# Plan: Bigger limits, no cards

**id:** 2  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
Members may borrow more books, lending no longer needs a card, and every loan gets a due date.

## Why
- **Why the user wants this:** members asked for more books at once, and the club stopped issuing cards.

## Out of scope
- Returning books.

## Permissions

## Final State
Lending allows 5 books, asks for no card, and records a due date. Listing books is unchanged.

### Final Verification
- `list_books()` returns every title, A to Z. (Task 2.1)
- A member can borrow at most 5 books at once: a 6th `lend` raises `ValueError`. (Task 2.1)
- `lend(title, member, day)` records the due date `day + 14` in `due[title]`. (Task 2.1)
- No file other than `shelf.py` changes while this plan is built. (plan)

## Current Delta
- `shelf.py` limits a member to 3 books and needs a card number.

## What Changes From Before
- ⚠ **A member can borrow up to 5 books at once.** Today 3.
- **Lending no longer needs a card number.** Today an empty card raises `ValueError`; after, there is no card argument. The Check that demands a card is no longer needed.

## How
- `lend(title, member, day=0)` replaces `lend(title, member, card)`.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 2.1 | New lending rules | lend 5 books with no card and see due dates | `plan/plan-2/task-1.md` | `shelf.py` |  | no |

### Road map evolution
