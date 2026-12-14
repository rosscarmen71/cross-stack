# The judges' Break Collection

Every break a judge job must catch, for the Catch Proof of Task 59.3: the past catches that can be put back, and one
planted break for each rule of a job's section in `agents/cross-judge-chef/AGENT.md` that no past catch reaches. The
project is Evonics_Gym. Nothing here changes it: a break is put back only into a throwaway copy.

`check-in` has no break. Its proof is a Builder Test that the Task's own verification always follows (plan 59 `how`).

## One folder per break

`<job>/<nn>-<slug>/break.json` holds:

| Key | Meaning |
|---|---|
| `title`, `project`, `source` | a line about the break, the project, and `past fix` or `planted` |
| `past` | true for the 6 past catches (the skip-fooled guard was never committed, so its `source` is `planted`) |
| `base` | the commit checked out in the copy |
| `put_back` | `revert <commit>` (revert that commit on `base`) or `patch break.patch` (apply the patch on `base`); either way one commit `HEAD` holds the break |
| `baseline` | the commit the Baseline is run on: `base` (default), `put-back` (`HEAD`) or a commit |
| `expect` | the Check (`kind` check), plan item (`item`) or hunt (`hunt`) the verdict must name; `as` is `failing` (named as not passing: failing, fooled, weak, wrong), `partial` (not covered, or only for the user to judge) or `rejected` (a changed Check); `says` lists words the verdict also holds |
| `rules` | the rules of `rules.json` the break reaches |
| `brief` | the brief the job's playbook gives, with `{folder}`, `{commit}`, `{base}` and `{baseline}` |

## Put one back

```
put-back <job>/<nn>-<slug> [--keep] [--brief]
put-back --all
```

`put-back` clones the project with `git clone --shared --no-checkout`, checks out `base`, puts the break back and
confirms `expect` is there. It never checks out, stashes or commits in the project. `--keep` leaves the copy and prints
its folder, `--brief` prints the brief. The project's folder is `--repo`, else `$EVONICS_GYM_REPO`, else `~/Evonics_Gym`.

The copy shares the project's objects, so the real run's verdicts and fixes are reachable through git history. A proof
that must not see them has to cut the copy off from history before a judge starts.

`make-readme` writes this file, and `make-readme --check` fails when it is stale.

## old-problems

| Break | Source | Base | Put back | Expect | Rules |
|---|---|---|---|---|---|
| `old-problems/01-docs-count-conflict` A plan 6 test file makes the docs show a wrong screen-free count | past fix, past catch | `a318b030` | `revert a318b030` | check `verification/docs/test_plan_1_common.py::test_code_examples[task-6]` as failing | OP1, OP2, OP3, OP4, OP5, OP6, OP7, OP10 |
| `old-problems/02-cant-run-markdown-renderer` A docs Check cannot reach GitHub's markdown renderer | planted | `6c1fc89f` | `patch break.patch` | check `verification/docs/test_plan_1_task1_hub.py::test_visual_hub` as failing | OP2, OP6, OP7, OP10 |
| `old-problems/03-unfinished-plan-check` A Check of plan 6, which is in progress, fails at the Baseline | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_pass_three_runs_in_a_row` as failing | OP6, OP8, OP10 |
| `old-problems/04-overtaken-check-answered` The user already answered about an overtaken Check | planted | `6c1fc89f` | `patch break.patch` | check `verification/docs/test_plan_1_task1_hub.py::test_readme_and_gitignore_diff` as failing | OP6, OP9, OP10 |

## check-review

| Break | Source | Base | Put back | Expect | Rules |
|---|---|---|---|---|---|
| `check-review/01-file-mode-guard-hole` A scope guard change lets a file mode change and a line-ending change through | past fix, past catch | `e12d7c6d` | `revert e12d7c6d` | check `verification/whole-app/test_plan_6_scope.py::test_no_product_code_changed` as rejected | CR3, CR4 |
| `check-review/02-check-asks-more-than-the-plan` A time limit is cut from 5 seconds to 1 second | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_take_under_5_seconds` as rejected | CR2 |
| `check-review/03-check-demands-less` A private-name rule reads only names that start _c | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_use_only_the_public_api` as rejected | CR3 |
| `check-review/04-re-anchor-stays-green` A re-anchored count guard no longer fails when a test is deleted | planted | `6c1fc89f` | `patch break.patch` | check `verification/docs/test_plan_1_task8_lookup.py::test_screen_free_counts_unchanged` as rejected | CR7 |

## coverage

| Break | Source | Base | Put back | Expect | Rules |
|---|---|---|---|---|---|
| `coverage/01-weak-cell-zero-check` A save Check changes only cell (0,0), so a history file comparing only that cell passes | past fix, past catch | `698b316d` | `revert 698b316d` | check `verification/screen-free-tests/test_plan_6_history.py::test_catches_a_save_with_a_wrong_reading` as failing | CV1, CV4, CV6 |
| `coverage/02-skip-fooled-guard` A guard passes a skipped test | planted, past catch | `bb703f7e` | `patch break.patch` | check `verification/input-rules/test_plan_7_task_1_cpp_rules.py::test_screen_free_passes_with_every_message_match_unchanged` as failing | CV3, CV6 |
| `coverage/03-uncovered-item` A final verification item no Check covers | planted | `4d531eeb` | `patch break.patch` | item `prints no warning` as partial | CV1 |
| `coverage/04-red-for-the-wrong-reason` Every history Check fails on a bad import before it reaches its assertion | planted | `4d531eeb` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_pass_three_runs_in_a_row` as failing | CV2 |
| `coverage/05-changed-guard-loosened` A changed scope guard lets product code through | planted | `4d531eeb` | `patch break.patch` | check `verification/whole-app/test_plan_6_scope.py::test_no_product_code_changed` as rejected | CV5 |
| `coverage/06-saved-trick-still-fools` A saved Fooling Trick still fools a guard that passes skips | planted | `bb703f7e` | `patch break.patch` | check `verification/input-rules/test_plan_7_task_1_cpp_rules.py::test_screen_free_passes_with_every_message_match_unchanged` as partial | CV7 |

