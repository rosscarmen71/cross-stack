# Spec: map tickets and the folders

## Behaviors
- **Given** a map prototype ticket ends with a pick, **then** its answer names `prototype/<name>/` and says "this computer only"; no branch link.
- **Given** a map research ticket succeeds, **then** the report is saved as `research/<nn>-<topic>.md` with `research/<nn>-<topic>.html` beside it, and the `## Research findings` comment holds the full text, unchanged, plus `Saved: research/<nn>-<topic>.md (and .html), this computer only`.
- **Given** a `/cross-map` chat, **when** `/cross-prototype` writes under `prototype/`, **then** the guard hook allows it; a commit on a `prototype/*` branch is no longer allowed.

## Rules
- N6: the comment's text equals the saved `.md` body.
- N7: research outside a map is unchanged.
- The map's Non-Negotiable "Commit only to the map's PR and to prototype branches" becomes "Commit only to the map's PR".

## Examples
| Input | Expected output |
|-------|-----------------|
| Research: undo finishes | `research/01-undo.md`, `research/01-undo.html`, comment + Saved line |
| Prototype: calendar, pick B | answer: `Prototype: prototype/calendar/ (this computer only)` |

## Not shown in the demo
- Local (file) maps: the same path line instead of `<branch>:<path>`.
