#!/usr/bin/env python3
"""Prints every skill in the Ferret Stack as Markdown tables, read from each SKILL.md's frontmatter.

Usage: list-skills.py [words]   only skills whose name or description contains every word"""
import pathlib, sys

sys.stdout.reconfigure(encoding="utf-8")
skills_dir = pathlib.Path(__file__).resolve().parents[2]
words = " ".join(sys.argv[1:]).lower().split()


def unquote(value):
    if len(value) > 1 and value[0] == value[-1] == '"':
        return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(value) > 1 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def frontmatter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    if not lines or lines[0].strip() != "---" or end is None:
        sys.exit(f"{path}: missing or unclosed frontmatter")
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = unquote(value.strip())
    if not fields.get("name") or not fields.get("description"):
        sys.exit(f"{path}: frontmatter needs a name and a description")
    return fields


skills = [frontmatter(p) for p in sorted(skills_dir.glob("*/SKILL.md"))]
skills = [s for s in skills if all(w in f"/{s['name']} {s['description']}".lower() for w in words)]
query = " ".join(words)
if not skills:
    print(f"No Ferret Stack skill matches {query!r}.")
    sys.exit(0)

principles = [s for s in skills if s["name"].startswith("principle-")]
workflows = [s for s in skills if s not in principles]


def table(rows):
    return "| Skill | What it's for |\n| --- | --- |\n" + "\n".join(
        f"| `/{s['name']}` | {s['description'].replace('|', chr(92) + '|')} |" for s in rows)


def plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def and_list(items):
    return items[0] if len(items) == 1 else f"{', '.join(items[:-1])}{',' if len(items) > 2 else ''} and {items[-1]}"


sections = [f"{plural(len(skills), 'skill')}{f' matching {query!r}' if query else ''}: "
            f"{plural(len(workflows), 'workflow skill')}, {plural(len(principles), 'principle')}."]
if workflows:
    sections.append("## Workflow skills\n\n" + table(workflows))
if principles:
    sections.append("## Principles\n\n`/ferret-mode` reads these for you. Type one to load it on demand.\n\n" + table(principles))
auto = [f"`/{s['name']}`" for s in skills if s.get("disable-model-invocation") != "true"]
if auto:
    sections.append(f"Every skill loads when you type it. {and_list(auto)} also load{'s' if len(auto) == 1 else ''} when your words match.")
print("\n\n".join(sections))
