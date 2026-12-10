# Coverage Map: ok

**Area:** a project where everything goes well the first time

**Run:** `python3 -m unittest discover -s test/ok -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/ok/test_ok.py::Ok.test_adds | Two and two make four | python3 -m unittest test.ok.test_ok.Ok.test_adds | test/evidence/ok/test_adds/ | plan 1 · 1.1 |
| test/ok/test_ok.py::Ok.test_first_time_only | Passes the first time it runs | python3 -m unittest test.ok.test_ok.Ok.test_first_time_only | test/evidence/ok/test_first_time_only/ | plan 1 · 1.1 |
| test/ok/test_ok.py::Ok.test_known_bug | A known bug still fails | python3 -m unittest test.ok.test_ok.Ok.test_known_bug | test/evidence/ok/test_known_bug/ | plan 1 · 1.1 |
| test/ok/test_ok.py::Ok.test_not_today | Skipped today | python3 -m unittest test.ok.test_ok.Ok.test_not_today | test/evidence/ok/test_not_today/ | plan 1 · 1.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-01 | test/ok/test_ok.py::Ok.test_adds | added | plan 1 · 1.1 | Task 1.1 |
