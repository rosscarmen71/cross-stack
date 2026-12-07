# Spec: Before → after, and what happens to today's Checks

## Behaviors
- **Given** today's layer (2026-12-03: `test/plan_1`, `plan_2`, `plan_3`, `plan_5` with 286 Checks, `hooks` with 6, four `plan-<n>-coverage.md` files), **when** this plan is done, **then** there are no `test/plan_<n>/` folders and no `plan-<n>-coverage.md` files, and the Checks form one suite grouped by what they check.
- **Given** the 261 Checks of done plans that test lasting behavior and the 6 `hooks` Checks, **when** they are migrated, **then** each sits in the area it checks, keeps `made by plan N`, and still passes.
- **Given** the 25 run-scoped guards of done plans, **when** they are migrated, **then** they are removed from the suite and each plan's record says "passed throughout, removed".
- **Given** two existing Checks found to test exactly the same requirement, **when** they are migrated, **then** they become one Check, the other plan is recorded as citing it, and the merge is recorded.
- **Given** an existing Check whose behavior no longer exists, **when** it is migrated, **then** it is retired with a recorded reason, never silently deleted.
- **Given** plan 4's Checks are on its own branch, **when** plan 4 merges, **then** they join the one suite. Until then they are not on `main`.

## Rules
- Every one of the 292 Checks is accounted for (moved, removed, merged or retired) with a reason. The migration report lists the counts per outcome, and they add up to 292.
- After the migration the whole suite passes with 0 skipped.
- The area names on slide 4 are illustrative; the real areas come from the Seam Map.

## Examples
| Input | Expected output |
|-------|-----------------|
| `test/plan_2/test_task_4_cross_plan.py::test_step_1_2_shows_a_demo_menu` | Lives under `cross-plan ▸ Demo menu`, tagged `made by plan 2` |
| plan 2's run-scoped "no other files change" guard | Not in the suite; plan 2's record: "Guards: 8, passed throughout, removed" |
| Filter plan 2 in the Layer View after the migration | Every item plan 2 asked for, with the Check proving it today |

## Slides
1. Summary: today vs after. 2. The layer on `main` today, with numbers. 3. Why per-plan breaks: one story, plus the research. 4. After: one suite grouped by what it checks, and plan traceability. 5. Migration table for all 292 Checks. 6. The three trees' rules on one page. 7. What done looks like.
