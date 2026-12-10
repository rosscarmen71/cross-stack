# Sub-plan: Fixes that don't give up

**plan-id:** 42  ·  **task-id:** 42.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none

**After this you can:** watch a sample Task pass after four fixes, each one that didn't help undone and taken over by a fresh builder, and see a dead end reach you in the chat while another Task keeps building, with a fresh builder carrying on after your answer.
**Worth attacking:** a fix loop with no count must still never repeat a fix, never lose a Tried line across handovers, and never lower the goal; a question must never be shown twice or lost.

## Goal
Remove every limit on fixes in `/cross-execute`. Every fix proves its cause and fixes every place the fault appears; a fix that didn't help is undone and a fresh builder takes over with the Tried List; a shared assumption is tested before a third fix; a part is replanned before a Dead End. Questions reach the user as soon as they are written, numbered, while the rest keeps building, and a fresh builder continues with the answer.

## Why
- **Why the user wants this:** the stack is bad at problem-solving and the user likes how pstack does it (goals 3 and 11). Agents must never "just keep trying the same thing to pass" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** [What happens when a fix keeps failing?](https://github.com/rosscarmen71/cross-stack/issues/49) and decision record 0033: the pstack way, no limit on tries, asking only at a real dead end or for a choice that is the user's, right away, with the rest building; a fresh agent continues after the answer with the list of what was tried. The user accepts that a stuck part can use much more time and usage before they hear of it.
- **Why this approach:** plan 40 already builds a handover with a Handover block and a step for the fresh builder, so a failed fix is one more reason for it, not a new mechanism. A read-only background command, like plan 38's PR Watcher, is the only way the chat can hear of a question while the Execution Agent keeps running its sub-agents.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- Repairs, files outside the list and clashes with older behavior (42.2); choices and `Mode` (42.3); guards (42.4); named steps (42.5).
- `/cross-verification`'s own dispute limit.
- How a `flaky Check` or `moved code` is repaired: only its "counts as one fix attempt" changes here.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 1 to 12 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md`, its `## Needs human` record, and rules 1 to 22 of `plan/plan-42/task-1-demos/01-fixes-and-questions.spec.md` hold in `handle-task.md`, `bug-fix.md`, `handle-verification.md`, `/cross-execute`, `cross-execute-chef`, `tools/run-questions` and the guides.

### Final Verification
- `plan/plan-42/task-1-demos/01-fixes-and-questions.spec.md`: the fix loop's wording, the Handover block for a failed fix, the record form, `tools/run-questions`, and practice runs 1 and 2. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Every path of `plan/plan-42/demos/03-when-a-fix-fails.html` holds.
- Slides 1 and 2 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` describe the result.
- Must-haves 1 to 4 of the plan.
- `tools/run-questions` gives the output and exit code of every Example row of the Task's spec, on fixture queue files in `test/fixtures/plan-42/`, and never writes a file.
- `docs/images/run.svg` and `docs/images/answers.svg`, redrawn by `docs/images/build.py`, say "At a dead end: asks you" and "A fresh Sub-agent continues, with what was tried", with no label overlapping another.
- Lines no rule here touches stay word for word.

## Current Delta
- `agents/cross-execute-chef/AGENT.md` L39: the `Fix attempts` row.
- `handle-task.md` L31 (brief), L61–62, L66–73 (the fix loop with a count and one builder), L100 (step 6, a new set of fix attempts for the same agent). After plan 40, its "Running out of room", `handover` report, Handover block and step 8; after plans 34 and 36, the lines that make a rejected Check change or a PR Review send-back use a fix attempt.
- `bug-fix.md` L10–17: proves the cause, but fixes one place and keeps no Tried line.
- `handle-verification.md` L51 and L55, and step 6.1's brief, which carries no list of what was tried.
- `SKILL.md` L69 (passes fix attempts to the Verification Handler), L58 (step 1.4, the main agent only passes questions once the Execution Agent ends), L159–160 (one report once nothing can move; the same sub-agent resumed), L170, and the record at L174–184. After plan 40, a hunt send-back uses a fix attempt.
- `tools/run-questions` does not exist.
- Guides: `docs/when-it-asks-you.md` L20, L25 and "What you are shown"; `docs/judge-decision.md` L6; `docs/execution-settings.md` L9; `docs/images/build.py` L328 and L352, with `run.svg` and `answers.svg`.

## How
- Every rule of `plan/plan-42/task-1-demos/01-fixes-and-questions.spec.md`, word for word where it gives the words.
- The fix loop names `principle-fix-root-causes`, `principle-maker-never-has-the-last-word`, `principle-attack-the-premise` and `principle-use-helpers-on-purpose` in brackets on the sentences that follow them; step 3.2 item 4 names `principle-never-block-on-the-human`.
- `tools/run-questions` is a Python 3 file with the standard library only and a `#!/usr/bin/env python3` line, executable, in the style of `tools/show-plan`. It finds the queue file at `plan/plan-<id>/execution-queue.md` under the current folder, and reads `## Needs human` records by their `### Q<k> · ` headings.
- The record numbers `Q<k>` are given by the Execution Agent, the only writer of the queue file, in the order written.
- The redraws use `docs/images/build.py` as it is, changing only the two labels' text.
- **Proof:** text Checks for every changed line; Checks of `tools/run-questions` on fixtures; practice runs 1 and 2 of the plan.

### How out of scope
- A file for the Tried List. It lives in reports, Handover blocks, records and briefs only.
- Any change to `agents/hooks/guard-verification-layer.py`.

## Context
- [auto-yes] Who makes the next fix after one that didn't help? → a fresh builder through plan 40's `handover`, reason `failed fix`.
- [auto-yes] 🟡 (agreed, but unsure) How does a question reach the user right away? → `tools/run-questions wait` in the background, answers passed with SendMessage; a guess, no research.
- [auto-yes] 🟡 (agreed, but unsure) "Counts as one fix attempt" for a `flaky Check`, `moved code` and every send-back becomes one more Tried line.
- [auto-yes] 🟡 (agreed, but unsure) `/cross-verification` keeps its own dispute limit; `/cross-execute` stops passing a number.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 1, the test brief's instructions to base fixes on a given assumption stand in for a real wrong guess, which can't be forced on cue.
- A fresh builder that finds the branch tip is not the Handover's revert commit reports `needs-human` with both commits, and changes nothing (as plan 40 says).
- A record already shown is never shown again, even after a fresh Execution Agent takes over (plan 40): the main agent keeps the highest `Q` number shown.
