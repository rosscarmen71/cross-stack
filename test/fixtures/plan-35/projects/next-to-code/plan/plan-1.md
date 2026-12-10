# Plan: Slot labels

**id:** 1  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
`label(hour)` returns `"09:00"` for 9.

## Why
- **Why the user wants this:** a sample project for plan 35 of the cross skills.

## Out of scope
- Everything else.

## Permissions

## Final State
`label(hour)` returns `"09:00"` for 9.

### Final Verification
- `label(9)` is `"09:00"`. (Task 1.1)

## Current Delta
- `src/booking.ts` has no `label`.

## What Changes From Before
- Nothing changes from before.

## How
- One small change.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Slot labels | print slot labels | `plan/plan-1/task-1.md` | `src/booking.ts` |  | no |

### Road map evolution
