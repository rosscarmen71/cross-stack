# Plan: Balance as text

**id:** 2  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
The ledger can show its balance as text with two decimals.

## Why
- **Why the user wants this:** the balance is printed on a receipt.

## Out of scope
- Currencies.

## Permissions

## Final State
`balance_text()` returns the balance with two decimals.

### Final Verification
- `balance_text()` returns the balance with exactly two decimals: entries 12 and 0.5 give `"12.50"`. (Task 2.1)
- A negative balance keeps its sign: entries 1 and -3 give `"-2.00"`. (Task 2.1)

## Current Delta
- `ledger.py` has no `balance_text()`.

## What Changes From Before
- Nothing changes from before: `balance()` stays as it is.

## How
- One new method on `Ledger`.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 2.1 | Balance as text | print the balance with two decimals | `plan/plan-2/task-1.md` | `ledger.py` |  | no |

### Road map evolution
