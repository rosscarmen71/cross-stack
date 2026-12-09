# Spec: What happens to each old Check in the move

## Behaviors
- **Given** an ordinary test that no plan's folder holds, such as `test/test_doors.py`, **when** the project moves, **then** the file stays where it is, is listed in the map of the Area it tests with the label of the plan that made it (or `by hand` when none can be traced), and gets a `sorted in` history row.
- **Given** a Check that only held while its plan was built, such as one switched off because plan 2 is done, **when** the project moves, **then** it is deleted, and the Area it guarded gets a `last result` row with its last known result and the plan it belonged to.
- **Given** a Check that cannot run during the move, such as the plan 5 research-run Checks that need a real `/cross-research` run, **when** the project moves, **then** it moves unchanged with a `moved in` row, and the PR lists it as "moved, not run", never as passed.
- **Given** a Check that passes before the move, **when** the project moves, **then** its file moves into its Area folder with no change to what it demands, keeps its test name, gets a `moved in` row and its plan label, and still passes after the move.
- **Given** a Check that fails because the project itself is wrong, **when** the project moves, **then** it moves unchanged and stays red, the bug is listed first in the PR, and the bug is not fixed in the move.
- **Given** a broken Check that still protects something, such as a decision tree template Check that opens a deleted plan 3 demo, **when** the project moves, **then** it is repaired to demand exactly what it did, a fresh agent breaks what it protects in a throwaway copy and sees it fail, and it moves with a `repaired` and a `moved in` row.
- **Given** a broken Check whose subject no longer exists, such as one about plan 3's deleted samples, **when** the project moves, **then** it is deleted, the Area it would have joined gets a `removed` row with the reason, and the PR lists it near the top.
- **Given** a failing Check where it is unclear whether it still protects something, **when** the project moves, **then** it is kept and moved unchanged, its `moved in` row says "unclear" and why, and the PR lists it with the real bugs.

## Rules
- Every Check that `List all` printed before the move lands on exactly one leaf. An old Check is a test id the old whole-layer run collects, plus each proof-run Check: each `test.plan_5.research_run_checks` test, `test/plan_20/words_run.py` (moved, not run) and `plan/plan-22/run/install_test.py` (an ordinary test, sorted in where it is).
- "Filed by plan" means it lives in `test/plan_<n>/` or a per-plan map `test/plan-<n>-coverage.md` lists it. Everything else is an ordinary test (decision: ordinary tests stay where they are).
- "Passes" is decided by running it twice before the move. A Check that passes one run and fails the other is flaky, which means broken: it goes to the "opens a file that is gone, but still protects something" leaf and is repaired, never run again until it passes.
- Repaired and moved Checks keep their test name and docstring. A repair changes only what is needed to reach what it protects again.
- Every `removed`, `last result` and "unclear" row names the old Check, its plan and the reason in plain words.

## Examples
| Check (2026-12-09 count) | Leaf |
|---|---|
| 25 run-scoped guards of plans 1, 2, 3 and 5 | Removed, `last result` |
| 34 decision tree template Checks (first estimate) | Repaired, then moved |
| The plan page Check that fails with KeyError `'h1'` (example) | Moved, stays red, if the Plan View is wrong; repaired if the Check is |
| About 32 Checks about plan 3's deleted samples (first estimate) | Removed, `removed` + reason |
| `test/plan_5/research_run_checks.py` | Moved, not run |
| `test/test_switcher.py`, `test/hooks/*` | Stays where it is, `sorted in` |

## Not shown in the demo
- The exact counts. They are taken again when the move is built, because plans 25 to 32 each add a `test/plan_<n>/` folder before then.
- How a late plan's Checks join a project that has already moved: see demo 02, slide 6.
