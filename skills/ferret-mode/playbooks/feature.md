### Feature

**You own the design.**

1. Trace the affected subsystem, then name the data shape the change needs and the structure that organizes it (**principle-model-the-domain**): a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions.
2. Build in small units, each verified before the next (**principle-sequence-verifiable-units**), yourself or through subagents when the work splits (SKILL.md, Subagents). When the implementation admits several valid shapes (error handling, abstraction layer, test structure), run the **arena** skill so the runners surface the alternatives and the cross-judge guards the pick. Port an improvement to a shared primitive to every consumer, and verify each. Edit a file derived from upstream surgically, against its source.
3. Verify on the matching surface (SKILL.md, Done means).
4. If the design is contested, `interrogate` before shipping.
5. Rebase into small, ordered commits, stack follow-ups, and run **Opening a PR**.

**Reply:** what you built, what you chose and why, and open decisions. Tables for design alternatives.
