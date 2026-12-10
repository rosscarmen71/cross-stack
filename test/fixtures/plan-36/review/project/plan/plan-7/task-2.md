# Sub-plan: Give events a time and a color

**plan-id:** 7  ·  **task-id:** 7.2  ·  **Status:** in progress

**After this you can:** run `python3 agenda.py` and see each of today's events with its time and its color.

## Goal
Each event in today's list shows its time first, then its name, then its color.

## Why
- **Why the user wants this:** they want to see at a glance when each event is and what kind of event it is.

## Out of scope
- Themes, dark mode or any other change to how the list looks.
- Adding, editing or removing events.

## Final State
Every event has a time and a color, and `python3 agenda.py` prints them.

### Final Verification
- `plan/plan-7/task-2-demos/01-time-and-color.spec.md`.

## How
- Give each event in `EVENTS` a time and a color, and print `<time>  <name>  [<color>]` for each.
