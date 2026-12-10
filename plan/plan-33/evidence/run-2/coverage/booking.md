# Coverage Map: Booking

**Area:** prices, booking and cancelling rooms

**Run:** `python3 -m unittest discover -s test/booking -t . && python3 -m unittest test.test_rules`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/booking/test_plan_1_task_1.py::T.test_a | A small room costs 60 a night | python3 -m unittest test.booking.test_plan_1_task_1.T.test_a | test/evidence/booking/test_a/ | plan 1 · 1.1 |
| test/booking/test_plan_1_task_1.py::T.test_b | A large room costs 100 a night | python3 -m unittest test.booking.test_plan_1_task_1.T.test_b | test/evidence/booking/test_b/ | plan 1 · 1.1 |
| test/booking/test_plan_1_task_1.py::T.test_c | 10% off from 300 | python3 -m unittest test.booking.test_plan_1_task_1.T.test_c | test/evidence/booking/test_c/ | plan 1 · 1.1 |
| test/booking/test_plan_1_task_2.py::T.test_d | A booked night cannot be booked again | python3 -m unittest test.booking.test_plan_1_task_2.T.test_d | test/evidence/booking/test_d/ | plan 1 · 1.2 |
| test/booking/test_plan_1_task_2.py::T.test_e | Cancelling frees the night | python3 -m unittest test.booking.test_plan_1_task_2.T.test_e | test/evidence/booking/test_e/ | plan 1 · 1.2 |
| test/booking/test_plan_4_task_1.py::T.test_k | Two nights in a large room cost 200 | python3 -m unittest test.booking.test_plan_4_task_1.T.test_k | test/evidence/booking/test_k/ | plan 4 · 4.1 |
| test/booking/test_plan_4_task_1.py::T.test_l | No discount under 300 | python3 -m unittest test.booking.test_plan_4_task_1.T.test_l | test/evidence/booking/test_l/ | plan 4 · 4.1 |
| test/booking/test_plan_4_task_2.py::T.test_week_price | week_price("small", 7) is 357: 7 nights of 60, 15% off | python3 -m unittest test.booking.test_plan_4_task_2.T.test_week_price | test/evidence/booking/test_week_price/ | plan 4; plan 4 · 4.2 |
| test/test_rules.py::Rules.test_i | Every room has a price above 0 | python3 -m unittest test.test_rules.Rules.test_i | test/evidence/booking/test_i/ | by hand |
| test/test_rules.py::Rules.test_j | Booking an empty night books it | python3 -m unittest test.test_rules.Rules.test_j | test/evidence/booking/test_j/ | by hand |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/booking/test_plan_1_task_1.py::T.test_a | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_a, map test/plan-1-coverage.md@e5f6a7b |
| 2026-12-09 | test/booking/test_plan_1_task_1.py::T.test_b | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_b, map test/plan-1-coverage.md@e5f6a7b |
| 2026-12-09 | test/booking/test_plan_1_task_1.py::T.test_c | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_c, map test/plan-1-coverage.md@e5f6a7b |
| 2026-12-09 | test/booking/test_plan_1_task_2.py::T.test_d | moved in | plan 9 | from test/plan_1/test_task_2.py::T.test_d, map test/plan-1-coverage.md@e5f6a7b |
| 2026-12-09 | test/booking/test_plan_1_task_2.py::T.test_e | moved in | plan 9 | from test/plan_1/test_task_2.py::T.test_e, map test/plan-1-coverage.md@e5f6a7b |
| 2026-12-09 | test/test_rules.py::Rules.test_i | sorted in | plan 9 | an ordinary test, found unlisted and left unchanged |
| 2026-12-09 | test/test_rules.py::Rules.test_j | sorted in | plan 9 | an ordinary test, found unlisted and left unchanged |
| 2026-12-09 | test/booking/test_plan_4_task_1.py::T.test_k | moved in | plan 4 | from test/plan_4/test_task_1.py::T.test_k, map test/plan-4-coverage.md@500d1cd |
| 2026-12-09 | test/booking/test_plan_4_task_1.py::T.test_l | moved in | plan 4 | from test/plan_4/test_task_1.py::T.test_l, map test/plan-4-coverage.md@500d1cd |
| 2026-12-09 | test/booking/test_plan_4_task_2.py::T.test_week_price | added | plan 4 · 4.2 | plan 4 final verification: week_price("small", 7) is 357 (Task 4.2) |
