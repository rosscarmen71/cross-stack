# Sub-plan: The move

**plan-id:** 33  ·  **task-id:** 33.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 33.2

**After this you can:** open one PR with only the move, real bugs and removed Checks first and 0 missing, and after merging it find every Check by Area with `check-coverage-maps`.
**Worth attacking:** a Check that quietly stops running after the move, such as a file no longer collected because its folder lacks `__init__.py`.

## Goal
Move this project's Checks into one set with `move.md`, The whole project, following `sorting.md`, and make the PR text.

## Why
- **Why the user wants this:** one set that describes this project today, with none lost or weakened.
- **Why this result:** demo 02, from [Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64).
- **Why this approach:** whole files, renamed, with only imports changed, so `check-move` and a reviewer can see that nothing else changed.

## Out of scope
- Any change to what a Check demands. Fixing a real bug. Plan files and `bug-report.md`.

## Permissions
- A moved file changes only its `import` lines (at any indent), `python3 -m test.` commands, and path text naming a moved file or its Evidence folder.

## Final State
This project's `test/` is the "After" of demo 02 slide 2, and `check-move` and `check-coverage-maps` pass.

### Final Verification
- `plan/plan-33/task-3-demos/01-the-pr-text.spec.md`: the PR text's order and what each part holds. Made with the spec playbook.
- `check-move test --before <commit before 33.2> --table plan/plan-33/sorting.md` and `check-coverage-maps test` both exit 0. (Must-haves 1, 2)
- The Layer File's `List all` prints every Check that `sorting.md` does not remove, and no other.
- `test/` has no `plan_<n>/` and no `plan-<n>-coverage.md`. No line of `.claude/skills/verify-cross-skills/SKILL.md` names an old path.
- The fresh agent's report has no open point.

## Current Delta
- See the plan's Current Delta: filed by plan, shared helpers in `__init__.py`, Evidence by plan in `test/helpers/base.py` L126.

## How
- `git mv` each file to the place `sorting.md` gives. Move `test/plan_<n>/__init__.py` to `test/helpers/plan_<n>.py`, and add an `__init__.py` to each Area folder.
- `test/helpers/base.py`: a Check in an Area folder writes Evidence to `test/evidence/<area>/<check>/`, with the Area read from its folder. A Check anywhere else keeps `test/evidence/plan-<PLAN>/<GROUP>/<check>/`. `PLAN` and `GROUP` stay.
- Modules that are not Checks go with the Checks that use them, renamed `plan_<n>_<name>.py`, and the path text that names them is updated.
- Write `test/coverage/layer.md` and one map per Area in plan 32's shape. `Run all` is `python3 -m unittest discover -s test -t . && skills/cross-verification/tools/check-coverage-maps test`. `List all` lists the unittest ids and the proof-run Checks.
- The Checks of this Task are `run-only · plan 33` in `whole-app`: `check-move` and `check-coverage-maps` on the real project.

### How out of scope
- Splitting a file, or renaming a test.

## Context
- [order] Last of three Tasks. Its PR is made as `move.md` says.

## Other Specs
- n/a
