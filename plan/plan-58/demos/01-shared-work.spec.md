# Spec: One run does each shared job

## Behaviors
- **Given** two or more `/cross-execute` runs on one project on one computer, **when** each reaches the Move of old Checks at the same moment, **then** exactly one run does the Move, and every other run writes one progress line `Move owned by plan <x> (since <time>), waiting for it to be proven`, waits, and builds on that Move once it is proven, as it would on its own.
- **Given** a run waiting on another run's shared job, **when** it waits, **then** it asks the user nothing and writes no record that needs an answer.
- **Given** two runs that each find the same old-problem cause, **when** each would make a ticket, **then** one ticket exists; the other run links it as `(already open)` and still tells the user with its `news` record.
- **Given** two runs that each need the same old bug fixed, **when** each would open a fix PR, **then** the fix is written once: the later run waits for the first run's fix commit, takes it in as its own fix entry and re-proves it on its own branch.
- **Given** the owner of a shared job stops for good (crash, closed laptop) while holding it, **when** another run finds the claim stale, **then** that run takes the job over and writes one line `plan <x>'s <job> claim was stale; plan <y> took it over`. A live owner is never taken over.

## Rules
- The shared jobs are exactly: the Move of old Checks, making old-problem tickets, and fixing one old bug (round 1, Q3b B).
- No run ever asks the user who owns a shared job.
- Runs on different computers are out of scope.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plans 6 and 7 reach the Move 1 s apart | Plan 6 moves; plan 7: `Move owned by plan 6 …, waiting`; one Move PR |
| Plans 6, 7, 11 start within 70 s | One Move; no Move work thrown away; no question |
| Plans 6 and 7 find "leftover PNG" | One ticket `Old bug: leftover PNG`; plan 7 links it `(already open)` |
| Plan 6 holds the Move claim and its run is gone | Plan 7 takes over and says so in one line |
| Plan 6 holds the Move claim, still working after 60 min | Plan 7 keeps waiting |

## Not shown in the demo
- Times are made up.
- How a claim is held and when it counts as stale is decided in the `how`.
