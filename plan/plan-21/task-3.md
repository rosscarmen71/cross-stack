# Sub-plan: Catch later doors

**plan-id:** 21  ·  **task-id:** 21.3  ·  **Date:** 2026-12-08  ·  **Status:** approved

**depends-on:** 21.1, 21.2

## Goal
A test fails when a skill is sorted as neither a door nor a part, when a door lacks the lock, or when a door's description invites starting it by itself.

## Why
- **Why the user wants this:** inherited from plan 21.
- **Why this result:** inherited from plan 21: offers only when a door's job clearly fits, because without a skill Claude can "be simpler and just behave like normal for simple things".
- **Why this approach:** the user chose a lock plus a side door (option B) over a written rule only or a guard on reading.

## Out of scope
- Checking that Claude obeys the rules in a chat. Plan 21's chat checks do that.

## Permissions
- None beyond plan 21.

## Final State
A door added later that skips the rule cannot pass the project's tests.

### Final Verification
- `plan/plan-21/task-3-demos/01-test-output.spec.md`: what the test checks and the message for each failure. Made with the `spec` playbook.
- Plan 21's how non-negotiable: a test skill with no lock, or not sorted, makes the test fail.

## Current Delta
- No test in `test/` looks at a skill's settings.

## How 
- New file `test/test_doors.py`, reading the doors and parts from `rules/cross-doors.md`, run with the project's other tests.

### How out of scope
- Changing what a door does once it is open.

## Context
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76

## Other Specs
- File scope: `test/test_doors.py` (new)
