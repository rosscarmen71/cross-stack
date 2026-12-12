# Sub-plan: The "after" replay, counted

**plan-id:** 56  ·  **task-id:** 56.3  ·  **Date:** 2026-12-12  ·  **Status:** skipped


**depends-on:** 56.1, 56.2

**After this you can:** Open `benchmark/plan-6-evonics.md` and read whether plan 56 is done.

## Goal
`tools/wait-counts` counts what decides plan 56 for plan 54's 3 "before" replays and one "after plan 56" replay of Evonics_Gym plan 6, and writes the plan 56 table into `benchmark/plan-6-evonics.md`.

## Why
- **Why the user wants this:** Inherited from plan 56: the map "Faster, cheaper verification" wants verification cost and time cut with no lost catch; a third of the spend was agents re-reading their memory after waits.
- **Why this result:** the user chose a saving of at least half (after the research), and four ways of failing; one replay is enough because the saving is larger than the swing between plain re-runs.
- **Why this approach:** a tool, like plan 55's `tools/judge-counts`, so the counts are repeatable and reuse the meter's parsing.

## Out of scope
- New "before" replays: plan 54's 3 are reused.
- Changing `tools/replay` or `tools/meter`.

## Permissions
- Inherited from plan 56's Permissions.

## Final State
`benchmark/plan-6-evonics.md` has one "after plan 56" line and a plan 56 table as demo 02 shows, ending with "Plan 56 done." or "Plan 56 not done: <what failed>".

### Final Verification
- `plan/plan-56/demos/02-after-replay.html` (+ `.spec.md`), all five cases.
- `plan/plan-56/task-3-demos/01-counting-rules.spec.md`: how each count is read, with one fixture per count. Playbook: spec.
- Builder Tests on fixtures: each count and the done rule, including "the setting never applied".
- The plan's item "One "after" replay, counted". (skill run: /cross-execute)

## Current Delta
- No plan 56 line or table, and no tool counting questions asked twice, jobs done twice or failures not found.

## How 
- Plan 56 How: "`tools/wait-counts`".

### How out of scope
- Judging the money "within noise": the done rule is fixed by plan 56.

## Context
- [cost] One "after" replay costs about $60–$130 (a guess from plan 54's $180–$400 for 3).

## Other Specs
- none
