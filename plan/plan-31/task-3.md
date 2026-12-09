# Sub-plan: /cross-execute checks before it builds

**plan-id:** 31  ·  **task-id:** 31.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 31.1


## Goal
`/cross-execute` runs `tools/plan-waits` before it builds anything and follows demo 01: needed plans first or not now, no two plans on the same file at once, a paused plan gives up its turn, an older plan gets its list, dropped plans lead to questions, and queued plans are reminded once their wait is over.

## Why
- **Why the user wants this:** a plan built on one the user has not approved may have to be redone, and two plans editing the same file at once always leave edits to fit together.
- **Why this result:** no "start anyway", because the user prefers to wait and a wrong list is corrected instead. A paused plan gives up its turn so one forgotten plan holds up nothing.
- **Why this approach:** the check runs in step 1, where the main agent already talks to the user, before any branch is made.

## Out of scope
- Noticing merges, asking right after one, and starting by itself in `Hands-off`: Plan: Merges.
- `agents/cross-execute-chef/AGENT.md`, `skills/cross-plan/` (Tasks 31.1 and 31.2).

## Permissions
- Live runs happen only in a throwaway project in a temporary folder. No plan file in this project changes, except plan 31's own.


## Final State
`/cross-execute` behaves as every path of demo 01 and every "After this plan" chat of this Task's demo, and `docs/workflow.md` says so.

### Final Verification
- `plan/plan-31/task-3-demos/01-cross-execute-chats.html` (+ `.spec.md`). Eight situations, today next to after. Made with the interactive-prototype playbook.
- `plan/plan-31/demos/01-running-a-plan.html` (+ `.spec.md`): every path.
- **Live proof** (part of the plan's 8): the six `/cross-execute` runs named in the plan, each stopped at the check. A fresh agent reads the transcripts against demo 01's paths.
- **Must-have 1 and 2** of the plan: no Plan Branch is made in any live run that should wait.
- **Must-have 4** of the plan for `skills/cross-execute/SKILL.md` and `docs/workflow.md`.
- "start anyway" appears nowhere in `skills/cross-execute/` except in "There is no start anyway".



## Current Delta
- Step 1 confirms the plan id and checks `git status`, and nothing else.
- Non-negotiable 8 does not allow writing a list, setting `queued`, or a line in another plan.
- Step 3.2's `needs-human` record for a file outside the scope does not name a plan being built.
- `docs/workflow.md`'s "Coming back to a plan" has no row for waiting.



## How 
- Step 1 gains, as its first step, `tools/plan-waits reminders`, and after the plan id is confirmed, `tools/plan-waits check <id>` (with `--tasks`). A plan with no list gets one worked out and confirmed. Then follow `plans-that-wait.md`. Step 4 of step 1 hands over only on exit code 0, or for the needed plan the user chose to build first.
- Non-negotiable 8 gains the three allowed changes.
- Step 3.2, item 4: the `needs-human` record for a file in another running plan's scope names that plan.
- Where the user stops a run and drops the plan, ask the dropped-plan questions.
- `docs/workflow.md`: three new rows in "Coming back to a plan".

### How out of scope
- Any change to the Run Settings or the agent files.



## Context
- [order] Built once plans 26 and 28 are in main, after Task 31.1.
- [decisions] Every choice here is the agent's recommendation, taken as approved with the user's blanket yes.
