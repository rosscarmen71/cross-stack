# Spec: What new-survey does

Attached to `02-what-new-survey-does.html` (decision tree).

## Behaviors
- **Given** you run `new-survey` with no name and it asks for one, **when** you press Enter without typing a name, **then** nothing is made and it prints “No name given. Nothing was made.”
- **Given** the name has no letters or digits, such as `new-survey "???"`, **when** you press Enter, **then** nothing is made and it says the name needs letters or digits, with an example.
- **Given** you run `new-survey login` inside a project, even from a subfolder and a survey called login was already made today, **when** you press Enter, **then** it makes `2026-12-11-login-2.html (or -3 …)` in `survey/` in the project's top folder, leaves the existing survey untouched, and opens it in the browser in edit mode on the empty subject line.
- **Given** you run `new-survey login` inside a project, even from a subfolder and a survey called login was already made today and no browser can be opened, **when** you press Enter, **then** it makes `2026-12-11-login-2.html (or -3 …)` in `survey/` in the project's top folder, leaves the existing survey untouched, and prints the file's path and how to open it.
- **Given** you run `new-survey login` inside a project, even from a subfolder and no survey called login was made today, **when** you press Enter, **then** it makes `2026-12-11-login.html` in `survey/` in the project's top folder and opens it in the browser in edit mode on the empty subject line.
- **Given** you run `new-survey login` inside a project, even from a subfolder and no survey called login was made today and no browser can be opened, **when** you press Enter, **then** it makes `2026-12-11-login.html` in `survey/` in the project's top folder and prints the file's path and how to open it.
- **Given** you run `new-survey login` outside any project and a survey called login was already made today, **when** you press Enter, **then** it makes `2026-12-11-login-2.html (or -3 …)` in `survey/` in the current folder and says so, leaves the existing survey untouched, and opens it in the browser in edit mode on the empty subject line.
- **Given** you run `new-survey login` outside any project and a survey called login was already made today and no browser can be opened, **when** you press Enter, **then** it makes `2026-12-11-login-2.html (or -3 …)` in `survey/` in the current folder and says so, leaves the existing survey untouched, and prints the file's path and how to open it.
- **Given** you run `new-survey login` outside any project and no survey called login was made today, **when** you press Enter, **then** it makes `2026-12-11-login.html` in `survey/` in the current folder and says so and opens it in the browser in edit mode on the empty subject line.
- **Given** you run `new-survey login` outside any project and no survey called login was made today and no browser can be opened, **when** you press Enter, **then** it makes `2026-12-11-login.html` in `survey/` in the current folder and says so and prints the file's path and how to open it.

## Rules
- It never writes over a file that already exists.
- If it stops partway, no half-made file is left in `survey/`.
- It needs no internet, no account and no Claude.
- The file name is `<yyyy-mm-dd>-<name>.html`, using the day the survey is made. The name keeps only letters, digits and dashes, in lower case.
- The name fills in nothing inside the survey.

## Examples
| Input | Expected output |
|-------|-----------------|
| `new-survey login` in `~/my-app`, no survey yet | `~/my-app/survey/2026-12-11-login.html`, opened in edit mode |
| `new-survey login` again the same day | `~/my-app/survey/2026-12-11-login-2.html`; the first file is unchanged |
| `new-survey "Login & 2FA?"` in `~/my-app/src` | `~/my-app/survey/2026-12-11-login-2fa.html` |
| `new-survey gym` in `~` (no project) | `~/survey/2026-12-11-gym.html`, plus a line saying it is not in a project |
| `new-survey`, then Enter with no name | nothing made; "No name given. Nothing was made." |
| `new-survey "???"` | nothing made; it says the name needs letters or digits |

## Not shown in the demo
- What the survey looks like once it opens, and how typing is saved: see `01-new-blank-survey.html` and its spec.
- "In a project" means inside a git repository; its top folder is the repository's top folder.
