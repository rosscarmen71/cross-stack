# Spec: Which tests run at a check-in

## Behaviors
- **Given** a Task's own verification, the test-writer's hand-over run or the final verification, **when** any test is considered, **then** it runs, with no earlier result reused.
- **Given** a check-in or fix round in a project with no test runner, **when** any test is considered, **then** the whole layer runs, as today.
- **Given** a check-in or fix round, **when** the test is one of the Task's Target Checks or the Check just fixed, **then** it runs.
- **Given** a check-in or fix round, **when** a test has no recorded reads, or reads the network, the clock, a browser or anything that is not a file in the project, **then** it runs.
- **Given** a check-in or fix round, **when** any file the test read last time has changed since its last result, committed or not, **then** it runs.
- **Given** a check-in or fix round, **when** no file the test read has changed since its last result, **then** it is skipped, and the compare tool shows its last result with the commit it came from, so a skipped failing test still shows as failing.

## Rules
- "Changed" compares the file's bytes now with its bytes when the test last ran, so an edit that is not committed counts.
- A test's reads are the files it opened while running, its subprocesses included, recorded by the runner on every run.
- A skipped test is never reported as `pass` for this run: the compare tool shows it as skipped with its last result and commit.

## Examples
| Input | Expected output |
|-------|-----------------|
| Final verification, any test | Runs |
| Check-in, `test_counts` reads `tests/` and a test file was added | Runs |
| Check-in, a visual test that opens Chrome | Runs |
| Check-in, `test_login` read only `app/login.py`, unchanged | Skipped, last result shown |
| Check-in, Evonics project with no runner | Whole layer runs |

## Not shown in the demo
- How reads are recorded is decided in the `how`.
