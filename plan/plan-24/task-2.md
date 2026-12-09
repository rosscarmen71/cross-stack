# Sub-plan: The pointers

**plan-id:** 24  ·  **task-id:** 24.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 24.1


## Goal
Name the three rules at the steps of `/cross-plan`, `grill-how`, `/cross-verification` and `/cross-research` that already agree with them, and add the guide entry for rule 1.

## Why
- **Why the user wants this:** honest checking is the user's first reason for using agents at all, ahead of better work, speed and usage. Big jobs lost quality when one agent did them alone, and the user wants helpers used "to their maximum reasonable capacity", never just because they can be. Deep modules are "the architecture to keep a codebase in for good", and the user plans and designs so much up front so that a run can then mostly work by itself.
- **Why this result:** a skill points to a rule only where its step already agrees, so no skill gets two clashing orders while later plans are unbuilt.
- **Why this approach:** additions only. A rule is named on the step's `Principles:` line where it has one, or in brackets at the end of its sentence, as the skills already do.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The rule files themselves (Task 24.1).
- Every step not named below, and everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The skills name the rules at exactly the steps in the demo, and nothing else in them changes. `docs/principles.md` has a full entry for rule 1.

### Final Verification
- `plan/plan-24/task-2-demos/01-the-pointers.slides.html` (+ `.spec.md`). Every added line, today next to after, and what does not change. Made with the slides playbook.
- `plan/plan-24/demos/02-today-and-after.html`: /cross-plan, grill-how, /cross-verification and /cross-research behave as its "After plan 24" chats show, and /cross-execute as its last scene shows.
- Every line of each changed skill file is still there, in the same order. (Must-have 2)
- Only the files in this Task's file scope change. (Must-have 3)
- A fresh agent reads each pointed step next to its rule and finds no clash. (Must-have 4)
- `test/plan_2/test_task_5_docs.py` passes: `docs/principles.md` has an entry, with the six parts in order, and an index row, for every principle `/cross-plan` applies.
- `test/plan_2/test_plan_level.py` and `test/plan_2/test_task_4_cross_plan.py` pass: grill-how gains only a `Principles:` line, and each `/cross-plan` step still has exactly one `Principles:` line.

## Current Delta
- `skills/cross-plan/SKILL.md`: the `Principles:` lines of steps 3, 3.1, 4, 4.1 and 4.4, and the `## Principles` list, do not name rule 1.
- `skills/grill-how/SKILL.md` has no `Principles:` line.
- `skills/cross-verification/SKILL.md`: step 5 item 2, step 4 item 3, and the `## Principles` list name neither rule.
- `skills/cross-research/playbooks/scope-broad.md` and `scope-narrow.md`: steps 4 and 6 name no principle.
- `docs/principles.md` has no entry for rule 1.

## How 
- The exact lines are those in green in the Task's demo. Lines marked "..." stay as they are.
- grill-how's line, at the top after the frontmatter: `` **Principles:** `principle-shaping-or-settled-work`, for questions about how pieces are arranged: read it in full and print `📖 Applying principle-shaping-or-settled-work` before the first such question. ``
- The `docs/principles.md` entry follows the six parts of the other entries, with the diagram from the rule, a bad example (three ways in no order) and a good one (the tidiest way first, recommended), taken from demo 02.
- `test/plan_1/test_plan_level.py` (`test_guard_cross_plan_and_the_grill_skills_unchanged`) is updated so it allows this Task's lines.

### How out of scope
- Any change to a step's wording beyond adding the rule's name or the one sentence shown.

## Context
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [order] Plan 24 is built once plan 22 (The pstack skills) is in main.
