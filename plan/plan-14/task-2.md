# Sub-plan: Layer View

**plan-id:** 14  ·  **task-id:** 14.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.1

## Goal
Extend plan 9's Layer View so the user can see each Check's history, what became of every plan's items, quarantined Checks, a red `main`, and the missed impacts of each plan.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** The user wants to see at a glance what a plan asked for, what proves it today and why that changed.

## Out of scope
- Changing plan 9's look, or any part of the view this plan does not name.
- Approving changes in the view. Approval happens in the conversation.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
The Layer View reads the area maps and Plan Records and shows demos 04 and 08, in plan 9's look.

### Final Verification
- `plan/plan-14/demos/04-layer-view-history.html` + `.spec.md`: history, the plan filter, plan records, retired items, quarantined Checks and the red-on-main banner. *(interactive-prototype)*
- `plan/plan-14/demos/08-missed-impact-trend.html` + `.spec.md`: missed impacts per plan, as a part of the Layer View. *(interactive-prototype)*
- Plan final verification item 28 (shown as quarantined), and items 30 and 31 as far as they are about seeing it.
- There are exactly seven states: plan 9's six and `quarantined` (⏸). A Check that could not run is shown as plan 9's `error`.
- Every state has a word as well as a color.
- On a fixture project with no `record.md` files, the view opens, and each finished plan's record reads `not recorded`.
- Every plan 9 Check on the Layer View still passes, except those about "exactly six states", the totals line, the worst-first order and one map per plan, which change with this plan.

## Current Delta
- Gap 10: plan 9's view has no history, no plan filter, no records, no `quarantined` state and no missed-impact chart, and it reads per-plan Coverage Maps.

## How
- Extend plan 9's files in place: `serve-layer.py` (standard library only) and `layer-view.html` (self-contained, offline).
- Read `<area>/coverage.md` and `plan/plan-<id>/record.md` as Task 14.1 defines them. "Proven today" and "changed later" are worked out from the maps, never from a record.
- The missed-impact chart is a part of the Layer View. It starts with the first plan run under the new rules, and older plans show "not recorded", never 0.
- The view shows the folder it is started in: `main` in the project folder, or a plan's branch in that plan's own copy. It needs no switch between them.
- The Layer Snapshot for PRs (`tools/snapshot.py`) shows the `quarantined` state too.

### How out of scope
- The "Showing" switch in demo 04, which only stands in for opening the view in another folder.

## Context
- [how] The plan is research based: `plan/plan-14/research-01-test-organization.md`.

## Other Specs
- `plan/plan-9/demos/01-layer-view.html` and its spec, which demo 04 builds on.
- 🟡 Plan 9's limit still holds: the strip shows within 2 s for a layer of 1,000 Checks.
