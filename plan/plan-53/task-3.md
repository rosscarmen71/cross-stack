# Sub-plan: Map tickets use the folder, and map research is saved

**plan-id:** 53  ·  **task-id:** 53.3  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** none

**After this you can:** A map prototype ticket shows its `prototype/<name>/` path; a finished map research ticket gives you `research/<nn>-<topic>.md` and `.html` plus a "Saved:" line; the map hook allows `prototype/` writes.


## Goal
`/cross-map` links prototypes by their `prototype/<name>/` path, saves each finished research ticket's report in `research/` with its page, and its hook allows prototype folder writes instead of prototype branch commits.

## Why
- **Why the user wants this:** No reason given.
- **Why this result:** No reason given beyond the choices in the plan's Final Verification.
- **Why this approach:** The pick is packed because hiding a folder from git does not hide it from tests, lint and build (user, Q5 A).


## Out of scope
- `prototype.py` and `show-prototype` (53.1, 53.2).
- `/cross-research` itself (N7: unchanged).

## Permissions
- A branch test may be deleted only when the behaviour it checks is gone. Every other rule it protected gets a test for the folder.



## Final State
Map tickets point at local folders, and map research is kept as files as well as in the ticket.

### Final Verification
- `plan/plan-53/task-3-demos/01-map-tickets.slides.html` (+ `01-map-tickets.spec.md`): a prototype ticket and a research ticket after the change. Made with the Slides playbook.
- A map prototype ticket's answer names `prototype/<name>/`, "this computer only". (skill run: /cross-map)
- A map research ticket saves `research/<nn>-<topic>.md` and `.html` and adds the "Saved:" line. (skill run: /cross-map)
- N6 and N7 from the plan. (skill run: /cross-map) (skill run: /cross-research)
- The guard hook allows writes under `prototype/` in a map chat and refuses commits on `prototype/*` branches.



## Current Delta
- `skills/cross-map/SKILL.md`:28 (commit rule).
- `skills/cross-map/playbooks/prototype.md`:20, :30.
- `skills/cross-map/playbooks/research.md` steps 3-4: no `Save:`, no page, no Saved line.
- `skills/cross-map/trackers/github.md`:56-58, `trackers/local.md`:49-51.
- `agents/hooks/guard-cross-map.py` :10-19, :41, :58-59, :68, :72; `test/hooks/test_guard_cross_map.py`:98, :341-368.



## How 
- Research call adds `Save: yes`; after it returns, run `skills/cross-research/report-page/make-page.py <saved .md> --saved`, then post the comment with the Saved line.
- Tracker files: a prototype is named by its local path, "this computer only", for GitHub and local maps alike.

### How out of scope
- Anything another Task of plan 53 owns.



## Context
- [why] Decision record 0010 chose the branch over a folder on 2026-12-07; the user reversed it without giving a reason.




## Other Specs
- See `plan/plan-53/task-3-demos/01-*.spec.md`.
