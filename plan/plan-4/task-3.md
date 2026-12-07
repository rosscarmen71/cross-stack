# Sub-plan: /cross-research hands off to /cross-prototype

**plan-id:** 4  ·  **task-id:** 4.3  ·  **Date:** 2026-12-02  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 4.1


## Goal
Remove the `prototypes` Output Type from `/cross-research` and turn the "try it" rule into a pointer to `/cross-prototype`.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- Every other `/cross-research` playbook, including the empty ones.
- Narrowing the plan-1 playbook guard Check (a Verification Handler's job, plan N11).

## Permissions
- (From the plan.) The only file any Task may delete is `skills/cross-research/playbooks/conjure-prototypes.md`.


## Final State
`/cross-research` lists 7 Output Types, and a "try it" / "build a quick version" request ends its report with the `/cross-prototype` pointer.

### Final Verification
- `plan/plan-4/task-3-demos/01-research-edits.spec.md`: the before and after of each changed line, and the deleted file. Playbook: `spec`.
- Plan N10: the diff of `skills/cross-research/SKILL.md` touches only lines 3, 93 ("the only 8"), 101, 108 and 110; `playbooks/conjure-prototypes.md` no longer exists; every other file in `skills/cross-research/` is byte-for-byte unchanged.



## Current Delta
- `prototypes` is in the description (line 3), the type list (line 101), the inference rule (line 108) and the run order (line 110); "These are the only 8" (line 93); `playbooks/conjure-prototypes.md` exists and is empty.



## How 
- Plan `how` Q8.

### How out of scope
- none



## Context
- none



## Other Specs
- none
