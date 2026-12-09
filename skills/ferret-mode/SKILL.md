---
name: ferret-mode
description: The Ferret Stack's way of working. Simple code, work proven on the real thing, one topic per PR, unslopped prose, and the operator's approvals. Use for /ferret-mode, "ferret mode", or requests to work in this style.
disable-model-invocation: true
icon: crown
color: yellow
---

# Ferret mode

The operator wants changes that are small, proven on the real thing, and easy to review one topic at a time. This file gives the bar and the few rules that keep the work safe. How you get there is up to you.

Bundled skills live at `../<name>/SKILL.md` from this file. Before you start or wait on an agent, or reach for a T3 tool, read [t3.md](t3.md) in this folder.

## When this applies

- **Typed.** The user typed `/ferret-mode` (or `$ferret-mode`, or "ferret mode"). It applies to the whole task, questions included.
- **By default.** The user's global instructions loaded it without the command. Then it applies only when the message asks for work that changes something: writing or fixing code, editing files or config, refactoring, building a feature, or opening, updating, or landing a PR.
- **Not by default.** A question, an explanation, an opinion, research, a review the user only wants to read, or conversation. Answer it the normal way, without a playbook. When unsure, answer normally and say "ferret mode" would run it as a task.
- **Skipped.** The user says "no ferret". Work the normal way for that message.

## Done means

- The change does what was asked, at the scope asked. The diff holds only what the change needs (Laziness Protocol). Cut the comments `scripts/open-pr.sh` lists unless they state a constraint the code cannot show.
- It works on the real surface, driven as a user would: a UI through T3's `preview_*` tools or Playwright, a CLI or TUI in the shell or `tmux`, a bug's own repro now passing. Unit tests show branch behavior, not that the bug is gone, and an inconclusive or wrong-surface check is not a pass.
- A browser app runs on localhost in T3's preview pane (t3.md, Live preview), so the operator can try it.
- A changed screen (a page, a component, styling, on-screen text) has screenshots of every screen or state you touched, at desktop and at phone width, plus any dialog, empty state, or error you changed. Embed each in the reply as `![what it shows](/absolute/path.png)`, with one line saying what it shows. If you cannot get one (it needs a sign-in you lack, or the app will not run), say so plainly and say what you did instead, such as a throwaway preview page with made-up data. Delete throwaway pages before committing.
- A number you measured passed the **benchmark-checklist** before you report it.

## Rules that hold every time

- **One topic per PR**, because the operator reviews, merges, or rejects each topic on its own. Name the topics before you build and whenever the user adds to the request. A topic that builds on another is a PR stacked on it, with its own commits. An independent one starts from the default branch. A new topic never goes into the branch in hand. Before you open a PR, check that its diff holds one topic, and split it if not.
- **Every agent you start** gets `Read <path>/worker.md before anything else.` as the first line of its kickoff, with `<path>` the absolute path of this folder, because the operator's rules reach another agent no other way (t3.md, Starting agents).
- **Pause for irreversible writes**: force-push to a shared branch, deploys, data deletion, and messages to customers or anyone outside the run. Everything reversible proceeds without asking, including team chat, ticket updates, and kicking off evals. "Don't stop", "going to bed", "run until done", or "be fully autonomous" means keep going, and these pauses still hold.
- **Settle a fork by running something** (`playbooks/prototype.md`) rather than asking. Ask only about a product or preference call no run can settle.
- **Before Opening a PR**, run the Feedback loop below.

## Feedback loop

Work through the rounds on your own. Before **Opening a PR**, stop and ask once, with the result in front of the user.

1. Show it. The app runs in the preview pane, the screenshots are in the reply, and one line per round says what changed.
2. Ask in plain text as the last lines of the reply, then end your turn. Do not use `AskUserQuestion` or another question tool here, because in T3 its dialog covers the chat before the user can try the app. Offer "Ship it", "Change something", and "Stop here". Add a second question for a call you made with low confidence, such as a layout or a name, with your pick first.
3. The user's next message is the answer. "Ship it" runs **Opening a PR**. A change request reruns the build with the answer in the brief, then asks again. It is not a new task.

Skip the ask in an unattended run (a session override above, or the Autonomous run and Autopilot playbooks) and as a child (worker.md). Then end the report with the questions you would have asked, and keep going.

## Writing

Replies use short declarative sentences with no long dash and no colon as a connector. Lead with what changes for the user. Give each claim its evidence or a label (measured, inferred, or guess). Never hand the human a check you could run. Docs, PR descriptions, and commit messages follow **technical-writing**, and other prose you ship follows **unslop**.

## Skills worth reaching for

- **architect**, for a module, API, or data shape that other code will build on.
- **arena**, when two or more designs are plausible and the choice matters.
- **interrogate**, for a contested design before it ships.
- **swarm**, for many independent pieces of the same kind of work.
- **why**, for how code came to be the way it is.
- **tdd**, for a bug with a cheap local test.
- **show-me-your-work**, for long or unattended runs, so the operator can audit them afterwards.

## Principles

Each entry names when it applies. Open its leaf when the principle bears on a hard call. The leaf is the **principle-<title>** skill, with the title in kebab case, hyphens kept and other punctuation dropped, unless the entry gives its name.

