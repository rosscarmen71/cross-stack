# Spec: Scripted jobs on Sonnet, and the "after plan 58" replay

## Behaviors
- **Given** a `/cross-execute` run, **when** it starts an agent for moving old Checks with `check-move`, for a git-only step, or for checking a PR description against its rules, **then** that agent runs on Sonnet. Every other role (judges, builders, the Execution Agent, Verification Handlers writing or repairing Checks) runs on the model it uses today.
- **Given** a Sonnet job, **when** it ends, **then** its result is checked against its exact answer: `check-move` passes, the git state is the one asked for, the PR description meets every rule.
- **Given** plan 58's Tasks merged into its Plan Branch, **when** Evonics_Gym plan 6 is replayed once with `tools/replay` at that branch's tip, **then** `benchmark/plan-6-evonics.md` gets one "after plan 58" line and a plan 58 table with, for that replay and each of plan 54's 3 "before" replays: Moves done, questions on who owns a shared job, Overtaken-Check questions, scripted jobs not on Sonnet, Sonnet jobs that failed their exact check, failures not found, and test-layer minutes and verification money (shown only).

## Rules
- Plan 58 is done when, on the "after" replay, questions on who owns a shared job = 0, scripted jobs not on Sonnet = 0, Sonnet jobs that failed their exact check = 0, failures not found = 0, and Overtaken-Check questions = 1 when any Overtaken Check is red.
- Minutes and money are shown and never decide. The map's "test-layer minutes per plan halved" target is read on this replay against plan 54's 3 "before" replays and decides nothing about plan 58.
- The "before" replays are plan 54's 3 (Task 54.3); they must exist before the "after" replay runs.

## Examples
| Input | Expected output |
|-------|-----------------|
| Move handler on Sonnet, `check-move` passes | counted, 0 failures |
| PR rule check on Opus | scripted jobs not on Sonnet = 1 → not done |
| Minutes 41 vs before middle 68, every count right | Done; minutes shown only |
| One failure every "before" replay found is missing | Not done |

## Not shown in the demo
- All numbers are made up.
