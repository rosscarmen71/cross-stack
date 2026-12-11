# Sub-plan: An editor that keeps in step with its file

**plan-id:** 51  ·  **task-id:** 51.1  ·  **Date:** 2026-12-11  ·  **Status:** in progress
**depends-on:** none (the plan waits for plan 49)
**After this you can:** Change a survey's file while it is open and watch the tab pick it up with nothing lost; see the Sent, file-gone and tool-stopped notes
**Worth attacking:** every survey carries its own copy of the editor, so how a tab and its file stay in step lives on in every survey made.

## Goal
Plan 49's editor and survey server, changed so an open tab keeps in step with its file without losing anything, and shows the Sent, file-gone and tool-stopped notes.

## Why
- **Why the user wants this:** Claude changes the survey file while the user has it open (Q3); with last-save-wins, the user's next keystroke would wipe out Claude's change.
- **Why this result:** the user took the recommended answers ("yes to all").
- **Why this approach:** your standing yes.

## Out of scope
- The `edit-survey` command (51.2) and `/cross-survey` (51.3).
- Merging two edits to the very same box at the same moment: the later wins.

## Permissions
- none

## Final State
A survey served by `serve-survey.py` shows outside changes to its file within 2 seconds with "Updated: this survey was changed outside this tab.", keeps every box the user changed, refuses out-of-date saves, and shows "Sent on <date>…", "This survey's file is gone…" and "Not saved: the survey tool stopped…" when they apply. Opened from disk, its warning names `edit-survey <name>`.

### Final Verification
- `plan/plan-51/task-1-demos/01-editor-in-step.spec.md` (spec): the behaviors of this Task, pointing to stories 5, 7 and 9 of `plan/plan-51/demos/01-edit-saved-survey.html`.
- The plan's final verification items about keeping in step, two tabs, the Sent note, file gone, tool stopped and the from-disk warning.
- **Non-negotiable:** no words typed and no outside change lost when both happen within 2 seconds, except two edits to the very same box. **Verify by:** the user's own use.

## Current Delta
- Plan 49's editor saves with the token and never re-reads its file; its server takes any save with the token.
- No Sent note, file-gone or tool-stopped warning; the from-disk warning says "open it with the edit tool".

## How
- The server gives the tab the file's version (a hash) with every load; each save names it; a save against a changed file is refused with the new content and version.
- The tab asks the server about once a second for the file's version. A new version: it loads the content, puts back the boxes the user changed since the last good save, saves if any were put back, and shows "Updated: this survey was changed outside this tab." for a few seconds.
- No answer from the server: "Not saved: the survey tool stopped. Run edit-survey <name> to go on." and "Not saved" in the bar. File missing: "This survey's file is gone. Changes here aren't saved." Saving stops until the server answers again with the file.
- "Sent on <date>. Changes here change the copy you sent." when the block's first line is `// Sent: <YYYY-MM-DD>`; the server sends that line's date with the content.
- The editor reads both the template's survey form and the editor's saved form (`keep` flags, options as `{t,keep}`).
- From disk: "Changes here aren't saved. To edit it, run edit-survey <name>.", `<name>` being the file name without `.html`.
- Python 3 standard library only; 127.0.0.1, token and `survey/` rules from plan 49 unchanged.

### How out of scope
- Live push from the server (once-a-second asking is enough for "within 2 seconds").

## Context
- [map] Plan: Tool to open a saved survey for editing: https://github.com/rosscarmen71/cross-stack/issues/158

## Other Specs
- none
