# Sub-plan: Survey tickets on maps

**plan-id:** 50  ·  **task-id:** 50.3  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** 50.1

**After this you can:** ask cross-map for a `Survey:` ticket. It is never charted for you, nothing waits for it, it is skipped unless you name it, and the map can finish with it open. The glossary's "Ticket" includes survey.


## Goal
Give `/cross-map` a sixth ticket type, `Survey: `, that only the user adds, that opens `/cross-survey`, and that nothing ever waits for.

## Why
- **Why the user wants this:** a survey can be "a component in a map or like a ticket".
- **Why this result:** surveys are "purely a tool for the user"; "no agent should ever make anything dependent on a survey ticket".
- **Why this approach:** a ticket type of its own shows on the map, like research and prototype tickets.


## Out of scope
- `skills/cross-survey/` (Task 50.1), `rules/cross-doors.md` and the docs (Task 50.2).
- Any change to how grill, prototype, research, plan and errand tickets work.

## Permissions
- none beyond the plan's



## Final State
`/cross-map` knows `Survey:` tickets with the label `cross-map:survey` and a `playbooks/survey.md`. `GLOSSARY.md` "Ticket" includes survey.

### Final Verification
- `plan/plan-50/task-3-demos/01-survey-ticket.spec.md` (spec), with slide 10 of `plan/plan-50/demos/01-a-day-with-cross-survey.slides.html`.
- A `Survey:` ticket is made only when the user asks for one; charting never makes one.
- No step adds a "waits for" to or from a `Survey:` ticket.
- `/cross-map <map>` with no ticket named skips `Survey:` tickets; it works one only when the user names it, by opening `/cross-survey`'s `SKILL.md`. The ticket closes once its survey is saved.
- A map finishes with `Survey:` tickets open, and its summary lists them as still open.
- `GLOSSARY.md` "Ticket" reads, word for word, as in the plan's New Words And Decisions.
- **Non-negotiables:** nothing waits for a `Survey:` ticket; the other 5 ticket types work as today. **Verify by:** the user's own use.
- No Checks or skill runs: the user's call.



## Current Delta
- `skills/cross-map/SKILL.md` "Ticket Types", the naming rule and the steps know 5 types.
- `skills/cross-map/trackers/github.md` lists 5 type labels and "create each of the six labels"; `trackers/local.md` has `**Type:** <grill | prototype | research | plan | errand>`.
- There is no `skills/cross-map/playbooks/survey.md`.
- `GLOSSARY.md` "Ticket" lists five types.



## How 
- Add only the lines a survey type needs; edit only the lines that list types or labels ("six labels" becomes "seven labels"). Leave every other line as it is.
- `playbooks/survey.md` follows the shape of the other playbooks: When To Use (only when the user names the ticket), Steps (read the ticket, open `../../cross-survey/SKILL.md` and follow it, giving it the ticket's question and any decision it names), Leaves Behind (the survey's file path as the answer; the ticket closes once the survey is saved), Never (add a "waits for" to or from it; make one unasked).
- The Survey ticket is HITL.

### How out of scope
- Rewording the other ticket types.



## Context
- [map] Map: cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/156
- [map] Surveys are "purely a tool for the user". No agent ever makes a ticket wait for a Survey ticket; only the user may, by hand on GitHub.
