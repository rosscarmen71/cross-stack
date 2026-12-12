# Spec: where prototypes and map research are saved

## Prototypes
- `/cross-prototype` saves a pick and its note, or only the note, in `<project root>/prototype/<name>/`: `note.md` (readable) and, when code is kept, `pick.zip` (the pick packed into one file, so no test runner, linter or builder reads it). It makes no branch and pushes nothing. `<project root>` is the git top folder, even when started from a subfolder.
- `<name>` is the prototype's name. If `prototype/<name>/` already exists, the next is `<name>-2`, then `<name>-3`, and so on. An existing folder is never overwritten.
- A chat that ends with no verdict saves nothing, as today.
- In a git project, `prototype/` is skipped by git on this computer only (the same way `research/` is), so `git status` shows nothing new and no tracked file changes.
- In a folder with no git, it saves to `prototype/<name>/` without asking.
- A saved prototype never makes the project's own tests, lint or build fail, even when the prototype has errors. Checked on a small sample code project with a test runner, a linter and a build step.
- The code is kept without asking, unless the user said not to (as today).

## Finding saved prototypes
- "Show my saved prototypes" lists every folder under `prototype/`, and every old `prototype/<name>` branch, labelled "old branch". Either kind opens its pick and note in the browser; a folder pick is unpacked to a temporary folder to open it, and `prototype/` is never changed by opening.
- `/cross-execute` looks for a saved decision in `prototype/` first, and old branches too.
- A map prototype ticket's answer links to `prototype/<name>/` and says it is on this computer only.

## Map research
- When a map research ticket succeeds, the report is saved as `research/<nn>-<topic>.md` with its Report Page `research/<nn>-<topic>.html` beside it, numbered as "save that" numbers them.
- The ticket's `## Research findings` comment keeps the full text, unchanged, and adds one line: `Saved: research/<nn>-<topic>.md (and .html), this computer only`.
- Research outside a map keeps working as today.

## Examples
| You do | You get |
|---|---|
| Pick B of a calendar prototype | `prototype/calendar/note.md` + `pick.zip`; no branch |
| Reject all versions | `prototype/calendar/note.md` only |
| Prototype a calendar again later | `prototype/calendar-2/` |
| A map research ticket on undo finishes | `research/01-undo.md`, `research/01-undo.html`; the ticket still holds the text |
| `git status` after either | clean |
