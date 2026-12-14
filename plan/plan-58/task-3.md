# Sub-plan: Overtaken Checks get one question

**plan-id:** 58  ·  **task-id:** 58.3  ·  **Date:** 2026-12-13  ·  **Status:** in progress

**depends-on:** 58.1, 58.2

**After this you can:** Answer one question and see each Check re-anchored, removed or kept red

## Goal
A Check the judge proves a finished plan's approved change made wrong is an Overtaken Check: the run asks one question listing all of them, does not wait, and carries out each answer.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" aims to cut verification time and tokens without reducing quality (see plan 58 `why`). 7 Evonics_Gym Checks frozen to finished plans stayed red forever, cost about 62 s of every ~190 s run, and hid a broken README link.
- **Why this result:** as plan 58 `why`; the user took every recommendation.
- **Why this approach:** as plan 58 `how`.

## Out of scope
- Clearing Evonics_Gym's own Overtaken Checks: Evonics_Gym plan 13.
- Re-anchoring or removing without an answer.

## Permissions
- none (as the plan)

## Final State
A fourth old-problem kind `overtaken Check`, proven by the judge; one non-blocking `needs-human` record of kind `overtaken Checks` per run; answers carried out by a Verification Handler and recorded in the Coverage Map history, never offered again.

### Final Verification
- `plan/plan-58/task-3-demos/01-behavior.spec.md`: this Task's behaviors and examples. Playbook: spec.
- `plan/plan-58/demos/02-overtaken-checks.slides.html` and its spec, every behavior and example. Playbook: slides.
- A test project with 3 Checks made wrong by a finished plan and 1 real old bug: one question listing the 3 (with plan and commit), the old bug ticketed as today, the plan not waiting. (skill run: /cross-execute)
- With no answer: nothing re-anchored or removed (N3). (skill run: /cross-execute)
- Re-anchor: Check Review ok and a planted break of today's state turns it red (N4). Remove: deleted with a `by answer <record>` history row. Keep red: recorded; the next run does not offer it.

## Current Delta
- old-problems.md:11-16, :55, :81; cross-verification SKILL.md:148; one-set.md:53-56; judge-chef :103-111, :121; SKILL.md:231,237.

## How 
- Proof: Check passes on the commit's parent, fails on the commit, commit inside a done plan's approved scope.
- The answer record stands in for a What Changes From Before line for SKILL.md 5.6 and one-set rule 3.
- Every judge reads `by answer` history rows before offering a Check.

### How out of scope
- Anything another Task of plan 58 does.
