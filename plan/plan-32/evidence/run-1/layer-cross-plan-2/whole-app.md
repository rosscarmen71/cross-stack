# Coverage Map: Whole app

**Area:** Checks that cross the books and lending Areas

**Run:** `python3 -m unittest discover -s test/whole-app -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/whole-app/test_whole_app.py::WholeAppChecks.test_only_shelf_py_changes_during_plan_2 | no file other than `shelf.py` changed since where this branch left `main` (committed, staged, unstaged or untracked), not counting `test/` and plan 2's own plan files | python3 -m unittest test.whole-app.test_whole_app.WholeAppChecks.test_only_shelf_py_changes_during_plan_2 | test/evidence/whole-app/test_only_shelf_py_changes_during_plan_2/ | plan 2; run-only · plan 2 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-10 | test/whole-app/test_whole_app.py::WholeAppChecks.test_only_shelf_py_changes_during_plan_2 | added | run-only · plan 2 | Final Verification: no file other than `shelf.py` changes while this plan is built. A guard: it passes now and fails if another file changes; deleted when plan 2 finishes. |
