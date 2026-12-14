# Sub-plan: Scripted jobs on Sonnet

**plan-id:** 58  ·  **task-id:** 58.4  ·  **Date:** 2026-12-13  ·  **Status:** in progress

**depends-on:** 58.3

**After this you can:** Read the new Run Settings row and PR Review's Catch Proof table

## Goal
The Move's Verification Handler, git-only Queue Entries and, if its Catch Proof passes, PR Review run on Sonnet at effort high; every other role keeps its model.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" aims to cut verification time and tokens without reducing quality (see plan 58 `why`). 97 of 101 agents in plans 6–11 ran on Opus; Opus costs twice Sonnet; the Move handlers and PR-text reviews were about $43.
- **Why this result:** as plan 58 `why`; the user took every recommendation.
- **Why this approach:** as plan 58 `how`.

## Out of scope
- Judges, builders, the Execution Agent and Check-writing Verification Handlers: the Cheaper judges plan.

## Permissions
- none (as the plan)

## Final State
Run Settings row `Model: scripted jobs | sonnet, effort high`, passed as the spawn's model for the three jobs; PR Review's Catch Proof in `plan/plan-58/catch-proof.md`.

### Final Verification
- `plan/plan-58/task-4-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-58/demos/03-sonnet-and-replay.slides.html` slide 1 and its spec. Playbook: slides.
- The Run Settings table has the new row, and the Move, git-only entries and PR Review in `/cross-execute` and `job-pr` pass it as `model`.
- Catch Proof: every Caught Break of PR Review, 3 runs each on Opus and Sonnet (5 on disagreement); Sonnet catches each at least as often, or PR Review stays on Opus with the reason in the row (N5). (skill run: cross-judge-chef)

## Current Delta
- chef AGENT.md:46-49, SKILL.md:64,77,84,309, opening-a-pr.md:20, job-pr/SKILL.md:46; no test pins the model rows.

## How 
- Caught Breaks: every past `Broken:` line in saved `pr-review.md` files of both repos, plus one planted break per rule no saved one reaches, stored in `test/fixtures/plan-58/`.

### How out of scope
- Anything another Task of plan 58 does.
