# Coverage Map: plan 32

* **Plan:** `plan/plan-32.md` (id 32), with Sub-plans `plan/plan-32/task-1.md` to `task-3.md`. This project is still filed by plan, so this plan's own Checks are filed the old way (plan 32's How).
* **Framework:** Python 3 `unittest` (standard library), run here with `python3.10 -m pytest -p no:cacheprovider` because the system `python3` is 3.9 without pytest.
* **Whole layer:** `python3 -m unittest discover -s test -t .` (from the project root).
* **Plan 32 only:** `python3 -m unittest discover -s test/plan_32 -t .`
* **Per Task:**
  * Task 32.1: `python3 -m unittest test.plan_32.test_task_1_checker`
  * Task 32.2: `python3 -m unittest test.plan_32.test_task_2_one_set`
  * Task 32.3: `python3 -m unittest test.plan_32.test_task_3_readers`
  * Plan level: `python3 -m unittest test.plan_32.test_plan_level` (reads the committed practice-run evidence in `plan/plan-32/evidence/`)
* **Sample layers:** `test/fixtures/plan-32/layers/<name>/`, each a small project root with `checks.txt` (what its `List all`, `cat checks.txt`, prints) and `test/coverage/`. Every sample but `booking` is `booking` with one thing broken. A Check copies `booking` into a scratch git repo on `main`, branches off and lays the sample over it, so the history rule compares with a real merge-base.
* **Skill text:** `/cross-verification` is Markdown an agent follows, so Task 32.2's Checks assert the instruction text an agent reads. The live behavior is proven by the practice runs (plan level).
* **Baseline:** `test/fixtures/plan-32/baseline/` holds every file this plan may change as committed at `6c679c3`, before the build (Must-have 5).
* **Practice runs:** `test/plan_32/practice_run.py` builds the test home from the README, the throwaway projects in `test/fixtures/plan-32/practice/`, and collects what each run left into `plan/plan-32/evidence/`. The test home cannot sign in, so the model part ran as sub-agents of the building chat; see `plan/plan-32/evidence/README.md`.
* **Verify skill:** `.claude/skills/verify-cross-skills/SKILL.md`. No Check of this plan is visual: the checker's surface is its terminal output, which the Checks read whole.
* **Evidence:** `test/evidence/plan-32/<task-n or plan>/<check>/` (git-ignored): `log.txt` with every command and its output, `output.txt` with the checker's last output.

