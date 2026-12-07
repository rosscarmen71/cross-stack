# Sub-plan: Ticket agent and hook

**plan-id:** 12  ·  **task-id:** 12.3  ·  **Date:** 2026-12-06  ·  **Status:** writing in progress

**depends-on:** none


## Goal
Create `cross-map-chef`, the agent that works exactly one ticket and asks the user by relay, and the hook that blocks its edits outside the folders a map may change.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** Agents writing product code in the middle of a map is the most-reported Wayfinder failure, so a hook enforces the rule and not only instructions.

## Out of scope
- What each session type does (Task 12.4).
- Installing the agent and hook on the user's machine: the README explains it (Task 12.6).

## Permissions
- (From the plan.) Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.


## Final State
`agents/cross-map-chef/AGENT.md` and `agents/hooks/guard-cross-map.py` exist, and the agent's frontmatter runs the hook.

### Final Verification
- **Demo:** `plan/plan-12/task-3-demos/01-map-hook.html` (made with the `decision-tree` playbook). What the hook allows and refuses.
- **Spec:** `plan/plan-12/task-3-demos/01-map-hook.spec.md`. The same behaviors, the exact folders and the agent's rules.
- **Non-negotiable:** no session writes product code. **Verify by:** feed the hook an edit to a file outside the allowed folders; it exits 2 with the reason.
- **Non-negotiable:** cross-map never commits, pushes or opens a PR. **Verify by:** feed the hook `git commit`, `git push` and `gh pr create`; each exits 2.
- **Non-negotiable:** the agent never answers its own questions. **Verify by:** the agent definition says it ends with its questions and waits to be resumed, and a test session with no answer leaves the ticket open.


## Current Delta
- No agent in `agents/` works a ticket.
- `agents/hooks/guard-verification-layer.py` is the pattern for a hook run from an agent's frontmatter.
- `skills/cross-research/SKILL.md:145` is the pattern for the relay.


## How
- Follow the format of `agents/cross-research-chef/AGENT.md`. Model `opus`, effort `medium`, run in the background.
- The brief holds the map's path, the ticket's name, and the paths of the skill and of the one playbook for the ticket's type.
- The hook resolves `..` and links before it compares paths.

### How out of scope
- Changing `guard-verification-layer.py`.


## Context
- None specific to this `Task`.


## Other Specs
- `README.md:155`: a hook does not reach agents that the ticket agent starts, so the agent definition tells it to pass the same rule on to them.
