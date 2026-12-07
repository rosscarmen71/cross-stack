# Sub-plan: Map files and script

**plan-id:** 12  ·  **task-id:** 12.1  ·  **Date:** 2026-12-06  ·  **Status:** writing in progress

**depends-on:** none


## Goal
Create the map and ticket templates, and one script, `map.py`, that is the only thing that changes a ticket's status and that rebuilds the lists in `map.md` from the ticket files.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** One source for each status means the map and its tickets cannot disagree, and one script for claims means two chats cannot take the same ticket.

## Out of scope
- The map page (Task 12.2).
- Deciding what the tickets are: charting belongs to Task 12.5.

## Permissions
- (From the plan.) Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.


## Final State
`skills/cross-map/templates/map.md`, `skills/cross-map/templates/ticket.md` and `skills/cross-map/tools/map.py` exist. Every command in the Task's spec works on a map in any project.

### Final Verification
- **Spec (the demo):** `plan/plan-12/task-1-demos/01-map-script.spec.md` (made with the `spec` playbook). Every command, what it prints and what it changes. A script has no screen to show, so a spec is its demo.
- **Non-negotiable:** of two claims made at the same moment, exactly one succeeds. **Verify by:** start two `claim` processes on one ticket at once, 20 times; each time one exits 0 and one exits 1.
- **Non-negotiable:** `map.md` always agrees with the ticket files. **Verify by:** after every command, compare the lists in `map.md` with the ticket files.
- **Non-negotiable:** at most 7 open tickets, except for a reopened decision. **Verify by:** an 8th `add` is refused and changes no file; `reopen` with 7 open works.
- **Non-negotiable:** nothing is deleted. **Verify by:** after `reopen` and a second `close`, the first answer is still in the ticket file.
- **Non-negotiable:** only the Python standard library. **Verify by:** the script's imports.


## Current Delta
- `skills/cross-map/` is an empty folder.


## How
- Stored statuses are `open`, `claimed`, `running`, `closed` and `reopened`. `takeable` and `blocked` are worked out from the blocking tickets, never stored.
- The script rewrites only the `Decisions so far` and `Tickets` sections of `map.md`. Destination, Notes, Not yet specified and Out of scope are written by the main chat and left as they are.
- A one-line gist is stored in the ticket file, so `Decisions so far` can be rebuilt too.
- Claims take a lock that only one process can create, so they are safe across chats.

### How out of scope
- Any database, server or package.


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/08-cross-map-map-file.spec.md` (the file format).
