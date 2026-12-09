# Coverage Map: Login

**Area:** logging in and out

**Run:** `python3 -m unittest discover -s test/login -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/login/test_login.py::test_log_in | The right password logs you in | python3 -m unittest test.login.test_login.LoginTest.test_log_in | test/evidence/login/log-in/ | by hand |
| test/login/test_login.py::test_log_out | Logging out ends the session | python3 -m unittest test.login.test_login.LoginTest.test_log_out | test/evidence/login/log-out/ | by hand |
| test/login/test_login.py::test_wrong_password_says_so | A wrong password says so and does not log you in | python3 -m unittest test.login.test_login.LoginTest.test_wrong_password_says_so | test/evidence/login/wrong-password/ | plan 1 · 1.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-10 | test/login/test_login.py::test_log_in | sorted in | by hand | found unlisted, left unchanged |
| 2026-12-10 | test/login/test_login.py::test_log_out | sorted in | by hand | found unlisted, left unchanged |
| 2026-12-10 | test/login/test_login.py::test_wrong_password_says_so | added | plan 1 · 1.1 | "A wrong password is refused" |
