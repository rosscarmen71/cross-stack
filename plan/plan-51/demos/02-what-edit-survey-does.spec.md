# Spec: What edit-survey does

Attached to `02-what-edit-survey-does.html` (decision tree). Several matches and no word both end in a numbered list you pick from, then follow the "one survey" branch.

## Behaviors
- **Given** no survey's name contains the word you typed, **when** you run `edit-survey signup`, **then** it says no survey matches, lists the surveys in `survey/`, and opens nothing.
- **Given** a survey file outside any `survey/` folder, **when** you run `edit-survey ~/Downloads/pricing.html` and answer `y`, **then** it copies it to `survey/<today>-pricing.html` and opens the copy for editing, and the original is unchanged.
- **Given** a survey file outside any `survey/` folder, **when** you run `edit-survey ~/Downloads/pricing.html` and answer `n`, **then** nothing is copied or opened.
- **Given** one survey made with the old editor, and a newer draft downloaded from it in Downloads, **when** you run `edit-survey` on it and answer `y` to using the draft, **then** it is moved to the new editor with the draft's words, opened, and the draft is left in Downloads.
- **Given** one survey made with the old editor, and a newer draft downloaded from it in Downloads, **when** you run `edit-survey` on it and answer `n`, **then** it is moved to the new editor with the file's words unchanged, and opened.
- **Given** one survey made with the old editor and no newer draft in Downloads, **when** you run `edit-survey` on it, **then** it is moved to the new editor with its words unchanged, says so, and opens.
- **Given** one survey marked as sent on 2026-12-04, **when** you run `edit-survey` on it, **then** it opens for editing with "Sent on 2026-12-04. Changes here change the copy you sent." on top.
- **Given** one survey, not sent, and a browser, **when** you run `edit-survey login`, **then** it opens in edit mode, ready to type, within 3 seconds, and every keystroke saves into the file.
- **Given** one survey, not sent, and no browser can be opened, **when** you run `edit-survey login`, **then** it prints the link to open and which survey it edits.

## Rules
- Every path changes no file but the survey named, a move to the new editor, or a copy you said yes to.
- The old-editor branch is checked before the sent branch; a moved survey that was sent also shows the "Sent on" note.

## Examples
| Input | Expected output |
|-------|-----------------|
| `edit-survey login`, normal survey | Opens ready to type |
| `edit-survey signup` | No match, list, nothing opened |
| `edit-survey ~/Downloads/pricing.html`, `n` | Nothing copied or opened |

## Not shown in the demo
- The real terminal and browser: see `01-edit-saved-survey.html`.
- Keeping the tab in step with outside changes, and the file-gone and tool-stopped warnings: see demo 01 and its spec.
