### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.**

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero).
2. Pick the wake mechanism (t3.md, Other tools). Keep working in the turn while there is work. An event to watch (CI, a merge, a ref advancing) gets a watcher that wakes you on the event, `watch_pull_request` for a PR or a watcher subagent otherwise, with a long `schedule_task` interval as a fallback heartbeat. No event gets a fixed-interval `schedule_task` heartbeat sized to when the result is worth re-checking. Bind each schedule to the current thread, and delete it with `delete_scheduled_task` when the run stops. Pick each subagent's reasoning level for the job, per the Subagents section.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits if it advanced, and discards changes that didn't help.
4. Fix what stands in the way of the goal yourself, such as a broken skill, a flaky verifier, or a tooling failure, each in its own PR. List other problems you find in the report instead of fixing them, so the run stays at the scope the operator asked for. Do not stop to ask about reversible work. Surface only irreversible actions, product or preference calls no experiment can settle, or a real dead end.
5. Checkpoint every iteration via the **show-me-your-work** skill, a row for what changed and whether the predicate moved.
6. Stop when the predicate is met. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state.
