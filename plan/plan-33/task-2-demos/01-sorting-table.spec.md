# Spec: the sorting table

## Behaviors
- **Given** the count of the day (`Before` is `pass`, `fail`, `flaky`, `skipped` or `not run`), **when** 33.2 is done, **then** `plan/plan-33/sorting.md` has one row per old Check and nothing else.
- **Given** a row whose leaf is `removed`, `last result` or `unclear`, **when** the table is read, **then** its Reason says in plain words what the Check was about and why it is gone or unclear.

## Rules
- Columns, in order: `Old Check`, `Before` (pass, fail, skipped, not run), `Leaf` (one of the eight of demo 01), `Area`, `New file`, `Label`, `Reason`.
- `Old Check` is the unittest id, or the proof-run module for a proof-run Check.
- `Before` is `flaky` for a Check that passed one run and failed the other. A flaky Check is always sorted `repaired`.
- Leaf words: `sorted in`, `last result`, `moved, not run`, `moved`, `real bug`, `repaired`, `removed`, `unclear`.
- Label: from the Check class's `PLAN` and `GROUP` when `PLAN` is a plan number (`PLAN = "19"`, `GROUP = "task-2"` → `plan 19 · 19.2`), else the plan its first commit names, else `by hand`.
- `New file` is empty for a removed Check.

## Examples
| Old Check | Before | Leaf | Area | New file | Label | Reason |
|---|---|---|---|---|---|---|
| `test.plan_3.test_task_1_template.Template.test_counter_red_when_a_behavior_is_removed` | fail | repaired | cross-plan | `test/cross_plan/test_plan_3_task_1_template.py` | `plan 3 · 3.1` | opened `plan/plan-3/task-1-demos/01-test-decision-tree.html`, deleted in `4e91c8f`; now reads the restored copy |
| `test.plan_2.test_task_5_docs.Docs.test_guard_build_py_leaves_existing_svgs_byte_identical` | skipped | last result | guides | | `run-only · plan 2` | guarded plan 2 while it was built; plan 2 is done |

## Not shown in the demo
n/a
