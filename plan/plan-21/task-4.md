# Sub-plan: The docs

**plan-id:** 21  ·  **task-id:** 21.4  ·  **Date:** 2026-12-08  ·  **Status:** approved

**depends-on:** 

## Goal
The glossary's "Door" includes naming it in words, and a decision record explains the lock and side door.

## Why
- **Why the user wants this:** inherited from plan 21.
- **Why this result:** inherited from plan 21: offers only when a door's job clearly fits, because without a skill Claude can "be simpler and just behave like normal for simple things".
- **Why this approach:** the user chose a lock plus a side door (option B) over a written rule only or a guard on reading.

## Out of scope
- Any other glossary term or decision record.

## Permissions
- None beyond plan 21.

## Final State
`GLOSSARY.md` and `docs/adr/` describe doors as plan 21 builds them.

### Final Verification
- `plan/plan-21/task-4-demos/01-docs-draft.spec.md`: the new "Door" text and the decision record. Made with the `spec` playbook.

## Current Delta
- `GLOSSARY.md` "Door" leaves out naming it in words. No decision record covers the lock.

## How 
- Change only the "Door" entry in `GLOSSARY.md`, and add one decision record numbered after the highest in `docs/adr/` when built.

### How out of scope
- Changing what a door does once it is open.

## Context
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76

## Other Specs
- File scope: `GLOSSARY.md`, `docs/adr/<next>-doors-are-locked-and-opened-by-reading-their-instructions.md` (new)
