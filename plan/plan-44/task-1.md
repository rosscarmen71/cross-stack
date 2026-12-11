# Sub-plan: Telling old problems from new ones

**plan-id:** 44  ·  **task-id:** 44.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 

**After this you can:** build a sample plan whose project already has a broken Check in a part the plan doesn't use, and see the judge prove it old and not needed on the commit the run started from, the Task pass, `old-problems.md` list it, and the Plan PR open with it first under Bad news as "Not checked"; and see a needed one keep the Plan PR from opening.
**Worth attacking:** that a failure the run caused can never be called old, and that nothing needed is ever excused.

## Goal
The judge proves whether each failure is old on the Baseline commit, names its kind and whether the plan needs that part, and the Execution Agent keeps `plan/plan-<id>/old-problems.md`, looks at the Baseline's failing `existing` Checks before the queue, lets a Task and the final verification pass with old problems the plan doesn't need, lists them first as `Not checked:` in the PRs and the report, and holds back the Plan PR while a needed one is open.

## Why
- **Why the user wants this:** inherited from the plan: the pstack way, where an old problem holds up a plan only if the plan needs that part (ticket 65, decision record 0041).
- **Why this result:** a build must never "stop completely over something it doesn't need", and the user is "told first what wasn't checked, and why" (ticket 65). A false pass is worse than a false alarm (ticket 43), so a failure is old only with proof, and unclear means needed.
- **Why this approach:** the judge already reads everything, investigates every failure and makes throwaway worktrees, so it proves "old" too; one playbook holds the rules so the other steps only point to it.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- Fixing old bugs and making tickets (Task 44.2), repairing bad Checks and Checks that can't run (Task 44.3).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 1 to 9, 25, 29 to 31 and 33 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` and rules 1 to 10 of `plan/plan-44/task-1-demos/01-old-or-new.spec.md` hold. Until Tasks 44.2 and 44.3 are built, a needed old problem is a `your choice` question that the ship entry waits for.

### Final Verification
- `plan/plan-44/task-1-demos/01-old-or-new.spec.md`: the judge's section, the brief, the verdict lines, step 2.5, the log, passing with old problems and the `Not checked:` lines. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Slides 2, 3 and 10 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`, and the paths of `plan/plan-44/demos/02-a-failing-check-this-run-didnt-cause.html` that start "no" or end in "Not checked", describe the result.
- Must-haves 2 and 8 of the plan, in practice run 1.
- Lines no rule here touches stay word for word.

## Current Delta
- `agents/cross-judge-chef/AGENT.md` L31: nothing is excused at a Task's own or the final verification; no section on old problems; step 5 compares only Checks that passed in the Baseline.
- `handle-verification.md` "Verdict Format": no `old`, kind or `needed`; no `Old problems` line; no `pass with old problems`. Step 3 marks `done` only on a pass.
- `/cross-execute` step 2.4 saves `fail` rows that nothing reads; no step 2.5; step 3.1.7 lets the ship entry wait only for the final verification; step 4.4's report has no Not checked.
- `handle-task.md` steps 4.5, 5.2 and 5.4: no pass with old problems; no `Old problems` report line.
- `cross-execute-chef` and non-negotiable 5 don't name `old-problems.md`.
- Plan 36's `templates/pr.md` has no `Not checked:` line.
- `docs/judge-decision.md`, `judge-decision.svg` and `build.py`'s `verdict()`, and `docs/plan-files.md`, show none of it.

## How
- Every rule of `plan/plan-44/task-1-demos/01-old-or-new.spec.md`.
- `playbooks/old-problems.md` follows the layout of `handle-verification.md` (`When To Use`, `Description`, steps) and names the principles of rule 34 of the plan's spec at its steps.
- **Proof:** text Checks for every changed line; a Check that `docs/images/build.py` draws `judge-decision.svg` with the new node, byte-identical to the committed file; the parts of practice run 1 that this Task covers.

### How out of scope
- What happens to a needed old problem beyond the interim `your choice` record.
- Changing the Run Record or the Layer View (plan 39).

## Context
- [auto-yes] "Old" is proven on the Baseline commit, with the command and its output; without proof, the failure is the run's own.
- [auto-yes] The judge decides `needed`, with one line why; unclear means yes.
- [auto-yes] `Not checked:` lines go first in the Plan PR's `## Bad news` and the report, and after plan 42's `Major change made without you:` line in a Task PR.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- A Check of a plan that is not finished yet is recognized by its plan label in the Coverage Map (plan 32) or its folder `test/plan_<n>/` in a project filed by plan, together with that plan's status.
- The judge's Baseline-commit worktree is never the Task's worktree, so the builder's work is never touched.
