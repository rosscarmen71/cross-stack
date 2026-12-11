# Spec: Read mode in the survey page and server

The behaviors of Task 52.1, shown in stories 5, 6, 7 and 8 of `plan/plan-52/demos/01-read-saved-survey.html`.

## Behaviors
- **Given** a read link from the survey server, **when** it is opened, **then** the page shows only the email (as edit mode's "Preview email" does), the "Read only. To change it, run edit-survey <name>." line, and the "Copy email text" and "Download all pictures" buttons.
- **Given** a read link, **when** any save is sent with its key, **then** the server refuses it and the file is unchanged.
- **Given** a read view open, **when** its file changes, **then** within 2 seconds the email is redrawn with "Updated: this survey was changed."
- **Given** `// Sent: <date>` as the block's first line, **then** "Sent on <date>." shows on top.
- **Given** an old-editor survey, **then** the server serves its content inside the current template, the page shows the old-editor note, and the file is unchanged.
- **Given** the file gone, **then** "This survey's file is gone."; **given** the server stopped, **then** "The survey tool stopped. Run read-survey <name> to see changes."
- **Given** a read key for one file, **when** it is used to ask for another file, **then** the server refuses.
