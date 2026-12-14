# Sub-plan: The final check is marked

**plan-id:** 58  ·  **task-id:** 58.1  ·  **Date:** 2026-12-13  ·  **Status:** in progress

**depends-on:** none

**After this you can:** See `CROSS_VERIFICATION_RUN=final` in a final verification's layer run

## Goal
Every layer run a judge starts carries `CROSS_VERIFICATION_RUN` set to `check-in`, `task` or `final`, so a project's Checks can tell the last check before a PR from the others.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" aims to cut verification time and tokens without reducing quality (see plan 58 `why`). Evonics_Gym plan 13's visual Checks must render every page fresh only at the final check; today nothing tells a Check which kind of run it is in.
- **Why this result:** as plan 58 `why`; the user took every recommendation.
- **Why this approach:** as plan 58 `how`.

## Out of scope
- Any project reading the variable (Evonics_Gym plan 13 does).
- Changing which Checks run: every verification still runs the whole layer.

## Permissions
- none (as the plan)

## Final State
The judge's instructions set the variable for every layer run it starts, from the kind of verification in its brief, and `cross-verification/SKILL.md` documents it for Layer Files.

### Final Verification
- `plan/plan-58/task-1-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- Given a check-in, a Task's own verification and the final verification in a one-Task test project whose Layer File echoes the variable, the three Run Records show `check-in`, `task` and `final`. (skill run: /cross-execute)
- A layer run started without the variable (by hand) behaves as today; Checks that ignore it run as today.
- `cross-verification/SKILL.md` names the variable, its three values and that a project may ignore it.

## Current Delta
- judge-chef :37 runs `Run all` with no signal; :38 and `handle-verification.md:28` hold the kind of run only in the brief.

## How 
- (decided by Claude) The judge sets `CROSS_VERIFICATION_RUN` in the environment of the `Run all` command; the brief's kind decides the value: check-in or fix round → `check-in`, a Task's own verification → `task`, the final verification → `final`.
- Builder Tests in `test/cross_execute/test_plan_58_task_1_*.py` check the wording in the judge's instructions and handle-verification.

### How out of scope
- Anything another Task of plan 58 does.
