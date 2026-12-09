# Spec: Every file it changes

## Behaviors
- **Given** the build is done, **when** the user types `/grill-what-with-docs`, `/grill-how-with-docs`, `/grill-with-docs` or `/grill_me`, **then** no skill starts.
- **Given** the build is done, **when** `/cross-plan` reaches step 3.1, **then** it runs `grill-how` and `domain-modeling`.
- **Given** the user's own `~/.claude/skills/grill_me/SKILL.md` exists before the build, **when** it is removed, **then** an identical copy exists at `plan/plan-26/your-grill_me/SKILL.md`.

## Rules
- Removed: `skills/grill-what-with-docs/`, `skills/grill-how-with-docs/`, `skills/grill-with-docs/`, `skills/third-party/matt_pocock/grill_me/`, and in `~/.claude/skills/` the links `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and the folder `grill_me`.
- Changed: `skills/grill-what/SKILL.md`, `skills/grill-how/SKILL.md`, `skills/grill-non-negotiables/SKILL.md`, `skills/third-party/matt_pocock/grilling/SKILL.md`, `skills/domain-modeling/SKILL.md`, `skills/principle-clarify-first/SKILL.md`, `skills/cross-plan/SKILL.md` (step 3.1, the "Explain with a visual, and offer research" non-negotiable, and the `principle-clarify-first` entry in `## Principles`), `skills/cross-plan/templates/plan.md`, `skills/cross-execute/SKILL.md` (step 3.1, the stopgap entry), plus the guides and tests on slide 7.
- After the build, none of the removed names appears in any file outside `plan/`, `test/fixtures/` and `.git/`.
- In every changed skill file, lines that this plan's rules do not touch stay word for word.
- No file under `skills/cross-map/` or `agents/`, and no pstack skill, changes. In `skills/cross-execute/`, only the stopgap entry is added.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -r grill-how-with-docs skills docs README.md` | no match |
| `ls ~/.claude/skills/grill_me` | no such folder |
| `plan/plan-26/your-grill_me/SKILL.md` | the user's own text, unchanged |

## Not shown in the demo
- Which file holds each shared interview rule is settled in step 3 (how).
- Exact new wording of each line is written in the Tasks.
