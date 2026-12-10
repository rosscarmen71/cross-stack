# Coverage Map: interviews

**Area:** the interview skills, such as grill-what

**Run:** `python3 -m unittest discover -s test/interviews -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop | Demo 01 behavior: coverage check and the two endings | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop | test/evidence/interviews/test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop/ | plan 2 · 2.3 |
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_explain_elaborate_options_get_a_visual_and_a_research_offer | Demo 01 behavior: explain/options -> visual + research offer (cross-plan and grill-what) | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_explain_elaborate_options_get_a_visual_and_a_research_offer | test/evidence/interviews/test_explain_elaborate_options_get_a_visual_and_a_research_offer/ | plan 2 · 2.3 |
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_names_the_five_principles_and_the_applying_instruction | Rule: names all five principles and contains the `📖 Applying` instruction; spec behavior: printed before the first round | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_names_the_five_principles_and_the_applying_instruction | test/evidence/interviews/test_names_the_five_principles_and_the_applying_instruction/ | plan 2 · 2.3 |
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow | Demo 01 behavior: "ok" ends that question only, 🟡 | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow | test/evidence/interviews/test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow/ | plan 2 · 2.3 |
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_return_lists_accepted_as_given | Spec rule: Return gains **Accepted as given:** listing every 🟡 item | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_return_lists_accepted_as_given | test/evidence/interviews/test_return_lists_accepted_as_given/ | plan 2 · 2.3 |
| test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion | Demo 01 behavior: grill-what sketches drawable options | python3 -m unittest test.interviews.test_plan_2_task_3_grill_what.GrillWhat.test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion | test/evidence/interviews/test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion/ | plan 2 · 2.3 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_explain_elaborate_options_get_a_visual_and_a_research_offer | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_explain_elaborate_options_get_a_visual_and_a_research_offer, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_names_the_five_principles_and_the_applying_instruction | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_names_the_five_principles_and_the_applying_instruction, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_return_lists_accepted_as_given | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_return_lists_accepted_as_given, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/interviews/test_plan_2_task_3_grill_what.py::GrillWhat.test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion | moved in | plan 33 | from test/plan_2/test_task_3_grill_what.py::GrillWhat.test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion, map test/plan-2-coverage.md@abc7828 |
| 2026-12-09 | test/plan_2/test_task_3_grill_what.py::GrillWhat.test_guard_round_format_frontier_and_return_unchanged | last result | plan 33 | run-scoped guard of plan 2, held only while plan 2 was built (Guard: the round format, design-tree/frontier text and Return list are kept line for line); skipped since plan 2 was done and its plan file deleted, no result |
