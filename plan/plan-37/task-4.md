# Sub-plan: /cross-plan shows the cost before you approve

**plan-id:** 37  ·  **task-id:** 37.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 37.3

## Goal
`/cross-plan` marks every item checked by running a skill, writes a `Skill Runs` part with the number of runs and judge answers the plan needs (or `none`), keeps it in step with the Final Verification, and repeats the count in the final approval question, so the user sees the cost before saying yes.

## Why
- **Why the user wants this:** ticket 84: "`/cross-plan` says how many runs a plan needs, so that the user sees the cost first". Decision record 0031: "The plan says how many runs it needs."
- **Why this result:** the cost is shown where the user decides: in the plan, and again in the approval question.
- **Why this approach:** a few lines in steps 1.4 and 6.5 and one part in the template, so `/cross-plan` changes as little as possible.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Minutes or money in the count.
- Any other change to `/cross-plan` (plans 28 and 31 own those).

## Permissions
- As the plan, including the rule on old Checks that freeze text in `test/plan_1/`, `test/plan_2/`, `test/plan_31/`, `test/plan_35/` and `test/plan_36/`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
`/cross-plan` and its template work as the plan's demo 03 and `task-4-demos/01-counting-runs.spec.md` say, `docs/plan-files.md` explains the part and the verdict's new line, and `/cross-plan`'s own three skill runs pass and are read by the user.

### Final Verification
- `plan/plan-37/task-4-demos/01-counting-runs.spec.md`: where the mark, the part and the approval sentence go, and the three requests of this Task's skill runs. Made with the spec playbook.
- `plan/plan-37/demos/03-the-cost-before-you-approve.slides.html` (+ `.spec.md`): every Behavior, Rule and Example holds.
- Ordinary Checks on the text: step 1.4 marks items and fills `Skill Runs`; steps 1.3, 3.2 and 6.4 recount it; step 6.5's question names the totals when not `none`; the template has `## Skill Runs` after `### Final Verification` with its note; `docs/plan-files.md` lists and explains it, and shows the skill line under `Needs your eye`.
- `/cross-plan`'s own skill runs to final approval, with a Stand-in User, judged by two judges and read by the user (skill run: /cross-plan): the normal, hard and hold-back requests in the spec's Examples each give the expected `Skill Runs` part and approval question.
- **Non-negotiable 5** (plan): the three runs pass the line "the final approval question names the runs and judge answers", and the break on purpose (a copy of `/cross-plan` without that sentence, rerunning the normal request) makes it fail.
- **Non-negotiable 7** (plan): every line of each changed file before the build is still there after it, in the same order, except the lines this Task names.

## Current Delta
- `skills/cross-plan/SKILL.md` step 1.4 (L133–153) and step 6.5 (L414–425) never count runs.
- `skills/cross-plan/templates/plan.md` (L48–55) has no `Skill Runs` part.
- `docs/plan-files.md` L64 lists the plan's parts without it, and its "Reading a verdict" sample has no skill line.

## How 
- `/cross-plan` and the template exactly as the plan's How and demo 03 say.
- This Task's own skill-run Checks are written in its `checks` entry (plan 35); the runs before the build use the commit just before this Task.
- Checks in `test/plan_37/test_task_4_cross_plan.py`; old text guards in `test/plan_1/test_plan_level.py`, `test/plan_2/test_plan_level.py` and `test/plan_2/test_task_4_cross_plan.py` allow the new lines.

### How out of scope
- Moving or rewording any other step of `/cross-plan`.

## Context
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [order] Plans 28 and 31 change `skills/cross-plan/SKILL.md` and the template first; this Task fits its lines around theirs.
- [auto-yes] Where does the cost appear? → a `Skill Runs` part after Final Verification and again in the approval question; runs and judge answers only. 🟡
- [auto-yes] How is `/cross-plan`'s change proven? → 3 real runs to final approval with a Stand-in User, plus 1 break on purpose: 7 runs, 14 judge answers. 🟡 (the longest runs in this plan)

## Other Specs
- `plan/plan-37/task-4-demos/01-counting-runs.spec.md`
- `plan/plan-37/demos/03-the-cost-before-you-approve.spec.md`
