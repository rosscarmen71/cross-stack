# Spec: finding saved prototypes

## Behaviors
- **Given** `prototype/calendar/` (pick) and `prototype/calendar-2/` (note only), and an old `prototype/todo` branch, **when** the user asks to see saved prototypes, **then** all three are listed newest first, the branch one labelled "old branch".
- **Given** the user opens "calendar", **then** `pick.zip` is unpacked to a temporary folder and the pick and note open in the browser; `prototype/` is unchanged.
- **Given** a folder without git, **when** the user asks to see saved prototypes, **then** the folder ones are listed (no "not in a git project" refusal).
- **Given** `/cross-execute` meets an open choice that `prototype/calendar/note.md` answers, **then** it follows that decision and reuses only the parts the note lists as real.

## Rules
- N5: old branch prototypes stay listed and openable.
- Opening never writes inside `prototype/`.

## Examples
| Input | Expected output |
|-------|-----------------|
| "show my saved prototypes" | calendar · calendar-2 · todo (old branch) |
| "open calendar" | browser page with pick B and its note |

## Not shown in the demo
- Fetching old branches from GitHub works as today.
