# Sub-plan: find-best-practice

**plan-id:** 27  ·  **task-id:** 27.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 27.1


## Goal
Add the `find-best-practice` skill: one kind of research for best and standard practice, with camps, how common each is, how good its reasons are, which one it would follow, official rules apart, and comments on the user's plan. It can be typed on its own, and `/cross-research` uses its method.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** best and standard practice were wanted for the same reasons and came out nearly the same, so they are one report. Being common is not a good enough reason to do something, so it says what it would follow and why, and the user decides.
- **Why this approach:** its method and layout live in its own folder, and the same files serve both a typed run and a piece of `/cross-research`, so both are equally thorough.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- `/cross-research` listing this skill's files in its brief, and removing the old playbooks (Task 27.4).
- The guides and glossary (Task 27.5).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/find-best-practice/` holds `SKILL.md`, `method.md` and `template.md`. The skill is a locked door, listed in `rules/cross-doors.md` when that file exists, and behaves as demo 1's find-best-practice tab and demo 3's slides 1 to 5 show.

### Final Verification
- `plan/plan-27/task-2-demos/01-find-best-practice.slides.html` (+ `.spec.md`): the new files, what happens when it is typed, how it searches and sorts, and what done looks like. Made with the slides playbook.
- `plan/plan-27/demos/01-pretend-chats.html`: every scene in the find-best-practice tab can be pointed to in the new text.
- `plan/plan-27/demos/03-two-reports.slides.html`, slides 1 to 5: the layout and the method produce every part shown.
- `plan/plan-27/demos/02-where-your-words-go.html`, paths 4 to 6, hold against `SKILL.md`.
- Must-have 5: no rule of `source-rules.md` is copied here.
- If plan 21's test `test/test_doors.py` exists, it passes. If plan 23's test that every skill carries its line exists, it passes.

## Current Delta
- `skills/find-best-practice/` does not exist.
- The nearest today are `playbooks/conjure-best-practices.md` (3 to 7 practices, who, why, trade-off, "common vs. contested", no camps and no pick) and `conjure-standards.md`. Their search order (named projects' docs, engineering blogs and talks first, forums only to confirm) carries over into `method.md`.

## How 
- `SKILL.md` follows the steps on slide 2, in the shape of the other locked doors. It starts `cross-research-chef` with the same five-item brief as `/cross-research` (ADR 0008): the request, the context, one part of kind `best-practice` with its Research Scope, the save decision, and the absolute paths of `method.md`, `template.md`, `source-rules.md` and the scope file.
- `method.md` follows slide 3. It is written for the researcher sub-agent, as the conjure playbooks are, and its step that starts research names `principle-use-helpers-on-purpose`.
- `template.md` gives the section order and the shape of each part, matching demo 3, and points to the camp block in `source-rules.md` instead of copying it.
- Add the door row to `rules/cross-doors.md`, only if that file exists. If plan 21 is built later, its own Task lists this skill, as plan 21's out of scope says.

### How out of scope
- Finding the one best guide for a tool. That belongs to Map: Research that finds the gold-standard guide.

## Context
- [map] Are best and standard practice one thing?: https://github.com/rosscarmen71/cross-stack/issues/52
- [map] How do the small research skills work on their own?: https://github.com/rosscarmen71/cross-stack/issues/56
- [map] What does a research report with camps look like?: https://github.com/rosscarmen71/cross-stack/issues/53
- [voice] The user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices.

## Other Specs
- `plan/plan-27/task-2-demos/01-find-best-practice.spec.md`
