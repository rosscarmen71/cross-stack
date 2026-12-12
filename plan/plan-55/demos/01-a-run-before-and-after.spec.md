# Spec: A run, before and after plan 55

## Behaviors
- **Given** a judge's whole-layer run shows a failure that is not a proven old problem with `needed: no`, **when** the judge writes its verdict, **then** it has run no Non-negotiable break and no try beyond the Checks for that verdict, and both lines read `skipped: a Check failed`.
- **Given** a judge's whole-layer run is still going, **when** a Check has already failed or not, **then** the judge starts no break and no try beyond the Checks until the layer run has ended and every failure is classified.
- **Given** a Task's own verification or the final verification where every failure left is a proven old problem with `needed: no` (result `pass with old problems`), **when** the judge goes on, **then** it runs the breaks and the hunt exactly as on a `pass`.
- **Given** a Check open only as `needs-human` (an item only the user can judge), **when** every other Check passes, **then** the breaks and the hunt still run, as today.
- **Given** any judge briefed for a verification (a Task's verification point, its own verification, a fix round, the final verification, a verification after merged Task PRs, or old problems at the start), **when** it has its verdict, **then** it first writes the verdict, word for word as it will reply, to `plan/plan-<id>/verdicts/<name>-<n>.md` in the project root, with `<name>` the name its brief gives and `<n>` the next free number for that name, and only then replies.
- **Given** a verdict file already exists for the same name, **when** a new round is verified, **then** the new verdict gets the next number and the older file is left unchanged.
- **Given** a `needs-human` record that the ship entry waits for (kinds `older behavior`, `only you`, `dead end` for a removed part), **when** it is written, **then** its `Q<k>` is also added to the final verification's `waits-for`, and the final verification does not start until it is answered.
- **Given** a `news` record, **when** it is written, **then** nothing waits for it, the final verification included.

## Rules
- On a green round (`pass` or `pass with old problems`) the judge runs no fewer breaks and tries than today.
- No verdict a judge gives is missing from `verdicts/` when the run ends.
- No verdict file is ever overwritten or deleted during a run.
- The final verification never starts while a question the ship entry waits for is open.

## Examples
| Input | Expected output |
|-------|-----------------|
| Task 6.1 round 1: layer shows `test_history_steps` failing (new) | `V1-1.md`: Breaks `skipped: a Check failed`, Beyond `skipped: a Check failed`, Result `problem`; no new folder under `breaks/` for this round |
| Task 6.1 round 2: everything passes | `V1-2.md`: 4 breaks tried, 2 tries beyond the Checks, Result `pass`; `V1-1.md` unchanged |
| Final verification: 7 old red tests, `needed: no`, rest green | `V2-1.md`: breaks and hunt run, Result `pass with old problems` |
| Q2 (`older behavior`) open, everything else done | Queue: V2 `waits-for` holds `Q2`, V2 stays `pending`; after the answer V2 runs once |
| Q3 (`news`) open, everything else done | V2 starts; nothing waits for Q3 |

## Not shown in the demo
- Timings are made up; the real time each green round gains is measured by the "after" replay (demo 02).
- How the judge is held to the order (the step layout of its instructions) is decided in the `how`.
- Verdict file names inside a Task and for merged-PR verifications are decided in the `how`.
