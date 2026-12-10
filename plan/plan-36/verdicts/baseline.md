Commit: ece810d

| Check | Kind | Result |
|---|---|---|
| test.plan_36.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | guard | pass |
| test.plan_36.test_plan_level.PlanLevel.test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged | guard | pass |
| test/plan_34 and test/plan_35 (109 Checks) | existing | pass |
| test.plan_34.test_plan_level.WordForWord.test_guard_every_line_no_rule_names_is_kept_in_order | existing | fail |
| test.plan_34.test_task_1_skill.StepsKeepTheirNumbers.test_steps_keep_their_numbers | existing | fail |
| test.plan_35.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | existing | fail |
| test.plan_35.test_task_1_place_and_hook.Recording.test_checker_still_passes_a_layer_file_with_the_two_lines | existing | fail |
| whole suite, other Checks (71 failed, 884 passed, 50 skipped) | existing | the 71 failures: 66 in plan 3, 2 in plan 34, 2 in plan 35, 1 in plan 2 |

The base took in plan 35's follow-up at 84e0d15 after this result (road map evolution, 2026-12-10). The first `checks-36.1.md` is the first result on the updated base.
