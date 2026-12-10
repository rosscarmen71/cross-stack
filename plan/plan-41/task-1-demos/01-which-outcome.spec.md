# Spec: Which outcome an old Check gets, in any project

What `01-which-outcome.html` shows: plan 33's eight outcomes, plus Expected Red, with "moved, not run" now naming what was missing. One behavior per path, copied word for word from the tree.

## Behaviors
- **Given** a test the old whole-layer run collected that no plan folder or per-plan map holds, such as cross-skills-trial's `tests/todos.test.js`, **when** the project moves, **then** the file stays where it is, is listed in the map of the Area it tests with the plan its first commit names or `by hand`, and gets a `sorted in` row.
- **Given** a Check filed by plan that mattered only while its plan was built, such as a run-only guard of a finished plan, **when** the project moves, **then** it is deleted and the Area it guarded gets a `last result` row with its last known result and plan.
- **Given** a Check filed by plan that passed both runs before the move, **when** the project moves, **then** its file moves whole into its Area folder demanding exactly the same, keeps its test name, gets a `moved in` row and its plan labels, and passes after the move.
- **Given** a Check filed by plan whose Run Record says `could-not-run` because a tool, a git-ignored file or the network it needs is missing in the throwaway copy, such as an Evonics_Gym visual Check without Chrome, **when** the project moves, **then** it moves unchanged with a `moved in` row naming the missing thing, and the Move PR lists it as "moved, not run", never as passed.
- **Given** a Check of a plan that is not built yet, which its plan's baseline lists as `new` and which fails because its work is not done, such as cross-skills-trial's `T1-B1`, **when** the project moves, **then** it moves unchanged with a `moved in` row saying "Expected Red, plan <n> not built yet", and is counted as Expected Red, not as a bug.
- **Given** a Check filed by plan that fails both runs the same way because the project is wrong while its subject still exists, **when** the project moves, **then** it moves unchanged and stays red, the bug is listed first in the PR, and the bug is not fixed in the move.
- **Given** a broken or flaky Check filed by plan that still protects something, such as one that opens a plan file that was deleted, **when** the project moves, **then** it is repaired to demand exactly what it did, a fresh agent breaks what it protects in a throwaway copy and sees it fail, and it moves with a `repaired` and a `moved in` row.
- **Given** a failing Check filed by plan whose subject no longer exists in the project, **when** the project moves, **then** it is deleted, the Area it would have joined gets a `removed` row with the reason in plain words, and the PR lists it near the top.
- **Given** a failing Check filed by plan where it is unclear whether it still protects something, **when** the project moves, **then** it is kept and moved unchanged, its `moved in` row says "unclear" and why, and the PR lists it with the real bugs.

## Rules
- Every old Check lands on exactly one leaf, and the sorting table has one row per old Check naming that leaf.
- "How did it do before the move" is read from the two before-run Run Records: `pass` twice → passed twice; `could-not-run` with a reason naming a missing tool, environment, network or git-ignored file → could not run; a Check of an unbuilt plan (baseline `new`, Task not verified) that is `fail` or `could-not-run` → Expected Red; everything else, including `untrusted` (passed once) → failed, crashed or flaky.
- Expected Red is decided before "failed": a red Check of an unbuilt plan is never a bug or a repair.
- A tool, environment or file that is missing only in the throwaway copy but present in the user's folder is still "could not run": the move never runs Checks in the user's folder.

## Examples
| Check | Leaf |
|---|---|
| cross-skills-trial `tests/todos.test.js` (3 tests) | Ordinary test, sorted in |
| cross-skills-trial `T1-B1` before Task 1.1 is built | Expected Red |
| cross-skills-trial `T3-G3` (no dependencies in `package.json`), a guard that passes today | Passed twice, moved in |
| Evonics_Gym visual Check without headless Chrome in the copy | Moved, not run: "headless Chrome not found" |
| Evonics_Gym Check that reads `docs/_tools/`, which git ignores | Moved, not run: "git-ignored `docs/_tools/` is not in a fresh copy" |
| Evonics_Gym `test_screen_free_counts_unchanged` if it fails because plan 4 changed the project's tests | Unclear, kept (or repaired, if the fresh agent shows it is the Check that is out of date) |

## Not shown in the demo
- Tests the old whole-layer run never collected, such as Evonics_Gym's `tests/`, are not old Checks and are in no leaf.
