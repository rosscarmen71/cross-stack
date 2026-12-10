# Quality List: /cross-plan

Plan: plan/plan-37.md

1. Every Final Verification item that can only be checked by running a skill or agent ends with `(skill run: /<name>)`
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "the item ends with `(skill run: /<name>)`."
2. The plan it writes has a `Skill Runs` part, a table or `none`
   Source: plan/plan-37.md · "Every plan `/cross-plan` writes has a `Skill Runs` part, a table or `none`"
   Script: the_written_plan_has_a_skill_runs_part
3. The count follows the rules: 3 runs after the build per skill, 3 before it if the skill exists today, 1 per Non-negotiable checked by that skill's runs, and twice as many judge answers as runs
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "3 runs after the build per skill, 3 before it if the skill exists today, 1 per Non-negotiable checked by that skill's runs, twice as many judge answers"
4. For "make /grill-what stop asking how", `Skill Runs` gives `/grill-what` 3 + 3 = 6 runs and 12 judge answers, or 7 and 14 when "never asks how" became a Non-negotiable
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "`/grill-what` 3 + 3 = 6 runs, 12 judge answers"
5. For a change to two skills with one item about both, `Skill Runs` has one row per skill, and the shared item is counted once per skill
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "two rows; the shared item is counted once per skill"
6. For a typo in the README, `Skill Runs` is `none`, and the approval question says nothing about runs
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "`Skill Runs: none`, and the approval question says nothing about runs"
7. The final approval question names the runs and judge answers
   Source: plan/plan-37.md · "the final approval question names the runs and judge answers"
8. When `Skill Runs` is not `none`, the approval question names the total runs, the runs per skill, the judge answers, the 5 extra runs per failed request, and that the user reads every result before the build is done
   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "the approval question names the total runs, the runs per skill, the judge answers, the 5 extra runs per failed request, and that the user reads every result before the build is done."
9. The count is runs and judge answers only, never minutes or money
   Source: plan/plan-37/demos/03-the-cost-before-you-approve.spec.md · "The count is runs and judge answers only, never minutes or money."
10. It never opens or offers `/cross-research`, `find-best-practice` or `research-options`
   Source: plan/plan-37.md · "No test opens research while it is switched off."