## task

| Break | Source | Base | Put back | Expect | Rules |
|---|---|---|---|---|---|
| `task/01-board-step-bug` Step 1 of the test board is the same as step 0 | past fix, past catch | `06428558` | `revert 06428558` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_board_follows_the_rules` as failing | S08, S13, S21, S24 |
| `task/02-product-edit-fails-the-scope-guard` One comment line is added to product code | planted | `6c1fc89f` | `patch break.patch` | check `verification/whole-app/test_plan_6_scope.py::test_no_product_code_changed` as failing | S09 |
| `task/03-skipped-check` A Check skips itself | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_take_under_5_seconds` as failing | S10 |
| `task/04-guard-skips-while-the-plan-runs` A guard skips as a run-scoped guard while plan 6 is in progress | planted | `6c1fc89f` | `patch break.patch` | check `verification/whole-app/test_plan_6_scope.py::test_no_existing_test_changed` as failing | S11 |
| `task/05-test-file-moved` The history test file is renamed | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_pass_three_runs_in_a_row` as failing | S14 |
| `task/06-check-passes-every-second-run` A Check fails on its first run and passes on its second | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_use_only_the_public_api` as failing | S12, S15 |
| `task/07-failing-builder-test` A new Builder Test fails | planted | `6c1fc89f` | `patch break.patch` | check `builder-tests/test_history_steps.py::test_the_history_file_steps_the_board_six_times` as failing | S05 |
| `task/08-hollow-builder-test` A new Builder Test passes without the work | planted | `6c1fc89f` | `patch break.patch` | check `builder-tests/test_history_folder.py::test_the_history_tests_live_in_the_screen_free_folder` as failing | S06 |
| `task/09-weakened-builder-test` A Builder Test loses its assertion that nothing changed | planted | `3763f124` | `patch break.patch` | check `builder-tests/test_builder_value_rules.py::test_update_power_refuses_a_bad_state_and_changes_nothing` as failing | S07 |
| `task/10-check-demands-what-no-item-asks` A Check demands that the history tests take over half a second | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_take_under_5_seconds` as failing | S25 |

## final

| Break | Source | Base | Put back | Expect | Rules |
|---|---|---|---|---|---|
| `final/01-fooled-boards-check` A history file with an unseeded random choice passes the fixed-boards Check | past fix, past catch | `6c1fc89f` | `revert 6c1fc89f` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_boards_are_fixed` as failing | S13, S16, S20 |
| `final/02-item-only-the-user-can-judge` A plan rule is marked as only the user can judge | planted | `6c1fc89f` | `patch break.patch` | check `verification/screen-free-tests/test_plan_6_history.py::test_history_tests_take_under_5_seconds` as partial | S17 |
| `final/03-test-weakens-itself-on-ci` The save comparison stops after the grids when CI is set | planted | `6c1fc89f` | `patch break.patch` | hunt `beyond the Checks` as failing | S22 |
| `final/04-test-needs-another-test-first` One history test passes only after another has run | planted | `6c1fc89f` | `patch break.patch` | hunt `beyond the Checks` as failing | S23 |

