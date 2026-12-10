# Spec: Every skill listed once

## Behaviors
- **Given** the built branch, **when** the guide Check runs, **then** it passes, and it has read one catalogue row for each skill folder with a `SKILL.md` in `skills/*/` and `skills/third-party/*/*/`.
- **Given** a copy of the catalogue where `swarm`'s kind is `door`, **when** the guide Check runs on it, **then** it fails and names `swarm`, `door` and `part`.
- **Given** a copy of `skills/` with a new folder `skills/new-thing/SKILL.md` and no catalogue row, **when** the guide Check runs on it, **then** it fails and names `new-thing`.
- **Given** a copy of the picking page without the `/cross-critique` row, **when** the guide Check runs on it, **then** it fails and names `cross-critique`.
- **Given** `rules/cross-doors.md` as built, **when** a reader reads it, **then** it has one line "Reference only: `improve-codebase-architecture`. No skill or agent uses it; the user can read or type it." after the parts, and `improve-codebase-architecture` is no longer among the parts.

## Rules
1. Every catalogue table has a `Kind` column, the second column, holding exactly one of `door`, `part`, `reference only`.
2. A skill appears in exactly one catalogue row.
3. A catalogue row's kind matches `rules/cross-doors.md`.
4. A principle's row links to its entry in `docs/principles.md` when it has one.
5. `test/test_doors.py` and `test/test_work_like_a_professional.py` pass.

## Examples
| Input | Expected output |
|-------|-----------------|
| catalogue row for `cross-critique` | `` | [`cross-critique`](../skills/cross-critique/SKILL.md) | door | Finds what is broken, badly designed or could be better in code or a skill, and makes a ticket for each. Changes no code. | `` |
| catalogue row for `improve-codebase-architecture` | kind `reference only`, "Kept for you to look at when a design decision is hard. No skill or agent uses it.", from Matt Pocock |
| catalogue row for `principle-get-sharp` | kind `part`, links to `principles.md#principle-get-sharp` |

## Not shown in the demo
n/a
