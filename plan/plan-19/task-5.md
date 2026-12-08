# Sub-plan: Telling the rest of the stack

**plan-id:** 19  ·  **task-id:** 19.5  ·  **Date:** 2026-12-07  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 19.3, 19.4


## Goal
`/grill-how`, `/cross-map` and `/cross-research` lead to `/cross-prototype` where it helps, and the guides list the skill and `show-prototype`.

## Why
- **Why the user wants this:** A prototype strengthens the how of a plan, so it has to be offered where the how is decided.
- **Why this result:** It is expensive, so it is only offered, never started without a yes. One saved copy keeps the project clean.
- **Why this approach:** The existing skills work, so only the lines that conflict change.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- `skills/cross-execute/`, `skills/cross-plan/` and `skills/grill-how-with-docs/`.
- Running `/cross-research`.

## Permissions
- The only existing file that may be deleted is the empty `skills/cross-research/playbooks/conjure-prototypes.md`. It may be deleted without asking.
- Old tests that expect `prototypes` as an Output Type, or 8 Output Types, may be changed to expect 7 without `prototypes`, without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The three skills and the guides read as in the demo, and a prototype ticket on a map can be worked on once the skill is installed.

### Final Verification
- `plan/plan-19/task-5-demos/01-before-and-after.slides.html` (+ `.spec.md`): before and after for the three skills and the guides. Playbook: `slides`.
- The plan's three real sessions, run by the user, pass.



## Current Delta
- `skills/grill-how/SKILL.md` has no rule that offers a prototype.
- `skills/cross-map/playbooks/prototype.md` step 4 saves a second copy. `skills/cross-map/SKILL.md` covers prototype files in "Files On Their Own Branch", and agents of `/cross-prototype` in "Pass that rule on".
- `skills/cross-research/SKILL.md` names `prototypes` in its description, its list of 8 types, its "try it" rule and its run order. `playbooks/conjure-prototypes.md` is empty. `GLOSSARY.md` says eight.
- `README.md`, `docs/README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and the `pick-a-skill` diagram list neither the skill nor the tool.
- `test/plan_1` and `test/helpers/research_report.py` expect `prototypes` to be an Output Type.



## How 
- The rule for `/grill-how`, word for word: "**Offer a prototype**: when a question has 2 or more really different answers and seeing them run would help the user choose, or the user says "try it", offer `/cross-prototype` with a yes/no. Never run it without a yes."
- `/cross-map` changes in three places only: step 4 of `playbooks/prototype.md`, and "Files On Their Own Branch" and "Pass that rule on" in `SKILL.md`.
- `/cross-research` changes only where it names `prototypes`. These are text edits.
- The diagram is changed in `docs/images/build.py` and redrawn by running it.

### How out of scope
- Rewriting or reordering any existing text.



## Context
- [how] `/cross-research` is not ready. Nothing may run it or offer it until the user says so. The hand-over in its text takes effect once the user uses it.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
