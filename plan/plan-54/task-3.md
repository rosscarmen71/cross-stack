# Sub-plan: The plan 6 benchmark
**plan-id:** 54  ·  **task-id:** 54.3  ·  **Date:** 2026-12-12  ·  **Status:** in progress
**depends-on:** 54.2
**After this you can:** Open `benchmark/plan-6-evonics.md` and see 3 measured "before" runs and the target
**Worth attacking:** a replay that runs PRs in a throwaway GitHub repo is costly to change once later plans compare against it; the other way (no PRs) would leave PR review out of verification's cost.

## Goal
Build `tools/replay` and use it to replay Evonics_Gym plan 6 three times with the skills as they are once plan 54 is merged, writing `benchmark/plan-6-evonics.md` as demo 02 shows.

## Why
- **Why the user wants this:** every later plan on the map shows a before and after on the same replayed past plan.
- **Why this result:** the user chose 3 "before" replays (option C of round 1), because "halved" only means something if a plain re-run doesn't already swing that much.
- **Why this approach:** a separate config folder and a throwaway repo keep the user's real skills, logs and Evonics_Gym untouched, while the replay still does every step a real run does.

## Out of scope
- "After" replays of later plans.

## Permissions
- The plan's permissions about `evonics-gym-replay`, the real Evonics_Gym, and the $150 stop after the first replay.

## Final State
`benchmark/plan-6-evonics.md` holds 3 measured replays, their middle values and ranges, and the map's target.

### Final Verification
- `plan/plan-54/task-3-demos/01-benchmark.spec.md`. Playbook: spec (the visual is the global demo 02).
- The plan's Final Verification items "The benchmark exists" and "The real Evonics_Gym is untouched".
- `builder-tests/test_replay.py` passes, using a fake `claude` and a fake `gh`, so it costs nothing.

## Current Delta
- The plan's item "No benchmark exists".

## How
- The plan's How items "Replays, `tools/replay`" and "The benchmark file".
- Replays run one after another, never at the same time, so they don't share GitHub's limits.
- Each replay's question log and `cost.md` are saved under `benchmark/plan-6-evonics/run-<n>/`.

### How out of scope
- Replaying any plan but Evonics_Gym plan 6.

## Context
- [benchmark] Start commit `365d4ab0` in Evonics_Gym ("chore(6): add plan 6 and its Task file and demos").

## Other Specs
- The real `~/.claude` folder and `/Users/carmenross/Evonics_Gym` are never written to.
