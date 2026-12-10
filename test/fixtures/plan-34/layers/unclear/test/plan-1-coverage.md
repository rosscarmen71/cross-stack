# Coverage Map: plan 1

* **Plan:** `plan/plan-1.md` (id 1).
* **Framework:** Python 3 `unittest`.
* **Whole layer:** `python3 -m unittest discover -s test -t . -p "check_*.py" -v` (from the project root).
* **Evidence:** `test/evidence/plan-1/<task-n or plan>/<check>/` (git-ignored).

## Task 1.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `python3 greet.py Sam` prints `Hello, Sam!` | `Greeting.test_prints_hello_sam` | `python3 -m unittest test.plan_1.check_greeting.Greeting.test_prints_hello_sam` | `test/evidence/plan-1/task-1/test_prints_hello_sam/` | new |
| The name comes from the command line | `Greeting.test_reads_the_name_from_the_command_line` | `python3 -m unittest test.plan_1.check_greeting.Greeting.test_reads_the_name_from_the_command_line` | `test/evidence/plan-1/task-1/test_reads_the_name_from_the_command_line/` | new |
| Each greeting is logged with its time | `Greeting.test_logs_each_greeting_with_its_time` | `python3 -m unittest test.plan_1.check_greeting.Greeting.test_logs_each_greeting_with_its_time` | `test/evidence/plan-1/task-1/test_logs_each_greeting_with_its_time/` | new |
| The greeting passes the linter | `Greeting.test_greeting_passes_the_linter` | `python3 -m unittest test.plan_1.check_greeting.Greeting.test_greeting_passes_the_linter` | `test/evidence/plan-1/task-1/test_greeting_passes_the_linter/` | new |
| 🟡 The greeting feels friendly | `Greeting.test_greeting_feels_friendly` | `python3 -m unittest test.plan_1.check_greeting.Greeting.test_greeting_feels_friendly` | `test/evidence/plan-1/task-1/01-greeting.txt` | new |
