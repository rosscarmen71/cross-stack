# Sub-plan: Every skill listed once

**plan-id:** 48  ·  **task-id:** 48.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 48.1


## Goal
Every skill in the stack has exactly one catalogue row marked door, part or reference only, matching `rules/cross-doors.md`, which lists `improve-codebase-architecture` as reference only; the picking page's door table holds every door; and the guide Check fails when a later plan breaks either.

## Why
- **Why the user wants this:** ticket 34: "Every skill in the stack is on this list as a door, a part, or reference only."
- **Why this result:** `/cross-critique`, `improve-codebase-architecture`, `show-tests` and six principles have no row today, and nothing says which kind each skill is.
- **Why this approach:** one `Kind` column that a Check compares with `rules/cross-doors.md` keeps one source of truth for kinds (the rules file) and catches drift; three tables would let a skill sit in two.

## Out of scope
- The wording of other plans' rows, apart from the order of the door table and the two rows demo 02's rule 2 names.
- The opening, the diagram and the lock sentence of the picking page (Task 48.3).
- `improve-codebase-architecture`'s own text.

## Permissions
- The plan's Permissions.


## Final State
The catalogue has a `Kind` column and a row for every skill; `rules/cross-doors.md` has a "Reference only" line; the picking page's door table has every door in demo 02's order; `test/guides/test_guides.py` holds the kind and door rules with planted failures.

### Final Verification
- `plan/plan-48/task-2-demos/01-every-skill-listed.spec.md`: rules 1 to 5 and the examples. Made with the spec playbook.
- `plan/plan-48/demos/02-the-picking-page.spec.md` behaviors 3 to 5 and rules 2, 3, 4, 6 and 7.
- `plan/plan-48/demos/01-which-door-to-type.spec.md` rules 1 (the table half), 2 and 3.
- Done-when 1 (kind and door rules) and 7 of the plan; Must-have 1 and 5.


## Current Delta
- Catalogue rows missing: `cross-critique`, `improve-codebase-architecture`, `show-tests`, `principle-clarify-first`, `principle-demonstrate-understanding`, `principle-get-measurable`, `principle-get-sharp`, `principle-get-specific`, `principle-prefer-visual-explanation`. No `Kind` column.
- `rules/cross-doors.md` L41 lists `improve-codebase-architecture` as a part.
- The picking page's door table has no `/cross-critique` or `grilling`.


## How 
- Kinds come from `rules/cross-doors.md`: its door table → `door`, its parts list → `part`, its new "Reference only" line → `reference only`.
- The guide Check lists skill folders the way the README install does (`skills/*/` and `skills/third-party/*/*/` with a `SKILL.md`), so it counts exactly what gets installed.
- Planted failures in `test/fixtures/plan-48/`: a catalogue with one wrong kind, a skill folder with no row, a door missing from the picking table.
- If `test/test_doors.py` reads only the parts list, it is changed to also read the "Reference only" line, and nothing else in it.
- Must-have 5 of the plan.

### How out of scope
- A catalogue built by a script: the table stays hand-written, and the Check guards it.



## Context
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [auto-yes] 🟡 A `Kind` column checked against `rules/cross-doors.md`.
- [auto-yes] `verify-cross-skills` named once under the catalogue, with no kind.



## Other Specs
- `plan/plan-48/task-2-demos/01-every-skill-listed.spec.md`
- `plan/plan-48/demos/02-the-picking-page.spec.md`
