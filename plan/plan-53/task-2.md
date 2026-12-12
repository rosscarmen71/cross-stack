# Sub-plan: Show and reuse saved prototypes from the folder

**plan-id:** 53  ·  **task-id:** 53.2  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** 53.1

**After this you can:** Ask to see your saved prototypes and get the folder ones plus old branches labelled "old branch"; `/cross-execute` reuses a pick from `prototype/`.


## Goal
`show-prototype` lists and opens prototypes from `prototype/` and old `prototype/*` branches (labelled "old branch"), with or without git, and `/cross-execute` looks in `prototype/` first.

## Why
- **Why the user wants this:** No reason given.
- **Why this result:** No reason given beyond the choices in the plan's Final Verification.
- **Why this approach:** The pick is packed because hiding a folder from git does not hide it from tests, lint and build (user, Q5 A).


## Out of scope
- Saving (53.1).
- Map skills (53.3).

## Permissions
- A branch test may be deleted only when the behaviour it checks is gone. Every other rule it protected gets a test for the folder.



## Final State
Saved prototypes are found in the folder and on old branches, by you and by `/cross-execute`.

### Final Verification
- `plan/plan-53/task-2-demos/01-finding.slides.html` (+ `01-finding.spec.md`): the list with folder and old-branch prototypes, and `/cross-execute` reusing a pick. Made with the Slides playbook.
- "Show my saved prototypes" lists folder ones and old branches labelled "old branch", newest first, and opens either. (skill run: /cross-prototype)
- Works without git for folder ones. (skill run: /cross-prototype)
- Opening never writes inside `prototype/`.
- N5 from the plan. (skill run: /cross-prototype)
- `/cross-execute` follows a decision saved in `prototype/<name>/note.md`. (skill run: /cross-execute)



## Current Delta
- `tools/show-prototype`: docstring :7-11, `NO_GIT`/`PREFIXES` :38-40, `saved_prototypes` :75-95, `list_prototypes` :104-116, `copy_files` :149-156, `open_prototype` :242, main :269-284.
- `docs/show-prototype.md` :13, :72-75, :89.
- `skills/cross-execute/playbooks/prototype.md`:12.
- `test/test_show_prototype.py` :1-6, :66-85, :161-197, :348-358, :374-496, :546-596.



## How 
- Folder prototypes: read `prototype/*/note.md` with `parse_note`; open by unpacking `pick.zip` into the temp `show-prototype-*` folder.
- Old branches: keep today's branch reading; label each "old branch". If a name exists in both, list both.
- Without git: list folder ones only, no refusal.

### How out of scope
- Anything another Task of plan 53 owns.



## Context
- [why] Decision record 0010 chose the branch over a folder on 2026-12-07; the user reversed it without giving a reason.




## Other Specs
- See `plan/plan-53/task-2-demos/01-*.spec.md`.
