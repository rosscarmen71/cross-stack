# Sub-plan: Slot times

**plan-id:** 7  ·  **task-id:** 7.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 7.1

## Goal
`times(open, close)` lists the time of every slot, one per hour, as `HH:00`.

## Out of scope
- Changing `open_hours()` or its Builder Tests.

## Final State
### Final Verification
- `times(9, 12)` is `["09:00", "10:00", "11:00"]`.
- `times(9, 9)` is `[]`.

## How
- Add `times` to `booking.py`.
