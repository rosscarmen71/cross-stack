# Plan: Longer stays

**id:** 4  ·  **Date:** 2026-12-12  ·  **Status:** in progress

## Goal
Longer stays are priced right, and a week or more gets 15% off.

## Why
- **Why the user wants this:** guests ask for weekly rates.

## Out of scope
- Seasons.

## Permissions

## Final State
Two nights cost twice one night, and a stay of 7 nights or more costs 15% less.

### Final Verification
- Two nights in a large room cost 200. (Task 4.1)
- No discount under 300: a total of 200 stays 200. (Task 4.1)
- `week_price("small", 7)` is 357: 7 nights of 60, 15% off. (Task 4.2)

## Current Delta
- `booking.py` has no `week_price()`.

## What Changes From Before
- Nothing changes from before.

## How
- One new function in `booking.py`.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 4.1 | Two nights | price a stay of several nights | | `booking.py` |  | no |
| 4.2 | A week | price a week with 15% off | `plan/plan-4/task-2.md` | `booking.py` | 4.1 | no |

### Road map evolution
