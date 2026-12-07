# Sub-plan: Docs and glossary

**plan-id:** 14  ·  **task-id:** 14.8  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.2, 14.7

## Goal
Make every page, diagram and term describe the one suite instead of one folder per plan.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** The docs are how the user and new agents learn where Checks live and what a verdict means.

## Out of scope
- Changing how any skill or agent behaves.
- Rewriting ADRs. They record what was decided at the time.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
The docs, the diagrams and the glossary match what the skills now do, and nothing outside the ADRs describes the old layout.

### Final Verification
- `plan/plan-14/task-8-demos/01-docs-after.html` + `.spec.md`: the new verdict diagram, the folders, the questions you are asked, and the glossary terms, each beside today's version. *(interactive-prototype)*
- `plan/plan-14/demos/05-before-after.slides.html` + `.spec.md`: the rules on one page (slide 6), which the docs must agree with. *(slides)*
- Plan final verification item 32: the plan's `How` names the research practice behind each main choice and gives the reason for each departure. This Task changes nothing for it, only confirms it.
- Searching `README.md` and `docs/`, without `docs/adr/`, for `plan-7-coverage.md` or `moved code` finds nothing.
- Running `python3 docs/images/build.py` a second time changes no file and prints no `OVERFLOW`.

## Current Delta
- Gap 11: `GLOSSARY.md` defines `Coverage Map` per plan, and `docs/plan-files.md`, `docs/judge-decision.md` and the diagrams describe today's layout.

## How
- Change the `verdict()` diagram in `docs/images/build.py` and redraw. Never edit an SVG by hand.
- `GLOSSARY.md`: change `Coverage Map`, and add `Listed Change`, `Brittle Check` and `Red Main`. `Missed Impact`, `Quarantined Check` and `Plan Record` were added while this plan was written.
- `README.md` and `docs/picking-a-skill.md`: one line each, "a Coverage Map for each area".
- **NN · Minimal edits to existing docs.** Only text that conflicts with this plan is changed. **Verify by:** a reviewer ties every changed line to an item in this Sub-plan.

### How out of scope
- New docs pages.

## Context
- [how] The plan is research based: `plan/plan-14/research-01-test-organization.md`.

## Other Specs
- Other plans edit `GLOSSARY.md` and `docs/` too, so start from the files as they are then.
