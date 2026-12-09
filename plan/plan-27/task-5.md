# Sub-plan: Guides and words

**plan-id:** 27  ·  **task-id:** 27.5  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 27.4


## Goal
Bring the guides, the glossary and the ADRs in line with six kinds of research and the two new skills, changing only their research lines.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** for any request, the user or someone new to the stack can tell which research skill to type.
- **Why this approach:** each plan updates its own part of the guides, and the last plan does only the overview and what is left.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The overview of the whole stack, and the pick-a-skill diagram. They belong to Plan: Guides and clean-up.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Every guide that talks about research names six kinds and the two small skills. The glossary matches. ADRs 0016 and 0037 say where their decisions now live.

### Final Verification
- `plan/plan-27/task-5-demos/01-guides-and-words.slides.html` (+ `.spec.md`): every changed guide line, today next to after. Made with the slides playbook.
- No file outside `plan/` and `test/fixtures/` says research has seven kinds, or names the three deleted playbooks.
- `test/plan_1/test_task_3_docs.py`, `test_task_4_diagrams.py` and `test/plan_2/test_task_5_docs.py` pass, with only the README row's expected wording changed.

## Current Delta
- `README.md` line 30, `docs/skill-catalogue.md` line 12, `docs/picking-a-skill.md` line 22 and `docs/architecture.md` describe today's research ("standards, best practices, options, examples", "Output Types").
- `GLOSSARY.md`: "Output Type" lists seven kinds, and "Kind" still exists.
- ADR 0016 says the camp-hunter's rule lives "with the other shared research rules", and ADR 0037 does not name where `find-best-practice` lives.

## How 
- Change only the research lines named in the demo.
- In ADRs, add one line under the status, as earlier plans did, and change nothing else.

### How out of scope
- Any guide line not about research.

## Context
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [order] Each plan updates its own part of the guides. The last plan does only the overview and what is left.

## Other Specs
- `plan/plan-27/task-5-demos/01-guides-and-words.spec.md`
