# Spec: Open a saved survey as the email reads

Attached to `01-read-saved-survey.html` (interactive prototype).

## Behaviors
- **Given** `survey/2026-12-11-login.html` exists, **when** you run `read-survey login`, **then** it prints "Opened survey/2026-12-11-login.html to read." and a browser tab opens on that survey in read mode within 3 seconds of Enter.
- **Given** the read view is open, **then** it shows exactly what edit mode's "Preview email" shows for the same file: the subject line, then every page, section and question ticked "Include this in the survey", in order, with pictures, `[ ]` options, answer boxes, follow-ups and sources; nothing that is not ticked.
- **Given** the read view is open, **then** there is no box to type in, no sidebar, no add, delete, move or upload button, and no draft buttons; the only buttons are "Copy email text" and "Download all pictures", and "Copy email text" gives the same text, byte for byte, as edit mode's.
- **Given** the read view is open, **then** a line on top reads "Read only. To change it, run edit-survey <name>.", with the survey's file name without `.html`.
- **Given** two surveys whose names contain "log", **when** you run `read-survey log`, **then** it lists them numbered, asks "Which one? (1-2):", and opens the one whose number you type.
- **Given** surveys in `survey/`, **when** you run `read-survey` with no word, **then** it lists every survey newest first, numbered, and opens the one you pick; an empty or out-of-range answer opens nothing and says so.
- **Given** no survey's name contains the word, **when** you run `read-survey signup`, **then** it prints "No survey matches "signup"." and the surveys that are there, and opens nothing.
- **Given** the read view is open, **when** the survey's file changes (an edit tab, Claude, a text editor), **then** within 2 seconds the view shows the new email and "Updated: this survey was changed." for a few seconds.
- **Given** a survey whose block starts with `// Sent: 2026-12-04`, **when** you open it, **then** "Sent on 2026-12-04." shows on top.
- **Given** an old-editor survey (it has `STORE_KEY`), **when** you open it, **then** it shows in read mode with "This survey uses the old editor. edit-survey <name> moves it to the new one." on top, and its file is unchanged.
- **Given** a survey file outside any `survey/` folder, **when** you run `read-survey ~/Downloads/pricing.html`, **then** it opens in read mode as is, with no offer to copy it.
- **Given** a file with no `SURVEY CONTENT` block, **when** you run `read-survey ~/Downloads/notes.html`, **then** it prints "~/Downloads/notes.html isn't a survey." and opens nothing.
- **Given** the read view is open, **when** its file is deleted or renamed, **then** "This survey's file is gone." shows on top and the view keeps what it last showed.
- **Given** a read view whose survey tool is no longer running, **then** "The survey tool stopped. Run read-survey <name> to see changes." shows on top.
- **Given** no browser can be opened, **when** you run `read-survey login`, **then** it prints "Couldn't open a browser. Open this link to read <path>:" and the link.

## What the prototype fakes
- The email is a short made-up survey; the real view draws the survey's own content with the template's `preview()`.
- The terminal and timing are simulated; "within 2 seconds" and "within 3 seconds" hold on a normal laptop with nothing else running.
- The buttons only show a note; the real ones copy and download as edit mode does.

## Rules
- `read-survey` and the read view change no file; a read link can never save.
- Only Python 3's standard library and a browser, on macOS, Linux and Windows; no internet, account or Claude.
