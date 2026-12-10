# Plan: Move this project's tests

**id:** 9  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
This project's Checks, filed by plan, move into one set, all at once, with none lost or weakened.

## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them.

## Out of scope
- Fixing a real bug the move finds.

## Permissions
- A moved file may change only its `import` lines, `python3 -m test.<module>` commands and path text that names a moved file or its Evidence folder. Any other change is a repair.

## Final State
The Checks live in one set: `test/coverage/layer.md`, one Coverage Map per Area, and Check files in Area folders. The move is one PR holding only the move.

### Final Verification
- `check-move test --before <commit before the move> --table plan/plan-9/sorting.md` exits 0 and prints `0 missing`.
- `check-coverage-maps test` exits 0.
- `test/` has no `plan_<n>/` folder and no `plan-<n>-coverage.md`.

## Current Delta
- Filed by plan: `test/plan_1/`, `test/plan_2/`, `test/plan-1-coverage.md`, `test/plan-2-coverage.md`. `test/test_rules.py` is an ordinary test.

## What Changes From Before
- ⚠ Checks that only held while their plan was built, and Checks whose subject is gone, are deleted, each with a row saying why.

## How
- Follow `/cross-verification`'s `move.md`, The whole project.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 9.1 | The move | find every Check by Area | | `test/`, `plan/plan-9/sorting.md` |  | no |

### Road map evolution
