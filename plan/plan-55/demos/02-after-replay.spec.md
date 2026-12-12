# Spec: What the "after" replay shows

## Behaviors
- **Given** Tasks 55.1–55.3 are merged into plan 55's Plan Branch, **when** Evonics_Gym plan 6 is replayed once with `tools/replay` at the tip of plan 55's Plan Branch once Tasks 55.1–55.3 are merged into it, **then** `benchmark/plan-6-evonics.md` gets one "after plan 55" line, as plan 54 set it up, with verification dollars, test-run minutes and whole-run dollars, each read as a saving only when below the whole "before" range and otherwise as "within noise".
- **Given** that replay, **when** its files are counted, **then** `benchmark/plan-6-evonics.md` also holds a plan 55 table with, for the "after" replay and for each "before" replay:
  - the number of verdicts with a failure that is not a proven old `needed: no` problem whose `Breaks` or `Beyond the Checks` line holds anything other than `skipped: a Check failed`;
  - the number of runs of each Non-negotiable break (folders under `breaks/`);
  - the number of verdicts the run's judges gave (from the session logs) and the number of files in `plan/plan-6/verdicts/`, leaving out `baseline.md`, `checks-*.md`, `pr-*.md`, `needs-human.md` and `*-team.md`;
  - the number of final verifications started while a question the ship entry waits for was open (from the queue file's `## Needs human` answers and the session log times);
  - the number of breaks tried on each green round.

## Rules
- Plan 55 is done when, in the "after" replay: red verdicts with breaks or tries = 0; verdicts given = verdict files; final verifications started under an open question = 0; breaks per green round ≥ the "before" middle value.
- The money lines never decide whether plan 55 is done.
- One "after" replay is run, costing about $60–$130 (a guess from plan 54's $180–$400 for 3).

## Examples
| Input | Expected output |
|-------|-----------------|
| After: 0 red verdicts with breaks, 7 verdicts and 7 files, 0 early final checks, verification $59.10, before range $57.30–$68.00 | Counts hold; money "within noise"; plan 55 done |
| After: verification $52.80, before range $57.30–$68.00 | Money "saving: below every before run" |
| After: 1 red verdict with a break, or 7 verdicts and 6 files | Plan 55 not done |

## Not shown in the demo
- All numbers are made up.
- The "before" counts are taken from plan 54's 3 "before" replays, which are already saved; no extra "before" run is needed.
- How the counts are read from the replay's files is decided in the `how`.
