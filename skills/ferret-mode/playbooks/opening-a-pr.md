### Opening a PR

Invoked at the end of every other playbook, once the user said "Ship it" in the Feedback loop (SKILL.md) or the run is unattended.

Work from a git worktree off trunk, with one topic per PR (Non-negotiables). Rebase into small, landable commits. Before commit, reread the diff and delete what the change does not need (Laziness Protocol).

The title names a real symbol when one carries the change. The body is a one-minute briefing for the reviewer, and `## Tradeoffs` holds only the rejected alternatives a reviewer would otherwise ask about.

Stack follow-ups by base branch. Open the PR with `scripts/open-pr.sh --title <title> --body-file <file> [--base <branch>]` from this skill's folder. When the PR cannot be opened from here (no remote, or the body goes to a file), run it with `--check` instead. It fails on a title or body that breaks the format, prints the files the diff touches by folder, lists the comments the diff adds, and opens the PR ready for review. Cut any listed comment that does not state a constraint the code cannot show, then rerun it. Then call `link_pull_request` with the PR's URL. Opening a PR does not start a babysit.
