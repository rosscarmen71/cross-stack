# Spec: A run of plan 6, today and after

## Behaviors
- **Given** any verification point or fix round, **when** it runs, **then** the whole layer runs, as today.
- **Given** a layer run, **when** the compare tool reads its Run Record, **then** it prints the Baseline it used, how many Checks ran, the counts of `pass`, `old` and `new`, and one line per Check that is not `pass`.
- **Given** a check-in, **when** the judge starts, **then** it reads the compare tool's lines, the last verdict of the entry and the diff since that verdict's commit, and still investigates every `new` line itself.
- **Given** a coverage judge proves a fooling trick, **when** it ends, **then** the trick is saved as a runnable file under `plan/plan-<id>/layer/breaks/<task id>/`, and every later judge of that loop runs every saved trick before it hunts for new ones.
- **Given** a failing Check whose Check, Baseline commit and failure message are identical to a saved proof, **when** a later judge classifies it, **then** it cites that proof; with a new or changed message, or a Check added this run, it proves it again on the Baseline worktree.
- **Given** a fix loop at its `fix attempts` limit with a proven trick still uncaught, **when** the round ends, **then** the user gets today's open-dispute question with the trick's command added.
- **Given** a PR reviewer disputes a line, **when** the builder fixes the description, **then** it deletes the line instead of rewording it, and the next fresh reviewer gets every earlier disputed line; at the limit, the user is asked.
- **Given** a Task's own verification, the test-writer's hand-over run or the final verification, **when** it runs, **then** the judge reads everything as today, starting from the compare tool's lines.

## Rules
- Breaks are always re-run, never cited.
- `could-not-run` and `untrusted` count as `fail`; a Run Record the tool cannot read makes every Check `fail`, and the judge compares by hand.

## Examples
| Input | Expected output |
|-------|-----------------|
| Check-in after `app/history.py` changes | 175 of 175 run; the tool prints pass 164 · old 9 · new 2 |
| Old failure, same message | cited |
| Old failure, "got 412" → "got 415" | proven again on the Baseline |
| Round 2 judge, one saved trick, caught, nothing new | loop ends |
| Round 4 = limit, trick-03 uncaught | question to the user with `python3 plan/plan-6/layer/breaks/6.1/03-….py --at HEAD` |

## Not shown in the demo
- All numbers are made up; Check and file names are examples.
