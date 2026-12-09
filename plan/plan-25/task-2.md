# Sub-plan: Is this a mess?

**plan-id:** 25  ·  **task-id:** 25.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 25.1


## Goal
Write `playbooks/exists.md`: asked about what exists, it looks where things keep changing and opens the page with at most 5 improvements, most important first, or "nothing is wrong".

## Why
- **Why the user wants this:** deep modules are "the architecture to keep a codebase in for good", and the user wants "a big emphasis on systems and architecture", not bolted on. "If an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill." It keeps nothing: "I don't know that I even wanna save any output from cross design that's not really what it's supposed to do."
- **Why this result:** it looks mostly where the project keeps changing, because tidying pays off there. "Nothing is wrong" is a real answer, because inventing problems is a failure.
- **Why this approach:** adapted from Matt Pocock's audit, without its glossary and decision record offers, which would break "keeps nothing".

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Everything outside `skills/cross-design/playbooks/exists.md`.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`/cross-design is this repo a mess?` looks at the whole project, most at what changes most, and opens the page from demo 02. Talking an improvement through ends like a session for something new.

### Final Verification
- `plan/plan-25/task-2-demos/01-exists-playbook.slides.html` (+ `.spec.md`). The steps, and what it drops from Matt's audit. Made with the slides playbook.
- `plan/plan-25/demos/02-is-this-a-mess-page.html` and tab 2 of `plan/plan-25/demos/01-sessions.html` match what happens.
- NN1, NN2, NN4 and NN7 hold.
- Live run 1 (this repo) and live run 5 (a tiny tidy project) pass both judges.



## Current Delta
- `skills/cross-design/SKILL.md` (Task 25.1) links to `playbooks/exists.md`, which doesn't exist yet.
- The nearest thing is `skills/third-party/matt_pocock/improve-codebase-architecture/`, which offers glossary words and decision records.



## How 
- A named part: only that part. No part named: the whole project, weighted by how often git history shows each part changing.
- A fresh agent walks the code.
- The page uses `templates/page.html` from Task 25.1: where it looked, the big picture, at most 5 cards with now, after and a story.
- After the user picks one, it goes on as `playbooks/new.md` does.

### How out of scope
- Steps in `/cross-plan`, `/cross-execute`, `/cross-critique` or `/cross-mode` that ask `/cross-design`: their own plans add them.
- Any change to `skills/architect/` or `skills/third-party/matt_pocock/improve-codebase-architecture/` (NN7).



## Context
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [order] Built once plans 22, 23 and 24 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
