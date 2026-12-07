# Sub-plan: The skill

**plan-id:** 12  ·  **task-id:** 12.5  ·  **Date:** 2026-12-06  ·  **Status:** in progress

**depends-on:** 12.1, 12.3, 12.4


## Goal
Write `skills/cross-map/SKILL.md`: starting from an idea, an existing plan or a map, charting a map, and working one ticket per chat until it is done.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** The user wants it to follow how Wayfinder works as much as possible. A new chat for each ticket keeps every chat small.

## Out of scope
- What happens inside a session (Task 12.4).
- The real test run: it happens with the user after Task 12.6.

## Permissions
- (From the plan.) Never install the new skill or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because making a map from an existing plan sets that plan to `discarded`.


## Final State
Typing `/cross-map` with an idea, a plan path or a map behaves as trees 01 and 02 show, in any project that uses the cross skills.

### Final Verification
- **Demo:** `plan/plan-12/demos/01-cross-map-start.html` (made with the `decision-tree` playbook). What each input does.
- **Demo:** `plan/plan-12/demos/02-cross-map-drive.html` (made with the `decision-tree` playbook). What one chat does with a map.
- **Demo:** `plan/plan-12/demos/06-cross-map-journey.html` (made with the `slides` playbook). A whole run.
- **Spec:** `plan/plan-12/task-5-demos/01-cross-map-runs.spec.md`. What the chat says and does in each case.
- **Non-negotiable:** only the user can start it. **Verify by:** `disable-model-invocation: true` in the frontmatter.
- **Non-negotiable:** no product code. **Verify by:** in a chat where `/cross-map` was started, an edit to product code is blocked, and the message says to open a new chat to build.
- **Non-negotiable:** the agent never closes a ticket that needs the user. **Verify by:** a test session with no answer from the user leaves the ticket open.
- **Non-negotiable:** only research and prototype files are committed, each on its own branch. **Verify by:** the user's branch and its `git log` are the same before and after a run.


## Current Delta
- `skills/cross-map/SKILL.md` does not exist.


## How
- Follow the shape of the other cross skills: Goal, Non-Negotiables, then numbered steps with GOALS and STEPS.
- Keep `SKILL.md` to starting, charting and working a map, and point to the playbooks for the rest.
- The user talks directly to the agent working the ticket. There is no relay.
- If `docs/architecture.md` has the section "What every cross skill carries" (plan 8) when this is built, follow it.

### How out of scope
- Routing from `/cross-mode` (plan 13 rules it out).


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/01-cross-map-start.spec.md`, `plan/plan-12/demos/02-cross-map-drive.spec.md`.
