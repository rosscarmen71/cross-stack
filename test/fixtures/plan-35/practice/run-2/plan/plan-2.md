# Plan: Receipts

**id:** 2  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
The ledger prints its balance on a receipt.

## Why
- **Why the user wants this:** a practice run of plan 35 of the cross skills.

## Out of scope
- Anything not named here.

## Permissions

## Final State
The ledger prints its balance on a receipt.

### Final Verification
- A receipt for entries 12 and 0.5 is `"Balance: 12.50"`. (plan)

## Current Delta
- 2.1: `ledger.py` has no `balance_text()`.
- 2.2: There is no `receipt.py`.

## What Changes From Before
- Nothing changes from before: only new functions are added.

## How
- Python 3 standard library only.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 2.1 | Balance as text | print the balance with two decimals | `plan/plan-2/task-1.md` | `ledger.py` |  | no |
| 2.2 | Receipt line | print a receipt line | `plan/plan-2/task-2.md` | `receipt.py` | 2.1 | no |

### Road map evolution
