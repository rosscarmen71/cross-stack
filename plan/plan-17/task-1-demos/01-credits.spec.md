# Spec: Credits and conversion table

## Behaviors
- **Given** Task 17.1 is done, **when** this is checked, **then** it holds: pstack's `ADAPTED.md` has exactly 55 rows: the 21 new skills, the 32 copies, `poteto-agent` and `comment-sicko`. Each has the name, source path, version `0.15.36` and commit `05b4917`.
- **Given** Task 17.1 is done, **when** this is checked, **then** it holds: `cursor-team-kit`'s `ADAPTED.md` has exactly 3 rows: `control-cli`, `control-ui` and `deslop`, each with the version in that plugin's manifest and commit `05b4917`.
- **Given** Task 17.1 is done, **when** this is checked, **then** it holds: Each `ADAPTED.md` names its source's GitHub URL and folder.
- **Given** Task 17.1 is done, **when** this is checked, **then** it holds: **NN6:** both `THIRD_PARTY_LICENSE.md` files hold the source's full MIT license text, copyright line included.
- **Given** Task 17.1 is done, **when** this is checked, **then** it holds: `claude-code.md` contains no `pstack:` name, and has a row for each Cursor thing in the plan's `current delta`: Task, AskQuestion, agent types, `readonly`, cloud machines, model names, the models rule, chat transcripts, `create-skill` and Bugbot.

## Rules
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| Look up `why` in pstack's `ADAPTED.md` | `skills/why`, `0.15.36`, `05b4917` |
| Search `claude-code.md` for `pstack:` | No match |
| Calling another skill | When you tell the user to type it, write `/<name>`. |
| Agent names | `poteto-agent`, `comment-sicko` |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
