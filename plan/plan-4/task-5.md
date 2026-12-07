# Sub-plan: The docs know /cross-prototype

**plan-id:** 4  ·  **task-id:** 4.5  ·  **Date:** 2026-12-02  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 4.1, 4.3


## Goal
Make the six docs list `/cross-prototype` and say research has seven Output Types.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- The Prototype glossary term and ADR 0010 (already written).
- Any doc not listed in the file scope.

## Permissions
- None beyond the plan's.


## Final State
`README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/architecture.md`, the pick-a-skill diagram and `GLOSSARY.md` agree with the new skill set.

### Final Verification
- `plan/plan-4/task-5-demos/01-doc-edits.spec.md`: each doc edit, and the new diagram node. Playbook: `spec`.
- `docs/images/pick-a-skill.svg` is rebuilt by running `python3 docs/images/build.py` and shows a node "Need to see how it could be built?" leading to `/cross-prototype`.



## Current Delta
- No doc names `/cross-prototype`; `GLOSSARY.md` line 137 says eight Output Types, including `prototypes`; README's agents install loop has only `cross-research-chef`.



## How 
- Plan `how` Q19. The svg is only ever regenerated from `build.py`, never hand-edited.

### How out of scope
- none



## Context
- none



## Other Specs
- none
