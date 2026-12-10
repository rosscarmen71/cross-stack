# Plan: Opening times

**id:** 7  ·  **Date:** 2026-12-09  ·  **Status:** in progress

## Goal
The shop shows its opening hours and the time of every slot.

## Why
- **Why the user wants this:** a practice run of plan 35 of the cross skills.

## Out of scope
- Prices.

## Permissions

## Final State
`open_hours()` and `times()` exist.

### Final Verification
- `open_hours()` is `(9, 17)`. (Task 7.1)
- `times(9, 12)` is `["09:00", "10:00", "11:00"]`, and `times(9, 9)` is `[]`. (Task 7.2)

## Current Delta
- `booking.py` has neither function.

## What Changes From Before
- Nothing changes from before.

## How
- Python 3 standard library only.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 7.1 | Opening hours | see when the shop opens | `plan/plan-7/task-1.md` | `booking.py`<br>`builder-tests/` |  | no |
| 7.2 | Slot times | list the time of every slot | `plan/plan-7/task-2.md` | `booking.py`<br>`builder-tests/` | 7.1 | no |

### Road map evolution
