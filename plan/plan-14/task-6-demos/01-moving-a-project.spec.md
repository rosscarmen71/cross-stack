# Spec: Moving a project to one suite

## Behaviors
- **Given** a plan about to run, **when** the project and the plan's branch already use the one suite, **then** nothing is moved and the plan runs.
- **Given** a paused plan that resumes after the project was moved, **when** its own branch still has the old layout, **then** only its Checks are moved, on its branch and before any other work, with the same comparison and your approval of the report, and then the plan goes on.
- **Given** a project with the old layout, **when** another plan is running in it, **then** the move waits until that plan has finished.
- **Given** a project whose Checks have been moved away from main, **when** a Check gives another result than before, a count does not add up, or a Check is weaker, **then** nothing merges, main keeps the old layout, and you are told which Check it is and why.
- **Given** a move whose results and counts match and whose Checks are as strong as before, **when** you do not approve the report, **then** nothing merges, the move is corrected with your reasons, compared again and shown to you again.
- **Given** a move whose results and counts match and whose Checks are as strong as before, **when** you approve the report, **then** the whole move merges at once and the plan goes on.

## Rules
- A project has the old layout when its verification home holds a `plan-<n>-coverage.md` file. Test folders the project made for itself are not touched.
- The count before comes from the project's own test runner, not from the old Coverage Maps. A Check that no map mentions is moved and counted too.
- "Same result" is compared per Check, by name: a Check that passed still passes. A run-scoped guard of a finished plan is removed, and its last saved result goes in that plan's record.
- "Weaker" is decided by a fresh Judge that compares what each Check asserts before and after. Only paths, imports and file names may differ.
- Only a Verification Handler moves Checks.
- The old layout is deleted in the same merge that adds the new one, so `main` never holds both.
- The report has the layout of `plan/plan-14/demos/06-migration-report.html`.

## Examples
| Input | Expected output |
|-------|-----------------|
| A project with 12 Checks in `tests/plan_1/`, 1 of them a run-scoped guard | 12 before → 11 moved + 1 removed = 12 ✓. You are shown the report, and after your yes the whole move merges |
| The same project, but one moved Check can no longer find its sample file and fails | Nothing merges. "1 of 11 moved Checks gives another result: `test_empty_week` passed before and fails now, because it cannot find `empty.json`" |
| 12 before, 11 accounted for | Nothing merges. "Unaccounted for: 1", with the name of that Check |
| A Check compared with `== 3` before the move and `>= 1` after it | Nothing merges: the Judge calls it weaker |
| Plan B is paused with `test/plan_B/` on its branch, and the project is moved meanwhile | When plan B resumes, its Checks are moved on its branch first. The old folders never come back to `main` |

## Not shown in the demo
- The report itself: see demo 06.
- How long a move takes. It runs the whole layer twice.
