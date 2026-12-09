# Sub-plan: Critiquing a skill

**plan-id:** 29  ·  **task-id:** 29.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 29.1


## Goal
Write `skills/cross-critique/playbooks/skill.md`: a skill is attacked with difficult requests, each testing one of its own promises, played by a fresh agent acting as the user, and its ❌ ticket shows what it did beside what it should have done.

## Why
- **Why the user wants this:** the user wants bulletproof code, and one skill that rips it to shreds trying to break it. They really like how pstack finds, proves and writes up bugs, and want problems written up its way. Finding is kept apart from fixing: the user chooses which problems get fixed, by closing the tickets they don't want.
- **Why this result:** a skill can only be shown to break by really running it, and its own promises are the fairest measure of what it should have done.
- **Why this approach:** one playbook that `SKILL.md` opens only when the target is a skill.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Everything outside `skills/cross-critique/playbooks/skill.md`.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Pointed at a skill, `/cross-critique` really runs it on difficult requests in the throwaway copy and reports breaks, hunches and organization problems the same way as for code.

### Final Verification
- `plan/plan-29/task-2-demos/01-critiquing-a-skill.slides.html` (+ `.spec.md`). How the difficult requests are made and judged. Made with the slides playbook.
- Global demo `04-critiquing-a-skill` matches what happens.
- Must-haves NN1, NN2 and NN3 hold for skills.
- Live run 4 (a small sample skill with one broken promise) passes both judges.



## Current Delta
- `skills/cross-critique/SKILL.md` (Task 29.1) points to `playbooks/skill.md`, which doesn't exist yet.



## How 
- Each difficult request tests one promise in the skill's own text, and names it.
- A fresh agent plays the user, in the throwaway copy. Nothing the skill does reaches the project.
- A break is repeated by a second fresh agent. A sometimes-break gets more runs, as for code.
- The ❌ ticket's Proof has the request, how the pretend user answered, and what it did beside what it should have done.
- A skill that needs connectors or accounts the copy doesn't have goes under "couldn't check".

### How out of scope
- Anything in `SKILL.md`, `code.md` or `tickets.md` (Task 29.1).



## Context
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [order] Built once plans 23, 24 and 25 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.
