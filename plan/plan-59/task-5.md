# Sub-plan: The "after" replay and the plan 59 table

**plan-id:** 59  ·  **task-id:** 59.5  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** 59.1, 59.2, 59.3, 59.4

**After this you can:** Read the plan 59 table in `benchmark/plan-6-evonics.md`

## Goal
One "after plan 59" replay of Evonics_Gym plan 6 at the Plan Branch tip, and a plan 59 table beside plan 54's 3 "before" replays.

## Why
- **Why the user wants this:** money and usage limits; the map "Faster, cheaper verification" cuts verification cost without reducing quality (see plan 59 `why`). 43 Opus judges cost $57.22 in Evonics_Gym plans 6–11, 46% of verification.
- **Why this result:** as plan 59 `why`; the user took every recommendation.
- **Why this approach:** as plan 59 `how`.

## Out of scope
- Any map target deciding this plan.

## Permissions
- none (as the plan)

## Final State
`benchmark/plan-6-evonics.md` has the "after plan 59" line and the plan 59 table: judges per job and model, failures not found, Sonnet judges without a current proof, verification money, test-layer minutes.

### Final Verification
- `plan/plan-59/task-5-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-59/demos/02-misses-and-cost-summary.slides.html` slide 5 and its spec. Playbook: slides.
- N1: failures not found = 0; Sonnet judges without a current proof = 0. (skill run: /cross-execute)
- N5: the replay's meter total is at most $150, or a question appears before it passes $150. (skill run: /cross-execute)
- Money and minutes are shown and never decide; the map's cost target is read here.

## Current Delta
- `tools/replay` and `benchmark/` are not in main (Task 54.3 follow-up, needed first).

## How 
- As plan 59 `how`; replayed questions answered with recommendations.

### How out of scope
- Anything another Task of plan 59 does.

## Context
- [plan] Plan 59 `context` applies.

## Other Specs
- none
