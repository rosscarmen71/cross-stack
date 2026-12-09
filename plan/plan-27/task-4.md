# Sub-plan: /cross-research uses them

**plan-id:** 27  ·  **task-id:** 27.4  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 27.3


## Goal
Make `/cross-research` use six kinds of research, ask only when it is unclear what the research is for, send best-practice and options pieces to the small skills' methods, give one report with no repeats, and keep saved reports out of git. Remove the three playbooks they replace.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** the user should not have to know which kind of research to ask for: they just ask, and get one report. Asking about everything before starting was more than the decisions call for.
- **Why this approach:** only the lines that clash change, because existing text changes as little as possible. Pieces run the small skills' own methods, so there is one way to do each kind.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The guides, glossary and diagrams (Task 27.5).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: the three playbooks may be deleted, and old tests that pin today's research text may be changed to the new text, without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`/cross-research` behaves as demo 2's tree and demo 1's /cross-research tab show. Its `SKILL.md` and agent name six kinds, list the right files in every brief, and the three old playbooks are gone.

### Final Verification
- `plan/plan-27/task-4-demos/01-cross-research-uses-them.slides.html` (+ `.spec.md`): every changed line, today next to after, and what done looks like. Made with the slides playbook.
- `plan/plan-27/demos/02-where-your-words-go.html`: paths 1 to 3 and 10 hold against `SKILL.md`.
- `plan/plan-27/demos/01-pretend-chats.html`: the /cross-research tab can be pointed to in the new text.
- `plan/plan-27/demos/04-before-and-after.slides.html`: slides 2, 3 and 8 hold, and every line of slide 9. (Must-have 2)
- Must-have 3: in a throwaway git project, following the save step leaves `research/` in `.git/info/exclude` and `git status --porcelain` clean of it.
- Must-have 1: no test or Check runs research.

## Current Delta
- `SKILL.md` description, step 3 list, inference rules and run order name 7 kinds, with `best-practices` and `standards` separate.
- `SKILL.md` non-negotiable "Ask only before the Research Agent starts", and step 2: three gates, "lean hard toward asking".
- `SKILL.md` step 5 item 5: only `scope-<scope>.md` and `conjure-<type>.md` paths. No `source-rules.md`, methods or layouts.
- `SKILL.md` step 4 and `## Output`: a saved file is an ordinary file in `research/`.
- `AGENT.md` brief item 5 and "Your final message is the findings": "one playbook per Output Type".
- `test/plan_1/__init__.py` (`OUTPUT_TYPES`, `PLAYBOOKS`), `test/plan_1/test_task_1_agent.py` and `test_task_2_skill.py`, `test/plan_5/__init__.py` (`TYPES`, `CONJURE_FILES`), `test/plan_5/test_plan_level.py` (hash Check on `SKILL.md` and `AGENT.md`), and `test/helpers/research_report.py` (`TYPES`).

## How 
- Change only the lines on slides 2 to 4, and the description's list of kinds.
- Step 2 becomes one gate, "What the research is for", worded from today's gate 1. Gates 2 and 3 are removed. The non-negotiable "Ask only before the Research Agent starts" keeps its wording, with "the three gates of step 2" becoming "the one check of step 2".
- Step 4 gains one line: in a git project, before a run that saves, add the save folder to `.git/info/exclude` if it is missing. This is the skill's job, not the Research Agent's, which still writes only the one saved file.
- Delete the three playbooks, and update every pointer to them in `skills/` and `agents/`.
- Update the old tests only where they pin text this Task changes. The hash Check in `test/plan_5/test_plan_level.py` is a guard for plan 5, which is done, so it is updated to the new hashes rather than removed.

### How out of scope
- Rewording steps 1, 6 and 7, or the input labels.

## Context
- [map] How do the small research skills work on their own?: https://github.com/rosscarmen71/cross-stack/issues/56
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [ticket] Old tests guard `cross-research-chef` word for word. They are listed here as changed.

## Other Specs
- `plan/plan-27/task-4-demos/01-cross-research-uses-them.spec.md`
