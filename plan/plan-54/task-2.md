# Sub-plan: Every run ends with its cost
**plan-id:** 54  ·  **task-id:** 54.2  ·  **Date:** 2026-12-12  ·  **Status:** in progress
**depends-on:** 54.1
**After this you can:** Finish any `/cross-execute` run and read `## Cost of this run` at the end of the report and the Plan PR

## Goal
`/cross-execute` writes down the session id of every chat a run uses, and as its last step measures the run with `tools/meter` and adds the result to the final report, the Plan PR and the Plan Branch.

## Why
- **Why the user wants this:** every later plan on the map needs its run measured without anyone doing it by hand.
- **Why this result:** the user chose to see the cost where they already read a run (option A of round 1).
- **Why this approach:** the session id is the only sure link between a run and its logs, and `CLAUDE_CODE_SESSION_ID` gives it for free.

## Out of scope
- The opening line of a run (ADR 0029) and anything about how many agents a run starts.
- What the PR review checks: it never reviews the cost section.

## Permissions
- Inherited from the plan.

## Final State
Every `/cross-execute` run, in any project, records its chats in `plan/plan-<id>/sessions.txt` and ends with `## Cost of this run`, as demo 01 shows.

### Final Verification
- `plan/plan-54/task-2-demos/01-run-ends-with-cost.spec.md`: what a finished run leaves behind. Playbook: spec (the visual is the global demo 01, view "Final PR").
- The plan's Final Verification items "A real run ends with its cost", "A run carried on in a second chat", "The meter never stops or slows a run" and "No agent reports its own cost".

## Current Delta
- The plan's items "A run does not know its chats" and "The PR template has no cost part".

## How
- The plan's How item "Where `/cross-execute` uses it".
- `templates/pr.md` gets a last Plan PR part `## Cost of this run`, filled only by the Execution Agent's last step, with a note that the PR review skips it.
- `docs/plan-files.md` lists `cost.md` and `sessions.txt` among a plan's run records.

### How out of scope
- Changing when or how often any judge or Check runs.

## Context
- [adr] ADR 0029 forbids estimating agents or cost at the start of a run. A cost measured at the end does not conflict with it.

## Other Specs
- The meter is called with a 60-second limit; a failure never changes the run's outcome.
