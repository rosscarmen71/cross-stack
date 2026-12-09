# Sub-plan: A guard for a mistake made twice

**plan-id:** 42  ·  **task-id:** 42.4  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 42.3

**After this you can:** build a sample plan in which two Tasks make the same mistake, and get a guard proven on the old commit in its own PR into `main`, listed in the Plan PR, with the plan not waiting for it.
**Worth attacking:** that a guard can never be merged by the run, and never slip into the Plan PR.

## Goal
Every fixed cause is logged in `plan/plan-<id>/mistakes.md`. The second time the same kind of mistake is fixed, in this plan or after an earlier one, the run adds one guard entry that builds the highest-level automatic guard that works, proves it on the commit that had the mistake, and opens it as its own PR into the branch the run started from, which only the user merges.

## Why
- **Why the user wants this:** the user likes how pstack corrects problems (goal 3).
- **Why this result:** [What happens when a fix keeps failing?](https://github.com/rosscarmen71/cross-stack/issues/49) rules 9 and 10 and decision record 0033: the second time a mistake happens the build adds something automatic that catches it, in a separate PR the user can refuse; it doesn't rely on warnings; `/correct` still runs only when the user types it.
- **Why this approach:** `/correct`'s order (structure, type, a check that names the fix, a test, docs last) and its rule that a check is proven on a real past mistake are the pstack way. A guard entry is an ordinary unlabeled Queue Entry, so it gets a branch, a file list through `needs-files` (42.2) and its own verification like any other.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- `/correct`, which does not change.
- Mistakes the user corrects by hand outside a run.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 29 to 33 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` and rules 1 to 10 of `plan/plan-42/task-4-demos/01-a-guard-for-a-mistake-made-twice.spec.md` hold.

### Final Verification
- `plan/plan-42/task-4-demos/01-a-guard-for-a-mistake-made-twice.spec.md`: the report line, `mistakes.md`, `playbooks/guard.md`, the guard's PR and practice run 5. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Slide 7 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` describes the result.
- Must-have 9 of the plan, in practice run 5.
- Lines no rule here touches stay word for word.

## Current Delta
- No report line names a cause in a fixed form; `bug-fix.md`'s report has a free-text "root cause".
- Nothing records mistakes across Tasks or plans; `SKILL.md` non-negotiable 5 and step 3.2 "One writer" list no `mistakes.md`.
- No Execution Playbook builds a guard; "Handle An Unlabeled Entry" has no guard case.
- Step 3.1.7 makes the final verification wait for every entry except the ship entry.
- `shipping.md` and step 4.4 list no PR outside the plan.

## How
- Every rule of `plan/plan-42/task-4-demos/01-a-guard-for-a-mistake-made-twice.spec.md`.
- `playbooks/guard.md` follows the layout of the other Execution Playbooks (`When To Use`, `Steps`, `Report`) and names `principle-encode-lessons-in-structure`.
- The guard entry's branch and worktree follow the naming of `new-branch.md`, with `-guard-<n>`, started from the branch the run started from. Plan 38's `guard-main.py` already stops any agent merging into that branch.
- **Proof:** text Checks for every changed line; practice run 5 of the plan.

### How out of scope
- Keeping a list of kinds of mistakes.
- Removing a guard the user merged later.

## Context
- [auto-yes] 🟡 (agreed, but unsure) "The same mistake" is the Execution Agent's judgment, across this plan's and earlier plans' `mistakes.md`, one guard per kind per plan.
- [auto-yes] 🟡 (agreed, but unsure) The guard's PR goes into the branch the run started from, the run never merges it, and the plan never waits for it.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 5, the test brief makes each builder rename a function and leave one caller, which stands in for a real repeated mistake.
- A guard that turns out to need a file another running entry holds waits, as any repair does (42.2).
