# Sub-plan: A demo menu with no filler

**plan-id:** 28  ·  **task-id:** 28.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 

**After this you can:** start a plan and get only good demo ideas, 1 to 4, and hear "I have no other demo that would show you something new" instead of filler.


## Goal
Steps 1.2 and 1.3 of `/cross-plan` offer only good, clearly different demo ideas, 1 to 4, and say so when there is none, while only the user's "enough" still ends the demos. The old tests, the guide and its picture follow.

## Why
- **Why the user wants this:** there are endless possible options, and only the best and most relevant should reach the user. PRs were too big to review, because of how plans were cut. A plan that is refused must leave no mess behind.
- **Why this result:** a third idea that shows nothing new is filler.
- **Why this approach:** the rule on choices is written once, in `principle-ask-only-real-choices` (plan 26), and these steps point to it.

## Out of scope
- Every other step of `/cross-plan` (Tasks 28.2 to 28.4).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
Steps 1.2 and 1.3, and the `## Principles` list, read as `Other Specs` says. `test/plan_2/test_task_4_cross_plan.py` and `test/plan_3/test_task_3_samples.py` check the new wording. The guide and its picture say "only good ideas".

### Final Verification
- `plan/plan-28/task-1-demos/01-the-new-text.slides.html` (+ `.spec.md`). Each changed passage, today next to after. Made with the slides playbook.
- `plan/plan-28/demos/01-today-and-after.html` scenes 1 and 2, and `plan/plan-28/demos/03-tricky-cases.html` case 3.
- 1.3 step 6 ("Only \"enough\" ends the loop") is unchanged.
- `test/plan_2/test_task_4_cross_plan.py` and `test/plan_3/test_task_3_samples.py` pass with the new wording, and no test anywhere demands "at least 3" or "at least 2" demo ideas.
- `docs/images/principle-demonstrate-understanding.svg` is rebuilt from `docs/images/build.py` and says "Demo menu: only good ideas".
- Each changed passage matches `Other Specs` word for word, and every other line is still there, in the same order. (Must-have 1)
- Only the files in this Task's row of the road map change. (Must-have 4)

## Current Delta
- `skills/cross-plan/SKILL.md` step 1.2 step 0 asks for "at least 3 demo ideas"; 1.3 step 5 for "at least 2 new demo ideas"; the `principle-exhaust-the-design-space` entry repeats both.
- `test/plan_2/test_task_4_cross_plan.py` (`test_step_1_2_shows_a_demo_menu`, `test_step_1_3_loops_until_an_explicit_enough`) and `test/plan_3/test_task_3_samples.py` demand them. `test/plan_1/test_plan_level.py`, `test/plan_2/test_plan_level.py` and the line-order guard in `test/plan_2/test_task_4_cross_plan.py` freeze `/cross-plan`'s text.
- `docs/principles.md` says "at least 3 ideas" in demonstrate-understanding (What it does) and exhaust-the-design-space (What it does). `docs/images/build.py` draws "Demo menu: at least 3 ideas".

## How
- Replace or add only the passages in `Other Specs`, working from the text plans 23–26 and the earlier Tasks of this plan leave. Keep every other line word for word.
- Add `principle-ask-only-real-choices` to the `Principles:` lines of steps 1.2 and 1.3.
- Change the tests to the new wording, and let the guards allow this Task's lines. List them in the plan's What Changes From Before (already done).

### How out of scope
- Any line of `/cross-plan` that `Other Specs` does not name.

## Context
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [order] Built once plans 22, 25 and 26 are in main, after the Tasks it waits for.

## Other Specs
**`skills/cross-plan/SKILL.md`**, step 1.2 step 0 becomes:

> 0. **Show the demo menu first.** Before building any demo, show the user a menu of the good, clearly different demo ideas, 1 to 4, each with the demo playbook that would make it, and tell the user which it will start with (`principle-ask-only-real-choices`). With only one good idea, say so and ask whether the user agrees. Otherwise ask which other ideas they want too. Build the one it starts with in steps 1–3, then every other idea the user picked. After each approved demo, the 1.3 revision loop offers any new ideas and asks "another, or enough?".

Step 1.3 step 5 becomes:

> 5. **Offer new demos.** Each time the user approves a demo, offer the good new demo ideas, 1 to 4, each with its playbook, that would show something the demos so far have not (`principle-ask-only-real-choices`). If there is none, say so: "I have no other demo that would show you something new." Then ask "another, or enough?", for example "Want another demo, or is that enough?". Build each new idea the user picks with steps 1–3 of 1.2, show it, and revise it with steps 1–4 above.

In `## Principles`, the `principle-exhaust-the-design-space` entry becomes:

> * **`principle-exhaust-the-design-space`**: steps 1, 1.2, 1.3, 3 and 3.1. Offer the good, clearly different candidates side by side, as `principle-ask-only-real-choices` says: the demo menu, new demo ideas after an approved demo, and the options for `how`.

and, if `## Principles` has no entry for it yet, this entry is added after it:

> * **`principle-ask-only-real-choices`**: steps 1.2, 1.3, 3.1 and 4.3, and at any step that gives the user multiple choice. Show only good, clearly different options, put to the user only the choices they would notice, and list the rest under **I decided these**, hard-to-undo picks first.

**`docs/principles.md`**: in demonstrate-understanding's "What it does", "at least 3 ideas first, then after each approved demo, \"another, or enough?\"" becomes "only good, clearly different ideas, then after each approved demo any new ones and \"another, or enough?\"". In exhaust-the-design-space's "What it does", "the demo menu of at least 3 ideas, at least 2 new ideas …" becomes "the demo menu and new demo ideas, holding only good, clearly different ones". **`docs/images/build.py`**: "Demo menu: at least 3 ideas" becomes "Demo menu: only good ideas", and the picture is rebuilt.
