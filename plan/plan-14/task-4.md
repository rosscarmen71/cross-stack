# Sub-plan: `/cross-plan` lists the older Checks a plan changes

**plan-id:** 14  ·  **task-id:** 14.4  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 14.1

## Goal
Make every plan list the existing Checks it changes, retires or cites while it is being written, have the user approve that list, and compare it with every other unfinished plan.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** Today the real list is found only once a run has started, and nobody asks the user.

## Out of scope
- Changing any Check.
- Missed impacts found during a run, and the comparison before a merge (Task 14.7).

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
Every plan has an "Existing Checks this plan changes" section that the user has approved. A contradiction with another unfinished plan is settled before the plan is approved.

### Final Verification
- `plan/plan-14/demos/07-plan-review-check-changes.html` + `.spec.md`: the first tab, "While the plan is written". *(interactive-prototype)*
- `plan/plan-14/demos/10-two-plans-collide.html` + `.spec.md` and its recording `11-two-plans-collide.webm` + `.spec.md`: the first two cases, found while a plan is being written. *(interactive-prototype, video)*
- Plan final verification items 18, 19 (plan review), 22, 23 and 33.
- On a fixture plan that touches one Check that would go red and one that would stay green, both are listed.
- The plan cannot be set to `approved` while a change in meaning or a retirement on the list is not approved.
- A plan with nothing to list says so in the section: "None: no existing Check is about behavior this plan touches."

## Current Delta
- Gap 3: `/cross-plan` has no step or field for changes to older Checks.
- Gap 4: unfinished plans are not compared.
- Gap 9, in part: nobody notices a discarded plan.

## How
- `templates/plan.md` gets the section `## Existing Checks This Plan Changes` right after `Current Delta`, with its note.
- `SKILL.md` gets one new step at the end of step 2, and one line each in steps 6.1 and 6.5. The details go in a new file, `references/existing-checks.md`, so the skill itself barely grows.
- Two agents look for the Checks: the one writing the plan, and a fresh one that gets only the finished *what* and every area's requirements. Their lists are combined before the user sees them.
- Items that need approval come first: retirements, then changes. Citations come last. One "yes to all" approves the list if every item was shown with its before → after and why.
- The list is compared with the same section of every plan that is not `done` or `discarded`. An unfinished plan without the section gets one before it runs, and the user approves it then.
- When the user picks a winner, the losing plan drops its item. If it is already running, the item is marked replaced.
- A plan set to `discarded` without a `record.md` is noticed at the start of `/cross-plan`. Its record is written, and the user is asked about any code it had already merged.
- **NN · Code-writing agents never see Checks.** The section shows requirements and Check names, never test code or file paths. **Verify by:** read the section of a fixture plan.
- **NN · Minimal edits to existing skills.** Only text that conflicts with this plan is changed. **Verify by:** a reviewer ties every changed line to an item in this Sub-plan.

### How out of scope
- A page with buttons. In real use the approval happens in the conversation, and the buttons in demo 07 stand in for the answers.

## Context
- [delta] Plans 6, 8 and 9 each wrote a "Verification Layer conflicts" paragraph by hand, which this section replaces.

## Other Specs
- ADRs 0003, 0005 and 0012.
