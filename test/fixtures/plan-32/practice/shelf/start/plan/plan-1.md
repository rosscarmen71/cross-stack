# Plan: Books and lending

**id:** 1  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
`shelf.py` keeps a list of books and lends them to members.

## Why
- **Why the user wants this:** a small club library wants to stop using paper.

## Out of scope
- Returning books.

## Permissions

## Final State
`shelf.Shelf` adds and lists books and lends them, with a limit and a card number.

### Final Verification
- `Shelf().add_book(title)` adds a book, and `list_books()` returns every title, A to Z. (Task 1.1)
- `lend(title, member, card)` marks the book lent to the member, and lending a book that is already lent raises `ValueError`. (Task 1.2)
- A member can borrow at most 3 books at once: a 4th `lend` raises `ValueError`. (Task 1.2)
- Lending needs a card number: `lend` with an empty `card` raises `ValueError`. (Task 1.2)

## Current Delta
- `shelf.py` is empty.

## What Changes From Before
- Nothing changes from before: the project has no behavior yet.

## How
- One class, `Shelf`, in `shelf.py`.

## Context

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Books | add and list books | `plan/plan-1/task-1.md` | `shelf.py` |  | no |
| 1.2 | Lending | lend books | `plan/plan-1/task-2.md` | `shelf.py` | 1.1 | no |

### Road map evolution
