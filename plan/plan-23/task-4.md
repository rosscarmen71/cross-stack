# Sub-plan: Catch skills added later

**plan-id:** 23  ·  **task-id:** 23.4  ·  **Date:** 2026-12-09  ·  **Status:** approved


**depends-on:** 23.2, 23.3


## Goal
A test fails, naming each file, when any skill or agent in the stack (apart from the principles) doesn't read the principle at its start.

## Why
- **Why the user wants this:** in the user's words, it is "a fundamental core thing" that has to "permeate everything in the code base". See the plan.
- **Why this result:** Skills written later, such as `/cross-design`, must not slip through (round 1, Q4).
- **Why this approach:** A test is the only thing that reliably reaches skills nobody has written yet.


## Out of scope
- Live runs. They are the plan's final check.

## Permissions
- Inherited from the plan: live runs and test installs use a temporary test home folder, never the user's real `~/.claude`.
- Inherited from the plan: adding the one line to copied skills and agents needs no asking, and any other change to them stops and asks.



## Final State
The test passes now, and fails when the line is missing.

### Final Verification
- `plan/plan-23/task-4-demos/01-test-output.html` (+ `.spec.md`). What the test prints when everything has the line, and when one skill and one agent don't. Made with the interactive-prototype playbook.
- `test/test_work_like_a_professional.py` checks every `SKILL.md` under `skills/` (the `third-party/` ones included) except `skills/principle-*/`, and every `agents/*/AGENT.md`, for the principle's name in the first 15 lines after the frontmatter.
- It passes after Tasks 23.2 and 23.3.
- Run on a copy with the line removed from one skill and one agent, it fails and names both files (NN4).
- It also fails if a principle in `skills/principle-*/` reads it.



## Current Delta
- No test checks that skills read any principle. Tests are Python `unittest` files in `test/`.



## How 
- Follow the style of the existing tests in `test/`.

### How out of scope
- none



## Context
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [later skills] The user chose a test over relying on each later plan (round 1, Q4).




## Other Specs
- none
