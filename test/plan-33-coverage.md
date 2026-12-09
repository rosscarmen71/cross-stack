# Coverage Map: plan 33

* **Plan:** `plan/plan-33.md` (id 33), with Sub-plans `plan/plan-33/task-1.md` to `task-3.md`. This project is still filed by plan, so the Checks of 33.1 and 33.2 are filed the old way (plan 33's How), and Task 33.3 moves them with the rest. The Checks of 33.3 and of the plan level read this plan's own move and PR: they are `run-only · plan 33` (run-scoped here, so they go quiet once plan 33 is `done`), and go to `whole-app` in the move.
* **Framework:** Python 3 `unittest` (standard library). The system `python3` is 3.9; `python3.10 -m pytest -p no:cacheprovider` also runs them.
* **Whole layer:** `python3 -m unittest discover -s test -t .` (from the project root). Run Python with `PYTHONDONTWRITEBYTECODE=1`: this repo tracks `__pycache__/*.pyc` files.
* **Plan 33 only:** `python3 -m unittest discover -s test/plan_33 -t .`
* **Per Task:**
  * Task 33.1: `python3 -m unittest test.plan_33.test_task_1_check_move test.plan_33.test_task_1_playbook`
  * Task 33.2: `python3 -m unittest test.plan_33.test_task_2_sorting`
  * Task 33.3: `python3 -m unittest test.plan_33.test_task_3_move`
  * Plan level: `python3 -m unittest test.plan_33.test_plan_level test.plan_33.test_task_1_playbook.UntouchedLines`
* **Sample moves:** `test/fixtures/plan-33/moves/` (its `README.md` says how they are built). `make_sample` in `test/plan_33/__init__.py` builds each as a scratch git repo: `before/` committed on `main`, then `after/` plus the sample's overlay committed on a branch. Every sample but `clean` breaks exactly one thing, so check-move must give exactly one `✗` line. Nothing binary is committed.
* **The commit before Task 33.2:** `PLAN33_BEFORE`, else the first parent of the earliest commit whose subject names `(33.2)` (Task commits are `<type>(33.2): ...`). The old Checks are listed at that commit in a throwaway `git archive` copy, never run there (running them is check-move's job).
* **The move's PR:** read with `gh`: `PLAN33_MOVE_PR` (a number or URL), else the PR of the current branch. The PR Checks are red until it exists.
* **Practice runs:** `python3 -m test.plan_33.practice_run` (its docstring says how), in a test home and throwaway projects only. It and the model's part save to `plan/plan-33/evidence/run-<n>/`: `transcript.md`, `verdicts.json` (`{"<judge model>": {"overall": "pass" or "fail", ...}}`, two judges on different models), `must-have-5.txt`, `tools.txt`, `main-test-files.txt`, `test-files.txt`, `late-commits.txt` (run 2), `plan-9-sorting.md` (runs 1 and 3).
* **The fresh agent's Evidence:** `plan/plan-33/evidence/fresh-check/`: for each Check it broke, a folder holding the break (a diff) and the Check's failing run; and `report.md` with a line `Open points: none` once every point is settled.
* **Baseline for Must-have 6:** `test/fixtures/plan-33/baseline/` holds `README.md`, `skills/cross-verification/SKILL.md`, and the verify skill's `SKILL.md`, `features/README.md` and `features/research-reports.md` (under `dot-claude/`, so they are not found as a skill) as they were when this layer was built. The lines the plan names: README's playbooks line, step 3 and step 1's "Tell the layout" line of the skill, and the verify skill's lines that name old test paths.
* **Skill text:** `move.md` and `/cross-verification` are Markdown an agent follows, so Task 33.1's playbook Checks assert the instruction text an agent reads; the live behavior is proven by the practice runs.
* **Verify skill:** `.claude/skills/verify-cross-skills/SKILL.md`. No Check of this plan is visual: check-move's surface is its terminal output, and the PR's is its text on GitHub, which the Checks read whole.
* **Evidence:** `test/evidence/plan-33/<task-n or plan>/<check>/` (git-ignored): `log.txt` with every command and its output, `output.txt` with check-move's last output, and the PR body, diff or table a Check read.

Statuses: `new` (red now), `guard` (true now, must stay true), `altered` (an existing Check changed as the plan's Permissions allow), `existing-cited`, `uncovered` (with the reason).

## Plan

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Demo 01 (+ spec): each of the eight leaves, its history row and its Rules | Task 33.1 `MovePlaybook.test_leaf_*`, `test_flaky_means_broken_and_is_repaired`, `test_names_the_eight_leaves_of_demo_01`; Task 33.2 `SortingTable.*`, `Examples.*`; Task 33.3 `Leaves.*`; practice run 1 | see the Tasks | see the Tasks | new |
| Demo 02 (+ spec): folders before and after, Areas, the PR, nothing lost or weakened, a plan built after the move | Task 33.1 `MovePlaybook.*`, `SkillStep3.*`, `PracticeRuns.*`; Task 33.3 `TheMove.*`; `PlanLevel.*`, `CatchUp.*` | see the Tasks and below | see the Tasks and below | new |
| Every old Check lands on exactly one leaf of demo 01 (the old whole-layer run plus every proof-run Check) | `test_task_2_sorting.SortingTable.test_one_row_per_old_check_and_nothing_else`, `test_every_row_has_a_leaf_a_before_word_and_a_reason` | Task 33.2 | `test/evidence/plan-33/task-2/<check>/` | new |
| After the move: no `plan_<n>/`, no `plan-<n>-coverage.md`, the Layer File and one map per Area, `check-coverage-maps test` exits 0 | `test_task_3_move.TheMove.test_test_has_the_one_set_and_nothing_filed_by_plan`, `TheMove.test_check_coverage_maps_passes` | Task 33.3 | `test/evidence/plan-33/task-3/<check>/` | new |
| `check-move test --before <commit> --table plan/plan-33/sorting.md` exits 0, `0 missing`, numbers add up (Must-have 1) | `test_task_3_move.TheMove.test_check_move_passes_with_0_missing_and_numbers_that_add_up` | Task 33.3 | `test/evidence/plan-33/task-3/test_check_move_passes_with_0_missing_and_numbers_that_add_up/` | new |
| Every Check that passed twice before passes after; the broken ones repaired, removed or flagged (Must-have 2) | `TheMove.test_check_move_passes_with_0_missing_and_numbers_that_add_up` (check-move runs both sides), `test_task_2_sorting.Repairs.test_every_repaired_check_passes_twice`, `Leaves.test_real_bugs_move_unchanged_and_stay_red` | Tasks 33.2, 33.3 | see the Tasks | new |
| A moved file differs only in imports, `python3 -m test.` commands and moved path text, unless `repaired` | `TheMove.test_check_move_passes_with_0_missing_and_numbers_that_add_up` (check-move's diff rule, itself proven by `CheckMove.test_body_edit_without_a_repaired_row_is_caught`), `TheMove.test_shared_helpers_moved_to_helpers_unchanged_but_imports` | Tasks 33.1, 33.3 | see the Tasks | new |
| For every repaired Check, the fresh agent's Evidence shows the break and the Check failing | `test_task_2_sorting.Repairs.test_fresh_agent_broke_what_each_repaired_check_protects`, `test_task_3_move.FreshCheck.test_fresh_agent_report_has_no_open_point_and_covers_beyond_import_diffs` | Tasks 33.2, 33.3 | `plan/plan-33/evidence/fresh-check/` | new |
| The PR's parts in order: real bugs, removed, unclear, moved not run, numbers; approved unbuilt plans naming old paths are listed | `PlanLevel.test_pr_text_has_its_parts_in_order_and_empty_ones_say_none`, `test_pr_numbers_add_up_with_0_missing`, `test_pr_names_every_check_the_user_must_read_by_its_old_id`, `test_pr_lists_approved_unbuilt_plans_that_name_old_paths` (approved, in progress or paused plans other than 33) | `python3 -m unittest test.plan_33.test_plan_level.PlanLevel` | `test/evidence/plan-33/plan/<check>/` (`pr-body.md`) | new (run-only · plan 33) |
| The PR holds only the move (Must-have 4: outside `test/`, `plan/plan-33/` and lines naming moved paths, no file changes) | `PlanLevel.test_pr_holds_only_the_move` | `python3 -m unittest test.plan_33.test_plan_level.PlanLevel.test_pr_holds_only_the_move` | `test/evidence/plan-33/plan/test_pr_holds_only_the_move/` (`pr.diff`) | new (run-only · plan 33) |
| While the PR waits: plans meanwhile file the old way and say to merge the move first; the move catches up with main, moves new plan folders, counts again | `test_task_1_playbook.MovePlaybook.test_while_the_pr_waits_section`, `CatchUp.test_the_move_has_caught_up_with_main` | Task 33.1; `python3 -m unittest test.plan_33.test_plan_level.CatchUp` | `test/evidence/plan-33/plan/test_the_move_has_caught_up_with_main/` | new (run-only · plan 33) |
| `move.md` describes the whole method; step 3 sends a late plan to "one late plan" instead of stopping | Task 33.1 `MovePlaybook.*`, `SkillStep3.*` | Task 33.1 | `test/evidence/plan-33/task-1/<check>/` | new |
| Must-have 1 · No Check is lost: check-move passes on the real move, and fails on a sample with one dropped, one renamed and one removed with no reason | `TheMove.test_check_move_passes_with_0_missing_and_numbers_that_add_up`; `CheckMove.test_dropped_check_has_no_new_place`, `test_renamed_check_is_caught`, `test_removed_row_with_no_reason_names_the_check` | Tasks 33.1, 33.3 | see the Tasks | new |
| Must-have 2 · No Check is weakened: check-move fails when a passing Check now fails or is skipped; break Evidence for every repaired Check | `CheckMove.test_passing_check_now_skipped_is_caught`, `test_passing_check_now_failing_is_caught`; `Repairs.test_fresh_agent_broke_what_each_repaired_check_protects` | Tasks 33.1, 33.2 | see the Tasks | new |
| Must-have 3 · Main keeps the old Checks until the PR is merged | `MainKeepsTheOldChecks.test_every_old_check_file_is_still_on_main` | `python3 -m unittest test.plan_33.test_plan_level.MainKeepsTheOldChecks` | `test/evidence/plan-33/plan/test_every_old_check_file_is_still_on_main/` | guard (run-only · plan 33) |
| Must-have 4 · Real bugs are not fixed in the move | `PlanLevel.test_pr_holds_only_the_move`, `Leaves.test_real_bugs_and_unclear_ones_move_unchanged_and_stay_red`, `test_task_2_sorting.Scope.test_no_file_outside_task_2_file_scope_changes` | see above | see above | new; Scope is a guard |
| Must-have 5 · Practice runs never touch the real setup or projects | `PracticeRuns.test_must_have_5_the_real_setup_is_unchanged_after_each_run` | Task 33.1 | `plan/plan-33/evidence/run-<n>/must-have-5.txt` | new |
| Must-have 6 (How) · Lines no rule here touches stay word for word | `test_task_1_playbook.UntouchedLines.test_must_have_6_lines_no_rule_touches_stay_word_for_word` | `python3 -m unittest test.plan_33.test_task_1_playbook.UntouchedLines` | `test/evidence/plan-33/plan/test_must_have_6_lines_no_rule_touches_stay_word_for_word/` | guard (run-scoped) |

## Task 33.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Spec Behavior 1 and Example `clean`: the numbers line, exit 0 | `CheckMove.test_clean_prints_the_numbers_and_exits_0` | `python3 -m unittest test.plan_33.test_task_1_check_move.CheckMove` | `test/evidence/plan-33/task-1/test_clean_prints_the_numbers_and_exits_0/` | new |
| Spec Behavior 2, Example `dropped` | `CheckMove.test_dropped_check_has_no_new_place` | as above | `test/evidence/plan-33/task-1/test_dropped_check_has_no_new_place/` | new |
| Other Specs `renamed` | `CheckMove.test_renamed_check_is_caught` | as above | `test/evidence/plan-33/task-1/test_renamed_check_is_caught/` | new |
| Spec Behavior 6, `no-reason` | `CheckMove.test_removed_row_with_no_reason_names_the_check` | as above | `test/evidence/plan-33/task-1/test_removed_row_with_no_reason_names_the_check/` | new |
| Spec Behavior 3, Example `weakened` (now skipped) | `CheckMove.test_passing_check_now_skipped_is_caught` | as above | `test/evidence/plan-33/task-1/test_passing_check_now_skipped_is_caught/` | new |
| Spec Behavior 3, `now-failing` | `CheckMove.test_passing_check_now_failing_is_caught` | as above | `test/evidence/plan-33/task-1/test_passing_check_now_failing_is_caught/` | new |
| Spec Behavior 5, Example `edited-body` | `CheckMove.test_body_edit_without_a_repaired_row_is_caught` | as above | `test/evidence/plan-33/task-1/test_body_edit_without_a_repaired_row_is_caught/` | new |
| Spec Behavior 4 and Rule 3, `flaky` | `CheckMove.test_flaky_check_not_repaired_is_caught_and_never_counts_as_passing_before` | as above | `test/evidence/plan-33/task-1/test_flaky_check_not_repaired_is_caught_and_never_counts_as_passing_before/` | new |
| Other Specs `proof-run` | `CheckMove.test_missing_proof_run_check_is_caught` | as above | `test/evidence/plan-33/task-1/test_missing_proof_run_check_is_caught/` | new |
| Spec Behavior 7, `late-plan` (`--plan 4`) | `CheckMove.test_late_plan_checks_only_that_plans_checks` | as above | `test/evidence/plan-33/task-1/test_late_plan_checks_only_that_plans_checks/` | new |
| Spec Rule 2: every problem in one run | `CheckMove.test_every_problem_is_listed_in_one_run` | as above | `test/evidence/plan-33/task-1/test_every_problem_is_listed_in_one_run/` | new |
| Spec Rule 1 and Final Verification: writes no file in the project, removes its worktree even when it fails | `CheckMove.test_it_writes_nothing_in_the_project_and_removes_its_worktree` | as above | `test/evidence/plan-33/task-1/test_it_writes_nothing_in_the_project_and_removes_its_worktree/` | new |
| Spec Rule 1 and How: standard library only, `#!/usr/bin/env python3`, executable | `CheckMove.test_standard_library_only_and_runs_as_a_script` | as above | `test/evidence/plan-33/task-1/test_standard_library_only_and_runs_as_a_script/` | new |
| Other Specs: every named sample move exists, loads cleanly before and after, and the clean one passes check-coverage-maps | `Samples.test_every_sample_the_sub_plan_names_exists`, `Samples.test_every_sample_imports_cleanly_before_and_after`, `Samples.test_clean_sample_passes_check_coverage_maps` | `python3 -m unittest test.plan_33.test_task_1_check_move.Samples` | `test/evidence/plan-33/task-1/<check>/` | guard (fixture) |
| `move.md` has the four sections | `MovePlaybook.test_has_the_four_sections` | `python3 -m unittest test.plan_33.test_task_1_playbook.MovePlaybook` | `test/evidence/plan-33/task-1/<check>/` | new |
| `move.md`, The whole project: the steps of the plan's How; the sorting table | `MovePlaybook.test_whole_project_has_the_steps_of_the_plans_how`, `test_the_sorting_table_has_the_columns_and_is_given_to_check_move` | as above | as above | new |
| `move.md`: the eight leaves of demo 01 and their rules, flaky means repaired | `MovePlaybook.test_names_the_eight_leaves_of_demo_01`, `test_leaf_*` (7), `test_flaky_means_broken_and_is_repaired` | as above | as above | new |
| `move.md`: the PR order of demo 02 slide 4; a removed Check asked back | `MovePlaybook.test_pr_text_follows_demo_02_slide_4`, `test_a_removed_check_asked_back_is_moved_instead` | as above | as above | new |
| `move.md`: One late plan, While the PR waits, If the PR is closed without merging | `MovePlaybook.test_one_late_plan_section`, `test_while_the_pr_waits_section`, `test_if_the_pr_is_closed_without_merging_section` | as above | as above | new |
| `move.md`: demo 02's Rules (where things go, allowed lines, Evidence, labels, history, maps, fixtures, guides) | `MovePlaybook.test_where_things_go_rules_of_demo_02`, `test_only_allowed_lines_change_in_a_moved_file`, `test_evidence_labels_history_and_maps` | as above | as above | new |
| README L110 lists the playbooks as from scratch, from existing tests, or moving old tests | `Readme.test_readme_lists_the_three_playbooks` | `python3 -m unittest test.plan_33.test_task_1_playbook.Readme` | `test/evidence/plan-33/task-1/test_readme_lists_the_three_playbooks/` | new |
| Step 3: Layer File plus a per-plan map only on the current branch → `move.md`, One late plan; also in main → half moved, stop | `SkillStep3.test_step_3_sends_a_late_plan_to_move_md_one_late_plan`, `SkillStep3.test_a_real_half_move_still_stops` | `python3 -m unittest test.plan_33.test_task_1_playbook.SkillStep3` | `test/evidence/plan-33/task-1/<check>/` | new |
| Practice runs 1 to 3, scored by two judges on different models (Must-haves 1, 2, 5) | `PracticeRuns.test_three_runs_scored_by_two_judges_on_different_models`, `test_must_have_5_the_real_setup_is_unchanged_after_each_run`, `test_run_1_moved_the_whole_project_with_0_missing`, `test_run_2_moved_the_late_plan_first_in_a_commit_of_its_own`, `test_run_3_asked_back_check_is_moved_and_closing_keeps_main` | `python3 -m unittest test.plan_33.test_task_1_playbook.PracticeRuns` | `plan/plan-33/evidence/run-<n>/` | new |

## Task 33.2

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Spec Rules: the seven columns in order | `SortingTable.test_columns_are_the_seven_in_order` | `python3 -m unittest test.plan_33.test_task_2_sorting.SortingTable` | `test/evidence/plan-33/task-2/<check>/` | new |
| Spec Behavior 1; row count = old whole-layer count plus proof-run Checks | `SortingTable.test_one_row_per_old_check_and_nothing_else` | as above | as above | new |
| Every row has a leaf and a reason for every non-moved leaf; Before words; New file rules | `SortingTable.test_every_row_has_a_leaf_a_before_word_and_a_reason` | as above | as above | new |
| A broken or flaky Check is never simply `moved` (plan: broken ones repaired, removed or flagged) | `SortingTable.test_a_broken_check_is_never_simply_moved` | `python3 -m unittest test.plan_33.test_task_2_sorting.SortingTable` | `test/evidence/plan-33/task-2/<check>/` | new |
| Spec Behavior 2: removed, last result and unclear rows say what and why | `SortingTable.test_gone_and_unclear_rows_say_what_the_check_was_about` | as above | as above | new |
| Spec Rules and Final Verification: a flaky Check is sorted `repaired` | `SortingTable.test_a_flaky_check_is_always_repaired` | as above | as above | new |
| Spec Rules: labels from the old file, PLAN and GROUP, the first commit, else `by hand` (a run-scoped guard of a plan still being built may carry `run-only · plan <n>`) | `SortingTable.test_labels_follow_the_rule` | as above | as above | new |
| Demo 02 Rules: files move whole into their Area folder, renamed | `SortingTable.test_files_move_whole_into_their_area_folder_with_their_new_names` | as above | as above | new |
| Spec, demo 01 and demo 02 Examples | `Examples.*` (8) | `python3 -m unittest test.plan_33.test_task_2_sorting.Examples` | `test/evidence/plan-33/task-2/<check>/` | new |
| Every Check sorted "repaired" passes twice | `Repairs.test_every_repaired_check_passes_twice` | `python3 -m unittest test.plan_33.test_task_2_sorting.Repairs` | `test/evidence/plan-33/task-2/test_every_repaired_check_passes_twice/` | new |
| The fresh agent's Evidence shows each repaired Check failing on a break of what it protects | `Repairs.test_fresh_agent_broke_what_each_repaired_check_protects` | as above | `plan/plan-33/evidence/fresh-check/` | new |
| No file outside 33.2's File scope changes (Must-have 4) | `Scope.test_no_file_outside_task_2_file_scope_changes` | `python3 -m unittest test.plan_33.test_task_2_sorting.Scope` | `test/evidence/plan-33/task-2/test_no_file_outside_task_2_file_scope_changes/` | guard (run-scoped) |

## Task 33.3

All `run-only · plan 33` (run-scoped).

| item | check | run command | evidence | status |
|---|---|---|---|---|
| PR text spec: parts in order, empty parts say "none", numbers, every Check by old id, plans to correct | `test_plan_level.PlanLevel.test_pr_*` (4) | `python3 -m unittest test.plan_33.test_plan_level.PlanLevel` | `test/evidence/plan-33/plan/<check>/` | new |
| `check-move ... --before <commit before 33.2>` and `check-coverage-maps test` exit 0 (Must-haves 1, 2) | `TheMove.test_check_move_passes_with_0_missing_and_numbers_that_add_up`, `TheMove.test_check_coverage_maps_passes` | `python3 -m unittest test.plan_33.test_task_3_move.TheMove` | `test/evidence/plan-33/task-3/<check>/` | new |
| `List all` prints every Check sorting.md keeps, and no other (only this plan's own `test_plan_33_*` Checks, written after the counted commit, are allowed besides) | `TheMove.test_list_all_prints_every_check_the_table_keeps_and_no_other` | as above | `test/evidence/plan-33/task-3/test_list_all_prints_every_check_the_table_keeps_and_no_other/` | new |
| No `plan_<n>/`, no `plan-<n>-coverage.md`; Area folders have `__init__.py` (Worth attacking) | `TheMove.test_test_has_the_one_set_and_nothing_filed_by_plan` | as above | as above | new |
| No line of the verify skill names an old path; no guide or skill line does | `TheMove.test_verify_skill_names_no_old_path`, `TheMove.test_no_guide_or_skill_line_names_a_moved_path` | as above | as above | new |
| How: `Run all` is the unittest command and the checker | `TheMove.test_layer_file_shape_and_run_all` | as above | as above | new |
| How and demo 02 Rules: shared helpers to `test/helpers/plan_<n>.py`; modules that are not Checks go with theirs; Evidence by Area | `TheMove.test_shared_helpers_moved_to_helpers_unchanged_but_imports`, `test_modules_that_are_not_checks_go_with_their_checks`, `test_moved_evidence_lands_in_its_area_and_ordinary_evidence_stays` | as above | as above | new |
| Demo 01 leaves as the maps record them | `Leaves.*` (6) | `python3 -m unittest test.plan_33.test_task_3_move.Leaves` | `test/evidence/plan-33/task-3/<check>/` | new |
| The fresh agent's report has no open point; every moved file changed beyond imports was broken on purpose | `FreshCheck.test_fresh_agent_report_has_no_open_point_and_broke_every_file_changed_beyond_imports` | `python3 -m unittest test.plan_33.test_task_3_move.FreshCheck` | `plan/plan-33/evidence/fresh-check/report.md` | new |
| Plan 32's Check that the verify skill names plan 32's per-plan map contradicts the move (the verify skill names the new paths) | `test/plan_32/test_task_3_readers.py` `Guides.test_every_guide_names_the_one_set`: its verify-skill needle is now `` `test/coverage/ `` | `python3 -m unittest test.plan_32.test_task_3_readers.Guides` | `test/evidence/plan-32/task-3/test_every_guide_names_the_one_set/` | altered (Permissions: old Checks that freeze a guide this plan changes) |

## Known limits

* Proof-run modules beyond the ones the plan names (`test/plan_20/words_run.py`, `plan/plan-22/run/install_test.py`, the `test.plan_5.research_run_checks` tests) are allowed in the sorting table but not required: no rule tells a proof-run module from a helper such as `fake_gh.py`. The judge of the build reads the count.
* The `Before` column is not compared with a real run by these Checks; check-move runs the old layer twice and fails on any Check that passed both runs and does not pass now, or passed once and was not repaired.
* `check-move` on the real move always compares with the commit before Task 33.2. If main moves on while the PR waits, `CatchUp` requires main to be taken in and every plan folder moved; counting again against the new base is `move.md`'s step, checked in its text.
* Must-have 5 counts any change in the main checkout during a practice run as a failure, so run the practice runs while no other session writes there.
