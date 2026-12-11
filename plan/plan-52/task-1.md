# Sub-plan: Read mode in the survey page and server

**plan-id:** 52  ·  **task-id:** 52.1  ·  **Date:** 2026-12-11  ·  **Status:** in progress

**depends-on:** none

**After this you can:** Open a survey's read link and see the email only, kept current, with the Read only, Sent, old-editor, file-gone and tool-stopped notes

## Goal
`survey.html` gets a read mode that draws only the email, and `serve-survey.py` gets read links that show one survey, kept current, and can never save.

## Why
- **Why the user wants this:** to open a saved survey "in the format that you would actually like send in an email".
- **Why this result:** your standing yes.
- **Why this approach:** one page in two modes, so what you read is what "Copy email text" sends (your standing yes).

## Out of scope
- The `read-survey` command (52.2).
- Any change to edit mode's behavior.

## Permissions
- none

## Final State
A read link from the survey server opens the survey as `plan/plan-52/demos/01-read-saved-survey.html` shows in its browser pane: the email only, the "Read only" line, the two buttons, and each note when it applies.

### Final Verification
- `plan/plan-52/task-1-demos/01-read-mode.spec.md` (spec): the behaviors of this Task, pointing to stories 5, 6, 7 and 8 of `plan/plan-52/demos/01-read-saved-survey.html`.
- The plan's final verification items about what the view shows, its buttons, the "Read only" line, keeping in step, the Sent and old-editor notes, file gone, tool stopped, and a read link never saving.
- **Non-negotiables:** a read link can never save, and serving one changes no file; the read view's email and "Copy email text" match edit mode's for the same file. **Verify by:** the user's own use.

## Current Delta
- `survey.html` has only edit mode; `preview()`, `toText()` and the picture download are reached from its bar.
- `serve-survey.py` (plans 49 and 51) serves surveys in `survey/` for editing with one token; no read link, nothing outside `survey/`, no laying old-editor content into the current template.

## How
- Read mode is chosen by the server (the page learns it with the content), never by a URL flag the page could flip itself.
- In read mode the page hides the sidebar and every edit control, draws `preview()` full width, and shows only "Copy email text" and "Download all pictures", which call the same code as edit mode.
- A read link carries a key separate from the edit token, made when `read-survey` asks for it and tied to one file; the server answers that key only with that file's content, version and Sent date, and refuses any save with it.
- For a read link the server takes the `SURVEY CONTENT` block from the file and serves it inside the current template, so an old-editor survey (`STORE_KEY`) shows in read mode; it sends a flag so the page shows the old-editor note. The file is never written.
- Keeping current, file gone and tool stopped use plan 51.1's once-a-second version check, with the read-mode wording from the plan's final verification.
- Python 3 standard library only; 127.0.0.1 and the edit token's rules from plans 49 and 51 unchanged.

### How out of scope
- Showing the email as a given mail app would.

## Context
- [map] Plan: Tool to open a saved survey as the email reads: https://github.com/rosscarmen71/cross-stack/issues/159

## Other Specs
- none
