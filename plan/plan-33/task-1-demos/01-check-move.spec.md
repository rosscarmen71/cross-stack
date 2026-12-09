# Spec: check-move

## Behaviors
- **Given** the `clean` sample move, **when** `check-move test --before <commit> --table <table>` runs, **then** it prints `✓ <n> old Checks: <n> moved, <n> sorted in, <n> moved not run, <n> repaired, <n> last result, <n> removed, <n> real bugs, <n> unclear, 0 missing · every Check that passed still passes` and exits 0.
- **Given** an old Check with no row in the sorting table or no matching history row, **when** it runs, **then** it prints `✗ "<old id>" has no new place and no removed row.` and exits 1.
- **Given** a Check that passed twice before and fails, errors or is skipped now, **when** it runs, **then** it prints `✗ "<check>" passed before the move and does not pass now.` and exits 1.
- **Given** an old Check that passed one run and failed the other, with no `repaired` row, **when** it runs, **then** it prints `✗ "<check>" passed once and failed once before the move, and was not repaired.` and exits 1.
- **Given** a moved file whose diff changes a line that is not an `import` line, a `python3 -m test.` command or path text naming a moved file or its Evidence folder, and that has no `repaired` row, **when** it runs, **then** it prints `✗ <file>: line <n> changed, and it is not a repair.` and exits 1.
- **Given** a `removed` or `last result` row with an empty Why, **when** it runs, **then** it names the Check and exits 1.
- **Given** `--plan 4` on a moved project with plan 4's Checks newly moved, **when** it runs, **then** it checks only plan 4's old Checks and passes.

## Rules
- Standard library only. It writes nothing in the project, and removes its throwaway worktree even when it fails.
- Every problem is listed in one run, one `✗` line each, in plain words.
- An old Check that failed before counts as passing-before only if it passed both runs.

## Examples
| Sample move | Exit | Output |
|---|---|---|
| `clean` | 0 | `✓ 12 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 1 removed, 0 real bugs, 0 unclear, 0 missing · …` |
| `dropped` | 1 | `✗ "test.plan_1.test_task_1.T.test_a" has no new place and no removed row.` |
| `weakened` | 1 | `✗ "…test_b" passed before the move and does not pass now.` |
| `edited-body` | 1 | `✗ test/booking/test_plan_1_task_1.py: line 14 changed, and it is not a repair.` |

## Not shown in the demo
n/a
