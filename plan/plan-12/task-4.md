# Sub-plan: Session playbooks

**plan-id:** 12  ·  **task-id:** 12.4  ·  **Date:** 2026-12-06  ·  **Status:** in progress

**depends-on:** 12.1


## Goal
Write one playbook per session type: grill, prototype, research, plan and errand. Each tells the chat working the ticket what to do and what to leave behind.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** A session then reads only the playbook for its own ticket's kind, and each type can change without touching the others.

## Out of scope
- Choosing the next ticket and recording how it ended (Task 12.5).
- Building `/cross-prototype` (plan 4) or changing `/cross-research` or `/cross-plan`.

## Permissions
- (From the plan.) Never install the new skill or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because making a map from an existing plan sets that plan to `discarded`.


## Final State
`skills/cross-map/playbooks/` holds `grill.md`, `prototype.md`, `research.md`, `plan.md` and `errand.md`. An agent that follows one ends in exactly one of the outcomes of tree 03.

### Final Verification
- **Demo:** `plan/plan-12/demos/03-cross-map-sessions.html` (made with the `decision-tree` playbook). Every outcome of every session type.
- **Demo:** `plan/plan-12/demos/07-cross-map-chat.html` (made with the `slides` playbook). What a grill session looks like in the chat.
- **Spec:** `plan/plan-12/task-4-demos/01-session-playbooks.spec.md`. What each playbook must make the agent do.
- **Non-negotiable:** the agent never picks a prototype or closes a ticket that needs the user. **Verify by:** run a grill and a prototype session with no answer; both tickets stay open.


## Current Delta
- No session playbooks exist.
- `/cross-plan` has `disable-model-invocation: true`, so an agent cannot start it as a skill.
- `skills/cross-prototype/` is empty on `main`. Plan 4 has written it on `cross/plan-4`.


## How
- The plan playbook tells the agent to open `skills/cross-plan/SKILL.md` and follow it. The user approved this only for plan tickets on a map the user started.
- The research playbook calls `/cross-research` with a `Caller:` line. It finds facts and closes without the user. It is not run until the user says `/cross-research` is ready.
- The grill playbook uses the existing grill skills and `domain-modeling`, and does not restate them.
- The prototype playbook runs `/cross-prototype` and has no prototype method of its own. Without that skill, the ticket waits.

### How out of scope
- Copying the text of other skills into a playbook.


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/03-cross-map-sessions.spec.md`, `plan/plan-12/demos/07-cross-map-chat.spec.md`.
