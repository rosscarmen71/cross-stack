# Sub-plan: The "after" replay and the plan 58 table

**plan-id:** 58  ·  **task-id:** 58.5  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** 58.1, 58.2, 58.3, 58.4

**After this you can:** Read the plan 58 table in `benchmark/plan-6-evonics.md`

## Goal
One replay of Evonics_Gym plan 6 at the tip of plan 58's Plan Branch, counted against plan 54's 3 "before" replays.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" aims to cut verification time and tokens without reducing quality (see plan 58 `why`). Plan 58 is done on its own fixes seen working with no lost catch; the map's minute target is read here and decides nothing.
- **Why this result:** as plan 58 `why`; the user took every recommendation.
- **Why this approach:** as plan 58 `how`.

## Out of scope
- Running the "before" replays (plan 54 Task 54.3).

## Permissions
- none (as the plan)

## Final State
`benchmark/plan-6-evonics.md` has an "after plan 58" line and the plan 58 table of demo 03.

### Final Verification
- `plan/plan-58/task-5-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-58/demos/03-sonnet-and-replay.slides.html` slide 2 and its spec. Playbook: slides.
- Deciding counts as the plan's Final Verification; minutes and money shown (N1, N6). (skill run: /cross-execute)

## Current Delta
- `tools/replay` and `benchmark/` are not in main (plan 54 Task 54.3).

## How 
- `tools/replay` as plans 55–57 used it; replayed questions answered with recommendations; it asks before $150.

### How out of scope
- Anything another Task of plan 58 does.
