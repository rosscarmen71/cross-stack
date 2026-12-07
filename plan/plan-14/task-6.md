# Sub-plan: How to move a project

**plan-id:** 14  ·  **task-id:** 14.6  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.1, 14.3

## Goal
Write the steps that move any project from one test folder per plan to the one suite, with a report the user approves and nothing merged unless everything adds up.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** The skills are shared by every project, so a project with the old layout would otherwise be left behind.

## Out of scope
- Moving this project (Task 14.9).
- Moving tests the project made for itself, outside the cross skills.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
`/cross-verification` has a playbook that moves a project or a paused plan's branch, a tool that proves nothing was lost, and a report page the user can check.

### Final Verification
- `plan/plan-14/task-6-demos/01-moving-a-project.html` + `.spec.md`: when a project is moved, and what happens when the move does not add up. *(decision-tree)*
- `plan/plan-14/demos/06-migration-report.html` + `.spec.md`: the report. *(interactive-prototype)*
- Plan final verification items 14, 15, 35, 36, 37 and 38, each proven on a fixture project.
- The fixture project is not written in Python, so the move is shown to work with another test framework.
- `check-move.py` refuses each of these fixtures: a moved Check that now fails, a Check that is missing, and a Check whose name changed.

## Current Delta
- Gap 1: nothing moves the Checks that already exist.
- Gap 5: run-scoped guards of finished plans stay forever.

## How
- New files only: `playbooks/move-to-areas.md`, `templates/migration-report.html` and `tools/check-move.py` (standard library only).
- `check-move.py` compares two Run Records, one from before the move and one from after, with the list of outcomes, and writes the report from them.
- The report is a page in the project's `plan/` folder: `plan/migration-report.html`.
- A Verification Handler makes the move. It may also write the report and the records of finished plans, which are not plans, Sub-plans or demos.
- Finished plans' records are built from their old Coverage Maps and saved verdicts. Anything that was never recorded reads "not recorded".
- Checks that share a name keep it and go in separate files or classes.
- **NN · Check names kept.** **Verify by:** compare the names before and after, apart from those the report lists as removed, merged or retired.

### How out of scope
- Rewriting or improving Checks while moving them.

## Context
- [scope] The user wants other projects with the old layout moved the next time a plan runs in them.

## Other Specs
- `cross-skills-trial` is a real project with the old layout. It is not changed by this plan: it is moved the next time a plan runs in it.
