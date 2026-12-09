### Bug fix

**You own this task.** Delegate investigation and the fix to subagents, stay in the lead. Pick each subagent's reasoning level for the job, per the Subagents section.

Every shipped line traces to runtime evidence. A change that "might help" is a hypothesis, not a fix, and it does not ship. When evidence refutes a hypothesis, revert what it motivated.

1. Reproduce it yourself on the matching surface, driven as a user would (SKILL.md, Done means), even when a debug protocol says to ask the user to reproduce. Ask the user only with a specific reason your driver cannot reach the target, after driving it as far as it goes. If it won't reproduce directly, synthesize the trigger, tighten conditions, or instrument until it fires.
2. Find the cause by elimination. Seed the candidate hypotheses with a trace of the affected subsystem and the **why** skill for regression history. Each pass, take the split that cuts the most remaining problem space, get runtime evidence, and eliminate. When program state is unclear, instrument the code and read it as it runs. Confirm the surviving mechanism with runtime evidence before you fix it.
3. Delegate implementation to a subagent using your configured bug-fix model (default `claudeAgent/claude-opus-5-5 effort=xhigh`) with a specific scope.
4. The original repro now passes on the same surface.
5. Commit the failing repro or test before the fix, so history shows it failing first. The **tdd** skill has the cadence when the bug has a cheap local test. Skip the test when it would be expensive, integration-heavy, or unclear.
6. Run **Opening a PR**.

**Reply:** what was broken, root cause, fix, how you verified. Paste failing-then-passing repro output verbatim.
