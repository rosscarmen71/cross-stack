# Sub-plan: A model per Judge Job

**plan-id:** 59  ·  **task-id:** 59.1  ·  **Date:** 2026-12-13  ·  **Status:** approved

**depends-on:** none

**After this you can:** See `judge · <job>` and its model (Opus for all, until proven) in a run's cost summary

## Goal
Every judge of the six Judge Jobs is started on the model and effort `tools/judge-model <job>` prints and is named `judge · <job>`, and the meter and closing cost show it; with no proofs yet, every job prints `opus medium` · "no Catch Proof", so runs behave as today.

## Why
- **Why the user wants this:** money and usage limits; the map "Faster, cheaper verification" cuts verification cost without reducing quality (see plan 59 `why`). 43 Opus judges cost $57.22 in Evonics_Gym plans 6–11, 46% of verification.
- **Why this result:** as plan 59 `why`; the user took every recommendation.
- **Why this approach:** as plan 59 `how`.

## Out of scope
- Any Catch Proof or Break Collection (59.2, 59.3).
- Recording misses (59.4).
- PR Review, /cross-mode checking and testers.

## Permissions
- none (as the plan)

## Final State
`tools/judge-model` (with `miss`/`close` stubs left to 59.4) reads proofs and prints a model; the `Model: judges` Run Settings row reads "per Judge Job, from `tools/judge-model`"; every spawn site of the six jobs calls it and passes model and effort; spawn descriptions start `judge · <job>`; `tools/meter` labels them by job and the closing cost line adds `stayed: <reason>`.

### Final Verification
- `plan/plan-59/task-1-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-59/demos/02-misses-and-cost-summary.slides.html` slide 2 and its spec (cost summary). Playbook: slides.
- With no proof index, `tools/judge-model <job>` prints `opus medium · no Catch Proof` for each of the six jobs, and exits non-zero on an unknown job.
- With a fixture proof saying `sonnet high` and matching sha256s it prints `sonnet high`; with one byte changed in either hashed file, `opus medium · proof stale: judge instructions changed` (N2, Builder Test).
- Every spawn site of the six jobs names `tools/judge-model <job>` and passes its model and effort; a user's change to `Model: judges` still wins for that run.
- A run's closing cost shows each judge as `judge · <job>` with its model. (skill run: /cross-execute)

## Current Delta
- `agents/cross-execute-chef/AGENT.md:48`, `handle-verification.md:17`, `old-problems.md:25`, `handle-task.md:34`, `cross-execute/SKILL.md:85`, `cross-verification/SKILL.md:34-38,160`; `tools/meter:173-184`; frontmatter `agents/cross-judge-chef/AGENT.md:4-5` stays `opus`/`medium` as the fallback.

## How 
- `tools/judge-model`, proof index, sha256 and fail-closed rule as plan 59 `how`.
- Judge Job names `check-in`, `old-problems`, `check-review`, `coverage`, `task`, `final`.

### How out of scope
- Anything another Task of plan 59 does.

## Context
- [plan] Plan 59 `context` applies.

## Other Specs
- none
