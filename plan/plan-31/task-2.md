# Sub-plan: /cross-plan reads the other plans

**plan-id:** 31  ·  **task-id:** 31.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 31.1


## Goal
`/cross-plan` reads every other unfinished plan while it writes one, settles contradictions with the user, works out the `Depends-on Plans` list, refuses loops, and asks about plans that needed a dropped plan.

## Why
- **Why the user wants this:** a plan cannot run before the plans it depends on, and two unfinished plans must not undo each other.
- **Why this result:** contradictions are settled while the second plan is written, when both are still cheap to change. A plan being built is never changed under its run.
- **Why this approach:** lines are only added to `/cross-plan`, each pointing to `plans-that-wait.md` or running `tools/plan-waits`.

## Out of scope
- New words and big decisions in other plans: plan 26's `domain-modeling` rule already compares them.
- `skills/cross-execute/`, the template and the rules file (Tasks 31.1 and 31.3).

## Permissions
- Live runs happen only in a throwaway project in a temporary folder. No plan file in this project changes, except plan 31's own.


## Final State
`/cross-plan` behaves as every path of demo 02 and every "After this plan" chat of this Task's demo.

### Final Verification
- `plan/plan-31/task-2-demos/01-cross-plan-chats.html` (+ `.spec.md`). Seven situations, today next to after. Made with the interactive-prototype playbook.
- `plan/plan-31/demos/02-writing-a-plan.html` (+ `.spec.md`): every path.
- **Live proof** (part of the plan's 8): `/cross-plan` writing a plan that contradicts an unfinished one, and one that would make a loop, in the throwaway project. A fresh agent reads both transcripts against demo 02's paths.
- **Must-have 4** of the plan for `skills/cross-plan/SKILL.md`: every old line is still there, in order, and no step heading changes.



## Current Delta
- Step 0.1 reads the plan folder only to find a free id.
- Step 2 compares the project with the demos, never with other plans.
- Nothing works out which plans a plan needs, or looks for loops.
- Nothing asks about plans that needed a dropped plan.



## How 
- Step 0 gains one step after the Plan View opens: run `tools/plan-waits reminders` and ask the dropped-plan questions it reports, as `plans-that-wait.md` says.
- Step 2 gains two steps after "Record your findings": read every other unfinished plan and settle contradictions as demo 02 shows; then write the `Depends-on Plans` list with a reason for each, and run `tools/plan-waits check <id>` to find loops.
- Step 6.5 gains one line: if the user drops the plan instead of approving it, set it to `discarded` and ask the dropped-plan questions about every plan that needed it.
- A corrected plan is shown as its changed lines in the Plan View, and gets a dated line in its `road map evolution`.

### How out of scope
- Changing the order or wording of any existing step.



## Context
- [order] Built once plans 26 and 28 are in main, after Task 31.1.
- [decisions] Every choice here is the agent's recommendation, taken as approved with the user's blanket yes.
