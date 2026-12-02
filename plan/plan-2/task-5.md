# Sub-plan: Docs and glossary

**plan-id:** 2  ·  **task-id:** 2.5  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 2.1, 2.3, 2.4


## Goal
A principles page with one six-part entry and `build.py` SVG per principle cross-plan applies, linked from the catalogue; `Context` and Plan View documented; five glossary terms added.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they must elaborate constantly and rant to be understood; cross-plan claims to apply principles but does not act like it; demos and visuals are the user's preferred way to understand.
- **Why this result:** The user wants to know what each principle does, why it matters and what it asks for, with a visual; today the catalogue only lists names.
- **Why this approach:** `docs/principles.md` as its own page (the catalogue would become ~11 screens long); SVGs via `build.py` per the convention in `docs/README.md`.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Entries for principles cross-plan does not apply.
- Rewriting existing docs pages beyond the named additions.

## Permissions
- Inherited from the plan: `build.py` must leave existing SVGs byte-identical (stop and ask otherwise); in `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only, never delete or reword without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`docs/principles.md` has an intro, an index table (principle, one line, used by) and one entry per principle named in cross-plan's `## Principles` section (expected 11: the six new ones plus `exhaust-the-design-space`, `experience-first`, `prefer-visual-verification`, `test-behavior-not-implementation`, `decompose-tasks`). Each entry has, in order: one-line rule (blockquote), What it does, Why it matters, What it asks of the agent, How it gets that across (an SVG from `build.py` in `docs/images/principle-<name>.svg` plus a bad/good example pair), Related. `docs/skill-catalogue.md` Principles part links to it. `docs/plan-files.md` "Reading the plan file" table has a `Context` row. `docs/workflow.md` and `README.md` mention the Plan View where step 0 is described. `GLOSSARY.md` gains `Context`, `Plan View`, `Accepted As Given`, `Demo Menu`, `Sketch` in its format. The user approved every entry's text and visual.

### Final Verification
- `plan/plan-2/demos/03-docs-principles-page.html` + spec (global demo, reused): the page shape and the `get-specific` entry.
- `plan/plan-2/task-5-demos/01-docs.spec.md` (spec playbook): the entry list, the glossary entries' wording, and where each doc mention goes.
- Rule: number of `## ` entries in `principles.md` equals the number of principles in cross-plan's `## Principles` section.
- Rule: every entry has all six parts; every SVG referenced exists and is produced by a function in `build.py` (running `python3 docs/images/build.py` regenerates it unchanged).
- Rule: each entry's one-line rule matches the `description` in that principle's `SKILL.md`.



## Current Delta
- `skill-catalogue.md` lists 5 own principles in a table and 24 pstack names in a `<details>`; no per-principle page; `build.py` has no principle diagrams; `plan-files.md` lacks `Context`; `GLOSSARY.md` lacks the five terms; `workflow.md`/`README.md` do not mention a rendered view.



## How 
- One `build.py` function per principle, using the existing node kinds (you=amber, step=blue, judge=purple, file/end=green, stop=red).
- Glossary entries in the existing `**Term**: / _Avoid_:` format.

### How out of scope
- Everything in the plan's `out of scope`.



## Other Specs
- Non-negotiables from the plan apply in full.