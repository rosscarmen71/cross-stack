# Spec: Critiquing a skill

## Behaviors
- **Given** a skill as the target, **then** `SKILL.md` opens `playbooks/skill.md`.
- **Given** a skill, **then** each difficult request names the promise it tests.
- **Given** a break, **then** a second fresh agent repeats the same request before it becomes a ❌ ticket.

## Rules
- The skill is always run for real.
- Nothing the skill does reaches the project.

## Examples
| Input | Expected output |
|-------|-----------------|
| Live run 4, sample skill with one broken promise | One ❌ ticket with what it did beside what it should have done |

## Not shown in the demo
- How many requests it writes: enough to test each promise that matters.
