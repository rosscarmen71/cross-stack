# Spec: Critiquing code

## Behaviors
- **Given** `/cross-critique` with nothing named and changes since the last commit, **when** it starts, **then** it looks at the changed files and whatever uses them.
- **Given** a target, **when** it attacks, **then** it works only on a throwaway copy in the system's temp folder, deleted at the end.
- **Given** too much for one round of attackers, **then** it asks before a test team, with how many, why and roughly how long.
- **Given** a proven problem worth fixing, **then** its sub-issue is made at once, and the parent is reordered worst first when the run finishes.
- **Given** the run ends, **then** the chat shows the counts, the worst one, what it couldn't check, the hunches count and the link.

## Rules
- `SKILL.md` has `disable-model-invocation: true` and no "Use when" line.
- `rules/cross-doors.md` has its row, and `test/test_doors.py` passes.
- `critique/` is in `.git/info/exclude` before anything is written there.

## Examples
| Input | Expected output |
|-------|-----------------|
| Live run 1, planted app | 4 problems ticketed, the messy file left out, the hole in a private file |
| Live run 3, tidy project | A parent ticket with 0 problems |
| Live run 5, "no" to the test team | One round only, and a note on which parts got a light look |

## Not shown in the demo
- The wording inside each file, judged by eye.
- The sample app, tidy project and test repo, which the Verification Layer makes.
