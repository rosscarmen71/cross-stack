# Sub-plan: Nothing left undecided

**plan-id:** 28  ·  **task-id:** 28.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 28.1

**After this you can:** see, in a new plan, which code `how` studied, a What Changes From Before list with surprises on top, and a table of every gap with its decision before moving on. The plan review opens with that list.
**Worth attacking:** whether a gap counts as decided is a rule later plans rely on.

## Goal
`/cross-plan` runs `how` on code it has not studied, writes What Changes From Before with surprises first, may check facts with throwaway code outside the project, cannot leave step 3.1 while a gap has no decision, and opens the plan review with the list of changes.

## Why
- **Why the user wants this:** there are endless possible options, and only the best and most relevant should reach the user. PRs were too big to review, because of how plans were cut. A plan that is refused must leave no mess behind.
- **Why this result:** every gap gets a decision, you decide what you would notice, and one yes to the plan approves its list of changes.
- **Why this approach:** the list sits next to the delta it comes from, and each step points to the rules it follows.

## Out of scope
- The `/cross-design` offer (28.3) and the Tasks (28.4).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
Steps 2, 3, 3.1 and 6.2 and `templates/plan.md` read as `Other Specs` says, and `docs/plan-files.md` lists the new section.

### Final Verification
- `plan/plan-28/task-2-demos/01-the-new-text.slides.html` (+ `.spec.md`). Each changed passage, today next to after. Made with the slides playbook.
- `plan/plan-28/demos/01-today-and-after.html` scenes 5 to 8, and `plan/plan-28/demos/03-tricky-cases.html` cases 4, 5, 6 and 8.
- The Plan View shows a plan's `What Changes From Before` section with no change to its code.
- Each changed passage matches `Other Specs` word for word, and every other line is still there, in the same order. (Must-have 1)
- Only the files in this Task's row of the road map change. (Must-have 4)

## Current Delta
- Step 2 reads the code itself, and nothing runs `how` first. No step writes a list of changes from before, and `templates/plan.md` has no section for one. Step 6.2 shows the plan without it.
- Nothing says the agent may check a fact with code, or where that code lives.
- Step 3.1 can end while a gap has no decision.
- `docs/plan-files.md`'s table of plan sections has no row for it.

## How
- Replace or add only the passages in `Other Specs`, working from the text plans 23–26 and the earlier Tasks of this plan leave. Keep every other line word for word.
- Add `principle-shaping-or-settled-work` to step 2's `Principles:` line, and `principle-ask-only-real-choices` to step 3.1's.
- Let the guards allow this Task's lines.

### How out of scope
- Any line of `/cross-plan` that `Other Specs` does not name.

## Context
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [order] Built once plans 22, 25 and 26 are in main, after the Tasks it waits for.

## Other Specs
**`skills/cross-plan/SKILL.md`**, step 2, a new first item:

> 0. **Study unfamiliar code first.** For code the change touches that you have not studied in this chat, open `../how/SKILL.md` and follow it on that code before reading on. Skip code you already know (`principle-shaping-or-settled-work`).

Step 2 item 3 becomes:

> 3. Record your findings in the `current delta` field of the plan created in step 0. Then fill in `What Changes From Before`: every way the project will work differently from today, as today → after. Mark ⚠ and put first every change the user did not directly ask for. Where a Check already proves what the plan asks for, say that it is reused, not copied.

Step 3, after its GOALS and before `STEPS:`, a new note:

> >**Note: to check a fact, or a choice the user would not notice, you may write throwaway code in the system's temp folder, never in the project, and delete it when the check is done. A choice the user would notice, shown by building versions, is a prototype and needs their yes.**

Step 3.1, a new item 3:

> 3. **Every gap gets a decision.** Do not leave 3.1 while an item of `current delta` has no decision in `how`. Before moving on, show the user one table of every gap, its decision and who decided it (the user, or you), with your hard-to-undo picks first, marked ⚠ (`principle-ask-only-real-choices`). Change what the user objects to.

Step 6.2 item 1 becomes:

> 1. Show the user the plan created in step 0, starting with `What Changes From Before`, its ⚠ items on top.

**`skills/cross-plan/templates/plan.md`**, after the `## Current Delta` section and its note:

```markdown
## What Changes From Before
- <⚠ if the user did not directly ask for it> **<what>:** today <how it works now>. After: <how it works then>.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.
```

**`docs/plan-files.md`**, a row after Current Delta in the table of plan sections: `| What Changes From Before | Every way the project will work differently from today, surprises first | Step 2 |`.
