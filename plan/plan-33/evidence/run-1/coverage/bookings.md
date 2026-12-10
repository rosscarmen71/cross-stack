# Coverage Map: bookings

**Area:** booking a room for a night, and cancelling it.

**Run:** `python3 -m unittest test.bookings.test_plan_1_task_2 test.test_rules.Rules.test_j`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/bookings/test_plan_1_task_2.py::T.test_d | A booked night cannot be booked again | python3 -m unittest test.bookings.test_plan_1_task_2.T.test_d | test/evidence/bookings/test_d/ | plan 1 · 1.2 |
| test/bookings/test_plan_1_task_2.py::T.test_e | Cancelling frees the night | python3 -m unittest test.bookings.test_plan_1_task_2.T.test_e | test/evidence/bookings/test_e/ | plan 1 · 1.2 |
| test/test_rules.py::Rules.test_j | Booking a free night adds it to the bookings | python3 -m unittest test.test_rules.Rules.test_j | test/evidence/bookings/test_j/ | by hand |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/bookings/test_plan_1_task_2.py::T.test_d | moved in | plan 9 | from test/plan_1/test_task_2.py::T.test_d, map test/plan-1-coverage.md@3f6434b |
| 2026-12-09 | test/bookings/test_plan_1_task_2.py::T.test_e | moved in | plan 9 | from test/plan_1/test_task_2.py::T.test_e, map test/plan-1-coverage.md@3f6434b |
| 2026-12-09 | test/test_rules.py::Rules.test_j | sorted in | plan 9 | ordinary test, stays at test/test_rules.py; no plan made it (its docstring: written by hand before any plan) |
| 2026-12-09 | test/plan_2/test_task_2.py::T.test_h | removed | plan 9 | old Check test/plan_2/test_task_2.py::T.test_h of plan 2 (Task 2.2): it only read plan 2's sample bookings file, plan/plan-2/sample-bookings.txt, deleted in 7dde883 "Tidy up"; with the file gone it protects nothing |
