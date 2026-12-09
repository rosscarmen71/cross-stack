# Sub-plan: Lock every door, and open it by reading

**plan-id:** 21  ·  **task-id:** 21.2  ·  **Date:** 2026-12-08  ·  **Status:** approved

**depends-on:** 21.1

## Goal
Every door sets Claude Code's lock, and every step or build agent that starts a door opens it by reading its `SKILL.md`, so nothing that works today breaks. The descriptions that invite starting a door by itself lose those lines.

## Why
- **Why the user wants this:** inherited from plan 21.
- **Why this result:** inherited from plan 21: offers only when a door's job clearly fits, because without a skill Claude can "be simpler and just behave like normal for simple things".
- **Why this approach:** the user chose a lock plus a side door (option B) over a written rule only or a guard on reading.

## Out of scope
- The rules file (Task 21.1), the test (Task 21.3) and the docs (Task 21.4).
- Any other change to these skills. Lines change only where the demo shows.

## Permissions
- None beyond plan 21.

## Final State
No door can be started by Claude through the Skill tool, every door that starts another as a step still does without asking, and a door named or accepted by the user opens.

### Final Verification
- `plan/plan-21/task-2-demos/01-changed-lines.spec.md`: every line that changes, before and after. Made with the `spec` playbook.
- Plan 21's non-negotiables 1, 2 and 3, checked in fresh chats as the plan says.

## Current Delta
- Only `/cross-plan` and `/cross-map` have the lock. Steps in `/cross-map`, the interview wrappers and `/cross-plan` start doors with the Skill tool, which the lock refuses. See plan 21's Current Delta.

## How 
- Make exactly the changes in the demo, keeping every other word.
- Build on GitHub's `main`, which has `skills/cross-prototype/`.

### How out of scope
- Changing what a door does once it is open.

## Context
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76

## Other Specs
- File scope: the `SKILL.md` of `cross-mode`, `cross-execute`, `cross-verification`, `cross-research`, `cross-prototype`, `grill-what`, `grill-how`, `grill-non-negotiables`, `grill-what-with-docs`, `grill-how-with-docs`, `third-party/matt_pocock/grilling`; `skills/cross-map/SKILL.md`, `skills/cross-map/playbooks/grill.md`, `prototype.md`, `research.md`; `skills/cross-plan/SKILL.md`; `agents/*/AGENT.md`
