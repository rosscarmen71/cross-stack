# Sub-plan: Balance as text

**plan-id:** 2  ·  **task-id:** 2.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
`balance_text()` with two decimals.

## Final State
### Final Verification
- `balance_text()` returns the balance with exactly two decimals: entries 12 and 0.5 give `"12.50"`.
- A negative balance keeps its sign: entries 1 and -3 give `"-2.00"`.
