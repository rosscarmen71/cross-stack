# Spec: The plan 6 benchmark

## Behaviors
- **Given** plan 54 is merged, **when** `tools/replay` runs Evonics_Gym plan 6 from `365d4ab0` with cross-stack at that merge, **then** a full `/cross-execute 6` run happens in a temp folder against `evonics-gym-replay`, PRs included, and its `cost.md` is saved under `benchmark/plan-6-evonics/run-1/`.
- **Given** 3 replays have finished, **when** `benchmark/plan-6-evonics.md` is read, **then** it shows each replay and, for verification dollars, test-run minutes and whole-run dollars, the middle value, the range and the target.
- **Given** the first replay cost more than $150, **when** it ends, **then** nothing more runs until the user says to.

## Rules
- The real Evonics_Gym repo and folder, and `~/.claude`, are unchanged.
- Every question a replay asks is answered with its recommended option and logged.

## Examples
| Input | Expected output |
|-------|-----------------|
| Replays costing $96.40, $104.20, $88.90 | Whole run: middle $96.50, range $88.90–$104.20 |

## Not shown in the demo
- The real numbers are known only after the replays.
