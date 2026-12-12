# Spec: saving a prototype in prototype/

## Behaviors
- **Given** a git project, **when** the user picks B of "calendar", **then** `<git top folder>/prototype/calendar/` holds `note.md` and `pick.zip` (B packed), `/prototype/` is in `.git/info/exclude`, no branch is made and nothing is pushed.
- **Given** the user rejects every version, **when** it saves, **then** only `prototype/calendar/note.md` is written.
- **Given** `prototype/calendar/` exists (even empty), **when** "calendar" is saved again, **then** it goes in `prototype/calendar-2/` and the first folder is untouched.
- **Given** a folder without git, **when** the user picks B, **then** it saves to `prototype/calendar/` without asking.
- **Given** the chat ends with no verdict, **then** nothing is saved and `info/exclude` is unchanged.
- **Given** the user said not to keep the code, **then** only `note.md` is written.

## Rules
- N1: a saved prototype never makes the project's tests, lint or build fail (sample project with `tsc`, jest, ESLint).
- N2: nothing under `prototype/` is ever committed or pushed; `git status` is clean after a save.
- N3: an existing prototype folder is never replaced or changed.
- N4: nothing else in the project changes: other files, the git index and branches are identical before and after.
- The note's "Open it again" says to ask to see the prototype; it gives no `git archive` recipe.

## Examples
| Input | Expected output |
|-------|-----------------|
| pick B of calendar, git project | `prototype/calendar/{note.md,pick.zip}`, `git status` clean |
| reject all | `prototype/calendar/note.md` |
| calendar again | `prototype/calendar-2/` |
| started in `src/` subfolder | `prototype/` at the git top folder |

## Not shown in the demo
- The exact layout inside `pick.zip` (the pick's files at its root).
