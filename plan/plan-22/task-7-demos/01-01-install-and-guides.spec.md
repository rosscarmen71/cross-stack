# Spec: Task 22.7 · sharpen gone, and the guides say what's true

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: Follow the README's install steps in an empty test home, **then** Every skill and agent of this plan, no sharpen.
- **Given** the stack installed from the README with this Task built, **when** the user does: Open docs/skill-catalogue.md, pstack section, **then** Each pstack skill with who can start it.

## Rules
- Following the README's install steps in an empty test home with no pstack plugin gives every incoming skill and agent (NN7).
- `skills/third-party/pstack/sharpen/` and the link `~/.claude/skills/sharpen` are gone. No guide, and no test fixture that is still used, names `sharpen` as a skill.
- `README.md` and `docs/skill-catalogue.md` no longer call `architect` "a two-line version" or "shortened", and list the new skills.
- `docs/picking-a-skill.md` and the lines of `GLOSSARY.md` that name these skills match who can start each one.
- The pstack plugin's files and its line in `~/.claude/settings.json` are the same as before the plan (NN5). Every test that passed before the plan still passes (NN10).

## Examples
| Input | Expected output |
|-------|-----------------|
| Follow the README's install steps in an empty test home | Every skill and agent of this plan, no sharpen. |
| Open docs/skill-catalogue.md, pstack section | Each pstack skill with who can start it. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
