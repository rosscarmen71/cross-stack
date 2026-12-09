# Sub-plan: The line in every agent

**plan-id:** 23  ·  **task-id:** 23.3  ·  **Date:** 2026-12-09  ·  **Status:** approved


**depends-on:** 23.1


## Goal
Each of the 7 agents reads the installed principle at its start and tells the agents it starts to read it too, with nothing else changed.

## Why
- **Why the user wants this:** in the user's words, it is "a fundamental core thing" that has to "permeate everything in the code base". See the plan.
- **Why this result:** Agents can't see the chat that started them, so they must read it themselves (Grill: Which steps work like a professional?).
- **Why this approach:** The installed path reaches the principle from any project, and one line is the smallest change.


## Out of scope
- Changing what the judge or the builder does. That belongs to Plan: Builds that solve problems and Plan: Helpers and honest checking.

## Permissions
- Inherited from the plan: live runs and test installs use a temporary test home folder, never the user's real `~/.claude`.
- Inherited from the plan: adding the one line to copied skills and agents needs no asking, and any other change to them stops and asks.



## Final State
All 7 agent files read the principle at their start, and nothing else in them changes.

### Final Verification
- `plan/plan-23/task-3-demos/01-agent-starts.html` (+ `.spec.md`). The top of agent files before and after. Made with the interactive-prototype playbook.
- `agents/cross-execute-chef`, `cross-execute-sub-chef`, `cross-judge-chef`, `cross-verification-chef`, `cross-research-chef`, `cross-runner-chef` and `comment-sicko` each have, under their title: "Before anything else, read `~/.claude/skills/principle-work-like-a-professional/SKILL.md` in full, and tell every agent you start to read it too. It holds throughout."
- A diff of each agent file against its version before the Task shows that line and nothing else. `comment-sicko` counts as a copied pstack file (NN1).
- Every test that passed before still passes.



## Current Delta
- No agent reads a principle at its start. `comment-sicko` arrives with Plan: The pstack skills.



## How 
- Agents print no 📖 line.

### How out of scope
- none



## Context
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69




## Other Specs
- none
