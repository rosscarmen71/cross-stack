# Sub-plan: Glossary and docs name replay

**plan-id:** 10  ·  **task-id:** 10.2  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 10.1


## Goal
Define Replay and Blind Case in `GLOSSARY.md`, and name the replay mode in the `/cross-design` row of `docs/skill-catalogue.md`.

## Why
- **Why the user wants this:** Inherited from plan 10: not given yet.
- **Why this result:** Inherited from plan 10: not given yet.
- **Why this approach:** Inherited from plan 10: not given yet.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Any skill or playbook change (Task 10.1).
- `docs/picking-a-skill.md`, `docs/workflow.md`, `README.md`, `docs/architecture.md` and every diagram: replay adds a mode, not a new skill.
- Fixing unrelated stale lines, such as README's "six decision records".

## Permissions
- None beyond plan 10's `permissions`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`GLOSSARY.md` has a **Replay** entry and a **Blind Case** entry, each in its format (term, definition, `_Avoid_:` line). The `/cross-design` row of `docs/skill-catalogue.md` names three modes: audit, design-first and replay.

### Final Verification
- Demos: none yet; to be built with the user before the status moves to `draft`.
- `GLOSSARY.md` gains, after **Design**:
  - **Replay**: "The `/cross-design` mode that checks the design philosophy against decisions already recorded in ADRs, by having fresh agents decide Blind Cases and comparing their picks with the ADRs." `_Avoid_: backtest, regression test`
  - **Blind Case**: "One question a past decision settled, written as a neutral problem and its options, with nothing that shows which option was chosen. The user approves it before it is used." `_Avoid_: test case, fixture`
- The `/cross-design` row of `docs/skill-catalogue.md` says it works in audit, design-first and replay modes; every other row is unchanged.
- **NN · Minimal edits.** Only the two new glossary entries and the one catalogue row change. **Verify by:** `git diff GLOSSARY.md docs/skill-catalogue.md`.


## Current Delta
- `GLOSSARY.md` defines Design but not Replay or Blind Case. (plan 10 gap 7)
- After plan 8 (Task 8.6), the `/cross-design` row in `docs/skill-catalogue.md` names audit and design-first only. (plan 10 gap 7)


## How 
- Write both entries in the glossary's own format and place them after **Design**. (plan 10 gap 7)
- Edit only the `/cross-design` row of the catalogue's first table, in its two-column format. (plan 10 gap 7)

### How out of scope
- Shipping, retries and when to ask the user (Run Settings, ADR 0004).


## Context
- None given yet.


## Other Specs
- Plan 10: `plan/plan-10.md`.
- Plan 8 Task 8.6: `plan/plan-8/task-6.md` (adds the `/cross-design` row first).
