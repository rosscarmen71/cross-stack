# Sub-plan: The skill

**plan-id:** 12  ·  **task-id:** 12.5  ·  **Date:** 2026-12-06  ·  **Status:** writing in progress

**depends-on:** 12.1, 12.2, 12.3, 12.4


## Goal
Write `skills/cross-map/SKILL.md`: starting from an idea or a too-big plan, charting the map, and driving it from the user's chat until it is done.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** The main chat only starts agents, relays questions and reads the map, so it stays small over a long map.

## Out of scope
- What happens inside a session (Task 12.4).
- The real test run: it happens with the user after Task 12.6.

## Permissions
- (From the plan.) Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.


## Final State
Typing `/cross-map <idea>` or `/cross-map <plan path>` behaves as trees 01 and 02 show, in any project that uses the cross skills.

### Final Verification
- **Demo:** `plan/plan-12/demos/01-cross-map-start.html` (made with the `decision-tree` playbook). What each input does.
- **Demo:** `plan/plan-12/demos/02-cross-map-drive.html` (made with the `decision-tree` playbook). One pass of driving a map.
- **Demo:** `plan/plan-12/demos/06-cross-map-journey.html` (made with the `slides` playbook). A whole run.
- **Spec:** `plan/plan-12/task-5-demos/01-cross-map-runs.spec.md`. What the chat says and does in each case.
- **Non-negotiable:** only the user can start it. **Verify by:** `disable-model-invocation: true` in the frontmatter.
- **Non-negotiable:** the user never has to name a ticket. **Verify by:** a small test map is finished without typing one.
- **Non-negotiable:** nothing is committed or pushed. **Verify by:** `git log` and the branch are the same before and after a run.


## Current Delta
- `skills/cross-map/SKILL.md` does not exist.


## How
- Follow the shape of the other cross skills: Goal, Non-Negotiables, then numbered steps with GOALS and STEPS.
- Keep `SKILL.md` to starting, charting and driving, and point to the playbooks for the rest.
- Relay: the agent ends with its questions, the chat shows them word for word, and the same agent is resumed with the user's answer.
- If `docs/architecture.md` has the section "What every cross skill carries" (plan 8) when this is built, follow it.

### How out of scope
- Routing from `/cross-mode` (plan 13 rules it out).


## Context
- None specific to this `Task`.


## Other Specs
- `plan/plan-12/demos/01-cross-map-start.spec.md`, `plan/plan-12/demos/02-cross-map-drive.spec.md`.
