# Set up Ferret Stack

In this page you install the skills and run your first task. Setup is one script.

## Install the skills

Clone the repository, then run its install script with `--default`:

```text
git clone https://github.com/TheTrueFerret/ferret-stack.git ~/coding-projects/ferret-stack
~/coding-projects/ferret-stack/scripts/install.sh --default
```

The script links every skill into `~/.claude/skills`, `~/.codex/skills`, and `~/.gemini/config/skills`, and the two agents into `~/.claude/agents`. Claude Code, Codex, and Antigravity threads in T3 Code all find the skills from there. The script is safe to run again, and it skips any path where something else already sits. `--default` also adds a marked block to `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, and `~/.gemini/GEMINI.md`, so a request to change something runs in ferret mode without typing `/ferret-mode`, while questions and chat are answered normally. Leave it off if you only want the slash command. To remove the stack, run `scripts/install.sh --uninstall`. It deletes only its own links and that block.

Because the skills are links, a `git pull` in the repository updates them everywhere at once.

## Desktop app demos

Skip this if you don't build desktop apps. Before an agent asks you to ship, it runs a live demo of your project. For a desktop app, such as one built with Electron or GTK, it uses a hidden screen on the T3 machine and shows it in T3's preview pane. That needs Linux with `sway` and `wayvnc`. On Arch, run `sudo pacman -S sway wayvnc`.

## Models

There is nothing to pick. Every helper runs on the model of the thread you type in, so choose that model and Ferret Stack follows it. A model you name in a prompt wins.

The review panels for `/arena`, `/interrogate`, and `/council` are the one exception, because their point is more than one vendor. They seat your model plus one each from the other vendors among Claude Opus 5.5, GPT-6 Luna on Codex, and Gemini 4 Neon on Antigravity.

A provider can be enabled and still fail to start, for example when you haven't signed in to it. Ferret Stack retries that seat once. If it fails again, Ferret Stack drops the provider for the rest of the session, tells you which one and why, and keeps at least two vendors on every panel. Signing in is yours to do.

## Add a verification skill

Give agents a way to prove app behavior in your project. Run [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md). It writes `.claude/skills/verify-<app>/`, with a link at `.agents/skills/verify-<app>` so Codex threads find it too. It's a project-local skill that teaches agents to drive your app the way a user does, and it proves the skill works once before handing it over. [Verify and ship](./06-verify-and-ship.md#create-a-project-verification-skill) covers it in depth.

If you're new to Ferret Stack, do this first. An agent that can check its own work keeps going until the check passes. An agent that can't hands every result back to you to check by hand. Of everything in this guide, the verification skill pays off the most.

When your code has concurrency, retries, a state machine, or a parser, also run [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md). Tests check the cases someone thought to write. A formal verification skill checks one key property of your code, such as "a job never runs twice at once", in every case within a stated scope. [Verify and ship](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) covers it.

## Keep the cost in check

Ferret Stack spends extra tokens on helpers and review panels. That's the price of the rigor. To spend fewer:

- Run the thread on a cheaper model. Every helper follows it.
- Ask `/arena` for fewer candidates when a decision is cheap to change.
- Save `/ferret-mode` for work that needs rigor. A small, obvious edit doesn't.

## Run your first task

Pick something real but small, and describe it the way you'd describe it to a colleague:

```text
/ferret-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

In a Codex thread, type `$ferret-mode` instead. Every skill in this guide works the same way, with `$` in place of `/`.

The agent matches the prompt to a playbook, the Feature playbook here, and plans from its steps. Where a thread has a todo tool, the plan shows up there.

The thread you type in is the lead. It plans, reads results, and talks to you. When a step needs a helper, the lead starts one with T3's `delegate_task`, and you see it appear as its own child thread. The lead doesn't sit and poll. When a helper finishes, its report arrives in the lead thread as a wake-up, and the lead picks up from there.

From here you can type normal follow-ups. The skill stays in the thread's context, so short follow-ups keep its rules. It fades as a long thread moves on, so start each new task with `/ferret-mode` again. To make it the default in every session, add a line such as "use /ferret-mode for multi-step tasks" to `CLAUDE.md` for Claude threads or `AGENTS.md` for Codex threads.

Next: [Route work through `/ferret-mode`](./02-ferret-mode.md).
