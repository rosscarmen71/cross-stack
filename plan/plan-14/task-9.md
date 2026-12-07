# Sub-plan: Move this project

**plan-id:** 14  ·  **task-id:** 14.9  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.8

## Goal
Move every Check in this project into the one suite, build the records of its finished plans, and give the user the report to approve.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** The user chose to move today's Checks as well as change the skills, so that there is only one layout to understand.

## Out of scope
- Anything that is not the move: no Check is improved, sped up or rewritten.
- Skills, agents and docs.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
`test/` holds one folder per area with its Coverage Map and Checks, no per-plan folder or map is left, every Check passes with none skipped, and the user has approved the report.

### Final Verification
- `plan/plan-14/demos/06-migration-report.html` + `.spec.md`: the report, here for the whole project. *(interactive-prototype)*
- `plan/plan-14/demos/05-before-after.slides.html` + `.spec.md`: what happens to today's Checks (slides 2, 4, 5 and 7). *(slides)*
- Plan final verification items 13 to 16, 30, 31, 35 and 38, for this project.
- `check-map.py` and `check-move.py` both pass on this project.
- For plans 1, 2, 3 and 5, and every other plan finished by then, the plan filter in the Layer View shows every item of its old Coverage Map.
- Every command and path in `.claude/skills/verify-cross-skills/` works after the move.

## Current Delta
- Gap 1: `test/plan_1`, `plan_2`, `plan_3`, `plan_5`, their four maps, and the plan ids in `test/helpers/base.py` and `test/fixtures/`.
- Gap 5: 25 run-scoped guards of finished plans on 2026-12-03.

## How
- A Verification Handler does all of it, following `playbooks/move-to-areas.md`.
- **Use this plan's versions.** A run works with the skills as they are on `main`, which do not have this plan's changes yet. The brief names the playbook, the tools and the formats in the Plan Branch's copy of the project.
- It is the last Task, so the per-plan folders of plans 4 and 6 to 9, and this plan's own Checks, are moved too.
- This plan's own run-scoped guards are removed as part of the move. Their last result is from the verification of Task 14.8, and it goes in plan 14's record.
- After the move, the Execution Agent rewrites `plan/plan-14/verification-layer-paths.txt`, so the guard and the final verification use the new places.
- It gets its own PR, which holds only the move, the report and the records. The user approves the report before that PR is merged, whatever the Run Settings say.
- The whole layer runs twice. `plan_3` alone took about 10 minutes on 2026-12-03.

### How out of scope
- Moving `cross-skills-trial`. It is moved the next time a plan runs in it.

## Context
- [delta] Plan 4's Checks were on its own branch on 2026-12-06, because plan 4 is paused.

## Other Specs
- On 2026-12-03 there were 292 Checks: 267 to move and 25 run-scoped guards. Count again when the Task starts.
