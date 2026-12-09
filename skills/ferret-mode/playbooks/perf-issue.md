### Perf issue

**You own the measurement story.** Tie every fix to a measurement. Reading source is not measuring.

1. Capture a baseline trace on the matching surface, driven as a user would (SKILL.md, Done means). Vet the baseline, and each later number, with the **benchmark-checklist** skill.
2. Trace the code to ground hypotheses. Don't claim a perf ceiling without running it first. Try the performance mantras in order, cheapest first, and stop at the first that meets the target:
   1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.
3. Plan the fix from the trace. Delegate implementation to a subagent using your configured perf-issue model (default `claudeAgent/claude-opus-5-5 effort=xhigh`). Pick each subagent's reasoning level for the job, per the Subagents section. Review the diff. Measure each attempt before trying the next.
4. Capture a post-fix trace and compare the artifacts (JSON to sqlite, diff).
5. Run **Opening a PR**, with the measurement in the PR.

For sustained improvement against a metric rather than a one-off fix, use the Hillclimb playbook (`playbooks/hillclimb.md`).

**Reply:** baseline number, post-fix number, delta, artifact path.
