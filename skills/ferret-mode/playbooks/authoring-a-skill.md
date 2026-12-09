### Authoring or modifying a skill

**You own the skill's voice.**

1. Use the **skill-creator** skill (the built-in for authoring SKILL.md files in Claude Code and Codex).
2. Run `python3 scripts/check-skills.py` from the stack's root. It fails on missing frontmatter and links that do not resolve.
3. Test cases if structural. Skip if subjective.
4. Run **Opening a PR**.

When in doubt, delete. Keep only prose that changes a decision: the goal, what done means, and the rules that hold, each with when it applies and why. Leave out steps the model would take anyway. When a script, lint, or check can decide a rule, put the rule there instead of in prose, per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.
