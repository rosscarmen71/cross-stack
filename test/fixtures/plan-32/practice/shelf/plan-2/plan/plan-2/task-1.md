# Sub-plan: New lending rules

**plan-id:** 2  ·  **task-id:** 2.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
Lend up to 5 books with no card, with due dates.

## Final State
### Final Verification
- `list_books()` returns every title, A to Z.
- A member can borrow at most 5 books at once: a 6th `lend` raises `ValueError`.
- `lend(title, member, day)` records the due date `day + 14` in `due[title]`.
