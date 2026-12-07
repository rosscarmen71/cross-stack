# Spec: One area's map, and a Plan Record

## Behaviors
- **Given** an area with Checks, **when** you open its folder in the verification home, **then** `coverage.md` is beside them, with a "Today" table and a "History" section.
- **Given** a plan changes a Check, **when** the map is updated, **then** its "Today" row shows the new requirement and its source, and one line is added to its history.
- **Given** a plan retires a Check, **when** the map is updated, **then** its row leaves "Today" and its history stays, ending in a `retired` line.
- **Given** a Check is quarantined, **when** the map is updated, **then** its status reads `quarantined until <date>: <reason>`, and the try at fixing it and the quarantine each have a history line.
- **Given** a plan ends, done or discarded, **when** its record is written, **then** `plan/plan-<id>/record.md` holds the fields below.
- **Given** the maps and the latest Run Record, **when** `check-map.py <verification home>` runs, **then** it prints one line per area and exits with an error if a row names a Check that did not run, or a history line from the last commit was edited or deleted.
- **Given** a Check that ran and has no row, such as a test added by hand or by `/cross-critique`, **when** `check-map.py` runs, **then** it is named as `not in a map yet` and is not an error. The next plan that runs files it under its area.
- **Given** a plan id, and optionally a Task id, **when** `check-map.py <verification home> --plan <id> [--task <id>]` runs, **then** it lists every Check that plan or Task made, changed, cited or retired.

## Rules
- "Today" has the seven columns of plan 9's `coverage-map-shape.md`, unchanged: `area ▸ feature`, `requirement`, `source`, `check`, `run command`, `evidence`, `status`.
- `source` names the plan, and the Task when there is one: `plan 14 · Task 14.2 · Final Verification 3`.
- `status` is one of `in use`, `run-scoped (plan <id>)`, `quarantined until <date>: <reason>` or `uncovered: <reason>`.
- A history line is `<YYYY-MM-DD> · plan <id> · <event> · <details>`. The event is one of `made`, `changed`, `cited`, `fixed`, `retired`, `quarantined`, `released`, `restored` or `moved`.
- The first line of a Check made outside any plan is `<YYYY-MM-DD> · made outside a plan · <requirement>`.
- `changed` gives the requirement before → after, the why and how it was approved. `retired` gives the why and how it was approved. `fixed` says `requirement unchanged` and the why.
- History lines are only added, never edited or deleted.
- A Check has one home area, which holds its history. A second area it also proves something for has a row that names it and no history of its own.
- A requirement with no Check has a row with an empty `check` and the status `uncovered: <reason>`.
- A Plan Record has `Ended`, `Items`, `Changed older Checks`, `Retired`, `Listed up front`, `Missed impacts`, `Guards` and `Quarantined (other plans')`, in that order. Unknown values read `not recorded`. A discarded plan's record also has `Merged to main`, `Checks kept` and `Never built` (demo 12).
- A Plan Record is written once and not updated afterwards. "Proven today" in the Layer View is worked out from the maps.

## Examples
| Input | Expected output |
|-------|-----------------|
| 31 Checks ran in `cross-execute` and its map has 30 rows | `✓ cross-execute`, and `not in a map yet` with the name of the Check without a row |
| 21 Checks ran in `docs` and its map has 22 rows | `✗ docs`, the name of the Check that did not run, and a non-zero exit code |
| A 2026-11-28 history line was reworded | `✗`, naming the Check and the line |
| `--plan A` | One line per Check that plan A touched, with the event |
| Everything matches | One `✓` line per area and exit code 0 |

## Not shown in the demo
- The `run command` and `evidence` columns, left out to fit the page.
- Plan A and the numbers in step 6 are invented.
