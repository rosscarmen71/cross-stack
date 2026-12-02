# Sub-plan: Write the six principles

**plan-id:** 2  ·  **task-id:** 2.1  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Six approved principle skills exist: `get-specific`, `get-sharp`, `get-measurable`, `clarify-first`, `prefer-visual-explanation`, `demonstrate-understanding`, each in the existing principle format.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they must elaborate constantly and rant to be understood; cross-plan claims to apply principles but does not act like it; demos and visuals are the user's preferred way to understand.
- **Why this result:** Step 1.1 of cross-plan points at `principle-get-specific`, whose folder is empty, so the agent guesses what "specific" means and gives up early. `prefer-visual-verification` only covers Checks; nothing tells an agent to *explain* visually.
- **Why this approach:** Existing format (frontmatter + one heading + short paragraphs) so the files read like the other 28 and can be read in full at every step.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Any other principle folder (`delta-based`, `prefer-standard` stay empty).
- Editing the 28 existing principles.
- Docs entries (Task 2.5).

## Permissions
- Inherited from the plan: `build.py` must leave existing SVGs byte-identical (stop and ask otherwise); in `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only, never delete or reword without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Each of the six files exists at `skills/principle-<name>/SKILL.md`, has frontmatter `name`, `description`, `disable-model-invocation: true`, one `#` heading and 2–5 short paragraphs, and the user has approved its text. Meanings follow the plan's `[principles]` context entry: get-specific and get-measurable push the user and back off only on "it's fine" / "no measurable way exists"; get-sharp offers precise rewordings and cuts needless complexity without pushing the user; clarify-first biases toward follow-ups and offers research (never runs it without a yes) on explain / elaborate / options / weeds / direct question / "I don't understand"; prefer-visual-explanation adds a visual whenever one can be made, plus text; demonstrate-understanding shows a demo of the result before building it.

### Final Verification
- `plan/plan-2/task-1-demos/01-principles.spec.md` (spec playbook): one Given/When/Then per principle, the format rule, and the exact wording of each description.
- Rule: all six files exist and are non-empty; `grep -L 'disable-model-invocation: true'` over them returns nothing.
- Rule: each `description` starts with "Apply when" like the existing principles and states when it applies in one sentence.
- Rule: `clarify-first` contains the research-offer trigger list and the sentence that research never runs without the user's yes.
- Rule: the user approved every file's text (recorded in the plan review).



## Current Delta
- Folders `skills/principle-get-specific/`, `-get-sharp/`, `-get-measurable/`, `-demonstrate-understanding/` exist and are empty.
- Folders `skills/principle-clarify-first/`, `-prefer-visual-explanation/` do not exist.



## How 
- Follow the format of `skills/principle-never-weaken-a-check/SKILL.md`.
- Write the user's definitions from the plan's `[principles]` context entry; do not invent a stopping rule other than the ones the plan states.

### How out of scope
- Everything in the plan's `out of scope`.



## Other Specs
- Non-negotiables from the plan apply in full.