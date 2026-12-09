# Sub-plan: Critiquing code

**plan-id:** 29  ·  **task-id:** 29.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
Write the `/cross-critique` door and the steps for critiquing code: what it looks at, the attacks on a throwaway copy, proving each problem, asking `/cross-design`, asking before a test team, and writing the parent ticket and sub-issues (or `critique/` files) with no repeats.

## Why
- **Why the user wants this:** the user wants bulletproof code, and one skill that rips it to shreds trying to break it. They really like how pstack finds, proves and writes up bugs, and want problems written up its way. Finding is kept apart from fixing: the user chooses which problems get fixed, by closing the tickets they don't want.
- **Why this result:** missing a real problem is worse than a false alarm, so when unsure it searches harder, and an unproven suspicion is kept as a hunch. One sub-issue per problem lets the user choose by closing what they don't want. A ticket made as soon as a problem is proven means a stopped run still leaves what it found. A grid shows at a glance which part was never tried for which kind of attack.
- **Why this approach:** a short `SKILL.md` with the code and ticket playbooks opened only when needed, as `/cross-design` and `/cross-research` are laid out. Proven by live runs scored by two judges on different models, on a sample app with planted problems so that "did it miss something?" is checkable.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Attacking a skill (Task 29.2).
- `/cross-design`'s own files (Task 29.3).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Typing `/cross-critique` on code runs the whole thing on a throwaway copy and leaves one parent ticket with a sub-issue per problem worth fixing, worst first, or the same in `critique/`, and changes nothing else in the project.

### Final Verification
- `plan/plan-29/task-1-demos/01-critiquing-code.slides.html` (+ `.spec.md`). The steps of a run on code, what each file holds, and what done looks like. Made with the slides playbook.
- Global demos `01-the-tickets`, `02-a-whole-run`, `05-is-it-proven` and `06-what-happens-to-a-proven-problem` match what happens, and the `/cross-critique` tab of `03-the-design-handoff`.
- Must-haves NN1 to NN10 hold.
- Live runs 1, 2, 3 and 5 pass both judges.



## Current Delta
- `skills/cross-critique/` doesn't exist, so typing `/cross-critique` gives "Unknown skill".
- `rules/cross-doors.md` has no row for it, and `test/test_doors.py` fails for any unlisted skill.
- Nothing adds `critique/` to `.git/info/exclude`.



## How 
- `skills/cross-critique/SKILL.md`: `disable-model-invocation: true`, no "Use when…" line, the professional line at its start, then the steps: what it looks at, the copy, the attacks (`interrogate`, and `swarm` only after the user's yes), proof, asking `/cross-design` by following `skills/cross-design/playbooks/when-an-agent-asks.md`, the tickets, and the chat summary. It points to `playbooks/skill.md` for a skill.
- `playbooks/code.md`: the 12 kinds of attack, the expert comparison on the few biggest choices, the second fresh agent (`principle-maker-never-has-the-last-word`), more runs for a sometimes-break, and attackers and test team (`principle-use-helpers-on-purpose`).
- `playbooks/tickets.md`: the parent ticket, the Coverage Grid or one row per kind, hunches, "left out on purpose", the pstack sections with `blast-radius`, no labels, worst first at the end, unfinished runs, no repeats from earlier parent tickets, the private security file on a public project, and the `critique/` layout without GitHub.
- A row in `rules/cross-doors.md` with its one job, such as "Find what is broken, badly designed or could be better, and make a ticket for each", and the "Later plans add rows" line no longer names it.
- The build asks the user once before making the public test repo `critique-sandbox`.

### How out of scope
- Attacking a skill: `playbooks/skill.md` (Task 29.2).
- Any change to `skills/interrogate/`, `skills/swarm/` or `skills/blast-radius/` (NN11).



## Context
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [order] Built once plans 23, 24 and 25 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.
