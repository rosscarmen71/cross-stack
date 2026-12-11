# Spec: /cross-survey, before and after this plan

Attached to `03-cross-survey-before-after.slides.html` (slides).

## Behaviors
- **Given** you ask /cross-survey for a new survey, **when** Claude generates it, **then** it makes the file by running `new-survey <name>`, fills in only the template's survey content block, and opens it with `edit-survey`.
- **Given** a survey job ends with a survey to look at, **when** Claude ends the job, **then** the survey is open with `edit-survey`, and Claude does not tell you to click "Save draft to file".
- **Given** the survey is open in your tab and you have typed in it, **when** you ask Claude for a change, **then** Claude reads the survey's file, which holds your typing, makes the change there, and your tab shows it by itself.
- **Given** a survey made with the old editor, **when** Claude is asked to change it, **then** Claude opens it with `edit-survey` first, so it is moved to the new editor (and any newer draft in Downloads is offered to you there), then reads the file.

## Rules
- `skills/cross-survey/SKILL.md` no longer tells Claude to copy the template, set `STORE_KEY`, look in Downloads for drafts, or open surveys with the system's open command.
- Survey file names follow `new-survey`: `survey/<yyyy-mm-dd>-<name>.html`; finding a survey the user names uses the same matching as `edit-survey`.
- The rest of /cross-survey (its rules, playbooks' other steps, the "Sent:" mark, overwrite or new copy) is unchanged.

## Examples
| Input | Expected output |
|-------|-----------------|
| "/cross-survey a survey on how people log in" | `survey/2026-12-11-login.html` made with `new-survey`, filled, opened with `edit-survey` |
| "add a question about resetting passwords", tab open | Q4 in the file; tab shows it with "Updated: …" |

## Not shown in the demo
- The exact new wording of `SKILL.md` and of each playbook that mentions opening or reading a survey.
- Claude running the tools when the user has no browser: the link printed by `edit-survey` is passed on in the reply.
