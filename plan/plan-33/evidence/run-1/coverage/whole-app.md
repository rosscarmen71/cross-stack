# Coverage Map: whole-app

**Area:** Checks across Areas, and Check files whose Checks no single Area has most of.

**Run:** `python3 -m unittest test.whole_app.test_plan_1_task_3`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/whole_app/test_plan_1_task_3.py::T.test_m | Night 0 cannot be booked | python3 -m unittest test.whole_app.test_plan_1_task_3.T.test_m | test/evidence/whole-app/test_m/ | plan 1 · 1.3 |
| test/whole_app/test_plan_1_task_3.py::T.test_n | The rates page names every room | python3 -m unittest test.whole_app.test_plan_1_task_3.T.test_n | test/evidence/whole-app/test_n/ | plan 1 · 1.3 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/whole_app/test_plan_1_task_3.py::T.test_m | moved in | plan 9 | from test/plan_1/test_task_3.py::T.test_m, map test/plan-1-coverage.md@3f6434b. Real bug, stays red: booking.book accepts night 0 (AssertionError: ValueError not raised, both runs), not fixed in the move |
| 2026-12-09 | test/whole_app/test_plan_1_task_3.py::T.test_n | moved in | plan 9 | from test/plan_1/test_task_3.py::T.test_n, map test/plan-1-coverage.md@3f6434b. Unclear: old Check of plan 1 (Task 1.3), red because docs/rates.txt was deleted in 7dde883 as "the old rates page", yet no other rates page exists, so whether users must still see every room's rate is for the user to say; moved unchanged and red |
| 2026-12-09 | test/plan_2/test_task_2.py::T.test_guard | last result | run-only · plan 2 | skipped since plan 2 was done, no result. Old Check test/plan_2/test_task_2.py::T.test_guard of plan 2: a run-only guard that booking.py kept its four functions while plan 2 was built |
