# Fresh check of plan 33's repaired Checks

Fresh agent, no repair notes read. Inputs: `plan/plan-33/sorting.md` (36 rows with Leaf `repaired`), `abc7828`, `worktree-plan-33` (53c1910). Every break was made in a throwaway `git worktree add --detach` of `worktree-plan-33` under the scratchpad, run with `PYTHONDONTWRITEBYTECODE=1`, then removed. Evidence: `plan/plan-33/evidence/fresh-check/<Class>.<test>/` with `break.diff` + `failure.txt` (the break this brief asks for) and, where run, `break-2.diff` + `failure-2.txt` (a second break of the Check's subject).

Baseline: on an unbroken worktree all 36 repaired Checks pass (35 Chrome Checks on python3.10: `Ran 35 tests ... OK`; the stdlib Check on python3 3.9.0 and python3.10: OK), so every failure below comes from the break.

## Repair review (from `git diff abc7828 worktree-plan-33 -- test/`)

* `test/plan_2/test_task_2_plan_view.py`: adds `RESTORED` and points `serve(root=...)` and the demo path at it; test name, docstring, probe and all three assertions (h1 text, 3 embedded demos, 5 Road Map rows) unchanged. The 4 restored files under `test/fixtures/plan-2/restored/` are byte-identical to `4e91c8f^`. Still runs the project's real `serve-plan.py` and `plan-view.html`. Kept exactly what it demands.
* `test/plan_3/test_task_1_template.py`: only the import line changes and `TEST_DECISION`/`TEST_BEHAVIOR` are redefined to the restored copies; every class, test name, docstring and assertion is unchanged. Both restored demos are byte-identical to `4e91c8f^`. Kept exactly what it demands. (Nit: the old constants in `test/plan_3/__init__.py` still name the deleted paths; nothing else uses them.)
* `test/plan_32/test_task_1_checker.py`: the assertion now subtracts `stdlib_module_names()` instead of `sys.stdlib_module_names`; on Python 3.10+ that is the same set, on 3.9 it is built from the builtin modules plus the stdlib and lib-dynload folders. Test name, docstring and other assertions unchanged. See open point 1.

## Per Check

| Check | Broken how | Failed |
|---|---|---|
| `RealPlanVisual.test_visual_real_plan_rendered_like_demo_02` | plan-view.html renders every heading one level too deep (no h1); also: plan-view.html shows .html demos as links, not embedded iframes | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_behavior_1_no_open_pr_loop_stops` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_behavior_2_lint_and_tests_pass_merges` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_behavior_3_lint_passes_tests_fail_requests_changes` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_behavior_4_lint_fails_tests_pass_requests_changes` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_behavior_5_both_fail_requests_changes` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_example_remove_one_behavior_turns_the_counter_red` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_example_walk_no_loop_stops_path_1` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_example_walk_yes_yes_no_requests_changes_path_3` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_1280_text_at_least_11px_only_tree_area_scrolls` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_counter_reads_5_paths_5_behaviors_check` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_each_ticked_node_shows_success_or_failure` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_fallback_stops_at_its_first_succeeding_child` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_no_page_errors_no_external_requests` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_parallel_ticks_all_children_and_succeeds_only_if_all_succeed` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_repeat_ticks_its_child_again_until_it_fails` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_sequence_stops_at_its_first_failing_child` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_rule_uses_every_behavior_node_type` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `BehaviorTestDemo.test_visual_walks_match_test_demo_02` | restored 02-test-behavior-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_behavior_1_english_urgent_pages_on_call_and_urgent_en_queue` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_behavior_2_english_not_urgent_standard_en_queue` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_behavior_3_spanish_es_queue` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_behavior_4_other_language_auto_translated_standard_en_queue` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_example_remove_one_behavior_turns_the_counter_red` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_example_walk_english_yes_urgent_en_queue_path_1` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_example_walk_other_standard_en_queue_path_4` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_rule_1280_text_at_least_11px_and_no_sideways_scroll` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_rule_clicking_each_behavior_lights_its_path_and_names_its_outcome` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_rule_counter_reads_4_paths_4_behaviors_check` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_rule_no_page_errors_no_external_requests` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_rule_uses_every_decision_node_type` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `DecisionTestDemo.test_visual_walks_match_test_demo_01` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `TemplateBehavior.test_counter_flags_missing_orphan_and_duplicate_behaviors_in_red` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `TemplateBehavior.test_node_colours_follow_docs_images` | restored 01-test-decision-tree.html copy: tree-data block made unreadable; also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (ERROR); yes (FAIL) |
| `TemplateFile.test_template_differs_from_each_test_demo_only_in_the_data_block` | restored 01-test-decision-tree.html copy drifts from the template outside its data block (--q-fill colour); also: decision-tree-demo.html template never draws its tree (final render() removed) | yes (FAIL); yes (FAIL) |
| `Checker.test_standard_library_only` | check-coverage-maps gains `import yaml` (python3 3.9 and python3.10) | yes (FAIL) |

Every one of the 36 failed on its break: 36 yes, 0 no.

## Points I disagree with

1. `Checker.test_standard_library_only` on Python 3.9 does not demand exactly the 3.10 set. Its fallback accepts `test`, `xxlimited`, `xxsubtype` (and 3.9-only `formatter`, `parser`, `symbol`), which `sys.stdlib_module_names` rejects or lacks, and rejects Windows-only stdlib modules (`msvcrt`, `winreg`, `winsound`, `msilib`, `nt`, `ossaudiodev`, `spwd`). A third-party import from site-packages is still caught (shown: `yaml` fails on both 3.9 and 3.10), and on 3.10 the demand is unchanged. Minor; flagged because the system `python3` used for the count is 3.9, so this is the branch the layer runs.

Observations, not disagreements:

* `RealPlanVisual` reports a Plan View with no h1 as `ERROR` (`KeyError: 'h1'`, since a missing h1 drops the key from the probe), the same error it gave before the repair. The check body is unchanged; the second break (demos not embedded) shows it failing with a plain `FAIL` on an assertion while the plan is reached.
* The two copy breaks for the demo classes make the data block unreadable, so those Checks fail as `ERROR`; the template break (`break-2.diff`) shows all 34 plan 3 Checks failing on their assertions (`FAIL`).


## Settled by the Execution Agent (2026-12-09)

- Point 1, `Checker.test_standard_library_only` on Python 3.9: settled, the repair stands. Python 3.9 has no `sys.stdlib_module_names`, so the fallback reads this interpreter's own standard library folders. It still fails on any package from site-packages (shown by the `import yaml` break on both 3.9 and 3.10), and on 3.10 and later it demands exactly what it did. The modules it treats differently (`test`, `xxlimited`, `xxsubtype`, and Windows-only modules) are shipped in 3.9's standard library folder or are not importable on this machine, and no tool it scans imports them.

Open points: none
