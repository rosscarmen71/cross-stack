# Sub-plan: Record formats

**plan-id:** 14  ·  **task-id:** 14.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** (none)

## Goal
Define how an area's Coverage Map and a Plan Record are written, and add a tool that fails when the maps and the Checks do not match.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.
- **For this Task:** Every other Task reads or writes these two files, so their shape is settled first.

## Out of scope
- Changing the steps of any skill (Tasks 14.3, 14.4 and 14.7).
- Showing the files in the Layer View (Task 14.2).
- Writing this project's maps and records (Task 14.9).

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

## Final State
`references/coverage-map-shape.md` defines one map per area with each Check's history, `references/plan-record.md` defines the Plan Record, and `tools/check-map.py` proves that the maps and the Checks match.

### Final Verification
- `plan/plan-14/task-1-demos/01-map-and-record.html` + `.spec.md`: one area's map as plans make, change, retire and quarantine Checks, a Plan Record, and the tool's output. *(interactive-prototype)*
- Plan final verification items 20, 31 and 41, for the file formats and the tool.
- `check-map.py` exits with an error, naming the Check, in each of these two fixtures: a row whose Check did not run, and an edited history line. It exits with 0 on a fixture where everything matches, and on one where a Check ran without a row, which it names as "not in a map yet".
- `check-map.py --plan <id>` and `--task <id>` list exactly the Checks that plan or Task made, changed, cited or retired in a fixture with two plans and two areas.

## Current Delta
- Gap 2: no history on a Check, and no file holds a plan's record.
- Gap 1, in part: plan 9's `coverage-map-shape.md` describes one map per plan.

## How
- One Coverage Map per area, at `<verification home>/<area>/coverage.md`, beside that area's Checks (ADR 0023).
- Keep plan 9's seven columns and their names. Replace its groups (plan level, each Task) with the one "Today" table, and add the "History" section.
- `check-map.py` uses only the Python standard library. It reads the names of the Checks that ran from plan 9's Run Record, so it works with any test framework. It finds edited history lines by comparing with the last commit.
- History entries are only added, never edited or deleted. Dates are written `YYYY-MM-DD`.
- A Plan Record is one file, `plan/plan-<id>/record.md`.

### How out of scope
- Parsing test code to find Checks. The Run Record already lists them.

## Context
- [delta] On 2026-12-06, 11 test names are used more than once in this project.

## Other Specs
- ADR 0023; glossary terms Coverage Map, Plan Record, Quarantined Check, Missed Impact, Run Record, Area.
