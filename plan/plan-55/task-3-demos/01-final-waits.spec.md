# Spec: The final verification waits for your answer

## Behaviors
- **Given** an `older behavior` record Q2 is written while the final verification V2 is `pending`, **when** the queue is updated, **then** V2's `waits-for` holds `Q2` and V2 stays `pending` until Q2 has an answer.
- **Given** an `only you` or a `dead end` (removed part) record, **when** it is written, **then** the same happens.
- **Given** a `news` record, **when** it is written, **then** nothing waits for it.
- **Given** V2 is already `running` or `done`, **when** such a record is written, **then** V2's `waits-for` is not changed.

## Rules
- The final verification never starts while a question the ship entry waits for is open.

## Examples
| Input | Expected output |
|-------|-----------------|
| Q2 older behavior open, V1, V3, V4 done | V2 `pending`, waits-for `V1, V3, V4, Q2` |
| Q3 news open, everything else done | V2 starts |

## Not shown in the demo
n/a
