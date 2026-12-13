# Sub-plan: The "after" replay and the plan 57 table

**plan-id:** 57  ·  **task-id:** 57.5  ·  **Date:** 2026-12-13  ·  **Status:** approved


**depends-on:** 57.1, 57.2, 57.3, 57.4

**After this you can:** read the plan 57 table in `benchmark/plan-6-evonics.md`: the deciding counts, the Catch Proof, and minutes and money shown next to the 3 "before" replays.

## Goal
One "after" replay of Evonics_Gym plan 6 at the tip of plan 57's Plan Branch is counted against plan 54's 3 "before" replays, and the plan 57 table says whether plan 57 is done.

## Why
- **Why the user wants this:** Inherited from plan 57.
- **Why this result:** counts decide and money is shown, the same rule as plan 55; a missed map target never fails a plan (map, Q3 A, Q4 A).
- **Why this approach:** `tools/replay` and the meter are plan 54's.

## Out of scope
- The map's minute and cost targets (checked after the Tidying and Cheaper judges plans).

## Permissions
- Inherited from plan 57's Permissions.

## Final State
`benchmark/plan-6-evonics.md` has one "after plan 57" line and a plan 57 table with the counts of demo 02, the Catch Proof table under it, and a verdict line.

### Final Verification
- `plan/plan-57/demos/02-after-replay.html` (+ `.spec.md`).
- Plan 57 Final Verification: "One 'after' replay, counted"; Non-negotiables N1, N3 and N9.

## Current Delta
- No plan 57 table; plan 54's 3 "before" replays (Task 54.3) and `tools/replay` are not in main yet.

## How 
- The counting reads the replay's Run Records, verdicts, `broken-lines.md`, `layer/` and meter output; each count's rule is in demo 02's spec.
- If plan 54's "before" replays are missing, the Task stops and asks the user.

### How out of scope
- Running more than one "after" replay.

## Context
- [map] Task 54.3 is to be finished as a follow-up before the first "after" replay (about $180–$400).

## Other Specs
- none
