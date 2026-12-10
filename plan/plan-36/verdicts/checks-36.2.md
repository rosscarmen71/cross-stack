Commit: d0577ef

| Check | Kind | Result |
|---|---|---|
| test.plan_36.test_task_2_one_pr_per_task.HandleTask (7 Checks) | new | fail |
| test.plan_36.test_task_2_one_pr_per_task.HandleTask.test_guard_opening_a_pr_opens_only_after_ok_and_nothing_without_a_remote | guard | pass |
| test.plan_36.test_task_2_one_pr_per_task.OtherPlaybooks (3 Checks) | new | fail |
| test.plan_36.test_task_2_one_pr_per_task.SkillAndAgents (2 Checks) | new | fail |
| test.plan_36.test_task_2_one_pr_per_task.GitAttributes.test_guard_this_projects_gitattributes_holds_only_the_fold_lines | guard | pass |
| Task 36.1's 15 Checks and plan 36's two plan-level guards | existing | pass |
| whole suite at f67158c: 82 failed, 901 passed, 50 skipped | existing | 70 Baseline failures (66 plan 3, 1 plan 2, 2 plan 34, 1 plan 35) and the 12 new ones above |

The whole suite ran at f67158c; d0577ef changes only the Task 36.2 Check file (narrower patterns, one new guard) and the map. A fresh judge reviewed f67158c's coverage; its four weak spots were fixed in d0577ef, which no second judge has looked at yet.
