# Sub-plan: Docs, glossary and ADR

**plan-id:** 12  ·  **task-id:** 12.6  ·  **Date:** 2026-12-06  ·  **Status:** writing in progress

**depends-on:** 12.5


## Goal
Document cross-map where a reader looks for it: the README, the two skill lists, the glossary and one ADR.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** The other cross skills are documented in these same places.

## Out of scope
- A new docs page or diagram.
- Fixing the two ADRs that are both numbered 0016: they belong to another session.

## Permissions
- (From the plan.) Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.


## Final State
A reader can find, install and understand `/cross-map` from the README, `docs/skill-catalogue.md` and `docs/picking-a-skill.md`, and the glossary defines its terms.

### Final Verification
- **Spec (the demo):** `plan/plan-12/task-6-demos/01-docs.spec.md` (made with the `spec` playbook). The text each file gains. The result is text, so a spec is its demo.
- Every link added resolves, and the README's install commands link the new agent and hook. **Verify by:** run them with `HOME` set to a temporary folder.


## Current Delta
- `README.md`, `docs/skill-catalogue.md` and `docs/picking-a-skill.md` do not mention cross-map.
- `GLOSSARY.md` has none of its terms, and has uncommitted edits from another session (seen 2026-12-06).


## How
- Add only. Change existing lines only where they list every cross skill or agent.
- Number the ADR with the next free number when the work is done.
- Write glossary entries in the format of `GLOSSARY.md`, with their `_Avoid_` line and no implementation details.

### How out of scope
- Rewriting existing docs.


## Context
- None specific to this `Task`.


## Other Specs
- None.
