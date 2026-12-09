# Spec: The move of this project

What `02-the-move-of-this-project.slides.html` summarises, in full.

## Behaviors

- **Given** this project filed by plan, with plan 32 in main, **when** the move is built, **then** every per-plan Check file is in an Area folder, `test/coverage/layer.md` and one `test/coverage/<area>.md` per Area exist, and no `test/plan-<n>-coverage.md` and no `test/plan_<n>/` folder is left.
- **Given** the move is done, **when** `check-move --before <commit before the move>` runs, **then** it prints `✓ <n> old Checks: <n> moved, <n> sorted in, <n> removed, 0 missing` and exits 0.
- **Given** one old Check with no matching row, **when** `check-move` runs, **then** it prints `✗ "<old check id>" has no new place and no removed row.` and exits 1.
- **Given** a Check that passed at the commit before the move, **when** it fails or is skipped after the move, **then** `check-move` prints `✗ "<check>" passed before the move and does not pass now.` and exits 1.
- **Given** the move's PR, **when** the user opens it, **then** it starts with the real bugs, then the removed Checks with their reasons, then the unclear ones, then the "moved, not run" ones, then the numbers, which add up with 0 missing.
- **Given** the user asks in the PR for a removed Check back, **when** the build answers, **then** that Check is moved instead, its `removed` row becomes a `moved in` row in the same PR (history at the base is unchanged, so this is allowed), and the numbers are updated.
- **Given** the user closes the PR without merging, **when** that is noticed, **then** main keeps every old Check and the user is asked what they want instead.
- **Given** a plan whose Checks are still in `test/plan_<n>/` on its own branch, in a project whose main has moved, **when** `/cross-verification` runs for it, **then** it first moves that plan's Checks with the same method, in a commit of its own, tells the user in one line, and then carries on in the one set.
- **Given** approved plans that are not yet built, **when** the move's PR is made, **then** it lists each one whose files name a `test/plan_<n>/` path or a `plan-<n>-coverage.md`, so that it is corrected before it is built.

## Rules

- **The old Checks** are every test the old whole-layer run collects, plus every proof-run Check: each `test.plan_5.research_run_checks` test, `test/plan_20/words_run.py`, `plan/plan-22/run/install_test.py`, and any other proof-run module under `test/plan_<n>/` or `plan/plan-<n>/run/` at the count. 582 on 2026-12-09.
- **Only filed-by-plan Checks move.** `test/plan_<n>/` and the Checks listed in `test/plan-<n>-coverage.md`. Ordinary tests (`test/test_*.py`, `test/hooks/`, and `plan/plan-22/run/install_test.py`, which stays in its plan folder) stay where they are, and are listed in their Area with a `sorted in` row.
- **Files move whole** with `git mv` and are never split. A file goes to the Area most of its Checks test, or to `whole-app` when no Area has most of them. It is renamed `test_plan_<n>_<old name without test_>.py`. A module that is not collected by `discover` (a proof run, or a helper such as `fake_gh.py`) goes with the Checks that use it, renamed `plan_<n>_<old name>.py`: `plan_5_research_run.py`, `plan_5_research_run_checks.py`, `plan_20_words_run.py`, `plan_20_fake_gh.py`.
- **Area folders** are the Area's name with `-` written `_`, so Python can import them. Each has an `__init__.py`.
- **A per-plan `__init__.py`** with shared helpers becomes `test/helpers/plan_<n>.py`, unchanged except its own imports.
- **The only lines a moved file may change** are its `import` lines (at any indent), the `python3 -m test.<module>` commands in its text, and path text that names a moved file or its Evidence folder (such as `test/plan_20/fake_gh.py` in `words_run.py`). Anything else counts as a changed Check and needs the fresh agent's break on purpose.
- **Evidence** of a moved Check lands in `test/evidence/<area>/<check>/`, by one change in `test/helpers/base.py` that reads the Area from the Check's folder. An ordinary test that stays where it is keeps its Evidence path.
- **Labels:** a moved Check gets `plan <n> · <n>.<task>` from its old file (`test_task_2_*` → `· <n>.2`) and `plan <n>` for plan-level ones. A sorted-in test gets its label from its class's `PLAN` and `GROUP` when `PLAN` is a plan number (`PLAN = "19"`, `GROUP = "task-2"` → `plan 19 · 19.2`), else the plan its first commit names (`feat(plan-21): …` → `plan 21`), else `by hand`.
- **History rows** (plan 32's shape): `moved in` (Why: `from <old path>::<test name>, map <old map>@<commit>`), `sorted in`, `repaired`, `removed`, `last result`. By is `plan 33`.
- **`Requires today`** comes from the old map's `item` column, shortened to one line. Nothing the old map said is lost: the `moved in` row links the old map as it was at the commit before the move.
- **Fixtures** stay in `test/fixtures/plan-<n>/`. A fixture that only removed Checks used is deleted in the same PR and named in its removed rows.
- **Every guide or skill line that names a moved path** (every such line in `.claude/skills/verify-cross-skills/SKILL.md`, and the maps' run commands) is updated in the move. Plan files and `bug-report.md` are records and are left as they are.
- **Numbers** are counted again when the move is built, and again before the merge if main moved on: the old whole-layer run, run twice, plus the proof-run Checks. A Check that passes one run and fails the other is flaky, and is repaired.
- **While the PR waits,** plans built meanwhile file the old way and their PRs say to merge the move first. Before the merge, the move catches up with main and runs `check-move` against the new base.

## Examples

| Old | New |
|---|---|
| `test/plan_1/test_task_2_skill.py::SkillFile.test_input_lists_exactly_the_five_labels_with_their_rules` | `test/cross_research/test_plan_1_task_2_skill.py::SkillFile.test_input_lists_exactly_the_five_labels_with_their_rules`, label `plan 1 · 1.2`, `moved in` |
| `test/plan_1/__init__.py` | `test/helpers/plan_1.py` |
| `from test.plan_1 import AGENT, snapshot` | `from test.helpers.plan_1 import AGENT, snapshot` |
| `test/test_switcher.py` | unchanged, in `coverage/cross-prototype.md`, label `plan 19 · 19.2`, `sorted in` |
| `test/plan_2/test_task_5_docs.py::…test_guard_build_py_leaves_existing_svgs_byte_identical` (switched off) | deleted, `last result` row in `coverage/guides.md` |

## Not shown in the demo

- The Area list on slide 3 is a first sort from today's files. Plans 25 to 32 may add folders before the move is built, and each goes to the Area it tests.
- The PR on slide 4 shows example numbers and an example bug. The real ones come from the count when the move is built.
