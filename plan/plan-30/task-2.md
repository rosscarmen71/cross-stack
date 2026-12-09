# Sub-plan: The Report Page

**plan-id:** 30  ·  **task-id:** 30.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 30.1

## Goal
One fixed page and a small script that turns any finished research report into that page, with the look of demo 01, in one file that works with no internet.

## Why
- **Why the user wants this:** the user finds drawn HTML pages far easier to follow than text, and with text alone would have a hard time understanding a report. Plan 27 writes everything a report says as text, and this plan decides how the user reads it.
- **Why this result:** camps side by side with drawings, comments beside what they are about, and guesses that look different from facts are the form the user understands best. Every page looks the same, so the user learns it once.
- **Why this approach:** a script fills a fixed template, as the decision-tree demos do, so the page cannot say something the text does not.

## Out of scope
- When the page is made, where it is written and when it opens, and the chat (Task 30.3).
- Everything in the plan's `out of scope`.

## Permissions
- None beyond the plan's.

## Final State
`skills/cross-research/report-page/` holds the page template and a Python script (standard library only). Given a report's text and an output path, the script writes one page with every part of the text. It draws the drawing blocks, and marks a run that stopped partway.

### Final Verification
- `plan/plan-30/demos/01-report-page.html` (+ `.spec.md`): the page in 6 cases plus stopped partway, which every sample page must match.
- `plan/plan-30/task-2-demos/01-drawing-kinds.html` (+ `.spec.md`): each kind of drawing block and the picture the page draws from it. Made with the interactive-prototype playbook.
- 7 sample reports in `test/fixtures/plan-30/` (the 6 demo cases plus login stopped partway), written by hand in plan 27's layout with 30.1's drawing blocks.
- Each sample's page, opened in headless Chrome, is screenshotted and compared with demo 01, and the screenshots are stored as Evidence.
- **Must-have 2:** for each sample, every sentence and source link of the text is on the page, and every sentence on the page is in the text, apart from labels.
- **Must-have 6:** no page loads an `http` or `https` address, and with the network off a page looks the same as its screenshot.
- In a 400-pixel-wide window, the camps and margin comments stack and nothing is cut off.
- Two judges on different models score each sample page for "could you follow it without the text?", and the user reads the scores.

## Current Delta
- Nothing turns a report into a page. `tools/show-plan`, `tools/show-prototype` and `skills/cross-plan/templates/decision-tree-demo.html` are the patterns to follow.

## How
- The template is `skills/cross-research/report-page/page.html`. Only its data block is filled in. The script is `skills/cross-research/report-page/make-page.py`.
- The script reads the headings plan 27's layouts define. When it meets a part it does not know, it still shows that part as plain text, so nothing is lost.
- Must-have 1: nothing runs research.

### How out of scope
- A server or live updates. The page is a finished file.

## Context
- [look] The look is demo 01's. Exact colours and spacing may be adjusted, and are not must-haves.

## Other Specs
- None.
