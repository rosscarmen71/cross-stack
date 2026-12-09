# Sub-plan: Design first

**plan-id:** 28  ·  **task-id:** 28.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 28.2

**After this you can:** plan "let me share a plan with a friend", get the `/cross-design` offer, say yes, and see the plan carry on from that design without asking again. A small design choice shows up in the plan as "decided with /cross-design".


## Goal
`/cross-plan` offers `/cross-design` as soon as a big design choice shows up, starts from a session's sketch without asking again, asks `/cross-design` itself about a small one, and says nothing about design when there is none.

## Why
- **Why the user wants this:** there are endless possible options, and only the best and most relevant should reach the user. PRs were too big to review, because of how plans were cut. A plan that is refused must leave no mess behind.
- **Why this result:** the offer comes as soon as the choice shows up, because it can turn up while a Task is written.
- **Why this approach:** one new step, 3.0, and a note in 4.4 that points back to it, so the rule is written once. The offer follows plan 21's rules for doors.

## Out of scope
- `/cross-design` itself (plan 25).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
Step 3.0 exists as `Other Specs` says, step 4.4 points back to it, and `docs/workflow.md` mentions the offer.

### Final Verification
- `plan/plan-28/task-3-demos/01-the-new-text.slides.html` (+ `.spec.md`). Each changed passage, today next to after. Made with the slides playbook.
- `plan/plan-28/demos/01-today-and-after.html` scenes 3 and 4, and `plan/plan-28/demos/03-tricky-cases.html` cases 1 and 2.
- The step-numbering guard in `test/plan_2/test_task_4_cross_plan.py` allows the new step 3.0, and every step still has exactly one `Principles:` line.
- Each changed passage matches `Other Specs` word for word, and every other line is still there, in the same order. (Must-have 1)
- Only the files in this Task's row of the road map change. (Must-have 4)

## Current Delta
- Nothing in `/cross-plan` offers `/cross-design`, asks it, or starts from its sketch. Plan 25 leaves these to this plan.
- `docs/workflow.md` doesn't mention it.

## How
- Replace or add only the passages in `Other Specs`, working from the text plans 23–26 and the earlier Tasks of this plan leave. Keep every other line word for word.
- Let the guards allow this Task's lines.

### How out of scope
- Any line of `/cross-plan` that `Other Specs` does not name.

## Context
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [order] Built once plans 22, 25 and 26 are in main, after the Tasks it waits for.

## Other Specs
**`skills/cross-plan/SKILL.md`**, a new subsection before `### 3.1. Grill The \`How\``:

```markdown
### 3.0. Design First?

Principles: `principle-shaping-or-settled-work`, `principle-ask-only-real-choices`.

GOALS:
* Every design choice that other parts depend on is settled by `/cross-design` before or during the `how`, and nothing a `/cross-design` session settled is asked again.

STEPS:
1. **A session already ran.** If a `/cross-design` session ran earlier in this chat, start `how` from its code-level sketch: copy each decision into the `how` field, marked `(from /cross-design)`, and never ask the user again about what it settled.
2. **A big design choice.** Otherwise, if a design choice is open with more than one really different way to arrange the pieces, and other parts will depend on it, offer a session in one line, for example: "There are really different ways to build sharing. Want to work out the design with /cross-design first?" On yes, open `../cross-design/SKILL.md` and follow it in this chat, then do step 1. On no, work the design out in 3.1.
3. **A small design choice.** If other parts depend on a choice but one way is clearly right, ask `/cross-design` yourself, as its `playbooks/when-an-agent-asks.md` says, and write the answer in the `how` field, marked `(decided with /cross-design)`.
4. With no design choice, such as a typo fix, skip this step and say nothing about design.
```

Step 4.4, after `STEPS:` and before its first item, a new note:

> >**Note: a big design choice that first turns up while writing a `Sub-plan` gets step 3.0 for that choice before the `Sub-plan` goes on.**

**`docs/workflow.md`**, the row for step 3 in the table of steps adds, at the end of what happens: "If a big design choice is open, you're offered a `/cross-design` session first.
