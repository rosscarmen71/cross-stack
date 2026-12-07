# Sub-plan: The Judge names each kind of red

**plan-id:** 14  ·  **task-id:** 14.5  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** (none)

## Goal
Make the Judge give every failure exactly one of nine kinds, and say what happens next for each.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** Today one word, `problem`, covers a regression, a change the plan intended but did not list, and a case only the user can settle.

## Out of scope
- What a run does about a red `main` or a missed impact, beyond naming it (Task 14.7).
- How often a run retries. That is a Run Setting.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
Every failure in a verdict has one of the nine kinds, with the cause and the next step, as in demo 09.

### Final Verification
- `plan/plan-14/demos/09-judge-verdicts.html` + `.spec.md`: what the Judge writes for each kind. *(interactive-prototype)*
- `plan/plan-14/demos/02-an-old-check-goes-red.html` + `.spec.md`: how the kind is decided. *(decision-tree)*
- Plan final verification items 26, 27 and 39.
- One fixture failure per kind gets that kind from a fresh Judge.
- At a Task's own verification and at the final verification, nothing is excused as unfinished, as today.

## Current Delta
- Gap 6: the verdict has four kinds of failure.
- Gap 7, in part: nothing says what happens when a flaky Check cannot be made reliable.

## How
- `agents/cross-judge-chef/AGENT.md`: steps 6 and 7. Step 9 (a Check that contradicts the plan) stays.
- `handle-verification.md`: the Failures line of the Verdict Format, and steps 5 and 6. `Result` keeps its three values.
- `handle-task.md` step 4.5: the two bullets about moved code and flaky Checks become `brittle Check` and `flaky Check`.
- `agents/cross-verification-chef/AGENT.md`: the list of changes it may make during a run gains updating a missed impact and quarantining.
- The Judge decides what the plan intends from its demos and specs. It uses `unclear: ask the user` only when they do not settle it, with one question the user can answer without reading code.
- A verdict goes to agents that write code, so it names the Check and its requirement and never quotes test code, as today.
- **NN · Minimal edits to existing skills.** Only text that conflicts with this plan is changed. **Verify by:** a reviewer ties every changed line to an item in this Sub-plan.

### How out of scope
- Letting the Judge change a Check.

## Context
- [how] The plan is research based: `plan/plan-14/research-01-test-organization.md`.

## Other Specs
- ADR 0003.
