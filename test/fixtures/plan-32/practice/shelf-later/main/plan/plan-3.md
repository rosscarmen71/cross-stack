# Plan: Reservations

**id:** 3  ·  **Date:** 2026-11-25  ·  **Status:** in progress

## Goal
Members can reserve a book and cancel a reservation.

## Final State
### Final Verification
- A reserved book is lent only to the member who reserved it. (Task 3.1)
- `cancel_reservation(title)` frees a reserved book for anyone. (Task 3.2)

## What Changes From Before
- Nothing changes from before.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 3.1 | Reserve | reserve a book | `plan/plan-3/task-1.md` | `shelf.py` |  | no |
| 3.2 | Cancel a reservation | cancel a reservation | `plan/plan-3/task-2.md` | `shelf.py` | 3.1 | no |

### Road map evolution
- 2026-11-28: Task 3.1 merged into main on its own, at the user's request. Task 3.2 is on the Plan Branch `cross/plan-3` only.
