# Sub-plan: /grill-how offers /cross-prototype

**plan-id:** 4  ·  **task-id:** 4.2  ·  **Date:** 2026-12-02  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 4.1


## Goal
Add the one "Offer a prototype" Non-Negotiable bullet to `skills/grill-how/SKILL.md`.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- `skills/grill-how-with-docs/SKILL.md`: unchanged (it calls `/grill-how`).
- Every other line of `skills/grill-how/SKILL.md`.
- Narrowing the old guard Checks (a Verification Handler's job, plan N11).

## Permissions
- None beyond the plan's.


## Final State
`/grill-how` offers `/cross-prototype` with a yes/no on the agreed trigger, and calls it with the four labels on a yes.

### Final Verification
- `plan/plan-4/task-2-demos/01-grill-how-bullet.spec.md`: the exact bullet, where it goes, and that the diff is only that bullet. Playbook: `spec`.
- Plan N10: `git diff skills/grill-how/SKILL.md` adds exactly one bullet in `## Non-Negotiables` and removes nothing.



## Current Delta
- `skills/grill-how/SKILL.md` lines 32–39 (Non-Negotiables) have no offer rule.



## How 
- Plan `how` Q7: the bullet text is fixed in `plan/plan-4/task-2-demos/01-grill-how-bullet.spec.md`. It is appended as the last bullet of `## Non-Negotiables`.

### How out of scope
- none



## Context
- none



## Other Specs
- none
