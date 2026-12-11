# Sub-plan: An editor that saves into its file

**plan-id:** 49  ·  **task-id:** 49.1  ·  **Date:** 2026-12-11  ·  **Status:** done
**depends-on:** none
**After this you can:** open a survey through the survey server and see every keystroke land in the file; open it from disk and see the warning.
**Worth attacking:** how a survey saves itself is what the edit tool and the read tool build on, and surveys carry their own copy of the editor, so a wrong shape lives on in every survey made.

## Goal
Change `skills/cross-survey/templates/survey.html` so that it is the blank survey and saves into its own file when opened through a new survey server, `skills/cross-survey/tools/serve-survey.py`, and warns when opened from disk.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." The user wants to start, edit and read surveys themselves, with no need for Claude.
- **Why this result:** the user took the recommended answer each time: no Save button, edits saved as you type (Q5 A, Q9 A), a warning on a double-clicked file (Q10 A).
- **Why this approach:** the template is the edit mode (from the initial request); one server for every survey, so the edit tool only has to open a URL (your standing yes).

## Out of scope
- The `new-survey` command, the README and docs (Task 49.2).
- Opening a saved survey for editing, and the read mode (their own plans).
- `skills/cross-survey/SKILL.md` and its playbooks (plan 50).

## Permissions
- none beyond the plan's

## Final State
The template opens as a blank survey with grey hints and no examples. Served by `serve-survey.py`, every edit is written into the survey's own file at once; opened from disk, it shows "Changes here aren't saved. To edit it, open it with the edit tool." and keeps nothing.

### Final Verification
- `plan/plan-49/task-1-demos/01-saving-editor.spec.md` (spec): the behaviors of this Task, pointing to the matching steps of `plan/plan-49/demos/01-new-blank-survey.html`.
- The plan's final verification items about the pages, grey hints, ready-made wording, no examples, saving as you type, no draft buttons, no older text, no hints in the email, the warning, one `.html` file, and the server non-negotiables.
- **Non-negotiables:** the server answers only on 127.0.0.1, refuses a save without its token, writes nothing but `*.html` files directly in a `survey/` folder, and never leaves a half-written file. **Verify by:** the user's own use.

## Current Delta
- The template is untracked in the user's folder and not on `main`; copy it byte for byte from `/Users/carmenross/Desktop/Cross_Skills/skills/cross-survey/templates/survey.html` first, as its own commit, then change it.
- It saves to `localStorage` under `STORE_KEY`, has "Save draft to file" and "Load draft from file", holds `<…>` text as content, and ships `FIGURES.example` and `OPTIONS.q1`.
- No survey server exists.

## How
- The template's `SURVEY CONTENT` block: empty strings where it had `<…>` text; ready-made wording kept; `FIGURES={}` and `OPTIONS={}`; no `STORE_KEY`. Update the comment at the top to match (how saving works now; no `STORE_KEY`).
- One hints table in the layout part, keyed by field, with the template's `<…>` words without brackets; an empty field shows its hint as a placeholder. Hints never reach Preview email or Copy email text.
- Remove both draft buttons and the `localStorage` store. On load, the page asks the server that served it, with the token from its URL, whether it may save; yes → every edit sends the survey content to the server, and the bar shows "Saved ✓"; no answer → the yellow warning on top, and nothing is kept.
- `serve-survey.py`: Python 3 standard library only, `127.0.0.1`, a fixed default port with a fallback when taken, a new secret token on each start, serves a survey given by absolute path, and on save replaces only the `const SURVEY=…;` statement of that file, writing a temporary file beside it and renaming it over the old one. It refuses any path that is not an `.html` file directly inside a folder named `survey`.
- It can be run by hand: `python3 skills/cross-survey/tools/serve-survey.py <path to a survey>` opens that survey in the browser, ready to edit.

### How out of scope
- Starting the server from `new-survey` (Task 49.2).

## Context
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157
- [order] Plan 50's branch has an unchanged copy of the template; it takes this changed one when it takes in `main`.

## Other Specs
- none
