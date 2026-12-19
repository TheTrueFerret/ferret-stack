#!/usr/bin/env python3
"""Runs a desktop app on a hidden screen and shows that screen on a localhost page.

Usage: desktop-demo.py --home <dir> [--port 6080] -- <command> [args...]

Open http://localhost:<port> to see the app and use it with the mouse and the
keyboard. The screen takes the size of the page. Nothing shows up on the real
desktop: the app gets its own compositor, its own session bus, no sound, and
<dir> as its home. Put the files and settings the demo needs in <dir> first,
such as <dir>/Music or <dir>/.config/<app>. The app inherits PATH and LANG only,
so pass anything else it needs with `-- env NAME=value <command>`.

The app starts again when it ends, so closing it is fine. The demo ends when the
app stops within 5 seconds of its start, or when this script stops.
Needs sway, wayvnc, and dbus-run-session."""
import argparse, base64, contextlib, hashlib, http.server, io, json, os, pathlib, shlex, shutil, signal, socket, subprocess, sys, tarfile, tempfile, threading, time, urllib.parse, urllib.request

NOVNC = "https://registry.npmjs.org/@novnc/novnc/-/novnc-1.7.0.tgz"
NOVNC_SHA256 = "32689f18d6abe96bc6530828a6bd0b9ae33bda07c083a6575ed255b5a8f2e903"

PAGE = b"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Desktop demo</title>
<style>
html, body, #screen { margin: 0; height: 100%; background: #111; overflow: hidden }
textarea { position: fixed; bottom: 0; left: 0; width: 1px; height: 1px; padding: 0; border: 0; opacity: 0 }
</style>
<div id="screen"></div>
<textarea id="text" aria-label="Paste text into the app" tabindex="-1"></textarea>
<script type="module">
import RFB from "/core/rfb.js";
const text = document.getElementById("text");
let rfb;
const connect = () => {
  rfb = new RFB(document.getElementById("screen"), `ws://${location.host}/screen`);
  rfb.resizeSession = rfb.scaleViewport = rfb.focusOnClick = true;
  rfb.addEventListener("connect", () => rfb.focus());
  rfb.addEventListener("disconnect", () => setTimeout(connect, 1000));
};
connect();
// T3's preview_act cannot type into a canvas, so it types here and the app gets the text as a paste.
let paste;
text.addEventListener("input", () => {
  clearTimeout(paste);
  paste = setTimeout(() => {
    rfb.clipboardPasteFrom(text.value);
    text.value = "";
    setTimeout(() => {
      rfb.sendKey(0xffe3, "ControlLeft", true);
      rfb.sendKey(0x76, "KeyV");
      rfb.sendKey(0xffe3, "ControlLeft", false);
      rfb.focus();
    }, 300);
  }, 300);
});
</script>"""

SWAY = """swaybg_command -
default_border none
default_floating_border none
output * mode 1280x800
exec dbus-run-session --config-file={run}/bus -- {run}/session
"""

# No service directories, so the app cannot start portals, a keyring, or mounts.
BUS = """<!DOCTYPE busconfig PUBLIC "-//freedesktop//DTD D-Bus Bus Configuration 1.0//EN" "http://www.freedesktop.org/standards/dbus/1.0/busconfig.dtd">
<busconfig>
  <type>session</type>
  <listen>unix:dir={run}</listen>
  <auth>EXTERNAL</auth>
  <policy context="default"><allow send_destination="*" eavesdrop="true"/><allow eavesdrop="true"/><allow own="*"/></policy>
</busconfig>
"""

SESSION = """#!/usr/bin/env bash
(swaymsg --monitor --type subscribe '["shutdown"]' > /dev/null; kill 0) &
wayvnc --unix-socket "$XDG_RUNTIME_DIR/vnc" &
cd {cwd}
while SECONDS=0; {command}; status=$?; ((SECONDS > 5)); do
  echo "desktop-demo.py: the app ended with status $status, starting it again"
done
echo "$status" > "$XDG_RUNTIME_DIR/status"
swaymsg exit
"""


def novnc():
    cache = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache") / "ferret-stack" / NOVNC_SHA256[:16]
    if not cache.exists():
        data = urllib.request.urlopen(NOVNC, timeout=60).read()
        if hashlib.sha256(data).hexdigest() != NOVNC_SHA256:
            sys.exit(f"desktop-demo.py: {NOVNC} does not match its checksum")
        cache.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache.parent) as tmp:
            tarfile.open(fileobj=io.BytesIO(data)).extractall(tmp, filter="data")
            os.rename(f"{tmp}/package", cache)
    return cache


def frames_to_vnc(browser, vnc):
    """Unpacks the browser's WebSocket frames until it closes the connection."""
    while len(head := browser.read(2)) == 2 and head[0] & 15 != 8:
        size = head[1] & 127
        if size > 125:
            size = int.from_bytes(browser.read(2 if size == 126 else 8))
        mask = browser.read(4)
        vnc.sendall(bytes(byte ^ mask[i % 4] for i, byte in enumerate(browser.read(size))))


def vnc_to_frames(vnc, browser):
    with contextlib.suppress(OSError):
        while data := vnc.recv(65535):
            size = bytes([len(data)]) if len(data) < 126 else b"\x7e" + len(data).to_bytes(2)
            browser.sendall(b"\x82" + size + data)
    with contextlib.suppress(OSError):
        browser.shutdown(socket.SHUT_RDWR)


