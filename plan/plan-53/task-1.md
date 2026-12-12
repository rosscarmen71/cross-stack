# Sub-plan: Save prototypes packed in prototype/

**plan-id:** 53  ·  **task-id:** 53.1  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** none

**After this you can:** Pick B of a calendar and find `prototype/calendar/note.md` and `pick.zip`, with nothing on GitHub and your project's checks still passing. A project without git saves there too.

**Worth attacking:** packing vs plain files was a real choice, and the saved format is hard to change once prototypes exist.

## Goal
`/cross-prototype` saves the pick packed (`pick.zip`) and its `note.md`, or only the note, in `<git top folder>/prototype/<name>/`, git-skipped on this computer only, instead of on a pushed branch.

## Why
- **Why the user wants this:** No reason given.
- **Why this result:** No reason given beyond the choices in the plan's Final Verification.
- **Why this approach:** The pick is packed because hiding a folder from git does not hide it from tests, lint and build (user, Q5 A).


## Out of scope
- Listing and opening saved prototypes, and `/cross-execute` (53.2).
- Map skills and the map hook (53.3).

## Permissions
- A branch test may be deleted only when the behaviour it checks is gone. Every other rule it protected gets a test for the folder.



## Final State
Saving a prototype writes only `prototype/<name>/` and one `/prototype/` line in `info/exclude`; no branch, no push, no question without git.

### Final Verification
- `plan/plan-53/task-1-demos/01-saving.slides.html` (+ `01-saving.spec.md`): picking, rejecting, git staying clean, the project's checks passing, and a project without git. Made with the Slides playbook.
- Pick B of calendar → `prototype/calendar/note.md` + `pick.zip`; no branch, nothing pushed. (skill run: /cross-prototype)
- Second calendar → `prototype/calendar-2/`. (skill run: /cross-prototype)
- No git → `prototype/calendar/`, no question. (skill run: /cross-prototype)
- N1, N2, N3, N4 and N8 from the plan, verified as the plan says. (skill run: /cross-prototype)
- `GLOSSARY.md`'s `Prototype` entry and a new decision record match the plan's New Words And Decisions; ADR-0010's status says superseded by the new record.



## Current Delta
- `skills/cross-prototype/tools/prototype.py`: `save_on_branch` :543-574, `commit_files` :517, `taken_names` :482, `private_ref` :463, `undo_save`/`already_saved` :239/:603, `push_branch` :617, `finish`/`push` :760-804, CLI :820-824, `--to` handling :723-731, docstring :10-20, message :170; project root from cwd :642/:665; `save_in_folder` :577 can replace an empty folder via `os.rename`.
- `skills/cross-prototype/templates/note.md` and `render_note` :314-345: git `archive` recipe.
- `skills/cross-prototype/SKILL.md` :3, :21-22, :150-160, :180, :186, :190, :194, including "Show A Saved Prototype".
- `test/test_prototype.py`: branch assertions throughout (:158-170, :217-243, :247-465, :526, :623-690, :912-920).
- `GLOSSARY.md`:301, `docs/adr/0010-…`, `README.md`:35, `docs/skill-catalogue.md`:17.



## How 
- Reuse `save_in_folder` and `numbered()`; skip any name whose folder exists, even empty.
- Pack the pick's files into `pick.zip` (files at the zip's root) with Python's `zipfile`; write `note.md` beside it.
- Root: `git rev-parse --show-toplevel`; without git, the given or current folder.
- Append `/prototype/` to `git rev-parse --git-path info/exclude` only if missing, with a trailing newline, like `/cross-research`.
- Remove the branch save, `push`, `--to` and their helpers; keep `read`-side helpers that 53.2 needs to read old branches.
- New decision record: next free number in `docs/adr/`; set ADR-0010's status to `superseded by ADR-<n>`.

### How out of scope
- Anything another Task of plan 53 owns.



## Context
- [why] Decision record 0010 chose the branch over a folder on 2026-12-07; the user reversed it without giving a reason.




## Other Specs
- See `plan/plan-53/task-1-demos/01-*.spec.md`.
