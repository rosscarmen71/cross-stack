# Sub-plan: The overview pages

**plan-id:** 48  ·  **task-id:** 48.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 48.2


## Goal
The overview pages describe the finished stack: the picking page opens with three ways in and a redrawn diagram with every door; the README's Overview, Repo Layout, Who does what, Status, docs tree and decision-record list are whole and current; `docs/README.md`, `docs/architecture.md` and `docs/workflow.md`'s opening match; the out-of-date diagrams no plan redraws are redrawn; and fresh readers pick the right door for all 12 test requests.

## Why
- **Why the user wants this:** ticket 34: "For any request, the user or someone new to the stack can tell which one door to type." Ticket 55: "The last plan does only the overview and what is left."
- **Why this result:** today the overview starts with "two commands" and leaves out `/cross-mode` and `/cross-critique`, so a new reader is sent to the wrong door.
- **Why this approach:** the reader test checks the outcome the user asked for, not only the words; the path and grep rules keep the pages from drifting after later plans.

## Out of scope
- Other plans' own rows and lines, and the diagrams they redraw, apart from the rules below.
- The walk-through's example (the week view), which stays.
- Detail pages beyond the stale lines the plan's `Current Delta` lists.

## Permissions
- The plan's Permissions. The reader test runs only in plan 37's sealed test home.


## Final State
`docs/picking-a-skill.md` reads as demo 02; `pick-a-skill.svg` has demo 01's tree; the README, `docs/README.md`, `docs/architecture.md` and `docs/workflow.md` pass the guide Check and the greps; every SVG is what `build.py` draws; the reader test passes for both models.

### Final Verification
- `plan/plan-48/task-3-demos/01-the-overview-pages.spec.md`: rules 1 to 8 and the examples. Made with the spec playbook.
- `plan/plan-48/demos/01-which-door-to-type.spec.md`, every behavior, rules 1 (the diagram half), 4 and 5, and its Examples as the reader test.
- `plan/plan-48/demos/02-the-picking-page.spec.md` behaviors 1 and 2, rules 1, 5 and 8.
- Done-when 1 (path and docs-index rules), 2 and 3 of the plan; the reader test; Must-haves 2, 4 and 5.


## Current Delta
- The plan's `Current Delta` items on the picking page's opening and lock sentence, `pick-a-skill.svg`, `calls.svg`, the README, `docs/README.md`, `docs/architecture.md`, `docs/workflow.md`, and the diagrams `overview`, `requirement`, `plan-steps`, `plan-status` and `task-life-cycle`.


## How 
- Find every stale line by its words first; fix what is in scope and name it in the Task PR.
- Diagrams change only through `docs/images/build.py`, then every SVG is built again.
- The reader test: two fresh readers (Sonnet and Haiku) through plan 37's `skill-runs` sealed test home, with only the three guide pages, one request at a time; a wrong answer is fixed in the guides and the whole test runs again.
- Must-have 5 of the plan.

### How out of scope
- New guide pages.



## Context
- [map] Plan: /cross-mode: long jobs: https://github.com/rosscarmen71/cross-stack/issues/97
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [auto-yes] 🟡 The picking page opens with three ways in.
- [auto-yes] Reader test: two models, 12 requests, all right.



## Other Specs
- `plan/plan-48/task-3-demos/01-the-overview-pages.spec.md`
- `plan/plan-48/demos/01-which-door-to-type.spec.md`
- `plan/plan-48/demos/02-the-picking-page.spec.md`
