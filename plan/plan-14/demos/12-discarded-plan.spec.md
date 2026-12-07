# Spec: What happens to a discarded plan's Checks

## Behaviors
- **Given** a plan none of whose work was merged to `main`, **when** it is discarded, **then** no Check on `main` changes, and the plan's Check changes never reach `main`.
- **Given** a plan with a Task already merged to `main`, **when** the plan is discarded and that code is left in, **then** the Checks for that Task stay as they are.
- **Given** a Task of the plan that was never merged, **when** the plan is discarded, **then** `main` still has the older Checks that Task would have changed or retired.
- **Given** you also take the merged code out, **when** it is out, **then** the older Checks it changed or retired are restored and its new Checks are removed, each with a recorded reason.
- **Given** you take the merged code out but a later plan already built on one of its Checks, **when** that Check would be restored, **then** you are asked what it should say now, with the possible requirements in plain words.
- **Given** a discarded plan, **when** you look at its record, **then** it shows what was merged to `main`, which Checks were kept, and which Tasks were never built.

## Rules
- The Checks follow the code: a plan's Check changes reach `main` together with the work they check, and leave with it.
- When only some Tasks of a plan are merged, only those Tasks' Check changes reach `main`.
- A restored Check keeps its whole history, including the discarded change and the restore.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan A is discarded, nothing merged | Every Check on `main` is the same as before |
| Task A.1 ("stop" also ends the loop) was merged, then plan A is discarded | Plan 2's Check stays at "enough" or "stop"; the new-ideas and polling Checks on `main` were never changed |
| As above, and A.1's code is taken out | Plan 2's Check is restored to only "enough" |
| As above, but plan B already changed that Check | You are asked |

## Not shown in the demo
- Plans A and B are invented.
- Whether to take a discarded plan's merged code out is your decision when you discard it.
