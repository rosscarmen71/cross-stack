# Sub-plan: The line in every skill

**plan-id:** 23  ·  **task-id:** 23.2  ·  **Date:** 2026-12-09  ·  **Status:** approved


**depends-on:** 23.1


## Goal
Every one of the 41 skills reads the principle once at its start, prints the 📖 line, and tells the agents it starts to read it, with nothing else in them changed.

## Why
- **Why the user wants this:** in the user's words, it is "a fundamental core thing" that has to "permeate everything in the code base". See the plan.
- **Why this result:** It must reach every skill, the copied ones too (round 1, Q2), and change nothing else in them.
- **Why this approach:** Each kind of skill gets the principle the way it already names principles, which is the fewest changed lines.


## Out of scope
- Agent files (Task 23.3).
- Changing what any skill does, such as undecided choices, `task-decompose.md` or the research rule. Those belong to Plan: Builds that solve problems, Plan: Helpers and honest checking and Plan: Interviews.
- Principles, hooks and tools.

## Permissions
- Inherited from the plan: live runs and test installs use a temporary test home folder, never the user's real `~/.claude`.
- Inherited from the plan: adding the one line to copied skills and agents needs no asking, and any other change to them stops and asks.



## Final State
All 41 skills read the principle at their start, and each differs from before by the line only.

### Final Verification
- `plan/plan-23/task-2-demos/01-skill-starts.html` (+ `.spec.md`). The top of four kinds of skill file before and after, and what the user sees. Made with the interactive-prototype playbook.
- These 41 skills have the line within the first 15 lines after their frontmatter: `cross-plan`, `cross-execute`, `cross-verification`, `cross-map`, `cross-mode`, `cross-prototype`, `cross-research`, `grill-what`, `grill-what-with-docs`, `grill-how`, `grill-how-with-docs`, `grill-non-negotiables`, `grill-with-docs`, `domain-modeling`, `why`, `architect`, `arena`, `interrogate`, `tdd`, `in-your-own-words`, `create-verification-skill`, `maintain-verification-skill`, `blast-radius`, `how`, `correct`, `reflect`, `recall`, `bro`, `ketchup`, `teach`, `swarm`, `figure-it-out`, `show-me-your-work`, `no-comments`, `unslop`, `technical-writing`, `benchmark-checklist`, and Matt Pocock's `grilling`, `grill_me`, `wayfinder` and `improve-codebase-architecture`.
- Typing any of them in a test home folder prints `📖 Applying principle-work-like-a-professional` before its first piece of work.
- `grill-what` has the principle added to its `**Principles:**` list. `cross-plan` has the line under its title, the principle in step 0's list, and a row in `## Principles` saying every step. `cross-execute` and `cross-verification` have the line and the row.
- Every other skill has this sentence under its title, or right after its frontmatter when it has no title: "Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout."
- A diff of each skill from pstack or Matt Pocock against its version before the Task shows the added line and nothing else (NN1).
- `README.md` says "third-party skills, each with one added line" instead of "unchanged third-party skills". `skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md` and `skills/third-party/pstack/ADAPTED.md` say the one line was added.
- In a chat where the user typed no skill, no principle is read and no 📖 line is printed (NN5).
- `test/plan_2/test_plan_level.py` and every other test that passed before still pass.



## Current Delta
- Only `grill-what` lists principles at its start. `cross-plan`, `cross-execute` and `cross-verification` name them step by step. The other 37 name none.
- 14 of the skills arrive with Plan: The pstack skills, which this plan waits for.



## How 
- Change only the lines above, with Edit on those lines, never by rewriting a file.
- Use the exact same sentence in every skill that names no principles.

### How out of scope
- Moving the third-party skills out of `skills/third-party/`.



## Context
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [scope] The pstack and Matt Pocock skills get the one line too (round 1, Q2).




## Other Specs
- If Plan: The pstack skills left a different set of skills in the stack, the list follows what is there. Task 23.4's test is the final word.
