# Coverage Map: Reports

**Area:** the rooms page and the words run

**Run:** `python3 -m unittest discover -s test/reports -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/reports/test_plan_2_task_1.py::T.test_f | The app has a small and a large room | python3 -m unittest test.reports.test_plan_2_task_1.T.test_f | test/evidence/reports/test_f/ | plan 2 · 2.1 |
| test/reports/test_plan_2_task_1.py::T.test_g | Every room is on the rooms page | python3 -m unittest test.reports.test_plan_2_task_1.T.test_g | test/evidence/reports/test_g/ | plan 2 · 2.1 |
| test/reports/plan_2_words_run.py | The words run reads well | python3 -m test.reports.plan_2_words_run | test/evidence/reports/words-run/ | plan 2 · 2.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/reports/test_plan_2_task_1.py::T.test_f | moved in | plan 9 | from test/plan_2/test_task_1.py::T.test_f, map test/plan-2-coverage.md@@BEFORE@ |
| 2026-12-09 | test/reports/test_plan_2_task_1.py::T.test_g | repaired | plan 9 | opened plan/plan-2/demos/rooms.html, deleted with plan 2's demos; now reads the copy restored into test/fixtures/plan-2/restored/ |
| 2026-12-09 | test/reports/test_plan_2_task_1.py::T.test_g | moved in | plan 9 | from test/plan_2/test_task_1.py::T.test_g, map test/plan-2-coverage.md@@BEFORE@ |
| 2026-12-09 | test/reports/plan_2_words_run.py | moved in | plan 9 | from test/plan_2/words_run.py, map test/plan-2-coverage.md@@BEFORE@; moved, not run: needs a real model run |
| 2026-12-09 | test/plan_2/test_task_2.py::T.test_h | removed | plan 9 | about plan 2's sample bookings file, deleted with the samples, so there is nothing left to check |
| 2026-12-09 | test/plan_2/test_task_2.py::T.test_guard | last result | plan 9 | skipped since plan 2 is done; it guarded booking.py while plan 2 was built (run-only · plan 2) |
