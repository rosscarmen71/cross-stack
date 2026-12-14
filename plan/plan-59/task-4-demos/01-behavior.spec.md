# Spec: A miss sends the job back

## Behaviors
- **Given** a Sonnet `task` verdict pass at X and a later final verification failing `check_board_step`, **when** the Execution Agent re-runs it at X and it fails, **then** `judge-model miss task --check check_board_step --at X` is recorded, one `judge miss` ticket opens, and the next `task` judge runs on opus.
- **Given** the user says the coverage judge missed a weak Check, **when** the Execution Agent records it, **then** `judge-model coverage` prints `opus medium · missed …`.

## Rules
- Every rule of plan 59's `how` that applies to this Task holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| the Check also passes at X | not a miss |
| `close` with a proof that lacks the missed break | refused, miss stays open |

## Not shown in the demo
- n/a
