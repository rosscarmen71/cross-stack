# Sub-plan: Tasks you can use

**plan-id:** 28  ·  **task-id:** 28.4  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 28.3

**After this you can:** approve a Task list like demo 01, scene 9: what you can do after each Task, what it waits for, and Worth attacking hints, with no file lists. Every Sub-plan is written by the agent you talked to.


## Goal
Each `Task` is narrow but complete and ends with something the user can use or see. The Task list the user approves says what they can do after each, what it waits for and where attackers could help, with no file lists. The agent the user talked to writes every Sub-plan.

## Why
- **Why the user wants this:** there are endless possible options, and only the best and most relevant should reach the user. PRs were too big to review, because of how plans were cut. A plan that is refused must leave no mess behind.
- **Why this result:** the user decides from what they can do after each Task, which is also their list of PRs.
- **Why this approach:** two new rules in 4.1, and the templates hold the line the user reads, so the Plan View shows it with no change to its code.

## Out of scope
- How the PRs look (Plan: PRs you can review).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
Steps 4.1, 4.3, 4.4 and 4.5 and both templates read as `Other Specs` says, and the guides follow.

### Final Verification
- `plan/plan-28/task-4-demos/01-the-new-text.slides.html` (+ `.spec.md`). Each changed passage, today next to after. Made with the slides playbook.
- `plan/plan-28/demos/01-today-and-after.html` scene 9, and `plan/plan-28/demos/03-tricky-cases.html` case 7.
- The section-4 guard in `test/plan_2/test_task_4_cross_plan.py` allows this Task's lines, and every other line of section 4 is unchanged.
- Each changed passage matches `Other Specs` word for word, and every other line is still there, in the same order. (Must-have 1)
- Only the files in this Task's row of the road map change. (Must-have 4)

## Current Delta
- Step 4.1 has no rule that a `Task` must be usable, and no Worth attacking hint. Step 4.3 shows file scopes. Step 4.4 doesn't say who writes the `Sub-plans`.
- `templates/plan.md`'s road map and `templates/sub-plan.md` have no place for what the user can do after a `Task`.
- `docs/workflow.md` says Tasks come "each with the files it may touch", and the user approves "The list of Tasks with their file scopes". `docs/plan-files.md` describes the road map without it.

## How
- Replace or add only the passages in `Other Specs`, working from the text plans 23–26 and the earlier Tasks of this plan leave. Keep every other line word for word.
- Add `principle-shaping-or-settled-work` to step 4.1's `Principles:` line, `principle-ask-only-real-choices` to 4.3's, and `principle-use-helpers-on-purpose` to 4.4's, keeping what plan 24 put there.
- Let the guards allow this Task's lines.

### How out of scope
- Any line of `/cross-plan` that `Other Specs` does not name.

## Context
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [order] Built once plans 22, 25 and 26 are in main, after the Tasks it waits for.

## Other Specs
**`skills/cross-plan/SKILL.md`**, step 4.1 item 1, after the Task scope rule, two new rules:

```markdown
   * **Task scope.** The `Task` states what is and is not included in it, and what it means for it to be done.
   * **Usable.** The `Task` is narrow but complete: it ends with something the user can use or see, written as one line, "After this you can …". One agent can finish it in one chat. The first `Task` is the smallest version that works, and bigger tidying the user agreed to is its own `Task`, first (`principle-shaping-or-settled-work`).
   * **Worth attacking.** When a `Task` had serious alternatives and its result is hard to change later, add one line saying so, as a hint for the build. Otherwise add none.
```

Step 4.3 item 1 becomes:

> 1. Show the user the `Task` list: for each one, its id, title, what they can do after it, what it waits for, and any Worth attacking line. Say that this is also the list of PRs to expect, plus one last PR for the whole plan. File scopes stay in the road map, for the agents.

Step 4.4's "For each `Task`, in id order:" becomes:

> For each `Task`, in id order, write the `Sub-plan` yourself, with no helpers drafting it (`principle-use-helpers-on-purpose`):

Step 4.5 item 2 becomes:

> 2. In the `road map` field of the plan created in step 0, add one row to the table for every `Task`: its id, title, what the user can do after it, `Sub-plan` path, file scope, `depends-on` and whether it can run in parallel.

**`skills/cross-plan/templates/plan.md`**: the road map table gains a column `After this you can` after `Title`, and its note adds: "`After this you can` is one line on what the user can use or see once the `Task` is done."

**`skills/cross-plan/templates/sub-plan.md`**, under `**depends-on:**`:

```markdown
**After this you can:** <one line on what the user can use or see once this Task is done>

**Worth attacking:** <only when the Task had serious alternatives and is hard to change later: one line on why; otherwise leave this line out>
```

**`docs/workflow.md`**: the step 4 row says "The work is split into Tasks, each ending with something you can use or see, with the Tasks it waits for, a Sub-plan and its own demos". The approvals row says "The list of Tasks: what you can do after each, and what it waits for". **`docs/plan-files.md`**: the Road Map row says "One row per Task: what you can do after it, its Sub-plan, the files it may touch, what it waits for".
