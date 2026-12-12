# Spec: Plan 6 measured

## Behaviors
- **Given** the Evonics_Gym folder and plan 6's saved chats, **when** `tools/meter find 6` runs, **then** it lists main session `3289005a-ebce-4076-abdf-b0e7d19d546c` among its candidates.
- **Given** `--session 3289005a-ebce-4076-abdf-b0e7d19d546c`, **when** `tools/meter measure 6` runs, **then** `plan/plan-6/cost.md` has one line per agent transcript in that session, a total within 1% of the session's last `cost-state` `totalCostUSD` ($120.06), the 3 group totals, and the test-run table.
- **Given** a made-up log with a message logged in 3 pieces, **when** measured, **then** its usage counts once.
- **Given** a session id with no log, **when** measured, **then** the output is `Cost: not measured, because session <id> has no saved log` and exit code 0.

## Rules
- Exit code is 0 whenever it wrote an output, including "not measured".
- Every number in the output comes from the logs; none is estimated.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 6's main session | ~52 agent lines, total ≈ $120 (±1%) |
| A Haiku agent | `price unknown`, total notes it |
| A judge idle 41 min between answers | Waiting includes those 41 min; Re-loaded shows the cache rewrite after it |

## Not shown in the demo
- The exact number of agents depends on the logs on this computer.
