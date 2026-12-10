# Sub-plan: Slot labels

**plan-id:** 7  ·  **task-id:** 7.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 

## Goal
`label(hour)` gives the slot's label with two digits.

## Out of scope
- Anything not named here.

## Final State
`label(hour)` gives the slot's label with two digits.

### Final Verification
- `label(9)` is `"09:00"` and `label(14)` is `"14:00"`.
- `label(24)` raises `ValueError`.

## Current Delta
- `booking.py` has no `label`.

## How
- Add `label(hour)` to `booking.py`.
