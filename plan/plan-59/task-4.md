# Sub-plan: A miss sends the job back

**plan-id:** 59  ·  **task-id:** 59.4  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** 59.1

**After this you can:** See a planted miss turn its job back to Opus in the same run

## Goal
A Judge Miss found by the Execution Agent, or reported by the user, puts its job on `opus medium` at once for every run on this computer, opens one ticket and adds the missed state to the Break Collection in the run's PR; a new passing proof closes it.

## Why
- **Why the user wants this:** money and usage limits; the map "Faster, cheaper verification" cuts verification cost without reducing quality (see plan 59 `why`). 43 Opus judges cost $57.22 in Evonics_Gym plans 6–11, 46% of verification.
- **Why this result:** as plan 59 `why`; the user took every recommendation.
- **Why this approach:** as plan 59 `how`.

## Out of scope
- Running proofs (59.3).

## Permissions
- none (as the plan)

## Final State
`judge-model miss|misses|close` write and read `<git common dir>/cross/judge-misses/<job>.md`; `handle-verification.md` says how a later failure is checked at the earlier commit; docs say how the user reports a miss.

### Final Verification
- `plan/plan-59/task-4-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-59/demos/02-misses-and-cost-summary.slides.html` slides 1, 3 and 4 and its spec. Playbook: slides.
- N4: a planted run where a Sonnet Task verification passes a broken board step and the final verification catches it records a miss, and `judge-model task` prints `opus medium · missed <Check> at <commit>` before the next judge starts. (skill run: /cross-execute)
- A failure on a Check added after X is not a miss.
- `judge-model close task --proof <file>` closes the miss only if that proof passes and includes the missed break.

## Current Delta
- Nothing records a miss today.

## How 
- As plan 59 `how` (A Judge Miss).

### How out of scope
- Anything another Task of plan 59 does.

## Context
- [plan] Plan 59 `context` applies.

## Other Specs
- none
