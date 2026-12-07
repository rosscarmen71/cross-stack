# Sub-plan: A worked sample run

**plan-id:** 4  ·  **task-id:** 4.6  ·  **Date:** 2026-12-02  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 4.1, 4.2, 4.3, 4.4, 4.5


## Goal
Run `/cross-prototype` once for real on "how does the Plan View refresh when the plan file changes?", with the user answering each question, and save the result into plan 4.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- Changing `skills/cross-plan/tools/serve-plan.py` or the Plan View itself: options run on copies or import it.
- Any other plan file.

## Permissions
- (From the plan.) The only file any Task may delete is `skills/cross-research/playbooks/conjure-prototypes.md`.
- Task 4.6: never stop, restart or bind to the port of an already-running `serve-plan.py`; its options use their own free ports.
- Task 4.6: change `plan/plan-4.md` only by appending to its `how` list.


## Final State
`plan/plan-4/prototypes/01-plan-view-refresh/` holds a README in the template's format and one `option-<letter>-<slug>/` per built option, and `plan-4.md`'s `how` list has the appended link or spec lines.

### Final Verification
- `plan/plan-4/task-6-demos/01-sample-run.spec.md`: what the run must show and leave behind. Playbook: `spec`.
- The plan's global demo 03 is the expected shape of the run.
- Plan N1–N7, N13, N15 and N16 hold for this run, shown by its transcript and `git status`.
- The user approves the sample.



## Current Delta
- No prototype has ever been made with `/cross-prototype`; `plan/plan-4/prototypes/` does not exist.



## How 
- Started by a person typing `/cross-prototype`, with no `Caller:` line and no `Demo:` (so `/grill-what` runs first), unless the user picks otherwise when the run starts.
- This Task needs the user live: the Execution Agent pauses for each question.

### How out of scope
- none



## Context
- none



## Other Specs
- none
