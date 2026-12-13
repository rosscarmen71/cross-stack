# Sub-plan: The compare tool and its Catch Proof

**plan-id:** 57  ·  **task-id:** 57.1  ·  **Date:** 2026-12-13  ·  **Status:** approved


**depends-on:** none

**After this you can:** run `skills/cross-verification/tools/compare-layer` on an Evonics_Gym Run Record and read `pass · old · new` with one line per Check that is not `pass`, and read the tool's Catch Proof table.

**Worth attacking:** every later judge starts from this tool's sorting, and its Catch Proof is the only gate that can reject it.

## Goal
A standard-library tool next to `show-layer` sorts every Check of a Run Record against the Baseline as `pass`, `old` or `new`, saves and finds Old-Failure Proofs, fails closed, and passes a Catch Proof on every Caught Break in what it does.

## Why
- **Why the user wants this:** Inherited from plan 57: the map "Faster, cheaper verification" found judges comparing about 175 Checks with the Baseline by hand in big Opus contexts (the 12 costliest judges are 57% of judge cost).
- **Why this result:** the compare is mechanical, so code does it and the judge investigates only `new` lines; a Catch Proof is needed because the tool changes the last check before the PR.
- **Why this approach:** plan 57 How: "The compare tool", "Test names", "The Baseline per Check".

## Out of scope
- The judge's instructions and brief: when it runs the tool, saves a proof and cites one (57.2).
- The `plan/plan-<id>/layer/` folder's `.gitignore` and hiding it from builders (57.3); this Task's tests use a temporary folder.
- Any change to the judge's instructions (57.2).
- Any change to a runner or to the Run Record's fields.

## Permissions
- Inherited from plan 57's Permissions.

## Final State
`skills/cross-verification/tools/compare-layer <folder> --plan <id> [--record <path>] [--json]` prints demo 04's lines and `compare-layer --save-proof <check id>` writes an Old-Failure Proof to `plan/plan-<id>/layer/proofs/`; a Catch Proof script replays every Caught Break 3 times through `--json` and writes its table to `plan/plan-57/catch-proof.md`.

### Final Verification
- `plan/plan-57/task-1-demos/01-compare-lines.spec.md`: the tool's printout and `--json` for six cases. Playbook: spec.
- `plan/plan-57/demos/04-compare-tool.html`: the tool's lines, edge cases and Catch Proof table.
- Non-negotiables N2 and N6 of plan 57.
- The tool never runs a Check, and writes only through `--save-proof`, which refuses a Check that is not `fail` with a message at the Baseline commit in the Baseline worktree's own Run Record.

## Current Delta
- Plan 57 Current Delta: "Old proofs are free text" (nothing is keyed by Check, Baseline commit and message).
- Plan 57 Current Delta: "The judge compares by hand" (no code joins the Run Record, `baseline.md`, `checks-<task id>.md` and verdicts; `show-layer`'s `read_baseline` ignores `Commit:` and its names do not match Evonics_Gym's Run Record ids).

## How 
- Plan 57 How: "The compare tool", "Test names", "The Baseline per Check", "Saving an old-failure proof", "The Catch Proof", "cross-stack's own tests stay as they are".

### How out of scope
- Changing `show-layer`'s own `read_baseline`.

## Context
- [demos] Running example: Evonics_Gym plan 6, Task 6.1, 175 Checks, Baseline 702cd005.

## Other Specs
- Exit codes: 0 no `new`; 1 at least one `new`; 2 unreadable Run Record; 64 bad usage.
