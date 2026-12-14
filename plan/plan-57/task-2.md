# Sub-plan: The judge starts from the tool and cites old failures

**plan-id:** 57  ·  **task-id:** 57.2  ·  **Date:** 2026-12-13  ·  **Status:** approved


**depends-on:** 57.1, 57.4

**After this you can:** read a check-in judge's brief with the tool's lines, the last verdict and the diff since it, and see an old failure cited from `plan/plan-<id>/layer/proofs/` instead of proven again.

## Goal
Every judge starts from `compare-layer`'s lines and investigates every `new` line itself; at check-ins and fix rounds it is given only the tool's lines, the last verdict and the diff since it; it cites an Old-Failure Proof only on an identical Check, Baseline and message, and always re-runs breaks.

## Why
- **Why the user wants this:** Inherited from plan 57: judges re-proved the same 9 old failures on a Baseline that never moved, and read everything at every check-in.
- **Why this result:** the last check before the PR keeps its full read, so only the compare tool needs a Catch Proof (plan 57 Why).
- **Why this approach:** plan 57 How: "What the judge is given at a check-in", "Saving an old-failure proof".

## Out of scope
- The tool itself (57.1); saved tricks and loops (57.3); PR Review (57.4).
- Any change to which Checks run: every Check still runs (N3).

## Permissions
- Inherited from plan 57's Permissions.

## Final State
`agents/cross-judge-chef/AGENT.md` has the judge run `compare-layer` after every layer run and start from its lines, save a proof with `--save-proof` after proving an old failure on the Baseline worktree, and cite `proof: <path>` in its failure block; `handle-verification.md` gives the reduced brief at check-ins and fix rounds and today's brief plus the tool's lines at a Task's own verification and the final verification.

### Final Verification
- `plan/plan-57/task-2-demos/01-briefs-and-citing.spec.md`: the two briefs and four citing cases. Playbook: spec.
- Moments 1, 3 and 6 of `plan/plan-57/demos/01-a-run-today-and-after.html`.
- Non-negotiables N3, N4 and N5 of plan 57.
- If the tool prints `ALL FAIL`, the judge compares by hand as today.

## Current Delta
- Plan 57 Current Delta: "The judge compares by hand" (`AGENT.md:35,44-49`), "Old proofs are free text" (`AGENT.md:85,94`), "The judge's brief has no tool lines, last verdict or diff" (`handle-verification.md:19-26`).

## How 
- Plan 57 How: "What the judge is given at a check-in", "Saving an old-failure proof", "Older Checks that pin changed text".
- The judge's writable list (`AGENT.md:17`) gains `plan/plan-<id>/layer/proofs/`, written only through `compare-layer --save-proof`.

### How out of scope
- Changing the verdict's other fields or file names (plan 55).

## Context
- [map] Breaks are always re-run (map, Q3 A): plan 6's fooled Check was caught only 3 of 6 times.

## Other Specs
- none
