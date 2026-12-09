# Spec: What goes

## Behaviors
- **Given** the Task is built, **when** the user types `/grill-what-with-docs`, `/grill-how-with-docs`, `/grill-with-docs` or `/grill_me`, **then** no skill starts.
- **Given** `/cross-plan` reaches step 3.1, **when** it runs, **then** it runs `grill-how` and `domain-modeling`.

## Rules
- `plan/plan-26/your-grill_me/SKILL.md` exists and matches a hash of the user's original taken before any deletion.
- Only the four entries on slide 1 leave `~/.claude/skills/`.
- None of the four names appears outside `plan/`, `test/fixtures/` and `.git/`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `ls ~/.claude/skills/grill_me` | No such file or directory |
| `grep -rn grill-with-docs docs skills README.md` | no match |

## Not shown in the demo
- The rebuilt pictures, which are drawn by `docs/images/build.py`.
