# Sub-plan: The A/B/C buttons

**plan-id:** 19  ·  **task-id:** 19.2  ·  **Date:** 2026-12-07  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
One ready-made page that shows the versions of a "How should it look?" prototype one at a time, with a button for each, and says what is fake.

## Why
- **Why the user wants this:** A prototype proves the how with real code, and flipping between versions is how the user compares looks.
- **Why this result:** Someone who doesn't read code can judge the versions by clicking and watching.
- **Why this approach:** It is made and tested once, so it works the same in every prototype.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- What is inside each version, and deciding how many there are (19.3).
- "Which way should it work?" prototypes, which use one browser tab per version.

## Permissions
- No existing file may be deleted.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/cross-prototype/templates/switcher.html` is a template that an agent copies and fills in with 1 to 5 versions, their names and what is fake. Opened in a browser, it behaves like the demo.

### Final Verification
- `plan/plan-19/task-2-demos/01-flipping-between-versions.html` (+ `.spec.md`): a calendar in up to 5 versions, with a broken version, a version that changes while the page is open, and a single version. Playbook: `interactive-prototype`.
- `plan/plan-19/demos/01-prototype-session.html`: the same buttons inside a whole session.



## Current Delta
- There is no such template. `skills/cross-plan/templates/decision-tree-demo.html` is the closest example: a tested page in which an agent fills in only one marked part.



## How 
- One HTML file with everything inside it, opened from disk, with no server and nothing to install.
- The agent fills in only the marked parts. The rest of the page is never edited.

### How out of scope
- None.



## Context
- None.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
