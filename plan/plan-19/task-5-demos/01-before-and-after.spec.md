# Spec: The rest of your stack, before and after

## Behaviors
- **Given** a `/grill-how` question with 2 or more really different answers, **when** seeing them run would help the user choose, or they say "try it", **then** it offers `/cross-prototype` with a yes or no, and starts nothing without a yes.
- **Given** a map's prototype ticket, **when** the user picks a version, **then** it is saved once, by `/cross-prototype`, and the ticket has the decision and a link to the side branch.
- **Given** a research request that says "try it" or "build a quick version", **when** the report is done, **then** it ends by naming the question for `/cross-prototype`, and the user is asked yes or no.
- **Given** someone looking for the right skill, **when** they read `docs/picking-a-skill.md`, `README.md` or `docs/skill-catalogue.md`, **then** `/cross-prototype` is listed with when to use it.

## Rules
- `skills/grill-how/SKILL.md` gains only the offer rule, word for word as in the plan's How.
- `skills/cross-map/SKILL.md` changes only in "Files On Their Own Branch" and "Pass that rule on", and `playbooks/prototype.md` only in step 4.
- `skills/cross-research/SKILL.md` lists 7 Output Types and has no `prototypes` in its description, list, "try it" rule or run order. `conjure-prototypes.md` is deleted.
- `GLOSSARY.md` says seven Output Types.
- `README.md` lists the skill, `show-prototype` with its setup line, and both in the file tree. Its Status section no longer says that prototype tickets wait.
- `docs/README.md` links to `docs/show-prototype.md`.
- `docs/images/pick-a-skill.svg` is redrawn by `docs/images/build.py`, and no other diagram changes.
- `skills/cross-execute/`, `skills/cross-plan/` and `skills/grill-how-with-docs/` do not change.

## Examples
| Input | Expected output |
|-------|-----------------|
| "Not sure" about a name for a button | A clearer explanation, not an offer |
| "Try it" in `/grill-how` | "Do you want to try both in /cross-prototype? (yes/no)" |

## Not shown in the demo
- The redrawn picture itself. The slides only describe its new question.
- `/cross-research` is never run to check this. Its text is read instead.
