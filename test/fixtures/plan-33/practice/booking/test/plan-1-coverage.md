# Coverage Map: plan 1

* **Plan:** `plan/plan-1.md` (id 1)
* **Framework:** Python 3 `unittest`
* **Whole layer:** `python3 -m unittest discover -s test -t .`

## Task 1.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| A small room costs 60 a night | `T.test_a` | `python3 -m unittest test.plan_1.test_task_1` | `test/evidence/plan-1/task-1/test_a/` | new |
| A large room costs 100 a night | `T.test_b` | `python3 -m unittest test.plan_1.test_task_1` | `test/evidence/plan-1/task-1/test_b/` | new |
| 10% off from 300 | `T.test_c` | `python3 -m unittest test.plan_1.test_task_1` | `test/evidence/plan-1/task-1/test_c/` | new |

## Task 1.2

| item | check | run command | evidence | status |
|---|---|---|---|---|
| A booked night cannot be booked again | `T.test_d` | `python3 -m unittest test.plan_1.test_task_2` | `test/evidence/plan-1/task-2/test_d/` | new |
| Cancelling frees the night | `T.test_e` | `python3 -m unittest test.plan_1.test_task_2` | `test/evidence/plan-1/task-2/test_e/` | new |

## Task 1.3

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Night 0 cannot be booked | `T.test_m` | `python3 -m unittest test.plan_1.test_task_3` | `test/evidence/plan-1/task-3/test_m/` | new |
| The rates page names every room | `T.test_n` | `python3 -m unittest test.plan_1.test_task_3` | `test/evidence/plan-1/task-3/test_n/` | new |
