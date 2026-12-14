# Spec: Saved tricks and the loop's end

## Behaviors
- **Given** a coverage judge proves a Fooling Trick in a throwaway worktree, **when** it ends, **then** `layer-tricks save` writes `plan/plan-<id>/layer/breaks/<task id>/<nn>-<slug>.py`, refusing a change already saved.
- **Given** round 2's fresh judge, **when** it starts, **then** it runs `layer-tricks run <task id>` first and prints one line per saved trick: `CAUGHT`, `FOOLED`, `NO LONGER APPLIES` or `PATCH NO LONGER APPLIES`, then hunts for new ones.
- **Given** round 3 or later, **when** a point was argued twice with no new run behind it, **then** it is dismissed with the reason.
- **Given** a round with no new proven trick and every saved trick `CAUGHT`, **then** the loop ends.
- **Given** the round at the `fix attempts` limit with a trick still `FOOLED`, **then** the dispute is returned open with the trick's file and `python3 <file> --at <commit>`.
- **Given** a builder or its helper, **when** it reads, searches or runs a command naming `plan/*/layer/`, **then** the hook refuses it.

## Examples
| Input | Expected output |
|-------|-----------------|
| `python3 …/01-history-never-saved.py --at HEAD`, test catches it | exit 0, `CAUGHT by …::test_empty_day` |
| Its Check was deleted | `NO LONGER APPLIES` |
| A trick that only makes the Check `could-not-run` | `FOOLED` (could-not-run is never caught) |
| Round 4 = limit, trick 03 fooled | open dispute + `python3 plan/plan-6/layer/breaks/6.1/03-week-hardcoded.py --at HEAD` |
| `git status --porcelain` after saving | nothing under `plan/` |

## Not shown in the demo
- File names are examples.
