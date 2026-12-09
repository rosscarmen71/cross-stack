# Sub-plan: Each camp gets a drawing

**plan-id:** 30  ·  **task-id:** 30.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none (plan 27 must be in main first)

## Goal
Every camp, way or direction explained in full gets a short plain-text drawing block as its first part, which the page later draws. Nothing else in plan 27's report changes.

## Why
- **Why the user wants this:** the user finds drawn HTML pages far easier to follow than text, and with text alone would have a hard time understanding a report. Plan 27 writes everything a report says as text, and this plan decides how the user reads it.
- **Why this result:** each camp starts with a drawing of how it works, as settled in [What does a research report with camps look like?](https://github.com/rosscarmen71/cross-stack/issues/53). Every camp in one disagreement gets the same kind, so the user can compare them line by line.
- **Why this approach:** a plain-text block keeps the saved `.md` readable, and lets the script in Task 30.2 draw it, so the page adds nothing the text lacks.

## Out of scope
- Drawing the block on a page (Task 30.2).
- The chat, opening and saving (Task 30.3).
- Everything in the plan's `out of scope`.

## Permissions
- None beyond the plan's.

## Final State
Plan 27's camp block, `find-best-practice` layout, `research-options` layout and the layouts that can show camps ask for a `Drawing` block first. The Research Agent writes one for every camp, way or direction explained in full, using one of four kinds.

### Final Verification
- `plan/plan-30/task-1-demos/01-camp-with-drawing.html` (+ `.spec.md`): one camp before and after, the four kinds and their rules. Made with the interactive-prototype playbook.
- The four kinds are exactly `steps`, `tree`, `before-after` and `screen`, written as the spec says.
- **Must-have 7:** a Check compares plan 27's layout files and method steps before and after. The only difference is the drawing part and its rules.

## Current Delta
- Plan 27's camp block (in `skills/cross-research/source-rules.md`) lists the parts of a camp starting with "how it works". It has no drawing part. Plan 27's layouts for `find-best-practice`, `research-options` and the four other kinds have none either.

## How
- Add one `Drawing` part, with the four kinds and their rules, where plan 27 defines a camp's parts, once. The layouts point to it, as plan 27's source rules are written once.
- Sample text for the four kinds lives in `test/plan_30/`, which Task 30.2 reuses.
- Must-have 1: nothing runs research.

### How out of scope
- Any other wording change to plan 27's files.

## Context
- [order] Built only once plan 27 is in main. File paths are plan 27's, and are checked against main first.

## Other Specs
- None.
