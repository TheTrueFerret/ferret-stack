### Opening a PR

Invoked at the end of every other playbook, once the user said "Ship it" in the Feedback loop (SKILL.md) or the run is unattended.

Work from a git worktree off trunk, with one topic per PR (SKILL.md, Rules). Rebase into small, landable commits. Before commit, reread the diff and delete what the change does not need (Laziness Protocol).

The title names a real symbol when one carries the change. The body is a one-minute briefing for the reviewer, and `## Tradeoffs` holds only the rejected alternatives a reviewer would otherwise ask about.

Stack follow-ups by base branch. From the project's checkout, on the PR's branch, run this skill's `scripts/open-pr.sh --title <title> --body-file <file> [--base <branch>] --check` by its full path. It fetches the base from `origin` and compares against that, fails on a title or body that breaks the format, prints the files the diff touches by folder, and lists the comments the diff adds. Cut any listed comment that does not state a constraint the code cannot show, commit, and check again. Then run it without `--check`, which pushes the branch and opens the PR ready for review. When the PR cannot be opened from here (no remote, or the body goes to a file), stop after the check. Then call `link_pull_request` with the PR's URL. Opening a PR does not start a babysit.
