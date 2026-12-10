Commit: 444cf9a

| Check | Kind | Result |
|---|---|---|
| test.plan_40.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | guard | pass |
| test.plan_40.test_plan_level.PlanLevel.test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged | guard | pass |
| test.plan_40.test_plan_level.PlanLevel.test_words_entry_writes_the_new_words_and_the_helpers_record | new | fail |
| test/plan_3/test_task_1_template.py (34 Checks) | existing | fail |
| test/plan_3/test_task_3_samples.py (31 Checks) | existing | fail |
| test.plan_3.test_plan_level (test_visual_samples_side_by_side_with_the_global_prototype) | existing | fail |
| test.plan_2.test_task_2_plan_view.RealPlanVisual.test_visual_real_plan_rendered_like_demo_02 | existing | fail |
| test.plan_34.test_plan_level.WordForWord.test_guard_every_line_no_rule_names_is_kept_in_order | existing | fail |
| test.plan_34.test_task_1_skill.StepsKeepTheirNumbers.test_steps_keep_their_numbers | existing | fail |
| test.plan_35.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | existing | fail |
| every other Check of the whole suite | existing | pass |

Whole suite at 7c112aa, before plan 40's Checks (`python3.10 -m pytest -p no:cacheprovider test`): 70 failed, 925 passed, 50 skipped.