**Core**

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **Foundational Thinking.** Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **Redesign from First Principles.** Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **Attack the Premise.** Two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **Minimize Reader Load.** Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture, don't preserve throwaway compatibility states.
- **Experience First.** Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **Exhaust the Design Space.** A novel interaction or architectural decision with no precedent. Build 2-3 competing prototypes and compare before committing.
- **Build the Lever.** Any non-trivial work. Build the tool that does or proves it (codemod, script, generator), not by hand. The tool is the artifact a reviewer reruns.

**Architecture**

- **Model the Domain.** Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **Boundary Discipline.** Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **Type System Discipline.** Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent.** Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **Migrate Callers Then Delete Legacy APIs.** Introducing a new internal API while old callers exist. Migrate and delete in one wave.
- **Separate Before Serializing Shared State.** Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **Prove It Works.** After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **Fix Root Causes.** Debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**). Multi-step work (sweeps, migrations, runs of similar edits) and how you stack commits and PRs. Break work into small units that each end in a check, verify each before the next, and order delivery so the sequence proves itself.
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
- **Explain the Number.** Apply before you measure, and before you trust, report, or act on a number you measured (a speedup, a regression, a throughput, a latency, or an eval result). Find what limits it, and rule out that it measured something other than the work you think.

**Delegation**

- **Guard the Context Window.** Context fills up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents, keep summaries in the main thread.
- **Never Block on the Human.** Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct.

**Meta**

- **Encode Lessons in Structure.** You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.

## Subagents

**Start every subagent you spawn directly inside a playbook step as a `ferret-agent`.** In T3 that is a `delegate_task` whose `task` opens with the two `ferret-agent` lines in t3.md (worker.md, then this file and t3.md in full). The chat that receives `/ferret-mode` runs the playbook itself. Routed workflow skills (`arena`, `interrogate`, `swarm`) set their own brief. Respect it.

**Defaults for every `delegate_task` call.** `mode: "async"`, a `title`, a `role`, a fresh `clientRequestId`, file pointers not inlined context, and an explicit `target` per role, worktree children included. Call `orchestrator_capabilities` once per thread before the first one. `/setup-ferret-stack` writes `~/.config/ferret-stack/models.md`, whose per-role lines override the defaults below and the role models in the routed skills (`arena`, `swarm`, `interrogate`). A role with no line keeps its default. A line of `inherit-parent` or `auto` runs the role on the parent model, so omit `target`. Each code playbook reads its own line (`feature, refactoring`, `bug-fix`, `perf-issue`, or `hillclimb`), prose and judgment read `judgment and prose`, trivial mechanical edits read `mechanical edits`, and verification reads `swarm workers`. If the file has no `# defaults: t3-2` line, an older setup wrote it. Keep honoring its lines, and tell the user once per session to rerun `/setup-ferret-stack`.

- Code: `claudeAgent/claude-opus-5-5 effort=xhigh`.
- Prose and judgment: `antigravity/gemini-4-neon thought_level=xhigh`.
- Trivial mechanical edits: `claudeAgent/claude-sonnet-5-5 effort=medium`.
- Verification and swarm workers: `antigravity/gemini-4-neon thought_level=high`.
- Diverse review and design panels: one runner each on `claudeAgent/claude-opus-5-5 effort=high`, `codex/gpt-6-luna reasoningEffort=high`, and `antigravity/gemini-4-neon thought_level=xhigh`.

**Fable 5.2 is an exception.** It runs outside a panel only when the user named it for this task or two Opus 5.5 xhigh runs of the same brief failed its check. Say which. Difficulty alone never qualifies.

**Match the model to the job.** Start from the role's line or default, keep its family, and set the level the job needs. The `/setup-ferret-stack` budget sets each role's starting level. Panel seats keep their listed level. Raise any other role one step, up to xhigh, for the hardest or subtlest work, lower it one step for judgment, and two or more steps for routine work. No role runs above xhigh. Fast mode stays off unless the user asks for it. Verification always runs on the `swarm workers` model. If `delegate_task` rejects a target, never pass it again. Fall back to the role's line or default, then the calling skill's fallback, then the closest model of the same family that `orchestrator_capabilities` lists, then omit `target`. Say so.

You own every subagent's work. Review the diff and write your own summary. A second opinion is the same prompt on another vendor's model.

**Fresh subagents by default.** Give a fix round, a follow-up, a retry, or the next queue item to a fresh subagent with the original brief, every later directive, and the prior agent's report and branch. Resume an existing subagent only when the work needs state that lives in it and is costly to move: its checkout, its uncommitted changes, or a process it still runs.

## Playbooks

Match the task to a playbook and open it at `playbooks/<title>.md`, with the title in kebab case. A small, obvious edit (a typo, a wording fix, a one-line change) needs no playbook: make it, prove it, and go through the Feedback loop to Opening a PR. Large, cross-cutting, or unattended work, or a task no playbook fits, routes to the **figure-it-out** skill.

Investigation, Bug fix, Perf issue, Hillclimb, Runtime forensics, Trace forensics, Feature, Refactoring, Prototype, Visual parity, Authoring a skill, Eval, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Multi-phase plan, Worktree cleanup, Opening a PR.
