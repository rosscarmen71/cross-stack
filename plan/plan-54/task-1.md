# Sub-plan: The meter measures a saved run
**plan-id:** 54  ·  **task-id:** 54.1  ·  **Date:** 2026-12-12  ·  **Status:** in progress
**depends-on:** none
**After this you can:** Run `tools/meter measure 6` in Evonics_Gym and read `plan/plan-6/cost.md`: every agent, every test run, within 1% of Claude Code's total
**Worth attacking:** reading Claude Code's logs ties the meter to their format; the other way (agents report their own usage) was rejected because it costs tokens and cannot measure past runs.

## Goal
Build `tools/meter`, which reads Claude Code's saved chat logs for the chats of one plan's run and writes `plan/plan-<id>/cost.md` and the `## Cost of this run` section, as demo 01 shows.

## Why
- **Why the user wants this:** the map's target (verification cost and layer minutes per plan each halved) cannot be measured today; the critique counted plans 6–11 by hand.
- **Why this result:** the user accepted, in round 1, a table with working and waiting split, 3 groups, a test-run table, past runs measured from the logs, and a total within 1% of Claude Code's own.
- **Why this approach:** the logs already hold every number, so no agent spends tokens reporting its own cost, and past runs cost nothing to measure.

## Out of scope
- Any change to `/cross-execute` (Task 54.2) or replays (Task 54.3).
- Planning chats.

## Permissions
- Inherited from the plan. This Task reads the user's `~/.claude/projects/` logs and changes nothing there.

## Final State
`tools/meter measure <plan-id>` and `tools/meter find <plan-id>` work in any project, and `docs/meter.md` says how to use them.

### Final Verification
- `plan/plan-54/task-1-demos/01-plan-6-measured.spec.md`: what measuring Evonics_Gym plan 6 gives. Playbook: spec (the visual is the global demo 01, cases "A normal run", "A past run, measured afterwards", the odd cases and "The meter broke").
- The plan's Final Verification items "Measures a past run to Claude Code's own total", "Every agent is counted once", "Every agent has a group and a Task", "Working, waiting and re-loaded", "Test runs are timed", "Odd cases behave as demo 01 shows" and "Never a wrong number", checked by running the tool, not a skill.
- `builder-tests/test_meter.py` passes, using small made-up logs in `builder-tests/fixtures/meter/` for each odd case.

## Current Delta
- The plan's items "No run records its cost", "The logs hold everything needed" and "Test runs record no asker".

## How
- The plan's How items "One tool, `tools/meter`", "Counting", "Prices", "Groups", "Working and waiting" and "Test runs from the logs".
- The section printed by `measure` is exactly what Task 54.2 pastes into the report and the PR.
- `meter find` prints one line per candidate chat: session id, start time, first user message (cut to 80 characters), so a person or agent picks the right ones.

### How out of scope
- Any change to a project's `record_run.py` or Run Record format.

## Context
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209

## Other Specs
- Standard library only, like `tools/pr-watch`.
- Never writes anywhere but the `--out` file (default `plan/plan-<id>/cost.md`) and stdout.
