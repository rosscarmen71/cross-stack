# Sub-plan: The edit-survey command

**plan-id:** 51  ·  **task-id:** 51.2  ·  **Date:** 2026-12-11  ·  **Status:** in progress
**depends-on:** 51.1
**After this you can:** Type `edit-survey login` and go on editing it, as demos 01 and 02 show

## Goal
`tools/edit-survey`: find a saved survey from a word, a path or a list, move old-editor surveys to the new editor (offering a newer Downloads draft), offer to copy in files outside `survey/`, and open it in edit mode through the survey server.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else": reopen a survey without Claude.
- **Why this result:** the user took the recommended answers (Q1, Q2, Q4, Q8, Q9).
- **Why this approach:** your standing yes.

## Out of scope
- The editor and server (51.1) and `/cross-survey` (51.3).

## Permissions
- none

## Final State
`edit-survey` behaves as `plan/plan-51/demos/01-edit-saved-survey.html` and `02-what-edit-survey-does.html` show, and the README and docs describe it.

### Final Verification
- `plan/plan-51/task-2-demos/01-edit-survey-command.spec.md` (spec): the behaviors of this Task, pointing to stories 1–4, 6, 8 and 10 of demo 01 and every path of demo 02.
- The plan's final verification items about matching, lists, where it looks, old-editor moves, drafts, copying in, no browser, and the 3 seconds.
- **Non-negotiables:** changes no file but the survey named; a move keeps the content byte for byte and a stop partway leaves the old file whole; only Python 3's standard library. **Verify by:** the user's own use.

## Current Delta
- No `tools/edit-survey`; plan 49's `tools/new-survey` holds the project and `survey/` finding this command needs.
- README tools tree and "Commands you run in your own terminal" have no `edit-survey`; no `docs/edit-survey.md`.

## How
- Python 3 script, standard library only, run through an alias; README lines for zsh, bash and PowerShell.
- Shares project-finding and naming with `tools/new-survey` (move them into one place both use, or import one from the other); `new-survey`'s behavior is unchanged.
- Matching, lists, copying in and moving as the plan's `how` says; the copy takes `new-survey`'s next free name.
- An old-editor survey is one whose block has `STORE_KEY`. A draft is a `.json` in the user's Downloads folder whose name comes from the survey's subject line the way the old editor made it, and which is newer than the file.
- Starts the survey server if it is not running, then opens the survey's URL with `webbrowser`; no browser → prints the link and the survey's path.
- `docs/edit-survey.md` and a row in `docs/README.md`.

### How out of scope
- A read-only (email) mode: its own plan.

## Context
- [map] Plan: Tool to open a saved survey for editing: https://github.com/rosscarmen71/cross-stack/issues/158

## Other Specs
- none
