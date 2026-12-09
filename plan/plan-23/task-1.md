# Sub-plan: The principle and its docs

**plan-id:** 23  ·  **task-id:** 23.1  ·  **Date:** 2026-12-09  ·  **Status:** approved


**depends-on:** none


## Goal
Write `skills/principle-work-like-a-professional/SKILL.md` from demo 5, and add its entry, index row and diagram to `docs/principles.md` and its row to `docs/skill-catalogue.md`, as demo 7 shows.

## Why
- **Why the user wants this:** in the user's words, it is "a fundamental core thing" that has to "permeate everything in the code base". See the plan.
- **Why this result:** The user can type it today, and every later Task points to it.
- **Why this approach:** The same short form and docs entry as every other principle, so it reads like one of them.


## Out of scope
- The line in skills and agents (Tasks 23.2 and 23.3).
- Any change to `principle-clarify-first` or other principles. The research rule belongs to Plan: Interviews.

## Permissions
- Inherited from the plan: live runs and test installs use a temporary test home folder, never the user's real `~/.claude`.
- Inherited from the plan: adding the one line to copied skills and agents needs no asking, and any other change to them stops and asks.



## Final State
The principle exists, can be typed, never starts by itself, and has its docs entry.

### Final Verification
- `plan/plan-23/task-1-demos/01-typing-it.html` (+ `.spec.md`). Typing the principle on a screen, a bug and a test, each with a different professional, and the docs. Made with the interactive-prototype playbook.
- `skills/principle-work-like-a-professional/SKILL.md` has `name: principle-work-like-a-professional`, `disable-model-invocation: true`, no `hooks:` line, and every rule in `plan/plan-23/demos/05-the-principle.spec.md`, and nothing Grill: How does the whole stack work like a professional? didn't settle.
- Typing `/principle-work-like-a-professional make the Plan View nicer` in a test home folder gives what a top professional would do that the request doesn't ask for, the best source, what would prove it works, and a question. The request is not rewritten. Every source named is real and says what it claims (NN2), or it says it is guessing.
- `docs/principles.md` has the entry and index row from demo 7, and `docs/images/principle-work-like-a-professional.svg` with alt text. `docs/skill-catalogue.md` has its row.
- Every test that passed before still passes, `test/plan_2/test_plan_level.py` included.



## Current Delta
- The principle doesn't exist, so typing it gives "Unknown skill".
- `docs/principles.md` and `docs/skill-catalogue.md:28-43` have no entry for it.



## How 
- Write the principle from demo 5. The wording may be tightened, and every rule kept.
- The diagram follows the style of the other SVGs in `docs/images/`: a bad and a good case side by side.

### How out of scope
- Rewording the entries of other principles.



## Context
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [build order] Plan: The other shared rules (plan 24) also edits `docs/principles.md` and `docs/skill-catalogue.md`. Plans that edit the same file are built one at a time.




## Other Specs
- The principle's text is about one screen long, like the longer principles.
