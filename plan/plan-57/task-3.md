# Sub-plan: Saved tricks and loops that settle

**plan-id:** 57  ·  **task-id:** 57.3  ·  **Date:** 2026-12-13  ·  **Status:** approved


**depends-on:** 57.2

**After this you can:** run `python3 plan/plan-6/layer/breaks/6.1/01-….py --at HEAD` yourself, see round 2's coverage judge re-run every saved trick first, and see a builder refused when it reads `plan/*/layer/`.

## Goal
Every Fooling Trick a coverage judge proves is saved as a runnable file under `plan/plan-<id>/layer/breaks/<task id>/`, every later judge of the loop runs them all before hunting, loops settle by round 3, and a stuck loop asks the user with the trick's command; the folder never lands in a PR and builders never see it.

## Why
- **Why the user wants this:** Inherited from plan 57: fix loops started from nothing each round (plan 7's coverage judges were 79% of its judge cost).
- **Why this result:** map Q4 A, after comparing with pstack: only run-proven points count, dismiss from round 3, ask at the cap.
- **Why this approach:** plan 57 How: "Where saved tricks and proofs live" (the user can open and run a trick), "A trick file".

## Out of scope
- A verification judge's step-9 breaks under the Evidence folder: unchanged, always re-run.
- PR Review loops (57.4).

## Permissions
- Inherited from plan 57's Permissions.
- Task 57.3: it may only add `plan/*/layer/` to what `agents/hooks/guard-verification-layer.py` hides; it changes nothing else the guard allows or refuses.

## Final State
A `layer-tricks` tool next to `compare-layer` saves and replays tricks; `/cross-verification` 6.3 and 6.4 save every proven trick, have each fresh judge replay them first, apply the round-3 rule and stop at `fix attempts` with the open dispute and the trick's command; `plan/plan-<id>/layer/.gitignore` ignores everything; the hook hides `plan/*/layer/` from `cross-execute-sub-chef` and `cross-runner-chef`.

### Final Verification
- `plan/plan-57/task-3-demos/01-tricks-and-loops.spec.md`: saving, replaying and the loop's end. Playbook: spec.
- Moments 2 and 4 of `plan/plan-57/demos/01-a-run-today-and-after.html`.
- Non-negotiables N7 and N8 of plan 57.
- Plan 57 Final Verification: "Tricks carried forward", "Loops settle", "A stuck loop asks you".

## Current Delta
- Plan 57 Current Delta: "Tricks vanish", "Fix-loop limits" (the coverage loop's `fix attempts` only).

## How 
- Plan 57 How: "Where saved tricks and proofs live", "A trick file", N7, N8.
- The hook gets one constant for `plan/*/layer/`, not a line in each plan's `verification-layer-paths.txt`, so it holds for every plan and a standalone `/cross-verification` run from the first minute.

### How out of scope
- Changing which agents the hook already blocks from the Verification Layer.

## Context
- [map] pstack: fresh agent with the last report, only run-proven findings survive, lean to dismiss from the 3rd pass.

## Other Specs
- none
