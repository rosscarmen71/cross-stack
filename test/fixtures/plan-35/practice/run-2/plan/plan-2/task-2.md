# Sub-plan: Receipt line

**plan-id:** 2  ·  **task-id:** 2.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 2.1

## Goal
`receipt(ledger)` is `"Balance: "` and the balance text.

## Out of scope
- Anything not named here.

## Final State
`receipt(ledger)` is `"Balance: "` and the balance text.

### Final Verification
- A ledger with 12 and 0.5 gives `"Balance: 12.50"`.

## Current Delta
- There is no `receipt.py`.

## How
- A new module `receipt.py` that uses `balance_text()`.
