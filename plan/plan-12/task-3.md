# Sub-plan: Product code block

**plan-id:** 12  ·  **task-id:** 12.3  ·  **Date:** 2026-12-06  ·  **Status:** in progress

**depends-on:** none


## Goal
Create the hook that, in a chat where `/cross-map` was started, blocks edits to product code and commits of anything but research and prototype files.

## Why
- **Why the user wants this:** Inherited from the plan. The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** Agents writing product code in the middle of a map is the most-reported Wayfinder failure, so a hook enforces the rule and not only instructions.

## Out of scope
- What each session type does (Task 12.4).
- Installing the hook on the user's machine: the README explains it (Task 12.6).

## Permissions
- (From the plan.) Never install the new skill or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- (From the plan.) Every test uses a throwaway project. Never test on the real `plan/` folder, because making a map from an existing plan sets that plan to `discarded`.


## Final State
`agents/hooks/guard-cross-map.py` exists, ready for the frontmatter of `skills/cross-map/SKILL.md` to run (Task 12.5).

### Final Verification
- **Demo:** `plan/plan-12/task-3-demos/01-map-hook.html` (made with the `decision-tree` playbook). What the hook allows and refuses.
- **Spec:** `plan/plan-12/task-3-demos/01-map-hook.spec.md`. The same behaviors and the exact folders.
- **Non-negotiable:** no session writes product code. **Verify by:** feed the hook an edit to a file outside the allowed folders; it exits 2, and the message says to open a new chat to build.
- **Non-negotiable:** cross-map commits and pushes only research and prototype files, each to its own branch, and never opens a PR. **Verify by:** feed the hook `git commit` and `git push` on the user's branch and `gh pr create`; each exits 2. On a `research/` or `prototype/` branch, commit and push exit 0.


## Current Delta
- No hook covers a skill's own chat.
- `agents/hooks/guard-verification-layer.py` is the pattern for a hook run from an agent's frontmatter.


## How
- It runs from the skill's own frontmatter and stays on for the rest of the chat.
- Whether it reaches agents started from the chat is tested before anything relies on it. Tested 2026-12-07 on Claude Code 2.1.197: it does not, so `SKILL.md` passes the rule on to those agents.
- The hook resolves `..` and links before it compares paths.

### How out of scope
- Changing `guard-verification-layer.py`.


## Context
- None specific to this `Task`.


## Other Specs
- None.
