# Coverage Map: plan 2

* **Plan:** `plan/plan-2.md` (id 2)
* **Framework:** Python 3 `unittest`
* **Whole layer:** `python3 -m unittest discover -s test -t .`

## Task 2.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| The app has a small and a large room | `T.test_f` | `python3 -m unittest test.plan_2.test_task_1` | `test/evidence/plan-2/task-1/test_f/` | new |
| Every room is on the rooms page | `T.test_g` | `python3 -m unittest test.plan_2.test_task_1` | `test/evidence/plan-2/task-1/test_g/` | new |
| The words run reads well | `test/plan_2/words_run.py` | `python3 -m test.plan_2.words_run` | `test/evidence/plan-2/words-run/` | new |

## Task 2.2

| item | check | run command | evidence | status |
|---|---|---|---|---|
| The sample bookings file lists three bookings | `T.test_h` | `python3 -m unittest test.plan_2.test_task_2` | `test/evidence/plan-2/task-2/test_h/` | new |
| booking.py keeps its four functions while plan 2 is built | `T.test_guard` | `python3 -m unittest test.plan_2.test_task_2` | `test/evidence/plan-2/task-2/test_guard/` | guard |
