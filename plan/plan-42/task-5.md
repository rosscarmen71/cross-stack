# Sub-plan: Help at the right steps

**plan-id:** 42  ·  **task-id:** 42.5  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 42.4

**After this you can:** build a sample three-Task plan in Hands-off and see `how`, a contest, attackers, `blast-radius` in the PR's Risk, a test team after the final check, and a reviewed decision log used where they help, each with its reason.
**Worth attacking:** none.

## Goal
Name `how`, `arena`, `interrogate`, `blast-radius`, `swarm` and `show-me-your-work` at the steps of `/cross-execute` where each helps, as guidance the agent judges, with `architect` only through `/cross-design`, so the build weighs options and checks its work as pstack does without running the expensive skills every time.

## Why
- **Why the user wants this:** they want the stack to solve problems as well as pstack does (goals 3 and 11).
- **Why this result:** the skills "should rely on more agent judgment than like absolutely concrete rules, but cross execute can help guide"; the contest is the agent's call, and there is at most one test team per plan because every Task already has a fresh checker ([Grill: Which steps of the cross skills name the pstack skills?](https://github.com/rosscarmen71/cross-stack/issues/61)).
- **Why this approach:** each skill is already in this stack (plan 22); a judge already reads everything and changes nothing, so a tester is a judge with a narrower brief; `show-me-your-work` brings its own log script and cross-model review.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- `/cross-plan`'s `Worth attacking` hint (plan 28), and the pstack skills themselves.
- `/cross-critique`'s and `/cross-design`'s use of these skills.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 34 to 40 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` and rules 1 to 14 of `plan/plan-42/task-5-demos/01-help-at-the-right-steps.spec.md` hold.

### Final Verification
- `plan/plan-42/task-5-demos/01-help-at-the-right-steps.spec.md`: the wording at each step, the tester section, the decision log and practice run 6. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Slide 8 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` describes the result.
- `skills/cross-execute/playbooks/feature.md` has no "Mandatory", and no Execution Playbook runs `architect` except through `/cross-design`.
- In practice run 6: every builder report says, for each of `how`, `arena`, `interrogate` and `blast-radius` it met, whether it used it and why; the Task marked `Worth attacking` ran `interrogate`; the Task renaming a function three screens call has a `## Risk` naming them; `verdicts/<final entry>-team.md` exists, or the Plan PR says `No test team: <why>.`; `decisions.tsv` has a row for every choice in the reports; and the Plan PR's `## Bad news` holds the reviewer's flags or `Worth your eye: nothing`.
- Lines no rule here touches stay word for word.

## Current Delta
- `feature.md` L18 "Mandatory: no skip-with-reason escape …"; L23 `interrogate` "if the design is contested".
- `task-decompose.md` L9 and `bug-fix.md` L13: nothing runs `how` first.
- `handle-task.md` step 5 has no step before the Task's own verification.
- `handle-verification.md` "Steps, For A Verification Entry Run By A Judge" ends a passed final verification at once.
- `agents/cross-judge-chef/AGENT.md` has no tester role.
- `agents/cross-execute-chef/AGENT.md` "The agents you start" lists no testers and no reviewer.
- `/cross-execute` keeps no decision log, and step 4 has no review of one.
- `shipping.md` puts no team line or flags in the Plan PR.

## How
- Every rule of `plan/plan-42/task-5-demos/01-help-at-the-right-steps.spec.md`, word for word where it gives the words.
- Each new step names `principle-use-helpers-on-purpose`, and the attackers, tester and reviewer steps also `principle-maker-never-has-the-last-word`.
- The tester section of `cross-judge-chef` is short, like plan 34's "Reviewing a changed Check" and plan 36's "Reviewing A PR", and reuses plan 34's way of making a throwaway copy.
- **Proof:** text Checks for every changed line; practice run 6 of the plan.

### How out of scope
- A fixed number of testers.
- Keeping a decision log in `Hands-on`.

## Context
- [auto-yes] `interrogate` and `blast-radius` go in a new first sub-step of `handle-task.md` step 5.
- [auto-yes] 🟡 (agreed, but unsure) Testers are fresh `cross-judge-chef` agents briefed "as a tester", started by the Execution Agent.
- [auto-yes] 🟡 (agreed, but unsure) "Running alone" means `Hands-off`, which keeps `decisions.tsv` and its cross-model review.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- The sample of practice run 6 is built so that each named step has a clear reason to run or not: one Task touches code no builder has seen, one has two good shapes, one is marked `Worth attacking`, and one renames a function three screens call.
