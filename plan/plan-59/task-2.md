# Sub-plan: The judges' Break Collection

**plan-id:** 59  ·  **task-id:** 59.2  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** none

**After this you can:** List every Caught Break per Judge Job and put any one back into a throwaway copy

## Goal
`test/break-collection/judges/` holds, for each Judge Job but check-in, every past catch that can be put back and one planted break per rule of that job no past catch reaches, each one put back alone into a throwaway copy of Evonics_Gym.

## Why
- **Why the user wants this:** money and usage limits; the map "Faster, cheaper verification" cuts verification cost without reducing quality (see plan 59 `why`). 43 Opus judges cost $57.22 in Evonics_Gym plans 6–11, 46% of verification.
- **Why this result:** as plan 59 `why`; the user took every recommendation.
- **Why this approach:** as plan 59 `how`.

## Out of scope
- Running any judge on the breaks (59.3).
- Catches 7 and 8 (PR Review, plan 58).
- Changing any Evonics_Gym file: breaks are put back only in throwaway worktrees.

## Permissions
- none (as the plan)

## Final State
One folder per break with `break.json` (project, base commit, `revert <fix>` or `patch break.patch`, the brief, `expect`, source) and a `README.md` listing every break per job; a Check puts each back in a throwaway worktree and confirms it applies and that the `expect` Check or item exists there.

### Final Verification
- `plan/plan-59/task-2-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- The 6 past catches are present under their jobs: docs-count conflict (old-problems), board-step bug (task), fooled boards Check (final), weak cell-(0,0) Check and skip-fooled guard, planted (coverage), file-mode guard hole (check-review).
- Every rule of the five jobs' sections in `agents/cross-judge-chef/AGENT.md` is reached by at least one break; the README maps rule → break.
- Each break puts back alone into a throwaway worktree of Evonics_Gym; the user's Evonics_Gym folder is unchanged afterwards (`git status` identical).

## Current Delta
- No collection exists; commits as listed in plan 59 `current delta`; skip-fooled guard was never committed (bb703f7e already rejects skips).

## How 
- File format as plan 59 `how`. Briefs are copied from the saved judge briefs in the Evonics_Gym chat logs where they exist, otherwise written from the job's playbook.
- Planted breaks are as small as possible: one changed line or file.

### How out of scope
- Anything another Task of plan 59 does.

## Context
- [plan] Plan 59 `context` applies.

## Other Specs
- none
