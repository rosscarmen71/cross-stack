# Sub-plan: /cross-survey uses the tools

**plan-id:** 51  ·  **task-id:** 51.3  ·  **Date:** 2026-12-11  ·  **Status:** in progress
**depends-on:** 51.2
**After this you can:** Ask /cross-survey for a survey or a change and never be asked to click Save draft to file, as demo 03 shows

## Goal
Rewrite `/cross-survey`'s "Where Surveys Live" for `new-survey` and `edit-survey`, and change each playbook step that points to its old items, keeping every other line.

## Why
- **Why the user wants this:** Q6: Claude and the user use the same tools, so the user's edits and Claude's land in the same file.
- **Why this result:** the user took the recommended answer.
- **Why this approach:** your standing yes; existing skill text is changed minimally.

## Out of scope
- Any rule, playbook step or example not about making, finding, opening or reading a survey file.

## Permissions
- none

## Final State
`/cross-survey` makes surveys with `new-survey`, opens them with `edit-survey`, reads the file before any change, and never mentions `STORE_KEY`, Downloads drafts, "Save draft to file" or the system's open command.

### Final Verification
- `plan/plan-51/demos/03-cross-survey-before-after.slides.html` and its spec.
- `grep -n "STORE_KEY\|Downloads\|Save draft\|open command" skills/cross-survey/SKILL.md skills/cross-survey/playbooks/*.md` finds nothing.
- Every playbook reference to `SKILL.md` step 3 names an item that exists and says what the reference needs.

## Current Delta
- `SKILL.md` step 3 items 1–6 and the closing "Once those two tools exist" line; `generate.md` step 5; `change.md` steps 1 and 5; `add-question.md` steps 1, 6 and 7; `combine.md` steps 1, 6 and 7; `save.md` steps 1, 4 and 5's "new copy".

## How
- Step 3 becomes: one file per survey, `survey/<yyyy-mm-dd>-<name>.html`, made with `new-survey <name>` and then filled in only inside the `SURVEY CONTENT` block; find a survey with `edit-survey`'s matching (ask when several fit); a new copy is a copy of the file at `new-survey`'s next free name; read the file as it stands before any change (it holds the user's typing); open it with `edit-survey <path>` every time a job ends with a survey to look at, passing on the printed link when no browser opened.
- Playbooks: change only the words that point to removed items or set `STORE_KEY`; keep numbering where possible.
- The examples saying "Saved as a new copy, login-2" use the new names.

### How out of scope
- Changes to `/cross-map`'s Survey tickets.

## Context
- [map] Plan: The cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/160

## Other Specs
- none
