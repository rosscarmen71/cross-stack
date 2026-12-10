Commit: 11a061e

| Check | Kind | Result |
|---|---|---|
| test.plan_40.test_task_2_handover (12 Checks: HandleTask 5, ExecutionAgent 4, GuideAndSlide 2, step 8 wrong tip) | new | fail |
| test.plan_40.test_task_2_handover.HandleTask.test_guard_the_fix_loop_never_hands_over | guard | pass |
| test.plan_40.test_plan_level Must-have 8 guard | existing | pass |
| test.plan_34.test_plan_level.WordForWord.test_guard_every_line_no_rule_names_is_kept_in_order | altered | fail (failing before, same lines) |
| test.plan_35.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | altered | fail (failing before, same lines) |
| test.plan_36.test_plan_level.PlanLevel.test_guard_lines_no_rule_touches_stay_word_for_word_in_order | altered | pass |
| every other Check | existing | as V1.md |

Whole suite at 11a061e: 82 failed, 2 errors, 964 passed, 50 skipped; the only new failures are the 12 new Checks.
