# Sub-plan: One run per Shared Job

**plan-id:** 58  ·  **task-id:** 58.2  ·  **Date:** 2026-12-13  ·  **Status:** in progress

**depends-on:** none

**After this you can:** Start two runs at once and see one Move, one wait line, one ticket per cause

## Goal
Concurrent runs on one computer claim each Shared Job (the Move, old-problem tickets, one old bug's fix), so exactly one does it and the others wait with one line, never asking the user.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" aims to cut verification time and tokens without reducing quality (see plan 58 `why`). Plans 6, 7 and 11 started the same Move within 70 s (one 50-minute Move thrown away), plans 8–10 stopped to ask who owned it, and 8 causes got 16 tickets.
- **Why this result:** as plan 58 `why`; the user took every recommendation.
- **Why this approach:** as plan 58 `how`.

## Out of scope
- Runs on different computers.
- `plan-waits` (files only, unchanged).

## Permissions
- none (as the plan)

## Final State
`tools/claim` takes, renews, releases and shows Claims; the Move, ticket-making and old-bug fixes go through it; a losing run writes one wait line and builds on the owner's result.

### Final Verification
- `plan/plan-58/task-2-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-58/demos/01-shared-work.slides.html` and its spec, every behavior and example. Playbook: slides.
- `tools/claim take` by two processes at once, 100 tries: exactly one wins each time (Builder Test).
- A Claim untouched for 2 hours with its job unproven is taken over with one line; one written within 2 hours never is (Builder Test with a set clock).
- Two runs on one test project 1 s apart, 3 times: one Move each time, the wait line in the other, no ownership question (N2). (skill run: /cross-execute)
- Two runs finding the same old cause: one ticket, the second links it `(already open)`.
- Two runs needing the same old bug fixed: one fix commit, taken in by the later run and re-proven.
- `test_plan_33_task_1_playbook.py` updated to move.md's wording, never deleted.

## Current Delta
- SKILL.md:77-83, move.md:135-148, new-branch.md:16, opening-a-pr.md:10, pr-events.md:127-141, pr-watch:178 (reads `prs/move.md`), old-problems.md:57-62, :97-98; no claim code anywhere; test_plan_33_task_1 :158-161 pins `old way`, gone from move.md:145.

## How 
- Claim folder `<git common dir>/cross/claims/<job>/owner.md` made with `mkdir`; `last written` renewed at every finished Queue Entry and wake-up; stale after 2 hours with the job unproven.
- Jobs `move-checks`, `old-problems` (short, around read-and-create), and `fixes.md` under `old-problems` for old-bug fixes.
- A losing run writes the owner's Move PR into its own `prs/move.md` marked `owned by plan <x>`.

### How out of scope
- Anything another Task of plan 58 does.
