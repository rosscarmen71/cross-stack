# Sub-plan: The `new-survey` command

**plan-id:** 49  ·  **task-id:** 49.2  ·  **Date:** 2026-12-11  ·  **Status:** done
**depends-on:** 49.1
**After this you can:** type `new-survey login` and get a blank survey, open and saving, as demos 01 and 02 show.

## Goal
Add `tools/new-survey`, which makes `survey/<yyyy-mm-dd>-<name>.html` from the template and opens it through the survey server, and document it in the README and `docs/new-survey.md`.

## Why
- **Why the user wants this:** "there should also be a tool for that you call to create a new blank survey. That should work without needing claude or anything."
- **Why this result:** the user took the recommended answer each time (Q2, Q3, Q7, Q8, Q11–Q15).
- **Why this approach:** like `show-plan`, a Python script run through an alias (your standing yes).

## Out of scope
- The editor and the server themselves (Task 49.1).
- Opening a saved survey (its own plan).

## Permissions
- none beyond the plan's

## Final State
`new-survey <name>` works as demo 02's ten paths say, on macOS, Linux and Windows, and the README and `docs/new-survey.md` show how to set it up and use it.

### Final Verification
- `plan/plan-49/task-2-demos/01-new-survey-command.spec.md` (spec): pointing to every path of `plan/plan-49/demos/02-what-new-survey-does.html` and the terminal side of `plan/plan-49/demos/01-new-blank-survey.html`.
- Every behavior, rule and example in `plan/plan-49/demos/02-what-new-survey-does.spec.md`.
- The tab opens within 3 seconds of Enter on a normal laptop.
- **Non-negotiables:** never writes over a file; no half-made file after an error or Ctrl-C; standard library only. **Verify by:** the user's own use.

## Current Delta
- No `tools/new-survey`; the README's tools tree and "Commands you run in your own terminal" have no entry; no `docs/new-survey.md`; `docs/README.md` lists the guides.

## How
- Find the project's top folder with `git rev-parse --show-toplevel`; none (or no `git`) → the current folder, and print "You are not in a project, so it went in survey/ in this folder."
- The name: lower case, every run of other characters becomes one `-`, dashes trimmed at both ends; empty after that → nothing made, with a message and an example. No name given → ask "Name for the survey:"; an empty answer → "No name given. Nothing was made."
- Make `survey/` if missing; pick `<date>-<name>.html`, then `-2`, `-3` …; create it so that an existing file can never be replaced (open with exclusive create), copying the template byte for byte; on any error or Ctrl-C remove the half-made file.
- Start `serve-survey.py` if it is not running, then open the survey's URL with `webbrowser`; if that fails, print the path and "Open it with: python3 <repo>/skills/cross-survey/tools/serve-survey.py <path>".
- README: a line in the tools tree and a `new-survey` section with the alias for zsh, bash and Windows PowerShell; `docs/new-survey.md`: a short guide with the login example; a line for it in `docs/README.md`.

### How out of scope
- Any change to the editor or the server.

## Context
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157

## Other Specs
- none
