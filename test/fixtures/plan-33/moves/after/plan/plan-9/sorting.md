# Sorting table: plan 9

| Old Check | Before | Leaf | Area | New file | Label | Reason |
|---|---|---|---|---|---|---|
| `test.plan_1.test_task_1.T.test_a` | pass | moved | booking | `test/booking/test_plan_1_task_1.py` | `plan 1 · 1.1` | |
| `test.plan_1.test_task_1.T.test_b` | pass | moved | booking | `test/booking/test_plan_1_task_1.py` | `plan 1 · 1.1` | |
| `test.plan_1.test_task_1.T.test_c` | pass | moved | booking | `test/booking/test_plan_1_task_1.py` | `plan 1 · 1.1` | |
| `test.plan_1.test_task_2.T.test_d` | pass | moved | booking | `test/booking/test_plan_1_task_2.py` | `plan 1 · 1.2` | |
| `test.plan_1.test_task_2.T.test_e` | pass | moved | booking | `test/booking/test_plan_1_task_2.py` | `plan 1 · 1.2` | |
| `test.plan_2.test_task_1.T.test_f` | pass | moved | reports | `test/reports/test_plan_2_task_1.py` | `plan 2 · 2.1` | |
| `test.plan_2.test_task_1.T.test_g` | fail | repaired | reports | `test/reports/test_plan_2_task_1.py` | `plan 2 · 2.1` | opened `plan/plan-2/demos/rooms.html`, deleted with plan 2's demos; now reads the restored copy |
| `test.plan_2.test_task_2.T.test_h` | fail | removed | reports | | `plan 2 · 2.2` | about plan 2's sample bookings file, deleted with the samples, so there is nothing left to check |
| `test.plan_2.test_task_2.T.test_guard` | skipped | last result | reports | | `run-only · plan 2` | guarded booking.py while plan 2 was built; plan 2 is done |
| `test/plan_2/words_run.py` | not run | moved, not run | reports | `test/reports/plan_2_words_run.py` | `plan 2 · 2.1` | needs a real model run |
| `test.test_rules.Rules.test_i` | pass | sorted in | booking | `test/test_rules.py` | `by hand` | an ordinary test, it stays where it is |
| `test.test_rules.Rules.test_j` | pass | sorted in | booking | `test/test_rules.py` | `by hand` | an ordinary test, it stays where it is |
