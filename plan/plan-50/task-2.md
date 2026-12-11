# Sub-plan: /cross-survey listed as a door

**plan-id:** 50  ·  **task-id:** 50.2  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** 50.1

**After this you can:** see `/cross-survey` in `rules/cross-doors.md` as a door that is never offered, and in the README, the skill catalogue, "picking a skill" and the architecture page. The doors test passes again.


## Goal
List `/cross-survey` as a door that is never offered, in the doors rules and in the four docs pages that list every door.

## Why
- **Why the user wants this:** only the user, or a map ticket, opens it: "It's more a tool for the user than anything else."
- **Why this result:** without the docs, they say the door doesn't exist.
- **Why this approach:** the rules file is the one list of doors, and the docs follow it.


## Out of scope
- `skills/cross-survey/` (Task 50.1), `/cross-map` and `GLOSSARY.md` (Task 50.3).
- Any change to a test.

## Permissions
- none beyond the plan's



## Final State
`rules/cross-doors.md` and the four docs pages list `/cross-survey`, each saying it is never offered.

### Final Verification
- `plan/plan-50/task-2-demos/01-door-line.spec.md` (spec), with slide 11 of `plan/plan-50/demos/01-a-day-with-cross-survey.slides.html`.
- `rules/cross-doors.md` "The doors" has a `/cross-survey` row; "Offers" has a rule that it is never offered, only the user or a `Survey:` ticket opens it, and no other skill creates a survey.
- `README.md` (doors table and folder tree), `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/architecture.md` each list `/cross-survey`, saying it is never offered.
- **Non-negotiable:** nothing offers `/cross-survey`. **Verify by:** the user's own use.
- No Checks or skill runs: the user's call.



## Current Delta
- `rules/cross-doors.md` has no `/cross-survey`. `test/test_doors.py` fails because `skills/cross-survey` is in no list.
- The four docs pages list every door but `/cross-survey`.



## How 
- Change only the lines that list doors, and add the rule as one bullet under "Offers". Leave every other line as it is.
- The uncommitted light-offer line already in `rules/cross-doors.md` stays as it is.

### How out of scope
- Rewording other doors' lines.



## Context
- [map] Map: cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/156
