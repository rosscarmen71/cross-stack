# Spec: The test that catches later doors

## Behaviors
- **Given** every skill is sorted and every door has the lock, **when** the test runs, **then** it passes.
- **Given** a new skill folder `skills/cross-teach/` that is in neither list of the rules file, **when** the test runs, **then** it fails with: `skills/cross-teach is neither a door nor a part in rules/cross-doors.md`.
- **Given** a door without `disable-model-invocation: true`, **when** the test runs, **then** it fails with: `door cross-critique has no lock (disable-model-invocation: true)`.
- **Given** a door whose description says "Use when" or "Use for", **when** the test runs, **then** it fails with: `door cross-critique's description invites starting it by itself: "Use when …"`.
- **Given** a door in the rules file with no folder in `skills/`, **when** the test runs, **then** it fails and names it.

## Rules
- The test reads the doors and parts from `rules/cross-doors.md` only, so the file is the one list.
- It runs with the project's other tests (`python3 -m pytest test/`).

## Examples
| Input | Expected output |
|-------|-----------------|
| Today's `skills/` after Tasks 21.1 and 21.2 | pass |
| Remove the lock from `skills/cross-execute/SKILL.md` | fail, naming `cross-execute` |

## Not shown in the demo
- n/a beyond the messages above. Whether Claude obeys the rules file is checked by plan 21's chat checks, not by this test.
