# Sub-plan: The move works in any project

**plan-id:** 41  ·  **task-id:** 41.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 

**After this you can:** run `check-move` on pytest and node:test sample moves and watch it catch a lost, renamed or weakened Check, and read the dry-run Move PRs of local copies of Evonics_Gym and cross-skills-trial, each with 0 missing.
**Worth attacking:** every move in another project trusts `check-move`'s "0 missing" and "passes as before", now read from Run Records written by runners this Task adds.

## Goal
Make plan 33's move method work in any project and framework: `check-move` reads results only from Run Records, `pytest` and `node:test` runners ship with `/cross-verification`, `move.md` gains the **Another project** and **A plan's branch only** sections and the Expected Red outcome, and the diff rule covers JavaScript imports and moved paths in any line.

## Why
- **Why the user wants this:** the user's other projects are filed by plan too, in pytest (Evonics_Gym) and node:test (cross-skills-trial), and should reach the one set with none lost or weakened ([Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64)).
- **Why this result:** every old Check is matched by name, everything that passed still passes, and a fresh agent compares old and new (ticket 64 rules 9 to 11), whatever the framework.
- **Why this approach:** one tool that reads one file format (decision record 0013) instead of a parser per framework; the per-framework knowledge lives only in small runners. The method is plan 33's, kept whole. Taken as approved with the user's yes in advance.

## Out of scope
- Starting a move from a build, the Move PR and the plan on top (41.2), and its events (41.3).
- Moving the real Evonics_Gym or cross-skills-trial. The dry runs use local copies only.
- Runners for frameworks other than `unittest` (plan 39), `pytest` and `node:test`.

## Permissions
- This Task never changes, commits in, pushes from or runs the Checks of the real `~/Evonics_Gym` or `~/Desktop/cross-skills-trial`. It may read them and make local copies with `git clone --no-hardlinks`, whose `origin` is removed before anything runs in them. The copies never leave the computer.
- Old Checks that freeze the text of `check-move`, `move.md`, `/cross-verification`'s `SKILL.md` or the runners' folder (plan 33's and plan 39's) may be changed to allow this Task's lines. No other old Check may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`check-move` works from Run Records for every sample move of `task-1-demos/02-check-move-any-framework.spec.md` and of plan 33; the two runners write correct Run Records; `move.md` describes another project, a plan's branch only and the nine outcomes; and the dry runs on local copies of both real projects end with `0 missing`.

### Final Verification
- `plan/plan-41/task-1-demos/01-which-outcome.html` (+ `.spec.md`): the nine outcomes an old Check can get in any project, plan 33's eight plus Expected Red, with "moved, not run" naming what was missing. Made with the decision-tree playbook.
- `plan/plan-41/task-1-demos/02-check-move-any-framework.spec.md`: every behavior, rule and sample move of `check-move` in pytest and node:test projects. Made with the spec playbook.
- On each sample move in `test/fixtures/plan-41/moves/`, `check-move` gives the exit code and output of the spec's table, and on each of plan 33's sample moves the same as before this Task.
- On a pytest sample project and a node:test sample project with one Check per result of plan 39's Run Record spec (pass, fail, crash, skip, missing tool, flaky in a `--twice` run), each runner writes a Run Record that matches `templates/run-record.md` field by field, and the Checks' own results and output are the same with and without the runner.
- `move.md` has the sections **Another project** and **A plan's branch only** with the rules of `plan/plan-41/demos/03-your-two-projects.spec.md`, and its outcomes are the nine leaves of demo 01 above.
- `/cross-verification`'s `SKILL.md` says to use a shipped runner when the project's framework has one.
- **Dry runs.** `move.md` is followed on a local copy of `~/Evonics_Gym` and of `~/Desktop/cross-skills-trial` (for the trial, on its `cross/plan-1` branch, **A plan's branch only**). Each ends with `check-move` exiting 0 with `0 missing`, and its sorting table, Run Records and Move PR text are saved under `test/evidence/cross-verification/plan-41-dry-runs/` for the user to read. A fresh judge checks each against demo 03's spec. (Must-haves 2, 3, 6, 7)

## Current Delta
- `check-move` (plan 33) runs this project's unittest layer itself and allows `python3 -m test.` commands; it cannot run or read pytest or node:test results.
- `templates/runners/` (plan 39) holds only `unittest-record-run.py`.
- `move.md` (plan 33) has four sections, eight outcomes, and Python naming rules.

## How
- `check-move`'s command line and output keep plan 33's form, plus the `expected red` count. It reads the sorting table's `Old run:` and `Runner:` header lines, copies the runner into a `git worktree add --detach` of `--before`, runs the old command with it twice (`--twice`), runs the Layer File's `Run all` once, and compares the Run Records. It removes the worktree even when it fails.
- The pytest runner is one file, loaded with `-p`, that hooks pytest's report events and writes the Run Record at the end. The node:test runner is one ES module, loaded with `--test-reporter`, that reads the test events and writes the Run Record at the end. Each reads `Catches:` and `Misses:` lines as plan 39 says, from the docstring (pytest) or the test's leading comment (node:test).
- The sample moves and sample projects are made by a setup script inside the Checks, so nothing binary is committed. The node:test samples need only `node`; the pytest samples need only `pytest`, skipped with a `could-not-run` reason, never a pass, where it is missing.
- The dry-run copies are made in a temporary folder outside both projects, with `git clone --no-hardlinks <project> <copy>` and then `git -C <copy> remote remove origin`. The trial's copy checks out `cross/plan-1`. Nothing is pushed.

### How out of scope
- Deciding a Check's outcome. The tool checks only what the sorting table, the Run Records and the maps say.

## Context
- [order] First of three Tasks. 41.2 and 41.3 use what it builds.
- [conflict] Plan 33's answer said this plan reuses `move.md` and `check-move` "as they are"; they are extended here because they cannot run pytest or node:test Checks.

## Other Specs
- The sample moves: `pytest-clean`, `node-clean` (pass), `pytest-dropped`, `node-renamed`, `node-weakened`, `node-edited-body`, `node-paths` (passes: an import line and a moved path string), `node-expected-red` (passes, then a variant where the baseline says `guard`), `pytest-not-run-lie`, `no-runner`. Each failing one fails for exactly its one reason.
