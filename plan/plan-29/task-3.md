# Sub-plan: /cross-design's side

**plan-id:** 29  ·  **task-id:** 29.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 29.1


## Goal
Teach `/cross-design` to start from a critique ticket the user brings, to link to an open or closed one about the same code, and to add one comment to the ticket when a design is agreed.

## Why
- **Why the user wants this:** the user wants bulletproof code, and one skill that rips it to shreds trying to break it. They really like how pstack finds, proves and writes up bugs, and want problems written up its way. Finding is kept apart from fixing: the user chooses which problems get fixed, by closing the tickets they don't want.
- **Why this result:** `/cross-critique` and `/cross-design` must never say opposite things about the same unchanged code, and the user should not be asked again about what they already closed. A comment on the ticket keeps the agreed design next to the problem.
- **Why this approach:** the changes go into `/cross-design`'s own files, with one exception to its rule that nothing in the project changes: without GitHub, it may add the comment to the ticket's file in `critique/`.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Everything outside `skills/cross-design/SKILL.md` and `skills/cross-design/playbooks/exists.md`.
- The rest of a `/cross-design` session, which plan 25 owns.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`/cross-design` starts from a critique ticket, links to an open or closed one, and comments once on the ticket when a design is agreed.

### Final Verification
- `plan/plan-29/task-3-demos/01-design-side.slides.html` (+ `.spec.md`). The four cases and what changes in `/cross-design`. Made with the slides playbook.
- Global demo `03-the-design-handoff` matches what happens.
- Live runs 6 and 7 pass both judges.
- Plan 25's live runs still pass: nothing else in `/cross-design` changed.



## Current Delta
- After plan 25, `/cross-design` has no step for a critique ticket, and its rule that nothing in the project changes has no room for a comment in `critique/`.



## How 
- Opened with a critique ticket: says it starts from it, reads the ticket and only the code it names, and does not search the whole project again.
- Asked about code an open critique ticket covers: links to it and starts from it.
- Asked about unchanged code a closed ticket covers: says the user closed it and when, gives the same verdict, and asks whether to go on.
- Code changed since the ticket: looks again and says what changed.
- On agreement in a session that started from a ticket: one comment with the picture and one line. Without GitHub, in the ticket's file in `critique/`.

### How out of scope
- `skills/cross-design/playbooks/when-an-agent-asks.md`, which plan 25 owns.



## Context
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [order] Built once plans 23, 24 and 25 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.
