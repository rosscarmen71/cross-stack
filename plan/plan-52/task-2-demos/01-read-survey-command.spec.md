# Spec: The read-survey command

The behaviors of Task 52.2, shown in stories 1, 2, 3, 4, 8 and 9 of `plan/plan-52/demos/01-read-saved-survey.html`.

## Behaviors
- **Given** one survey whose name contains "login", **when** you run `read-survey login`, **then** it prints "Opened <path> to read." and opens its read link within 3 seconds.
- **Given** several matches, **then** a numbered list and "Which one? (1-n):"; **given** no word, **then** every survey in `survey/`, newest first; **given** no match, **then** "No survey matches "<word>"." with the list, and nothing opened; an empty or out-of-range answer opens nothing and says so.
- It looks in `survey/` in the project's top folder, also from a subfolder; outside any project, in `survey/` in the current folder, as `edit-survey` does.
- **Given** a full path to a survey anywhere, **then** it opens it as is; **given** a file with no `SURVEY CONTENT` block, **then** "<path> isn't a survey." and nothing opened.
- **Given** no browser, **then** it prints the link and which survey it shows.
- **Given** any run, **then** no file is created or changed, except the survey server's own state as plan 49 has it.
- The README's tools tree and "Commands you run in your own terminal" list `read-survey` with its alias line for zsh, bash and PowerShell; `docs/read-survey.md` describes it and `docs/README.md` links it.
