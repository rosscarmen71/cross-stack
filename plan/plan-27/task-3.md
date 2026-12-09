# Sub-plan: research-options

**plan-id:** 27  ·  **task-id:** 27.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 27.2


## Goal
Add the `research-options` skill: it finds the 2 to 4 strongest, really different ways to do one thing, says what it left out and why, and picks one for the user's case. It can be typed on its own, and `/cross-research` uses its method.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** the user worried that a plain comparison would not be useful, and wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, so each way comes with who uses it and the best thing to read, and the list ends with a pick.
- **Why this approach:** the same as Task 27.2. It waits for 27.2 because both add a row to `rules/cross-doors.md`, and its method reuses `find-best-practice`'s method when best practice could change the pick.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- `/cross-research` listing this skill's files, and removing `conjure-options.md` (Task 27.4).
- The guides and glossary (Task 27.5).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/research-options/` holds `SKILL.md`, `method.md` and `template.md`. The skill is a locked door, listed in `rules/cross-doors.md` when that file exists, and behaves as demo 1's research-options tab and demo 3's slide 6 show.

### Final Verification
- `plan/plan-27/task-3-demos/01-research-options.slides.html` (+ `.spec.md`): the new files, what happens when it is typed, how it finds, leaves out and picks, and what done looks like. Made with the slides playbook.
- `plan/plan-27/demos/01-pretend-chats.html`: every scene in the research-options tab can be pointed to in the new text.
- `plan/plan-27/demos/03-two-reports.slides.html`, slide 6: the layout and the method produce every part shown.
- `plan/plan-27/demos/02-where-your-words-go.html`, paths 7 to 9, hold against `SKILL.md`.
- Must-have 5: no rule of `source-rules.md` is copied here.
- If plan 21's and plan 23's tests exist, they pass.

## Current Delta
- `skills/research-options/` does not exist.
- The nearest today is `playbooks/conjure-options.md`: criteria from the decision, official docs before practitioner comparisons, 1 to 5 options in a criteria table, one recommendation. Its first three steps carry over into `method.md`. The table, and keeping any option that passes the hard needs, do not.

## How 
- `SKILL.md` mirrors `find-best-practice/SKILL.md`, with the offers on slide 2.
- `method.md` follows slide 3, written for the researcher sub-agent. Its step that starts research names `principle-use-helpers-on-purpose`.
- When best practice could change the pick, `method.md` tells the Research Agent to run a `best-practice` part first with `skills/find-best-practice/method.md`, and to pass its findings in, as broad findings pass into a narrow part today (`Part <n>·F<k>`).
- `template.md` gives the order on slide 4, matching demo 3, slide 6.
- Add the door row to `rules/cross-doors.md`, only if that file exists.

### How out of scope
- A ratings table in place of the descriptions of each way.

## Context
- [map] Are best and standard practice one thing?: https://github.com/rosscarmen71/cross-stack/issues/52
- [map] How do the small research skills work on their own?: https://github.com/rosscarmen71/cross-stack/issues/56
- [map] How does /cross-plan pick the options it shows?: https://github.com/rosscarmen71/cross-stack/issues/44

## Other Specs
- `plan/plan-27/task-3-demos/01-research-options.spec.md`
