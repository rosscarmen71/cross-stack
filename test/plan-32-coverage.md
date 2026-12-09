# Coverage Map: plan 32

* **Plan:** `plan/plan-32.md` (id 32), with Sub-plans `plan/plan-32/task-1.md` to `task-3.md`. This project is still filed by plan, so this plan's own Checks are filed the old way (plan 32's How).
* **Framework:** Python 3 `unittest` (standard library), run here with `python3.10 -m pytest -p no:cacheprovider` because the system `python3` is 3.9 without pytest.
* **Whole layer:** `python3 -m unittest discover -s test -t .` (from the project root).
* **Plan 32 only:** `python3 -m unittest discover -s test/plan_32 -t .`
* **Per Task:**
  * Task 32.1: `python3 -m unittest test.plan_32.test_task_1_checker`
* **Sample layers:** `test/fixtures/plan-32/layers/<name>/`, each a small project root with `checks.txt` (what its `List all`, `cat checks.txt`, prints) and `test/coverage/`. Every sample but `booking` is `booking` with one thing broken. A Check copies `booking` into a scratch git repo on `main`, branches off and lays the sample over it, so the history rule compares with a real merge-base.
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
