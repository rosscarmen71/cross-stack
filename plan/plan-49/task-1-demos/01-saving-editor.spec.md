# Spec: An editor that saves into its file

Points to `plan/plan-49/demos/01-new-blank-survey.html` (steps 1, 2, 3 and 7 of its things to try).

## Behaviors
- **Given** a copy of the template opened through `serve-survey.py`, **when** it loads, **then** the bar shows "Saves as you type", every `<…>` box is empty with its words as a grey hint, and the ready-made wording is text.
- **Given** a survey opened through the server, **when** you type in any box, **then** the file on disk holds what you typed within 1 second and the bar shows "Saved ✓".
- **Given** you typed a subject and closed the tab, **when** you open the same file through the server again, **then** the subject is there.
- **Given** a survey file, **when** you open it from disk (double-click, or `file://`), **then** the warning "Changes here aren't saved. To edit it, open it with the edit tool." is on top, and after typing and reopening, the file is unchanged.
- **Given** two survey files, **when** you open each through the server, **then** each shows only its own text.
- **Given** a survey with only its subject filled in, **when** you open Preview email or Copy email text, **then** no hint text appears.
- **Given** the server is running, **when** a save arrives without the token, or for a path that is not an `.html` file directly in a `survey/` folder, **then** it is refused and no file changes.
- **Given** a survey whose `SURVEY CONTENT` block starts with `// Sent: 2026-12-11`, **when** you edit it through the server, **then** the `// Sent:` line, `FIGURES` and `OPTIONS` are unchanged.

## Rules
- The top bar has no "Save draft to file" or "Load draft from file" button.
- The template has no example picture and no example wording or picture options.
- Only Python 3's standard library.

## Examples
| Input | Expected output |
|-------|-----------------|
| `python3 skills/cross-survey/tools/serve-survey.py ~/my-app/survey/2026-12-11-login.html` | the survey opens in the browser, ready to edit |
| the same command for `~/my-app/notes.html` | refused: not in a `survey/` folder |

## Not shown in the demo
- The demo fakes the file system; the real file is checked on disk.
