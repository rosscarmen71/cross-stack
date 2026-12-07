# Sub-plan: `/cross-verification` keeps one suite

**plan-id:** 14  ·  **task-id:** 14.3  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.1

## Goal
Make `/cross-verification` file Checks by area, record every change to a Check, and quarantine a flaky Check that one try could not fix.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** This skill is where the per-plan folders come from, so it is where they stop.

## Out of scope
- Moving Checks that already exist (Tasks 14.6 and 14.9).
- Asking the user for approval. `/cross-plan` and `/cross-execute` do that (Tasks 14.4 and 14.7).

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
Running `/cross-verification` for a plan adds, edits, cites and retires Checks in the one suite, writes each change to the area's map, and creates no file or folder named after a plan.

### Final Verification
- `plan/plan-14/demos/01-plan-touches-a-check.html` + `.spec.md`: what happens to an existing Check in each case. This Task covers everything except asking the user. *(decision-tree)*
- Plan final verification items 13 (the skill part), 17, 20, 21, 28 and 41.
- Run on a fixture plan with one requirement of each kind (new, exactly the same, stricter, changed, removed), the skill adds one Check, cites one, edits two and retires one, and each has its history line.
- Run on a fixture plan whose "Existing Checks this plan changes" section does not name a Check that has to change, the skill does not change that Check, and names it in its summary as a missed impact.
- A sixth quarantine, or one longer than 14 days, is refused and reported.
- The summary still has a command for each Task's Checks.

## Current Delta
- Gap 1: the Output section, steps 1, 5.3 and 5.5 and both playbooks name a per-plan map, and Evidence goes to `plan-<id>/<task>/`.
- Gap 2: a change is recorded only in the map of the plan that made it.
- Gap 7: there is no quarantine.

## How
- `SKILL.md`: the Output section, the Evidence path (`<evidence folder>/<area>/<check>/`), and steps 5.3, 5.5 and 5.6.
- `playbooks/from-existing.md`: step 1.3 opens the area maps, and step 4 reads the plan's approved list of changes. Its rules for cite, alter and remove already fit and keep their wording.
- `playbooks/from-scratch.md`: step 1.3 creates one map per area.
- `playbooks/from-existing.md` step 1 also files every Check that is not in a map yet under its area, with the history line `made outside a plan`.
- Area names come from plan 9's Seam Map, with one folder per area.
- If the project still has the old layout, the skill runs `playbooks/move-to-areas.md` (Task 14.6) first.
- A run-scoped guard is marked `run-scoped (plan <id>)` in the map. It is removed before its plan merges (Task 14.7), instead of being skipped once its plan is `done`.
- `principle-never-weaken-a-check`: the sentence that records a change as `altered` now names the history line. `principle-extensive-verification`: the Coverage Map is per area.
- Quarantine: one try at fixing it first, then at most 14 days and at most 5 Checks at once. A quarantined Check still runs, and its result never counts as a pass.
- **NN · Only a Verification Handler changes Checks.** **Verify by:** the existing guard still blocks every other agent.
- **NN · Minimal edits to existing skills.** Only text that conflicts with this plan is changed. **Verify by:** a reviewer ties every changed line to an item in this Sub-plan.

### How out of scope
- Changing how Checks are proven red first (ADR 0001).

## Context
- [what] Checks get edited, need updating during the plan that made them, and later plans need to update Checks from older plans.

## Other Specs
- ADRs 0001, 0005 and 0023.
