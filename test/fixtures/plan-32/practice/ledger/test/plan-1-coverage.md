# Coverage Map: plan 1

* **Plan:** `plan/plan-1.md` (id 1), with Sub-plan `plan/plan-1/task-1.md`.
* **Framework:** Python 3 `unittest`.
* **Whole layer:** `python3 -m unittest discover -s test -t .`
* **Per Task:** Task 1.1: `python3 -m unittest test.plan_1.test_task_1_entries`
* **Verify skill:** none.
* **Evidence:** `test/evidence/plan-1/<task-n or plan>/<check>/` (git-ignored).

## Task 1.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `add` records an entry, `balance()` is the sum | `Entries.test_balance_is_the_sum_of_entries` | `python3 -m unittest test.plan_1.test_task_1_entries` | `test/evidence/plan-1/task-1/test_balance_is_the_sum_of_entries/` | new |
