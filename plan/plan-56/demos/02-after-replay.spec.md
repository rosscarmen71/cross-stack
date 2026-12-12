# Spec: What the "after" replay shows

## Behaviors
- **Given** Tasks 56.x are merged into plan 56's Plan Branch, **when** Evonics_Gym plan 6 is replayed once with `tools/replay` at that branch's tip, **then** `benchmark/plan-6-evonics.md` gets one "after plan 56" line, as plan 54 set it up, and a plan 56 table.
- **Given** that replay and plan 54's 3 "before" replays, **when** their logs are counted, **then** the plan 56 table holds, for the "after" replay and each "before" replay:
  - re-reading after waits: the dollars of cache writes in the first answer after a gap of more than 5 minutes (the meter's "re-loaded"), for every agent the run started, leaving out the main chat;
  - the 1-hour extra: 1-hour cache-write tokens × (1-hour write price − 5-minute write price);
  - the same two, split by agent type;
  - questions asked twice: `## Needs human` records whose question repeats an earlier record of the same run that already has an answer;
  - jobs done twice: entries started a second time with no retry, handover or fix round recorded for them;
  - failures not found: Check failures found by every "before" replay's judges that no judge of the "after" replay found;
  - run minutes, first to last event;
  - 1-hour cache writes by `cross-judge-chef` or `cross-runner-chef` agents;
  - wake-ups from a Wake-up Note, and wake-ups with no note.
- **Given** the "after" replay has no 1-hour cache writes at all, **when** the table is written, **then** it says the setting never applied and plan 56 is not done.

## Rules
- Plan 56 is done when, in the "after" replay: re-reading + 1-hour extra ≤ half the "before" middle value; questions asked twice = 0; jobs done twice = 0; failures not found = 0; run minutes ≤ the slowest "before" replay; 1-hour writes by judges or helpers = 0.
- The user's own chat is left out of every money line.
- One "after" replay is run, costing about $60–$130 (a guess from plan 54's $180–$400 for 3).

## Examples
| Input | Expected output |
|-------|-----------------|
| After $6.20 + $3.10 = $9.30, before middle $24.10, every count 0, 402 min vs slowest 431 | Plan 56 done |
| After $11.90 + $3.40 = $15.30, before middle $24.10 | Not done: saving too small |
| One question asked twice | Not done |
| One failure every "before" replay found is missing | Not done |
| No 1-hour writes at all | Not done: the setting never applied |

## Not shown in the demo
- All numbers are made up.
- The "before" counts come from plan 54's 3 saved replays; no extra "before" run is needed.
- How the counts are read from the logs and records is decided in the `how`.
