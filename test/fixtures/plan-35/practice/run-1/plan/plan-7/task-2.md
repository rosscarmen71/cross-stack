# Sub-plan: Day schedule

**plan-id:** 7  ·  **task-id:** 7.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 7.1

## Goal
`schedule(open, close)` gives the label of every slot, using `label`.

## Out of scope
- Anything not named here.

## Final State
`schedule(open, close)` gives the label of every slot, using `label`.

### Final Verification
- `schedule(9, 12)` is `["09:00", "10:00", "11:00"]`.
- `schedule(9, 9)` is `[]`.

## Current Delta
- `booking.py` has no `schedule`.

## How
- Add `schedule` to `booking.py`, built on `label`.
