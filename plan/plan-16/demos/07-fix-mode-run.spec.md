# Spec: A fix-mode run of /cross-critique

## Behaviors
- **Given** `/cross-critique skills/cross-plan/tools fix`, **when** the run ends, **then** the chat shows one row per proven break with its status, one line per fix round, and a question for every break held back for the user.
- **Given** a proven security break in fix mode, **when** round 1 runs, **then** it is not fixed; its status reads "asks you" in the chat and "Waiting for you" in the report.
- **Given** round 1 fixed some breaks, **when** round 2 runs, **then** fresh attackers re-attack the same scope, and each earlier fix is marked "holds" or listed again.
- **Given** a fix causes a new break, **when** the next round's attackers find it, **then** it is listed as a new proven break with the round it was found in, and it is fixed in that round.
- **Given** a round finds 0 new proven breaks, **when** it ends, **then** fix mode stops, and the report's "Fix rounds" section explains every round.
- **Given** fix mode has run, **when** the report is written, **then** the coverage grid is still complete, and clicking a cell lists every break found there, including ones found in later rounds.

## Rules
- At most 3 rounds. The one exception: a held break the user says yes to at the end is fixed and attacked again, even after round 3.
- The report states that no test was weakened or deleted and that the only files added or changed outside the scope are new tests.

## Examples
| Input | Expected output |
|-------|-----------------|
| 5 proven breaks, 1 of them security | Round 1: 4 fixed, 1 held · Round 2: 1 new (caused by a fix), fixed · Round 3: 0 new → stop; chat asks about the held one |

## Not shown in the demo
- This is a recording of the prototype `01-example-report.html` (scenario "With fix"), not of real code. Breaks, commands and outputs are invented.
- What happens after the user answers the held break: `yes` fixes it and attacks it again, `no` leaves it in the report, `show me` shows the planned fix and asks again.
- How long each round takes.
- Made as captioned screenshots (Playwright is not installed): `07-fix-mode-run-frames/`, stitched into `07-fix-mode-run.gif`.
