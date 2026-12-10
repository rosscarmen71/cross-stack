Commit: 714a406

| Check | Kind | Result |
|---|---|---|
| test.plan_36.test_task_1_template_and_review.Template (9 Checks) | new | fail |
| test.plan_36.test_task_1_template_and_review.OpeningAPr (2 Checks) | new | fail |
| test.plan_36.test_task_1_template_and_review.TheJudge (2 Checks) | new | fail |
| test.plan_36.test_task_1_template_and_review.VerdictFormat (1 Check) | new | fail |
| test.plan_36.test_task_1_template_and_review.PreparedPRs.test_guard_the_six_prepared_prs_are_what_their_names_say | guard | pass |
| Must-have 5: six fresh-judge PR reviews of test/fixtures/plan-36/review/ | new | not run (nothing to review yet) |
| test.plan_36.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | guard | pass |
| test.plan_36.test_plan_level.PlanLevel.test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged | guard | fail (three test files changed by the base merge 84e0d15 after its snapshot 351094d) |
| whole suite: 85 failed, 885 passed, 50 skipped | existing | the 71 failures other than the 14 new ones are the Baseline's (66 plan 3, 1 plan 2, 2 plan 34, 1 plan 35, the plan 36 old-checks guard above) |
