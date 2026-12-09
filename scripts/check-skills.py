#!/usr/bin/env python3
"""Fails if a skill or agent lacks its frontmatter, or a Markdown file points at a file that does not exist.

Checks every skills/<name>/SKILL.md for `name: <name>` and a `description`,
every agents/*.md for `name` and `description`, and every relative link and
`playbooks/<x>.md` reference in the repo's Markdown.
Usage: python3 scripts/check-skills.py"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules"}
LINK = re.compile(r"\]\(([^)\s]+)\)")
PLAYBOOK = re.compile(r"(?<![\w/.-])playbooks/[a-z0-9-]+\.md")
problems = []


def frontmatter(path):
    text = path.read_text()
    if not text.startswith("---\n"):
        return {}
    block = text[4:].split("\n---", 1)[0]
    return dict(line.split(":", 1) for line in block.splitlines() if ":" in line and not line.startswith(" "))


for skill in sorted((root / "skills").glob("*/SKILL.md")):
    meta = frontmatter(skill)
    rel = skill.relative_to(root)
    if meta.get("name", "").strip() != skill.parent.name:
        problems.append(f"{rel}: frontmatter name is not {skill.parent.name!r}")
    if not meta.get("description", "").strip():
        problems.append(f"{rel}: frontmatter has no description")

for agent in sorted((root / "agents").glob("*.md")):
    meta = frontmatter(agent)
    for key in ("name", "description"):
        if not meta.get(key, "").strip():
            problems.append(f"{agent.relative_to(root)}: frontmatter has no {key}")

ferret_mode = root / "skills" / "ferret-mode"
for md in sorted(root.rglob("*.md")):
    if SKIP_DIRS & set(md.relative_to(root).parts):
        continue
    rel = md.relative_to(root)
    for n, line in enumerate(md.read_text(errors="ignore").splitlines(), 1):
        for target in LINK.findall(line):
            path = target.split("#", 1)[0]
            if not path or re.match(r"[a-z][a-z0-9+.-]*:", path) or path.startswith(("/", "<", "~")):
                continue
            if not (md.parent / path).exists():
                problems.append(f"{rel}:{n}: link to missing {target}")
        if md.is_relative_to(ferret_mode) or md.is_relative_to(root / "docs"):
            for ref in PLAYBOOK.findall(line):
                if not (ferret_mode / ref).exists():
                    problems.append(f"{rel}:{n}: missing {ref}")

print("\n".join(problems) or "ok: frontmatter and links resolve")
sys.exit(1 if problems else 0)
