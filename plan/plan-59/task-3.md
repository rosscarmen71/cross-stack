# Sub-plan: Each job's Catch Proof

**plan-id:** 59  ·  **task-id:** 59.3  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** 59.1, 59.2

**After this you can:** Read each job's table and see which jobs moved to Sonnet

## Goal
`judge-catch-proof` proves each Judge Job, cheapest first, within $400, writes `plan/plan-59/catch-proof.md` and the proof index, so `judge-model` prints each job's earned model.

## Why
- **Why the user wants this:** money and usage limits; the map "Faster, cheaper verification" cuts verification cost without reducing quality (see plan 59 `why`). 43 Opus judges cost $57.22 in Evonics_Gym plans 6–11, 46% of verification.
- **Why this result:** as plan 59 `why`; the user took every recommendation.
- **Why this approach:** as plan 59 `how`.

## Out of scope
- Misses (59.4).
- PR Review's proof (plan 58).

## Permissions
- none (as the plan)

## Final State
Five Catch Proof sections and the check-in lighter proof in `plan/plan-59/catch-proof.md`, each with breaks, catches, cost per answer, sha256s and result; `test/break-collection/judges/proofs.md` points to it; the running total stayed under $400 or the user was asked.

### Final Verification
- `plan/plan-59/task-3-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-59/demos/01-judge-jobs-and-proofs.slides.html` slides 3–5 and its spec. Playbook: slides.
- Every section has every Caught Break of its job, Opus and Sonnet out of 3 (5 on disagreement), cost per answer for each, both sha256s, and the result by the switch rule. (skill run: cross-judge-chef)
- The check-in section names the Builder Test pinning that the Task's own verification always follows, and 3 + 3 check-in costs.
- N3: a Builder Test with set prices stops before the run that would pass $400 and asks; the real running total is in the file.
- After the proofs, `judge-model <job>` prints each section's result for all six jobs.

## Current Delta
- No judge proof tool; `compare-layer-catch-proof` and `skill-runs:675,1019` are the patterns.

## How 
- As plan 59 `how`: `claude -p` runs on `opus medium` and `sonnet high`, catch = verdict names `expect` as not passing, cost by `tools/meter`, cheapest job first, stop at $400.
- A break Opus catches 0 times is "not counted".

### How out of scope
- Anything another Task of plan 59 does.

## Context
- [plan] Plan 59 `context` applies.

## Other Specs
- none
