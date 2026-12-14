# Spec: The after replay

## Behaviors
- **Given** every Task merged and plan 54's 3 before replays present, **when** the replay runs, **then** one "after plan 59" line and the table.

## Rules
- Every rule of plan 59's `how` that applies to this Task holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| one failure all before replays found is missing | not done |
| money $51 vs $118 | shown only |

## Not shown in the demo
- n/a
