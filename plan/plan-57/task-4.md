# Sub-plan: Review loops stop at the limit

**plan-id:** 57  ·  **task-id:** 57.4  ·  **Date:** 2026-12-13  ·  **Status:** approved


**depends-on:** none

**After this you can:** see a disputed PR line deleted rather than reworded, `broken-lines.md` handed to the next fresh reviewer, and a question to you after 3 more reviewers, in `/cross-execute`, `job-pr` (and so `/cross-map`) and `/cross-mode`.

## Goal
Every PR Review keeps every disputed line in `broken-lines.md`, the builder deletes a disputed line instead of rewording it, and after `fix attempts` more fresh reviewers (3 by default) the user is asked; fixing a failing Check keeps no limit.

## Why
- **Why the user wants this:** Inherited from plan 57: the Move PR took 9 review rounds, 3 hours and about $10.50.
- **Why this result:** each rewrite brought a new unproven claim (Move PR rounds 4–6).
- **Why this approach:** the new decision record "Review loops stop at a limit; fixes still do not" (plan 57 New Words And Decisions).

## Out of scope
- The coverage loop (57.3) and any fix loop on a failing Check (no limit, ADR 0033).

## Permissions
- Inherited from plan 57's Permissions.

## Final State
`cross-execute-chef`'s Run Settings hold `fix attempts` (3, review loops only); `handle-task.md`, `shipping.md`, `opening-a-pr.md`, `job-pr/SKILL.md` and `cross-mode/playbooks/opening-a-pr.md` keep `broken-lines.md`, delete disputed lines and ask at the limit; the judge's "Reviewing A PR" section reads `broken-lines.md` and writes each `Broken:` line with the line's text.

### Final Verification
- `plan/plan-57/task-4-demos/01-pr-review-rounds.spec.md`: three review rounds and the question. Playbook: spec.
- Moment 5 of `plan/plan-57/demos/01-a-run-today-and-after.html`.
- Plan 57 Final Verification: "PR lines deleted, not reworded".
- No file still says a PR Review has no limit; every "no limit" left is about fixing a failing Check.

## Current Delta
- Plan 57 Current Delta: "Fix-loop limits" (PR Reviews) and "PR Review starts from nothing".

## How 
- Plan 57 How: "Review loops stop at a limit, fixes do not", "PR Review keeps disputed lines", "Older Checks that pin changed text".

### How out of scope
- Changing what a PR reviewer checks.

## Context
- [map] The map's Map PR follows `job-pr`, so `/cross-map` needs no edit of its own.

## Other Specs
- none
