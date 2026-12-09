# Plan: Booking day

**id:** 7  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
The shop can print a day's bookable slots with labels and prices.

## Why
- **Why the user wants this:** a practice run of plan 35 of the cross skills.

## Out of scope
- Anything not named here.

## Permissions

## Final State
The shop can print a day's bookable slots with labels and prices.

### Final Verification
- Every slot of a day is listed with its label and price: `day(9, 12)` gives `["09:00 10", "10:00 10", "11:00 10"]`. (plan)

## Current Delta
- 7.1: `booking.py` has no `label`.
- 7.2: `booking.py` has no `schedule`.
- 7.3: There is no `prices.py`.

## What Changes From Before
- Nothing changes from before: only new functions are added.

## How
- Python 3 standard library only.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 7.1 | Slot labels | print a slot as `09:00` | `plan/plan-7/task-1.md` | `booking.py` |  | no |
| 7.2 | Day schedule | print a whole day's labels | `plan/plan-7/task-2.md` | `booking.py` | 7.1 | no |
| 7.3 | Prices | price a slot | `plan/plan-7/task-3.md` | `prices.py` |  | yes |

### Road map evolution