Statuses: `new` (red now), `guard` (true now, must stay true), `altered` (an existing Check changed as the plan's Permissions allow), `existing-cited`, `uncovered` (with the reason).

## Task 32.1

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Templates match demo 02 spec Rule 2, word for word | `Templates.test_coverage_map_template_has_exactly_the_fixed_shape` | `python3 -m unittest test.plan_32.test_task_1_checker.Templates` | `test/evidence/plan-32/task-1/test_coverage_map_template_has_exactly_the_fixed_shape/` | new |
| Templates match demo 02 spec Rule 3, word for word | `Templates.test_layer_template_has_exactly_the_fixed_shape` | `python3 -m unittest test.plan_32.test_task_1_checker.Templates` | `test/evidence/plan-32/task-1/test_layer_template_has_exactly_the_fixed_shape/` | new |
| Each sample layer gives the spec's exit code and `✗` lines (every checker Behavior that fails a layer; demo 02 spec Examples; Must-haves 1, 2 and 4) | `Checker.test_every_sample_layer_gives_its_exit_code_and_problem_lines` | `python3 -m unittest test.plan_32.test_task_1_checker.Checker` | `test/evidence/plan-32/task-1/test_every_sample_layer_gives_its_exit_code_and_problem_lines/` | new |
| `booking` passes with `✓ 3 Areas, <n> Checks, maps match`; a map new since the base passes | `Checker.test_passing_layers_print_one_line_with_areas_and_checks` | as above | `test/evidence/plan-32/task-1/test_passing_layers_print_one_line_with_areas_and_checks/` | new |
| Rule: one `✗` line per problem, every problem in one run | `Checker.test_every_problem_is_listed_in_one_run` | as above | `test/evidence/plan-32/task-1/test_every_problem_is_listed_in_one_run/` | new |
| Must-have 2: passes where history rows were only added | `Checker.test_history_only_added_to_passes` | as above | `test/evidence/plan-32/task-1/test_history_only_added_to_passes/` | new |
| Not shown: outside git the history rule passes and a note says so | `Checker.test_outside_git_the_history_rule_passes_with_a_note` | as above | `test/evidence/plan-32/task-1/test_outside_git_the_history_rule_passes_with_a_note/` | new |
| `--base` names the commit compared with | `Checker.test_base_option_names_the_commit_compared_with` | as above | `test/evidence/plan-32/task-1/test_base_option_names_the_commit_compared_with/` | new |
| Rule: it never writes a file | `Checker.test_it_never_writes_a_file` | as above | `test/evidence/plan-32/task-1/test_it_never_writes_a_file/` | new |
| Rule: standard library only | `Checker.test_standard_library_only` | as above | `test/evidence/plan-32/task-1/test_standard_library_only/` | new |
| `--plan 1` on `booking` prints slide 6 | `Questions.test_plan_1_lists_what_became_of_each_check_and_the_run_only_ones` | `python3 -m unittest test.plan_32.test_task_1_checker.Questions` | `test/evidence/plan-32/task-1/test_plan_1_lists_what_became_of_each_check_and_the_run_only_ones/` | new |
| `--task 3.2` prints one run command per line and nothing else | `Questions.test_task_prints_one_run_command_per_line_and_nothing_else` | as above | `test/evidence/plan-32/task-1/test_task_prints_one_run_command_per_line_and_nothing_else/` | new |
| `--check` prints the Area, what it requires today, its labels and every history row | `Questions.test_check_prints_area_requirement_labels_and_every_history_row`, `Questions.test_check_of_a_removed_check_still_shows_its_history` | as above | `test/evidence/plan-32/task-1/test_check_*/` | new |
| Other Specs: every named sample layer exists | `Samples.test_every_sample_the_sub_plan_names_exists` | `python3 -m unittest test.plan_32.test_task_1_checker.Samples` | `test/evidence/plan-32/task-1/test_every_sample_the_sub_plan_names_exists/` | new |

## Task 32.2

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Spec: a Layer File → `one-set.md`; per-plan maps and no Layer File → `from-existing.md`; neither → from scratch | `LayoutTest.test_step_1_tells_the_four_layouts_apart, LayoutTest.test_step_3_picks_the_playbook_by_the_layout` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Both layouts → stop before writing, name the files, half moved | `LayoutTest.test_step_1_tells_the_four_layouts_apart` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| `from-existing.md` gains one first line | `LayoutTest.test_from_existing_first_line_says_it_is_for_old_projects` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Output shows the one set; old-layout text stays reachable (Other Specs) | `LayoutTest.test_output_shows_the_one_set_and_keeps_the_old_layout, FromScratch.test_old_per_plan_map_stays_reachable_for_from_existing` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| `from-scratch.md` writes the Layer File, one map per Area, Area folders, Area Evidence | `FromScratch.test_writes_the_layer_file_one_map_per_area_and_area_folders` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Spec: existing tests sorted in as `by hand`, unchanged | `FromScratch.test_existing_tests_are_sorted_in_unchanged_as_by_hand` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| `one-set.md` has steps 1 to 5 and the two sections; step 1 reads the Layer File and runs the checker | `OneSetPlaybook.test_has_the_five_steps_and_the_two_sections, OneSetPlaybook.test_step_1_reads_the_layer_file_and_runs_the_checker` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Demo 01 paths 1 to 7 | `OneSetPlaybook.test_path_1_* to test_path_7_*` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Demo 01 rules: history only added to, label forms, skill labels kept; never changed only because it fails | `OneSetPlaybook.test_rules_history_only_added_labels_and_skill_labels_kept, OneSetPlaybook.test_never_changed_only_because_it_fails` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Guard bullet: run-only label, deleted when the plan finishes | `SkillSteps.test_guard_bullet_labels_run_only_and_keeps_run_scoped_for_old_projects` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Steps 4 to 7: batches by Area, rows and history, checker fails the layer, every changed map returned | `SkillSteps.test_step_4_*, test_step_5_*, test_step_6_*, test_step_7_*` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| The agent and the two principles change only the named lines | `AgentAndPrinciples.*` | `python3 -m unittest test.plan_32.test_task_2_one_set` | `test/evidence/plan-32/task-2/<check>/` | new |
| Practice runs 1 and 2, and two judges | see Plan level | see Plan level | `plan/plan-32/evidence/` | new |

## Task 32.3

| item | check | run command | evidence | status |
|---|---|---|---|---|
| One-set `verification-layer-paths.txt` lists `coverage/`, Area folders, outside Check files and `--task` commands | `Execute.test_layer_paths_file_lists_the_one_set_and_task_commands` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| The hook blocks a builder from `coverage/`, each Area folder and each listed Check | `Hook.test_builder_is_refused_coverage_area_folders_and_listed_checks, Hook.test_builder_may_still_edit_its_own_files` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | guard (the hook already reads the paths file; only what is written into it changes) |
| The hook's refusal names the Coverage Maps | `Hook.test_refusal_names_the_coverage_maps` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| `/cross-execute` and the judge find a Task's Checks with `--task`; old projects use the plan's map | `Execute.test_reads_task_checks_through_the_checker, Judge.*` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| Demo 01 path 9: run-only Checks deleted on the Plan Branch before the PR, `last result` row | `Execute.test_path_9_run_only_checks_deleted_on_the_plan_branch_before_the_pr` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| Demo 01 paths 10 and 11: dropped plan, keep or take out with a recommendation; Tasks not in main | `Execute.test_paths_10_and_11_dropped_plan_asks_keep_or_take_out_with_a_recommendation` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| Demo 01 path 12: a paused plan changes nothing | `Execute.test_path_12_paused_plan_changes_nothing_and_asks_nothing` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| Builders never open the one set | `Execute.test_builders_never_open_the_one_set` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new |
| Every guide names the one set | `Guides.test_every_guide_names_the_one_set` | `python3 -m unittest test.plan_32.test_task_3_readers` | `test/evidence/plan-32/task-3/<check>/` | new; `docs/plan-files.md` uncovered: held back, see the plan's road map evolution |
| Demo 01 path 8 (a `<skill> · <date>` label is kept, its `added` row carries the PR link) | `test_task_2_one_set.OneSetPlaybook.test_rules_history_only_added_labels_and_skill_labels_kept`, and practice run 3 | see Task 32.2 | see Task 32.2 | existing-cited |
| Practice run 3, and two judges | see Plan level | see Plan level | `plan/plan-32/evidence/` | new |

## Plan

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Must-have 5: lines no rule touches stay word for word | `PlanLevel.test_must_have_5_lines_no_rule_touches_stay_word_for_word` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | guard |
| Run 1, first plan: `layer.md`, Area maps, every Check `added` | `PracticeRuns.test_run_1_first_plan_builds_the_layer_file_and_area_maps_all_added` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Run 1, second plan: reused, changed, removed, sorted in, run-only labelled, checker passes | `PracticeRuns.test_run_1_second_plan_reuses_changes_removes_sorts_in_and_labels_run_only` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Must-have 1: no Check disappears without a trace (runs 1 and 3) | `PracticeRuns.test_must_have_1_no_check_disappears_without_a_trace` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Must-have 3: an old project is never half moved (run 2) | `PracticeRuns.test_must_have_3_an_old_project_is_never_half_moved` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Both layouts: stop before writing, name the files | `PracticeRuns.test_half_moved_project_stops_before_writing_and_names_the_files` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Must-have 4: the checker passes on the layers runs 1 and 3 left (the sample-layer failures are Task 32.1's) | `PracticeRuns.test_must_have_4_the_checker_passes_on_the_layers_runs_1_and_3_left` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Run 3: `kept after drop`, `last result`, Task 3.2's Check gone, the `cross-mode` Check untouched | `PracticeRuns.test_run_3_kept_after_drop_last_result_and_the_cross_mode_check_untouched` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Two judges on different models score the runs against demo 01 | `PracticeRuns.test_two_judges_on_different_models_scored_the_runs` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Must-have 6: runs never touch the real setup | `PracticeRuns.test_must_have_6_runs_never_touched_the_real_setup` | `python3 -m unittest test.plan_32.test_plan_level` | `test/evidence/plan-32/plan/<check>/` | new |
| Demo 01 paths 5, 6, 11 and 12 in a live run | none | none | none | uncovered: no practice run reached them; their rules are checked in the skill text (Tasks 32.2 and 32.3) |