def float_later_windows(env):
    """Lets one window fill the screen and floats the others above it, where sway would split the screen."""
    while not os.path.exists(env["SWAYSOCK"]):
        time.sleep(0.1)
    events = subprocess.Popen(["swaymsg", "--raw", "--monitor", "--type", "subscribe", '["window"]'], env=env, stdout=subprocess.PIPE, text=True)
    windows = []
    for line in events.stdout:
        event = json.loads(line)
        window = event["container"]
        command = ""
        if event["change"] == "new":
            windows.append(window["id"])
            if len(windows) > 1:
                outputs = subprocess.run(["swaymsg", "--raw", "--type", "get_outputs"], env=env, capture_output=True).stdout
                screen = json.loads(outputs)[0]["rect"]
                width, height = (min(window["geometry"][side] or screen[side], screen[side] * 9 // 10) for side in ("width", "height"))
                subprocess.run(["swaymsg", "--quiet", f"[con_id={window['id']}] floating enable"], env=env)
                time.sleep(0.3)  # A window that has just floated takes its own size first, and that undoes a resize.
                command = f"[con_id={window['id']}] resize set {width} px {height} px, move position center"
        elif event["change"] == "close" and window["id"] in windows:
            windows.remove(window["id"])
            if len(windows) == 1:
                command = f"[con_id={windows[0]}] floating disable"
        if command:
            subprocess.run(["swaymsg", "--quiet", command], env=env)


class Handler(http.server.SimpleHTTPRequestHandler):
    vnc = ""

    def do_GET(self):
        # Any site open in the operator's browser can reach localhost, and this page can type into the app.
        host = self.headers.get("Host", "")
        origin = self.headers.get("origin", f"http://{host}")
        if urllib.parse.urlsplit(f"//{host}").hostname not in ("localhost", "127.0.0.1", "::1") or origin != f"http://{host}":
            return self.send_error(403)
        if self.path == "/screen":
            return self.screen()
        if self.path.partition("?")[0] != "/":
            return super().do_GET()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)

    def screen(self):
        # wayvnc 0.10.2 has a WebSocket mode, but it crashes on the first handshake.
        self.close_connection = True
        accept = hashlib.sha1(self.headers["Sec-WebSocket-Key"].encode() + b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest()
        with socket.socket(socket.AF_UNIX) as vnc:
            try:
                vnc.connect(self.vnc)
            except OSError:
                return self.send_error(503)
            self.connection.sendall(
                b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                b"Sec-WebSocket-Accept: " + base64.b64encode(accept) + b"\r\n\r\n")
            threading.Thread(target=vnc_to_frames, args=(vnc, self.connection), daemon=True).start()
            with contextlib.suppress(OSError):
                frames_to_vnc(self.rfile, vnc)

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--home", required=True, type=pathlib.Path)
    parser.add_argument("--port", type=int, default=6080)
    parser.add_argument("command", nargs="+")
    args = parser.parse_args()
    missing = [tool for tool in ("sway", "wayvnc", "dbus-run-session") if not shutil.which(tool)]
    if missing:
        sys.exit(f"desktop-demo.py: install {', '.join(missing)} first")
    home = args.home.resolve()
    if home == pathlib.Path.home().resolve():
        sys.exit("desktop-demo.py: --home must be a throwaway folder, not your own home")
    home.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="desktop-demo-", dir="/tmp", ignore_cleanup_errors=True) as tmp:
        run = pathlib.Path(tmp)
        session = run / "session"
        session.write_text(SESSION.format(cwd=shlex.quote(os.getcwd()), command=shlex.join(args.command)))
        session.chmod(0o700)
        (run / "sway").write_text(SWAY.format(run=run))
        (run / "bus").write_text(BUS.format(run=run))
        Handler.vnc = str(run / "vnc")
        pages = novnc()
        server = http.server.ThreadingHTTPServer(
            ("127.0.0.1", args.port), lambda *a: Handler(*a, directory=str(pages)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        env = {name: os.environ[name] for name in ("PATH", "LANG") if name in os.environ}
        env |= {
            "HOME": str(home), "XDG_RUNTIME_DIR": tmp, "SWAYSOCK": f"{tmp}/sway.sock", "XDG_SESSION_TYPE": "wayland", "XDG_CURRENT_DESKTOP": "sway",
            "WLR_BACKENDS": "headless", "WLR_LIBINPUT_NO_DEVICES": "1", "WLR_RENDERER": "pixman",
        }
        sway = subprocess.Popen(["sway", "--config", str(run / "sway")], env=env, start_new_session=True)
        threading.Thread(target=float_later_windows, args=(env,), daemon=True).start()
        for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            signal.signal(sig, lambda *_: sys.exit(0))
        print(f"The demo runs at http://localhost:{args.port}", flush=True)
        try:
            sway.wait()
            status = run / "status"
            sys.exit(f"desktop-demo.py: the app ended with status {status.read_text().strip()}" if status.exists() else "desktop-demo.py: sway stopped")
        finally:
            try:
                os.killpg(sway.pid, signal.SIGTERM)
                sway.wait(5)
            except (ProcessLookupError, subprocess.TimeoutExpired):
                pass


main()
