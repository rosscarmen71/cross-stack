# Spec: The plan 55 counts

## Behaviors
- **Given** a replay folder, **when** `tools/judge-counts` runs, **then** it prints the five counts of demo 02 for it.
- **Given** `--before` folders, **when** it writes, **then** the table has one column per before replay, their middle value, and the after.
- **Given** a missing folder or unreadable log, **when** it runs, **then** it exits 0 and that count says `not counted, because <reason>`.

## Rules
- Plan 55 is done only when the after's counts meet the done-rule; the money never decides.

## Examples
| Input | Expected output |
|-------|-----------------|
| Before fixture: 4 red verdicts, all with breaks; 7 given, 2 files; 1 early final | `4 of 4`, `7 · 2`, `1` |
| After fixture: 3 red verdicts, none with breaks; 7 given, 7 files; 0 early | `0 of 3`, `7 · 7`, `0` |

## Not shown in the demo
n/a
