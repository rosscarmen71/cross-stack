# Spec: What the "after" replay shows

## Behaviors
- **Given** Tasks 57.x are merged into plan 57's Plan Branch, **when** Evonics_Gym plan 6 is replayed once with `tools/replay` at that branch's tip, **then** `benchmark/plan-6-evonics.md` gets one "after plan 57" line, as plan 54 set it up, and a plan 57 table.
- **Given** that replay and plan 54's 3 "before" replays, **when** their records and logs are counted, **then** the plan 57 table holds, for each of the 4 replays:
  - whole-layer runs and test minutes (the sum of every layer run's `finished` − `started`), shown only;
  - old proofs cited although the message changed;
  - saved tricks not re-run in a later round of the same loop;
  - loops past their `fix attempts` limit without a question to the user;
  - disputed PR lines reworded instead of deleted;
  - failures not found: Check failures found by every "before" replay's judges that no judge of the "after" replay found;
  - verification money, from the meter, with a line saying whether the difference is within the swing between the 3 "before" replays.
- **Given** the compare tool's Catch Proof ran during the build, **when** the table is written, **then** its result is shown under it: Caught Breaks replayed, runs each, caught by the old setup and by the tool, pass or fail.

## Rules
- Plan 57 is done when, in the "after" replay, every deciding count = 0 and the compare tool's Catch Proof passed.
- Minutes and money are shown and never decide. The map's minute and cost targets are checked after the Tidying and Cheaper judges plans.
- One "after" replay is run, about $60–$130 (a guess, the size of plan 55's); if it would cost more than $150, it stops and asks the user.
- The "before" replays are plan 54's 3 saved ones; they must exist before the "after" replay runs.

## Examples
| Input | Expected output |
|-------|-----------------|
| Every count 0, Catch Proof pass | Plan 57 done |
| 70.2 min vs before middle 66.4, every count 0, Catch Proof pass | Plan 57 done; minutes shown only |
| One old proof cited although its message changed | Not done |
| One failure every "before" replay found is missing | Not done |
| The tool missed one Caught Break once | Not done; the tool is rejected and judges compare by hand |

## Not shown in the demo
- All numbers are made up.
- How the counts are read from the records and logs is decided in the `how`.
