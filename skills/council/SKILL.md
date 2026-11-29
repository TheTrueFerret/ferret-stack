---
name: council
description: Three models from three vendors review the work or give feedback, and you revise until all three are satisfied. Use when the user says "council".
---

# Council

Read [t3.md](../ferret-mode/t3.md) once per session before you start agents. It covers `delegate_task`, waiting, and models.

Before the first round, address outstanding PR comments, fix known issues, and run the relevant checks. Give the council the updated work. Don't defer a known fix until the reviews return. If the user wants to drop the implementation and explore new ideas, skip fixes to code that is being replaced.

## Members

Seat one strong model from each of three vendors. Members the user names win, at high reasoning effort unless they name one. Otherwise use the `interrogate reviewers` line in `~/.config/ferret-stack/models.md`, or the review panel defaults in [ferret-mode](../ferret-mode/SKILL.md) (Subagents) when the file has no such line, each at the level it lists. An `inherit-parent` or `auto` entry is your own model and vendor. Never seat two models from one vendor (t3.md, Models). Call `orchestrator_capabilities` once per thread before the first round.

Never substitute another model for a member the user named. A seat from the models file or the defaults may take t3.md's same-family fallback, which keeps its vendor. If a seat fails to start, retry it once with a new `clientRequestId`. If it still fails, a named member is unavailable, or a vendor is unreachable, go on with the members you have, as long as two vendors remain. Otherwise stop. Either way, tell the user which member is missing and why, and put `not run` in its row for each round it missed.

## Each round

1. Start every member in one message: one `delegate_task` each, `role: "review"`, the worker.md line first (t3.md, Starting agents). Give each the user's request, the intent, and file paths or the branch and base to diff, not pasted content. For review or feedback, keep them read-only on the user's checkout. For a code review, ask each for a score out of 10.
2. Don't wait idle. When a result arrives, check its findings against the code at once and decide what to fix while the others run. Don't edit files in a checkout while a member still reviews it. If the user marked a member as non-blocking, don't wait for it, treat a late result as feedback, and don't record its score.
3. When all blocking members are in, summarize the useful findings, the disagreements, and the next steps. Make the changes you agree with and keep the reasons for the ones you reject.
4. Stop when every blocking member is satisfied. Otherwise start a fresh round with new `delegate_task` calls, never `t3_thread_send`, and give each member what changed and the findings you rejected with your reasons. Each full review pass is one round.

Fight scope creep. A finding outside the request goes in the report as a follow-up, not into this change.

## Report

A code review records each member's score per round. A member that gave no score gets `no score`. Never invent one.

```markdown
## Council review

Rounds: 2

| Member | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus 5.5 | 7/10 | 9/10 |
| GPT-6 Luna | 8/10 | 10/10 |
| Gemini 4 Neon | 7/10 | 9/10 |
```

If the work ends in a PR, put this section in the PR description, after `## Verification`, as its one extra heading. If the PR is already open, edit the description rather than posting a comment. With no PR, put it in the final reply.
