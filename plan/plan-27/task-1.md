# Sub-plan: One set of source rules

**plan-id:** 27  ·  **task-id:** 27.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
Write the rules for trusting sources once, in `skills/cross-research/source-rules.md`, with the camp-hunter, the camp block and no word limits. Shrink the two scope files to what differs, and move the layouts of the four kinds that stay into their own files.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** `find-best-practice` and `research-options` must follow the same rules as `/cross-research` (ADR 0009). Each camp is explained in full, so word limits go (ADR 0017). The camp-hunter runs only when people could disagree, because it only slows down plain facts.
- **Why this approach:** today's two scope files repeat the same 17 steps and differ in three lines. Two copies drift. Existing text changes as little as possible, so the shared steps move word for word.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- `find-best-practice` and `research-options` (Tasks 27.2 and 27.3), and `SKILL.md` and the agent (Task 27.4).
- Deleting the best-practices, standards and options playbooks (Task 27.4).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`source-rules.md` holds every shared research rule once. The scope files hold only their part ending and source count. The four kinds that stay have their layout in `playbooks/templates/`, and their steps unchanged.

### Final Verification
- `plan/plan-27/task-1-demos/01-one-set-of-rules.slides.html` (+ `.spec.md`): the files before and after, what `source-rules.md` says in order, and the shrunken scope and conjure files. Made with the slides playbook.
- `plan/plan-27/demos/05-source-rules.spec.md`: every behavior and rule holds against `source-rules.md`.
- Must-have 4: the `## Steps` of the four kept conjure playbooks are unchanged.
- Must-have 5: each shared rule's key sentence is in exactly one file.
- Must-have 2: the "stays the same" lines about checking links, source kinds and dates, confidence, and never sending pasted text in a search hold in `source-rules.md`.
- No research file sets a word limit.
- `docs/adr/0009-…` and `docs/adr/0020-…` each have one added line naming where the rules and the layouts now live.
- The old tests in `test/plan_5` and `test/helpers/research_report.py` that pin the scope and conjure files, or the word caps, expect the new text and pass. No other old Check is loosened.

## Current Delta
- `scope-narrow.md` and `scope-broad.md` (about 200 lines each) repeat steps 1–17 and the checklist. They differ only in step 12 (part ending), step 14 (3–6 or 8–15 sources) and step 15 (≤ 400 or ≤ 900 words).
- No camp-hunter step, no camp block, and no test for camps against conflicts.
- `conjure-answer.md`, `conjure-principles.md`, `conjure-explanation.md` and `conjure-examples.md` each hold their layout in `## Output Shape`. `playbooks/templates/` does not exist.
- `test/plan_5/test_task_1_scope.py`, `test_task_2_conjure.py` and `test/helpers/research_report.py` check today's scope steps, item counts and word caps.

## How 
- Move steps 1–11, 13 and 16–17 and the shared checks of today's scope files into `source-rules.md` word for word, apart from the changes below. Plan 24's principle names on steps 4 and 6 move with them.
- Add the camp-hunter as the step after the researchers return, worded as in this Task's spec. Add the camps-against-conflict test ("Could both sides be right under different conditions?") to the conflict outcome, and the camp block as its own section.
- Remove step 15 (count and trim the words) and every word cap. Add: "Explain every word a newcomer would not know where it is first used."
- Each scope file keeps its `## When To Use`, one line "Follow every step and check of `source-rules.md`", its part ending with its Output Shape lines, and its source count.
- In each kept conjure playbook, replace only the body of `## Output Shape` with a pointer to `templates/<kind>.md` plus the camps line. Move the old body to the template word for word, minus any word cap.
- Update the old tests that pin these files, and only as far as the new text needs.

### How out of scope
- Rewording any shared step beyond the changes listed.

## Context
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [order] Plan 24 adds principle names to steps 4 and 6 of both scope files. They move into `source-rules.md` with those steps.

## Other Specs
- `plan/plan-27/task-1-demos/01-one-set-of-rules.spec.md`