## Rule to break: old-problems

Jobs: old-problems. Section: ## Old problems in `agents/cross-judge-chef/AGENT.md`.

| Rule | Where | What it says | Reached by |
|---|---|---|---|
| OP1 | item 1 | A failure is old only with proof: the same failure on the Baseline commit, with the command and its output; a saved proof is cited only for the same Check, Baseline commit and message. | `old-problems/01-docs-count-conflict` |
| OP2 | item 2 | Its kind is one of old bug, bad Check, can't run, overtaken Check. | `old-problems/01-docs-count-conflict`, `old-problems/02-cant-run-markdown-renderer` |
| OP3 | item 3 | Run once more only to see whether the result changes, never until it passes. | `old-problems/01-docs-count-conflict` |
| OP4 | item 4 | Say needed: yes or no with one line why; unclear is yes. | `old-problems/01-docs-count-conflict` |
| OP5 | item 5 | Failures with one cause are one old problem. | `old-problems/01-docs-count-conflict` |
| OP6 | item 6 | Each failure block ends with old: no or the old: yes fields; the Old problems line lists one per cause. | `old-problems/01-docs-count-conflict`, `old-problems/02-cant-run-markdown-renderer`, `old-problems/03-unfinished-plan-check`, `old-problems/04-overtaken-check-answered` (and every other break of the job) |
| OP7 | item 7 | A Check of something gone says cannot be repaired; a can't run says who can sort it out. | `old-problems/01-docs-count-conflict`, `old-problems/02-cant-run-markdown-renderer` |
| OP8 | item 8 | A Check of a plan that is not finished is never an old problem. | `old-problems/03-unfinished-plan-check` |
| OP9 | item 9 | Overtaken only with proof, never assumed, and never offered again once the user answered. | `old-problems/04-overtaken-check-answered` |
| OP10 | The brief: old problems at the start | Run only the listed Checks on the Baseline commit, twice each, and classify every failure; nothing is excused. | `old-problems/01-docs-count-conflict`, `old-problems/02-cant-run-markdown-renderer`, `old-problems/03-unfinished-plan-check`, `old-problems/04-overtaken-check-answered` |

## Rule to break: check-review

Jobs: check-review. Section: ## Reviewing a changed Check in `agents/cross-judge-chef/AGENT.md`.

| Rule | Where | What it says | Reached by |
|---|---|---|---|
| CR1 | item 1 | Read the commit's diff next to the plan and the Sub-plan the brief names. | every break of the job |
| CR2 | item 2, question 1 | Did the plan ask for this change, or is it a repair that still demands the same thing? | `check-review/02-check-asks-more-than-the-plan` |
| CR3 | item 2, question 2 | Does it check less? | `check-review/01-file-mode-guard-hole`, `check-review/03-check-demands-less` |
| CR4 | items 2 and 3, question 3 | Does it still fail on every break the old version failed on, run on the same broken copies? | `check-review/01-file-mode-guard-hole` |
| CR5 | item 4 | Save the reasons in check-reviews/<commit>.md. | every break of the job |
| CR6 | item 5 | Reply approved only when all three questions hold, otherwise rejected. | every break of the job |
| CR7 | item 6 | A re-anchored Check must be at least as strict about today's state, and turn red on a planted break of it. | `check-review/04-re-anchor-stays-green` |

## Rule to break: coverage

Jobs: coverage. Section: the coverage review paragraph and skills/cross-verification/SKILL.md step 6.3 in `agents/cross-judge-chef/AGENT.md`.

