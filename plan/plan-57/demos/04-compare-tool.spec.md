# Spec: The compare tool and its Catch Proof

## Behaviors
- **Given** a layer run left a Run Record, **when** the compare tool runs, **then** it prints the Baseline it used and where it came from, how many Checks ran, the counts of `pass`, `old` and `new`, one line per Check that is not `pass`, and the Layer Snapshot line.
- **Given** a Check is `could-not-run` or `untrusted`, **when** the tool sorts it, **then** it is `new` and counts as `fail`.
- **Given** a Run Record the tool cannot read, **when** it runs, **then** every Check is `fail` and the judge compares by hand as today.
- **Given** a failing Check whose Check, Baseline commit and message equal a saved proof, **when** the tool sorts it, **then** it is `old` and names the proof; any other failing Check is `new`.
- **Given** the build of plan 57, **when** the Catch Proof runs, **then** every Caught Break in what the tool does (each past verdict's failures in Evonics_Gym and cross-stack, plus planted breaks for the cases no past verdict reached) is replayed 3 times, and the tool must give the judge's answer all 3 times for every one.
- **Given** the tool misses any Caught Break once, **when** the Catch Proof ends, **then** the tool is rejected, judges keep comparing by hand, and plan 57 is not done.

## Rules
- The judge still investigates every `new` line and runs the breaks and the hunt.
- The Catch Proof's table goes into the Plan PR and under the plan 57 table in `benchmark/plan-6-evonics.md`.
- It is proven again whenever the tool's rules change (map: proven again when its instructions change).

## Examples
| Input | Expected output |
|-------|-----------------|
| `could-not-run` Check | `NEW … could-not-run` |
| Message "got 412" → "got 415" | `NEW` |
| Same message as `old-problems-start-1.md` | `OLD`, naming it |
| Truncated `run-record.json` | every Check `fail` |
| 212 Caught Breaks, all matched 3 times | Catch Proof pass |

## Not shown in the demo
- All counts are made up; the real number of Caught Breaks comes from the saved verdicts.
- Where the tool lives and its command are decided in the `how`.
