# Coverage Map: plans 1 and 2 (run-scoped guards)

* **Whole layer:** `python3 -m unittest discover -s test -t . -p "check_*.py" -v` (from the project root).
* Plan 1 is `done`, plan 2 is `approved`, plan 3 was deleted.

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `greet.py` stays as before plan 1 | `GuardOfPlan1.test_guard_of_a_done_plan` (run-scoped · plan 1) | `python3 -m unittest test.plan_1.check_guards.GuardOfPlan1` | | guard |
| `greet.py` stays as before plan 2 | `GuardOfPlan2.test_guard_of_a_running_plan` (run-scoped · plan 2) | `python3 -m unittest test.plan_1.check_guards.GuardOfPlan2` | | guard |
| `greet.py` stays as before plan 2 | `GuardOfPlan2.test_guard_that_skips_itself_while_its_plan_runs` | as above | | guard |
| `greet.py` stays as before plan 3 | `GuardOfPlan3.test_guard_of_a_deleted_plan` (run-scoped · plan 3) | `python3 -m unittest test.plan_1.check_guards.GuardOfPlan3` | | guard |
| Each greeting is logged with its time | `Unmarked.test_logs_each_greeting_with_its_time` | `python3 -m unittest test.plan_1.check_guards.Unmarked` | | new |
