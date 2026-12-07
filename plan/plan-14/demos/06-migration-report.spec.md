# Spec: The migration report accounts for every existing Check

## Behaviors
- **Given** the migration has run, **when** you open its report, **then** a summary shows the Checks before and the count per outcome (moved into an area, removed as a run-scoped guard, merged as an exact duplicate, retired because the behavior is gone) and **unaccounted for**, plus the sum line `moved + removed + merged + retired = <sum> = <before> ✓ nothing lost silently`.
- **Given** the summary, **when** you click an outcome, **then** the table shows only the Checks with that outcome. Searching by name filters it too.
- **Given** any old Check, **when** you find its row, **then** it shows where it lived (`file::Class::test`), its outcome, the area it now sits in, and the reason.
- **Given** the whole layer, **when** you read the report's last part, **then** one row per old folder shows before / moved / removed / merged / retired / accounted for, and the totals.

## Rules
- The move does not reach `main` in any project until you have approved this report.
- Checks that share a name keep it and go in separate files or classes, so none overwrites another.
- "Unaccounted for" is 0, and the sum line equals the count before, for every folder and for the whole layer. Otherwise the migration is not done.
- Counts are Check runs, as `unittest` counts them.
- A merge or retirement always names the other Check (merge) or the reason the behavior is gone (retire). None is made up to fill the table: on 2026-12-03 no exact duplicates were found by name. Same-named Checks in plan 1 and plan 3 test the same rule on different subjects, not the same requirement.

## Examples
| Input | Expected output |
|-------|-----------------|
| plan 2 (real data) | 69 before → 61 moved + 8 removed + 0 merged + 0 retired = 69 ✓ |
| whole layer (real data, 2026-12-03) | 292 before → 267 moved + 25 removed = 292 ✓; after: 267 Checks, all pass, 0 skipped |
| `test/plan_2/test_task_4_cross_plan.py::CrossPlan::test_guard_step_numbering_kept_and_lines_only_added` | removed: run-scoped guard of a done plan, passed throughout, result kept in plan 2's record |

## Not shown in the demo
- The areas are illustrative (by the file a Check was in); the real areas come from the Seam Map.
- Merged and retired are 0 in this sample; a real migration may find some by comparing requirements, not names.
- The report is a page saved in the project's `plan/` folder.
