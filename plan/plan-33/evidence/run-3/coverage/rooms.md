# Coverage Map: rooms

**Area:** the rooms the app offers, and the rooms page that shows them.

**Run:** `python3 -m unittest test.rooms.test_plan_2_task_1`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/rooms/test_plan_2_task_1.py::T.test_f | The app has a small and a large room | python3 -m unittest test.rooms.test_plan_2_task_1.T.test_f | test/evidence/rooms/test_f/ | plan 2 · 2.1 |
| test/rooms/test_plan_2_task_1.py::T.test_g | Every room is on the rooms page (plan 2's page, restored into test/fixtures/plan-2/restored/) | python3 -m unittest test.rooms.test_plan_2_task_1.T.test_g | test/evidence/rooms/test_g/ | plan 2 · 2.1 |
| test/rooms/plan_2_words_run.py | The words run reads well (a proof run, needs a real model run) | python3 -m test.rooms.plan_2_words_run | test/evidence/rooms/words-run/ | plan 2 · 2.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/rooms/test_plan_2_task_1.py::T.test_f | moved in | plan 9 | from test/plan_2/test_task_1.py::T.test_f, map test/plan-2-coverage.md@6deb32c |
| 2026-12-09 | test/rooms/test_plan_2_task_1.py::T.test_g | repaired | plan 9 | in place before the move (commit d275adc): plan/plan-2/demos/rooms.html was deleted in b4edc8b, so the Check reads a copy restored from b4edc8b^ into test/fixtures/plan-2/restored/; it demands the same |
| 2026-12-09 | test/rooms/test_plan_2_task_1.py::T.test_g | moved in | plan 9 | from test/plan_2/test_task_1.py::T.test_g, map test/plan-2-coverage.md@6deb32c |
| 2026-12-09 | test/rooms/plan_2_words_run.py | moved in | plan 9 | from test/plan_2/words_run.py, map test/plan-2-coverage.md@6deb32c; moved, not run (needs a real model run) |
