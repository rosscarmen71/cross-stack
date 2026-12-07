# Spec: The docs after the change

## Behaviors
- **Given** a reader of `docs/picking-a-skill.md`, **when** they have code they want torn apart, **then** both the diagram and the table lead them to `/cross-critique`.
- **Given** a reader of the README, **when** they read the overview, agent table, folder tree, Install steps and decision table, **then** each one covers `/cross-critique`, its agent or ADR 0022.
- **Given** a machine without the skill, **when** the README's Install steps are run, **then** `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md` exist and point to this repo.
- **Given** a reader of `docs/skill-catalogue.md` or `docs/architecture.md`, **when** they look for the skill or its agent, **then** there is one row for it.

## Rules
- `docs/images/pick-a-skill.svg` is made by running `docs/images/build.py`, never edited by hand. No other diagram changes.
- Every command in the docs works as written. No `--flags`.
- Only lines about `/cross-critique` are added or changed.

## Examples
| Input | Expected output |
|-------|-----------------|
| Search the README for `cross-critique` | The overview row, agent row, folder tree, Install steps and ADR row |

## Not shown in the demo
- The rest of each page, which stays as it is.
- The final wording may differ from the preview, as long as it says the same thing.
