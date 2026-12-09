# Sub-plan: The rules file

**plan-id:** 21  ·  **task-id:** 21.1  ·  **Date:** 2026-12-08  ·  **Status:** approved

**depends-on:** 

## Goal
One always-loaded file lists every door with its one job, sorts every other skill as a part, and holds the rules for when a door opens and when it is offered. The README's install steps link it into `~/.claude/rules/`.

## Why
- **Why the user wants this:** inherited from plan 21.
- **Why this result:** inherited from plan 21: offers only when a door's job clearly fits, because without a skill Claude can "be simpler and just behave like normal for simple things".
- **Why this approach:** the user chose a lock plus a side door (option B) over a written rule only or a guard on reading.

## Out of scope
- Locking the doors and changing their steps (Task 21.2).
- The test (Task 21.3).

## Permissions
- None beyond plan 21.

## Final State
Any chat, in any project, of anyone who followed the README's install steps, has the door rules in Claude's context.

### Final Verification
- `plan/plan-21/task-1-demos/01-rules-file-draft.spec.md`: the rules file as Claude will read it, with every door, the four ways in and the offer rules. Made with the `spec` playbook.
- Every rule about offers in plan 21's Final Verification is in the file, including non-negotiables 4, 5 and 6.
- After the README's install steps, `~/.claude/rules/cross-doors.md` links to `rules/cross-doors.md` in this repo.

## Current Delta
- No always-loaded rule about doors exists. `README.md` "Install" links skills, agents and hooks only.

## How 
- New file `rules/cross-doors.md`, written as in the demo.
- `README.md`: add the linking line to "Install" (`mkdir -p ~/.claude/rules` and `ln -sf "$PWD/rules/cross-doors.md" ~/.claude/rules/cross-doors.md`), and one short part saying how a door opens and when Claude offers one.

### How out of scope
- Changing what a door does once it is open.

## Context
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76

## Other Specs
- File scope: `rules/cross-doors.md` (new), `README.md`
