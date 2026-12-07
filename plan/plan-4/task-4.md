# Sub-plan: /cross-execute reuses saved prototypes

**plan-id:** 4  ·  **task-id:** 4.4  ·  **Date:** 2026-12-02  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 4.1


## Goal
Make `/cross-execute`'s Prototype playbook reuse a saved prototype's verdict, share `/cross-prototype`'s REAL/DUMMY and verdict conventions, and bring the user in through `/cross-prototype` in a `hands-on` run.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- Every other `/cross-execute` playbook and `SKILL.md`.

## Permissions
- None beyond the plan's.


## Final State
`skills/cross-execute/playbooks/prototype.md` has a step 1b (reuse), a step 1c (`hands-on` hands a `/cross-prototype` call to the main agent, `hands-off` never calls it) and a sentence in step 3 (conventions).

### Final Verification
- `plan/plan-4/task-4-demos/01-execute-playbook-edits.spec.md`: the three additions and where they go. Playbook: `spec`.
- Plan N10: the diff of `prototype.md` is only those three additions.



## Current Delta
- `prototype.md` has no reuse check, no REAL/DUMMY marking, no shared verdict format and no way to bring the user in through `/cross-prototype`.



## How 
- Plan `how` Q9. Step 3's sentence points to `skills/cross-prototype/templates/prototype-readme.md` (made in Task 4.1).

### How out of scope
- none



## Context
- none



## Other Specs
- none
