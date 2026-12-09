### Refactoring

**You own the contract. The structure changes. The behavior does not.**

If the cleanup reveals a missing feature or a real bug, split it out and ship the structural change first against the pinned contract. A redesign is allowed, but name it and route to Feature. Large or cross-cutting structural work belongs to the **figure-it-out** skill.

1. Pin the behavior first. Trace the subsystem to learn its contract, then write a characterization test, snapshot, or equivalence harness that captures current behavior before any structure moves. Type check and lint are not a pin.
2. Name the target shape: the structure the code is missing (**principle-model-the-domain**) and what the module layout, types, and call graph would be if built today (**principle-redesign-from-first-principles**). The reshape must delete branches or invalid states, not add indirection. Boring code stays when its shape is already clear and local.
3. Subtract first. Delete dead code, collapse one-caller wrappers, drop redundant validators, and remove orphan references before the new shape goes in (**principle-subtract-before-you-add**).
4. Move in small behavior-preserving steps, each keeping the pin green. For an API reshape, migrate every caller and delete the old API in the same wave, with no shims or parallel paths (**principle-migrate-callers-then-delete-legacy-apis**). Check every rename against the files, because renames miss usages in strings, prose, and back-references. Delegate the mechanical edits to a subagent using your configured refactoring model (default `claudeAgent/claude-opus-5-5 effort=xhigh`) with a specific scope (file paths, the names being moved, the behavior to hold). Pick each subagent's reasoning level for the job, per the Subagents section.
5. Prove behavior is unchanged on the real artifact. For a larger reshape, diff old and new outputs, replay a recorded baseline, or smoke-run the matching surface.
6. Keep the change only if it lowers reader load somewhere (**principle-minimize-reader-load**). Otherwise revert it.
7. Rebase into small ordered commits: the subtraction, then the reshape, then any follow-on cleanup. Run **Opening a PR**.

**Reply:** the structure that changed, the pin you held it against, the equivalence proof, the reader-load delta, what shipped and what got reverted. No new behavior.
