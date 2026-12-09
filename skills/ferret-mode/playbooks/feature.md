### Feature

**You own the design.** Delegate implementation. Stay in the lead.

1. Trace the affected subsystem, then name the data shape the change needs and the structure that organizes it (**principle-model-the-domain**): a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions.
2. Delegate code-writing to a subagent using your configured feature model (default `claudeAgent/claude-opus-5-5 effort=xhigh`) with a specific scope: file paths, the data shape, and success criteria. Pick each subagent's reasoning level for the job, per the Subagents section. When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved). A subagent forbidden to spawn satisfies this by owning the diff directly with the same review separation. No "standing by" reply that waits on a nested agent.
3. Build in small units, each verified before the next (**principle-sequence-verifiable-units**). Port an improvement to a shared primitive to every consumer, and verify each. Edit a file derived from upstream surgically, against its source.
4. Verify on the matching surface (SKILL.md, Done means).
5. If the design is contested, `interrogate` before shipping.
6. Rebase into small, ordered commits, stack follow-ups, and run **Opening a PR**.

Code-coupled work (one feature, one migration) goes to a single owner, who fans out internally once the blocking work is done. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Spawn a fresh owner rather than chaining interrupts.

**Reply:** what you built, what you chose and why, and open decisions. Tables for design alternatives.
