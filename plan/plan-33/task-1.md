# Sub-plan: The move method

**plan-id:** 33  ·  **task-id:** 33.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 

**After this you can:** run `check-move` on sample moves and watch it catch a lost, renamed or weakened Check, and read the practice runs where `/cross-verification` moves a sample project and a late plan.
**Worth attacking:** every later move, here and in the other projects, trusts `check-move`'s "0 missing" and "passes as before".

## Goal
Write `/cross-verification`'s `move.md` playbook, with a section for a whole project and one for a late plan, and `check-move`, which proves that no old Check was lost or weakened. Point step 3 of `/cross-verification` at the late-plan section.

## Why
- **Why the user wants this:** the user wants this project's Checks, and later the other projects', in one set with none lost or weakened, and the method usable again for [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88).
- **Why this result:** from [Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64): every old Check is matched by name, everything that passed still passes, and a fresh agent compares old and new.
- **Why this approach:** a tool, not the mover's word, proves the numbers, because whoever made something never has the last word. Writing the method before using it lets the other projects reuse it unchanged.

## Out of scope
- Moving this project (33.3), and sorting or repairing its Checks (33.2).
- When another project moves, and its PR: [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88).

## Permissions
- Old Checks that freeze the text of `/cross-verification` or the README, including plan 32's in `test/plan_32/` and `test/hooks/`, may be changed to allow this Task's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies.

## Final State
`move.md` and `check-move` exist and behave as `task-1-demos/01-check-move.spec.md` says, and the 3 practice runs land on the outcomes of demos 01 and 02.

### Final Verification
- `plan/plan-33/task-1-demos/01-check-move.spec.md`: every rule, example and sample move `check-move` is tested on. Made with the spec playbook.
- On each sample move in `test/fixtures/plan-33/moves/`, `check-move` gives the exit code and the `✗` lines of the spec's table.
- `move.md` has the sections **The whole project**, **One late plan**, **While the PR waits** and **If the PR is closed without merging**, with the steps of the plan's How, the eight leaves of demo 01, and the PR order of demo 02 slide 4.
- `README.md` L110 lists the playbooks as from scratch, from existing tests, or moving old tests.
- `/cross-verification` step 3: a Layer File plus a per-plan map whose Checks are only on the current branch → `move.md`, One late plan. A Layer File plus a per-plan map that is also in main → stop as "half moved", as plan 32 says.
- Practice runs 1 to 3 of the plan's How, scored by two judges on different models against demos 01 and 02. (Must-haves 1, 2, 5)
- `check-move` uses the Python standard library only and writes no file in the project.

## Current Delta
- `skills/cross-verification/` has no playbook or tool for moving Checks. Plan 32 makes both layouts stop.

## How
- `check-move <verification home> --before <commit> --table <sorting table> [--plan <n>]`, executable, `#!/usr/bin/env python3`, next to `check-coverage-maps`. It reads the old Checks in a throwaway `git worktree add --detach` at `<commit>`, which it removes afterwards. The sorting table is always given with `--table`, because plan 32's Layer File has no field for it.
- The sample moves are small projects in git, made by a setup script inside the Checks, so nothing binary is committed.
- Ordinary Checks, filed the old way in `test/plan_33/` and `test/plan-33-coverage.md`. The practice-run harness is `test/plan_33/practice_run.py`, like `test/plan_20/words_run.py`.

### How out of scope
- Deciding a Check's leaf. The tool only checks what the sorting table and the maps say.

## Context
- [order] First of three Tasks. 33.2 and 33.3 use the playbook and the tool.

## Other Specs
- The sample moves: `clean` (passes), `dropped` (one old Check with no row), `renamed` (a test name changed), `no-reason` (a `removed` row with an empty Why), `weakened` (a passing Check now skipped), `now-failing`, `edited-body` (a moved file changes a line that is not an import, a command or a moved path, with no `repaired` row), `flaky` (an old Check that passed once and failed once, with no `repaired` row), `late-plan` (`--plan 4` passes), `proof-run` (a proof-run Check named in a map is missing). Each failing one fails for exactly its one reason.
