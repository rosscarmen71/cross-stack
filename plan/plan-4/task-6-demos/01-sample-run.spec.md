# Spec: A worked sample run

## Behaviors
- **Given** the user types `/cross-prototype how does the Plan View refresh when the plan file changes?`, **when** the run starts, **then** it states the what in one sentence instead of running an interview (no demo, clear request), and no file exists in `$TMPDIR/cross-prototype/` until the user says yes to the ask-first message.
- **Given** the ask-first message, **when** it is shown, **then** it has each option, REAL/DUMMY per option, a size estimate, a one-line "why N", the one-sentence what, and yes / no / change.
- **Given** a yes, **when** the options are built, **then** each one runs from its one-line command in current Chrome and Safari on macOS, and its size report is ≤ 600 non-blank code lines and ≤ 5 files.
- **Given** the user approves an option and picks "plan-4 (current)", **when** it saves, **then** `plan/plan-4/prototypes/01-plan-view-refresh/` holds `README.md` and only the picked `option-<letter>-<slug>/`, and after the user's yes to the old → new list `plan-4.md`'s `how` gets the spec lines, each ending `(from prototype plan/plan-4/prototypes/01-plan-view-refresh, option <X>)`.
- **Given** the run has ended, **when** `git status` is checked, **then** changes exist only under `plan/plan-4/prototypes/` and in `plan-4.md`'s `how`, and `skills/cross-plan/tools/serve-plan.py` is unchanged.

## Rules
- The README follows `skills/cross-prototype/templates/prototype-readme.md`.
- The user approves the sample at the end of the Task.

## Examples
| Input | Expected output |
|-------|-----------------|
| The user approves an option, saves it into plan 4 and says yes to the list | 1 or more `how` lines in `plan-4.md`, each citing the option; the other options are gone |

## Not shown in the demo
n/a
