# Fixtures of plan 40 (Helpers and honest checking)

* `baseline/`: every product file in plan 40's Road Map file scopes as committed at `7c112aa`, the Plan Branch
  before the build (main with plans 34, 35 and 36 in). Must-have 8 (`test/plan_40/test_plan_level.py`) compares
  with it. No file of the file scopes is new.
* `old-layer.sha256`: the sha256 and path of every committed file under `test/` (the old Checks, their helpers,
  fixtures and Coverage Maps) outside the Road Map's file scopes at `7c112aa`, compiled `.pyc` files and
  `test/evidence/` left out (526 files). The guard for "No other old Check may be loosened" compares with it.
* `hook/` (Task 40.1): the samples the hook Checks of `test/plan_40/test_task_1_helpers.py` build a scratch project
  from: `old-layout/` and `one-set/` hold a `verification-layer-paths.txt` with the layer at `test/` (a `command:`
  that the `builder-tests:` command starts with, so only plan 35's allowance lets it run); `file-list.txt` is the file
  list of the Task's worktree `cross-plan-7-task-1` (`reports/`, `builder-tests/`, as the Task spec's Examples say);
  `own-file-list.txt` is the file list of the helper worktree `cross-plan-7-task-1-h2`, which keeps its own.
