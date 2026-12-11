# Sub-plan: The read-survey command

**plan-id:** 52  ·  **task-id:** 52.2  ·  **Date:** 2026-12-11  ·  **Status:** in progress

**depends-on:** 52.1

**After this you can:** Type `read-survey login` and read it as the email, as demo 01 shows

## Goal
`tools/read-survey`: find a saved survey from a word, a path or a list, the way `edit-survey` does, and open it in read mode through the survey server.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else": read a survey as it will be sent, without Claude.
- **Why this result:** your standing yes.
- **Why this approach:** your standing yes.

## Out of scope
- The read mode itself and the server (52.1).
- Copying files into `survey/`, and moving old-editor surveys: reading changes nothing.

## Permissions
- none

## Final State
`read-survey` behaves as `plan/plan-52/demos/01-read-saved-survey.html` shows in its terminal pane, and the README and docs describe it.

### Final Verification
- `plan/plan-52/task-2-demos/01-read-survey-command.spec.md` (spec): the behaviors of this Task, pointing to stories 1, 2, 3, 4, 8 and 9 of demo 01.
- The plan's final verification items about matching, lists, where it looks, full paths, files that aren't surveys, no browser and the 3 seconds.
- **Non-negotiables:** changes no file; only Python 3's standard library. **Verify by:** the user's own use.

## Current Delta
- No `tools/read-survey`; `tools/edit-survey` (plan 51) holds the finding and listing this command needs.
- README tools tree and "Commands you run in your own terminal" have no `read-survey`; no `docs/read-survey.md`.

## How
- Python 3 script, standard library only, run through an alias; README lines for zsh, bash and PowerShell.
- Uses the same finding and listing code as `edit-survey` (move it to the place `new-survey` and `edit-survey` share, if it is not there yet); `edit-survey`'s and `new-survey`'s behavior is unchanged.
- A full path is taken as given, inside a `survey/` folder or not; a file with no `SURVEY CONTENT` block is "not a survey".
- Starts the survey server if it is not running, asks it for a read link for the file, and opens it with `webbrowser`; no browser → prints the link and the survey's path.
- `docs/read-survey.md` and a row in `docs/README.md`.

## Context
- [map] Plan: Tool to open a saved survey as the email reads: https://github.com/rosscarmen71/cross-stack/issues/159

## Other Specs
- none
