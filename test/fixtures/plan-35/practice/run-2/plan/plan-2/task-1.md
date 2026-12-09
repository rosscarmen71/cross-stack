# Sub-plan: Balance as text

**plan-id:** 2  ·  **task-id:** 2.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 

## Goal
`balance_text()` returns the balance with exactly two decimals.

## Out of scope
- Anything not named here.

## Final State
`balance_text()` returns the balance with exactly two decimals.

### Final Verification
- Entries 12 and 0.5 give `"12.50"`.
- Entries 1 and -3 give `"-2.00"`.

## Current Delta
- `ledger.py` has no `balance_text()`.

## How
- One new method on `Ledger`.