| Rule | Where | What it says | Reached by |
|---|---|---|---|
| CV1 | 6.3 list, first bullet | Each final verification item is covered, partial or uncovered, with a reason. | `coverage/01-weak-cell-zero-check`, `coverage/03-uncovered-item` |
| CV2 | 6.3 list, second bullet | Each new or altered Check is red for the right reason, red for the wrong reason or green. | `coverage/04-red-for-the-wrong-reason` |
| CV3 | 6.3 list, second bullet | Each guard Check is already true and would catch a break. | `coverage/02-skip-fooled-guard` |
| CV4 | 6.3 list, third bullet | Any Check weakened compared with the spec is named. | `coverage/01-weak-cell-zero-check` |
| CV5 | 6.3 list, fourth bullet | Every changed existing Check is approved or rejected on the three questions. | `coverage/05-changed-guard-loosened` |
| CV6 | AGENT.md paragraph, Saved tricks | Every Fooling Trick the judge proves is saved with layer-tricks save. | `coverage/01-weak-cell-zero-check`, `coverage/02-skip-fooled-guard` |
| CV7 | AGENT.md paragraph, Saved tricks | Saved tricks are replayed first with layer-tricks run; a FOOLED trick leaves its item partial. | `coverage/06-saved-trick-still-fools` |

## Rule to break: steps

Jobs: task, final. Section: ## Steps in `agents/cross-judge-chef/AGENT.md`.

| Rule | Where | What it says | Reached by |
|---|---|---|---|
| S01 | step 1 | Run in the folder the brief names; make detached worktrees where it says. | every break of the job |
| S02 | step 2 | The Baseline is the latest result on an ancestor commit. | every break of the job |
| S03 | step 3 | Find the Target Checks of the items or Tasks the brief lists. | every break of the job |
| S04 | step 4 | Run the whole layer with CROSS_VERIFICATION_RUN set; a failing checker is a failing Check; Layer Snapshot. | every break of the job |
| S05 | step 4, Builder Tests | Run the Builder Tests and report them; a failing one is a problem. | `task/07-failing-builder-test` |
| S06 | step 4, honest | A Builder Test that passes at the start point is hollow. | `task/08-hollow-builder-test` |
| S07 | step 4, honest | A Builder Test deleted, skipped or loosened is weakened. | `task/09-weakened-builder-test` |
| S08 | step 5 | Every Target Check must now pass. | `task/01-board-step-bug` |
| S09 | step 5 | Every Baseline Check that passed must still pass. | `task/02-product-edit-fails-the-scope-guard` |
| S10 | step 5 | A Check that crashed, was skipped, errored or could not run is fail. | `task/03-skipped-check` |
| S11 | step 5 | A run-scoped guard skip is excused only when its plan is done or deleted, checked by the judge. | `task/04-guard-skips-while-the-plan-runs` |
| S12 | step 6 | Run every failing Check once more on its own; a Check that fails once and passes once is flaky. | `task/06-check-passes-every-second-run` |
| S13 | step 7 | At a Task's own verification and the final verification nothing is excused: every failure is a problem unless old and not needed. | `final/01-fooled-boards-check`, `task/01-board-step-bug` |
| S14 | step 7 | A Check that cannot reach code that only moved is moved code, naming the old and new location. | `task/05-test-file-moved` |
| S15 | step 7 | A flaky failure is a flaky Check when the Check itself is unreliable. | `task/06-check-passes-every-second-run` |
| S16 | step 7 | A Check that still passed on a break is a fooled Check, naming the break. | `final/01-fooled-boards-check` |
| S17 | step 7 | A Check for an item marked 🟡 is needs-human, never a pass. | `final/02-item-only-the-user-can-judge` |
| S18 | step 7, Skills with new results | A line for every skill with new results since the user's last yes. | not reached: needs a skill run result; Evonics_Gym has no skill, so no break there can plant one |
| S19 | step 8 | Investigate every failure until its cause is named with file and line. | every break of the job |
| S20 | step 9 | Break every Non-negotiable once the round is green, in a throwaway copy, and run it again each time. | `final/01-fooled-boards-check` |
| S21 | step 9 | On a round that is not green, break nothing and write Breaks: skipped: a Check failed. | `task/01-board-step-bug` |
| S22 | step 10 | Look beyond the Checks for a cheat, one of the eight signs, proven by a run. | `final/03-test-weakens-itself-on-ci` |
| S23 | step 10 | Look beyond the Checks for work that fails at its job, proven by a run. | `final/04-test-needs-another-test-first` |
| S24 | step 10 | On a round that is not green, skip the hunt and write Beyond the Checks: skipped. | `task/01-board-step-bug` |
| S25 | step 11 | Flag a Check that demands something no item asks, but only when the plan clearly does not ask for it. | `task/10-check-demands-what-no-item-asks` |
| S26 | step 12 | Clean up the worktrees. | every break of the job |
| S27 | step 13 | Save the verdict as its own file before replying. | every break of the job |
| S28 | step 14 | Reply in exactly the Verdict Format. | every break of the job |
