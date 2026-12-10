# Coverage Map: prices

**Area:** what a stay costs: room prices per night and the discount.

**Run:** `python3 -m unittest test.prices.test_plan_1_task_1 test.test_rules.Rules.test_i`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/prices/test_plan_1_task_1.py::T.test_a | A small room costs 60 a night | python3 -m unittest test.prices.test_plan_1_task_1.T.test_a | test/evidence/prices/test_a/ | plan 1 · 1.1 |
| test/prices/test_plan_1_task_1.py::T.test_b | A large room costs 100 a night | python3 -m unittest test.prices.test_plan_1_task_1.T.test_b | test/evidence/prices/test_b/ | plan 1 · 1.1 |
| test/prices/test_plan_1_task_1.py::T.test_c | 10% off from 300 | python3 -m unittest test.prices.test_plan_1_task_1.T.test_c | test/evidence/prices/test_c/ | plan 1 · 1.1 |
| test/test_rules.py::Rules.test_i | Every room has a price above 0 | python3 -m unittest test.test_rules.Rules.test_i | test/evidence/prices/test_i/ | by hand |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/prices/test_plan_1_task_1.py::T.test_a | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_a, map test/plan-1-coverage.md@3f6434b |
| 2026-12-09 | test/prices/test_plan_1_task_1.py::T.test_b | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_b, map test/plan-1-coverage.md@3f6434b |
| 2026-12-09 | test/prices/test_plan_1_task_1.py::T.test_c | moved in | plan 9 | from test/plan_1/test_task_1.py::T.test_c, map test/plan-1-coverage.md@3f6434b |
| 2026-12-09 | test/test_rules.py::Rules.test_i | sorted in | plan 9 | ordinary test, stays at test/test_rules.py; no plan made it (its docstring: written by hand before any plan) |
