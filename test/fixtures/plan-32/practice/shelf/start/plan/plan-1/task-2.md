# Sub-plan: Lending

**plan-id:** 1  ·  **task-id:** 1.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 1.1

## Goal
Lend books to members.

## Final State
### Final Verification
- `lend(title, member, card)` marks the book lent to the member, and lending a book that is already lent raises `ValueError`.
- A member can borrow at most 3 books at once: a 4th `lend` raises `ValueError`.
- Lending needs a card number: `lend` with an empty `card` raises `ValueError`.
