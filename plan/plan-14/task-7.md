# Sub-plan: `/cross-execute` keeps the suite true during a run

**plan-id:** 14  ·  **task-id:** 14.7  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.3, 14.4, 14.5, 14.6

## Goal
Make a run handle a red `main`, missed impacts, quarantine, guards, clashes with other plans, and plans that pause or are discarded, and write the Plan Record at the end.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** Checks go stale during and between runs, so the run is where they are kept up to date.

## Out of scope
- Retries, merging and other Run Settings.
- Deciding what a failure is. The Judge does that (Task 14.5).

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
A run starts only on a `main` the user has accepted, never merges an unapproved change to an older Check, leaves no guard behind, and ends with a Plan Record.

### Final Verification
- `plan/plan-14/demos/02-an-old-check-goes-red.html` + `.spec.md`: what a run does about each kind of red. *(decision-tree)*
- `plan/plan-14/demos/03-a-plan-ends.html` + `.spec.md`: a plan that is done, paused or discarded. *(decision-tree)*
- `plan/plan-14/demos/07-plan-review-check-changes.html` + `.spec.md`: the second tab, "During the run". *(interactive-prototype)*
- `plan/plan-14/demos/10-two-plans-collide.html` + `.spec.md`: the third case, found at merge. *(interactive-prototype)*
- `plan/plan-14/demos/12-discarded-plan.slides.html` + `.spec.md`: a discarded plan's Checks. *(slides)*
- Plan final verification items 19, 22 to 25, 27 to 29, 31, 33, 34, 36, 37, 39 and 40.
- With every Run Setting on `hands-off`, a fixture run with one missed impact still stops for the user before it merges.
- A fixture run on a red `main` starts nothing until the user has chosen. After "start anyway", the next run asks again.

## Current Delta
- Gap 3, in part: missed impacts are not put to the user.
- Gap 4, in part: nothing is compared before a merge.
- Gap 5: run-scoped guards are skipped, not removed.
- Gap 7: no quarantine during a run.
- Gap 8: nobody owns a red `main`.
- Gap 9: nothing says what happens to a paused or discarded plan's Checks.

## How
- **Start (steps 1 and 2).** Notice discarded plans that have no record. Add the "Existing Checks" section, with the user's approval, to a plan that lacks one. Move a project or a resumed plan's branch that has the old layout. If `main` is red, ask the user before anything is built: fix it first, the Check is outdated, or start anyway for this run.
- **During (step 3.2).** Act on the nine kinds of failure. Collect missed impacts, and ask right away only when later work in the plan builds on one.
- **Before merging (`shipping.md`), in this order:** the final verification passes, the user decides on the missed impacts, the run-scoped guards are removed and a Judge confirms that nothing else was, the plan's Check changes are compared with `main`, and then the PR is merged.
- **End (step 4).** Write the Plan Record. Count and name the missed impacts in the report.
- When the user says no to a missed impact, the old requirement stands. The failure becomes a regression, and the plan's conflicting item is marked dropped with the user's answer. This is the one exception to "never change what the plan asks for", next to an item marked replaced.
- When only some Tasks are merged to `main`, only those Tasks' Check changes go with them.
- A quarantine past its deadline, or a sixth one, is handled like a red `main`.
- `agents/cross-execute-chef/AGENT.md`: the Plan Record joins the files only the Execution Agent writes.
- **NN · Minimal edits to existing skills.** Only text that conflicts with this plan is changed. **Verify by:** a reviewer ties every changed line to an item in this Sub-plan.

### How out of scope
- A check that runs on GitHub. A red `main` is found at the start of a run.
- A new command for discarding a plan.

## Context
- [what] The user does not know how to handle Checks going stale.

## Other Specs
- ADRs 0002, 0003, 0004, 0005 and 0012.
