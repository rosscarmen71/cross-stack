# Sub-plan: The door and sessions with you

**plan-id:** 25  ·  **task-id:** 25.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
Make `/cross-design` a door, with a short `SKILL.md` that routes every request, the two playbooks for sessions with the user (something new, one question), the wrong-door answer, the page that updates itself, and its rows in the door list and the guides.

## Why
- **Why the user wants this:** deep modules are "the architecture to keep a codebase in for good", and the user wants "a big emphasis on systems and architecture", not bolted on. "If an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill." It keeps nothing: "I don't know that I even wanna save any output from cross design that's not really what it's supposed to do."
- **Why this result:** every session with the user ends on a picture plus a story, because one of its failures is a design approved without being understood. It pushes back once and never more, because the user decides.
- **Why this approach:** `SKILL.md` holds the routing for all four kinds, so Tasks 25.2 and 25.3 each only add a playbook and can run side by side.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Asking about what exists (Task 25.2) and agents asking (Task 25.3).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Typing `/cross-design` opens the door. Something new and one question each run a full session on one self-updating page in the temp folder, ending on the agreed picture plus a story and an offer of `/cross-plan`. A request that isn't a design question gets the wrong-door answer. The door list and the guides list it.

### Final Verification
- `plan/plan-25/task-1-demos/01-door-and-sessions.slides.html` (+ `.spec.md`). What `SKILL.md` holds, a session with the user step by step, the page, and the lines added elsewhere. Made with the slides playbook.
- `plan/plan-25/demos/01-sessions.html`: tabs 1 (something new), 3 (one question) and 6 (not a design question) match what happens.
- `skills/cross-design/SKILL.md` links to `playbooks/new.md`, `playbooks/exists.md`, `playbooks/one-question.md` and `playbooks/when-an-agent-asks.md`.
- NN3, NN5, NN6, NN8 and NN9 hold.
- Live run 2 (something new, scripted user keeps the less organized pick) and live run 4 (not a design question) pass both judges.
- `SKILL.md` reads `principle-work-like-a-professional` at its start, and plan 23's test passes for it. Its steps name `principle-shaping-or-settled-work`.
- `docs/skill-catalogue.md` has a row for `/cross-design` in "The cross skills", and `docs/picking-a-skill.md` has one in "The skills you call yourself".



## Current Delta
- `skills/cross-design/` doesn't exist.
- `rules/cross-doors.md` (plan 21) has no row for it.
- `docs/skill-catalogue.md` and `docs/picking-a-skill.md` have no row.



## How 
- `skills/cross-design/SKILL.md` stays short: the door, its non-negotiables, its principles in order, the wrong-door answer, routing to the four playbooks, and how every session with the user ends.
- `playbooks/new.md` and `playbooks/one-question.md` read `skills/architect/SKILL.md` and follow only grounding and sketching, always stopping for the user's yes. Sketch files go in the temp folder.
- Several designers as `architect` does, unless the question is really small.
- When a design depends on a tool, a quick look at the maker's own guide, named beside the recommendation. Never `/cross-research`.
- `templates/page.html`: one page per session in the system's temp folder, reloading itself every 2 seconds, opened once. The code-level sketch sits folded under the agreed picture, "for the plan".
- Door: `disable-model-invocation: true`, no "Use when" in the description, a row in `rules/cross-doors.md` if it exists.

### How out of scope
- Steps in `/cross-plan`, `/cross-execute`, `/cross-critique` or `/cross-mode` that ask `/cross-design`: their own plans add them.
- Any change to `skills/architect/` or `skills/third-party/matt_pocock/improve-codebase-architecture/` (NN7).



## Context
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [order] Built once plans 22, 23 and 24 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- Description (default, changeable at review): "Help decide any system or architecture question that other parts depend on: something new, something that exists, or one decision. Changes no code and keeps nothing."
- Door row one job (default): "Help decide any system or architecture question that other parts depend on."
- `docs/picking-a-skill.md` row: `/cross-design` · You have a system or architecture question · Designs to choose from, or help with one decision, ending on a design you agree on.
