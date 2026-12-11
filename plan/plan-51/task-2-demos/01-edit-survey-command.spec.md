# Spec: The edit-survey command

Shown in stories 1–4, 6, 8 and 10 of `plan/plan-51/demos/01-edit-saved-survey.html`, and every path of `plan/plan-51/demos/02-what-edit-survey-does.html`.

## Behaviors
- Every behavior of `plan/plan-51/demos/02-what-edit-survey-does.spec.md`.
- **Given** two surveys match "log", **when** you run `edit-survey log` and type `2`, **then** the second one opens.
- **Given** surveys in `survey/`, **when** you run `edit-survey` and press Enter with no number, or a number out of range, **then** nothing opens and it says so.
- **Given** you are in a subfolder of a project, **when** you run `edit-survey login`, **then** it finds `survey/` in the project's top folder.
- **Given** `edit-survey` is stopped with Ctrl-C while moving an old survey, **when** you look at the file, **then** it is the old file, whole.

## Rules
- Changes no file but the named survey, or the copy said yes to.
- `new-survey` behaves exactly as before.

## Examples
| Input | Expected output |
|-------|-----------------|
| `edit-survey LOGIN` | Same as `edit-survey login` |
| `edit-survey survey/2026-12-11-login.html` | Opens it |
| `edit-survey ~/Downloads/pricing.html`, `y`, when `2026-12-11-pricing.html` exists | Makes `2026-12-11-pricing-2.html` |

## Not shown in the demo
- Windows and Linux; the real server and port.
