# Spec: Your two projects, moved

What `03-your-two-projects.slides.html` summarises, in full: how the method of plan 33 is used in a project that is not this one, with Evonics_Gym and cross-skills-trial as the two cases found.

## Behaviors
- **Given** Evonics_Gym with plan 1's Checks on main and plan 5 approved, **when** the user builds plan 5, **then** the Move PR moves every Check of `verification/plan-1/` into Area folders under `verification/`, writes `verification/coverage/layer.md` and one map per Area, deletes `verification/plan-1-coverage.md` and the `plan-1/` folder, and holds nothing else.
- **Given** the Evonics_Gym move, **when** `check-move verification --before <commit> --table <table>` runs, **then** it prints `0 missing` and that every Check that passed still passes, and exits 0.
- **Given** cross-skills-trial with plan 1 half-built, **when** the user continues plan 1, **then** the first commit of the continued run on `cross/plan-1` moves `tests/plan-1/` into Area folders under `tests/`, writes `tests/coverage/layer.md` and one map per Area, sorts `tests/todos.test.js` in where it is, and no Move PR is opened.
- **Given** a Check of cross-skills-trial's plan 1 that fails before the move because its Task is not built, **when** it is sorted, **then** it is Expected Red: it moves unchanged and is not listed as a bug.
- **Given** an Evonics_Gym Check whose Run Record says `could-not-run` because headless Chrome, the conda env `evonics_gym`, `gh` or a git-ignored file such as `docs/_tools/` is missing in the throwaway copy, **when** it is sorted, **then** it moves unchanged and the Move PR lists it as "moved, not run" with what was missing.
- **Given** Evonics_Gym's own `tests/` folder, which the old layer run (`pytest -c verification/pytest.ini verification/plan-1`) never collected, **when** the project moves, **then** it is not moved, not sorted in and not listed in any map.
- **Given** a Check that a later plan updated, as the old map's sections "Updated for plan 3" and "Updated for plan 4" list, **when** it moves, **then** it gets that plan's label as well as `plan 1 · 1.<n>`, and its `moved in` row links that section of the old map at the commit before the move.
- **Given** a git-ignored file in the project that names a moved path, such as `.claude/skills/verify-evonics-gym/`, **when** the Move PR is written, **then** it lists the file under "Files in your folder that git ignores", and the file is not changed by the move.
- **Given** an approved, unbuilt plan in that project that names an old path, such as Evonics_Gym's plan 5 if it names `verification/plan-1/`, **when** the Move PR is written, **then** it lists that plan, so that it is corrected before it is built, and the build on top reads its old paths through the sorting table.

## Rules
- **The method is plan 33's.** Count, sort onto one outcome each, repair, move, write the Layer File and maps, run `check-move` and `check-coverage-maps`, hand the fresh agent its brief, write the PR text, in that order. This plan only adds what another project needs.
- **Old Checks** are every test the project's old whole-layer command, as its per-plan map's header or Commands table gives it, collects at the commit before the move, plus any proof-run Check the map names. Only tests that command collects and that no plan folder or map holds are ordinary tests to sort in.
- **Results come from Run Records.** The move first adds the project's Run Record runner in its own framework (plan 39). The "before" runs (twice, the second in reverse order where the framework allows) use that runner copied into a throwaway worktree of the commit before the move; the "after" run uses the Layer File's `Run all`. `check-move` reads only the two Run Records.
- **Runners that ship:** `templates/runners/unittest-record-run.py` (plan 39), `templates/runners/pytest-record-run.py` (a pytest plugin, standard library plus pytest), `templates/runners/node-test-record-run.mjs` (a `node:test` reporter, no dependency). Any other framework gets a runner written by the Verification Handler, as plan 39 says.
- **Areas** follow the project's parts (its Design when one exists), plus `whole-app` for Checks of several parts. A file goes whole to the Area most of its Checks test.
- **Folder names:** the Area's name with `-` written `_`, in every framework.
- **File names keep the framework's pattern** and gain the plan: pytest and unittest `test_plan_<n>_<old name without test_>.py`; node:test `plan-<n>-<task folder>-<old name>.test.js`, so two plans' files never clash.
- **Helpers** of a plan folder go to `<home>/helpers/plan_<n>/`, unchanged except their import lines and path text. A pytest `conftest.py` that put the plan folder on `sys.path` becomes one `<home>/conftest.py` that puts `helpers/plan_<n>/` there, so the Check files' `import docslib as d` lines stay as they are.
- **Fixtures** go to `<home>/fixtures/plan-<n>/`.
- **Config:** a runner config that names the plan folder (`testpaths = plan-1` in `verification/pytest.ini`, `"test": "node --test tests/"` in `package.json`) changes only the path text, and markers stay.
- **Evidence:** moved Checks keep their Evidence folders, written in each map's Evidence column. No helper logic changes for Evidence in another project.
- **The lines a moved file may change** are its import lines (Python `import` and `from … import`, JavaScript `import … from` and `require(`), and lines where replacing every moved path with its new path in the old line gives the new line exactly (commands, path strings, comments). Anything else is a repair, needs a `repaired` row and is broken on purpose by the fresh agent.
- **Expected Red** is a Check of a plan whose `plan/plan-<n>/verdicts/baseline.md` lists it as `new` and whose Task has not been verified, and that fails before the move. `check-move` counts it apart and never requires it to pass.
- **"Moved, not run"** is a Check whose before-run result is `could-not-run` with a reason naming a missing tool, environment, network or git-ignored file. A `could-not-run` that names a crash in the Check's own code is broken, not "not run".
- **The project's own test runs, conda env, Chrome and network** are used as the project already uses them. The move installs nothing.

## Examples
| Old | New |
|---|---|
| `verification/plan-1/test_task1_hub.py::test_hub_lists_sections` | `verification/docs/test_plan_1_task1_hub.py::test_hub_lists_sections`, labels `plan 1 · 1.1`, `moved in` *(example test name)* |
| `verification/plan-1/test_common.py::test_links_resolve[task-3]` | `verification/docs/test_plan_1_common.py::test_links_resolve[task-3]`, label `plan 1 · 1.3` *(example)* |
| `verification/plan-1/docslib.py` | `verification/helpers/plan_1/docslib.py`, its `FIXTURES` path text updated |
| `verification/plan-1/fixtures/plan-4.json` | `verification/fixtures/plan-1/plan-4.json` |
| `verification/pytest.ini` `testpaths = plan-1` | `testpaths = docs` |
| `tests/plan-1/task-1/filter.test.js` `T1-B1 …` | `tests/todos/plan-1-task-1-filter.test.js` `T1-B1 …`, label `plan 1 · 1.1`, Expected Red |
| `import { check } from "../helpers/check.js";` | `import { check } from "../helpers/plan_1/check.js";` |
| `tests/todos.test.js` | unchanged, in `tests/coverage/todos.md`, label `by hand` (its first commit names no plan), `sorted in` |

## Not shown in the demo
- The real counts and outcomes. Counted on 2026-12-09 by reading files only (nothing was run): Evonics_Gym 9 Check files with 72 test functions before parametrizing (`test_common.py`'s run once per Task); cross-skills-trial 6 Check files with about 31 named Checks, plus 3 tests in `tests/todos.test.js`. They are counted again when each project moves.
- The Areas on slides 2 and 5 are a first sort from today's files. The Move PR shows the real ones.
- The Move PR number `#12` and its example findings are made up.
