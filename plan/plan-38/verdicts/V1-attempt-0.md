- **Verified:** worktree-plan-38 at 7e501d5
- **Baseline:** baseline.md (c014bfa)
- **Checks:** whole layer 1070 tests, 80 failures, 2 errors, 50 skipped. The 72 baseline failures and errors unchanged except one show_plan Check that now passes; 11 new failures.
- **Failures (problem):**
  1. TheEnd.test_the_report_ends_with_rule_6s_line_and_asks_no_approval_question: skills/cross-execute/SKILL.md step 4 GOALS line still reads "The user knows exactly what the run did and did not do, and has approved it or not." (a line the plan names).
  2. FromMain.test_every_plan_branch_starts_from_main_on_github_and_your_folder_is_left_alone: new-branch.md "Steps, For The Plan Branch" must write the commands in the plan's forms: "from the project root" with `git fetch origin`; `worktree add -b cross/plan-<id> <path> origin/<default branch>` (move `--no-track` after `origin/<default branch>`); `git symbolic-ref refs/remotes/origin/HEAD`.
  3. Must-have 8 guard: SKILL.md step 4.3 "Write the closing line" line was changed ("unless you wrote it before the ship entry"). Keep it word for word and add the condition as a line of its own.
  4. test_guides_no_longer_ask_you_to_approve_in_the_chat: docs/workflow.md "Coming back to a plan" row "You did not approve the result" still describes approving. Reword around a Plan PR you have not merged.
  5. test_execution_settings_guide_shows_mode_and_that_only_you_merge_the_plan_pr: docs/execution-settings.md Mode row never names `Hands-off`.
  6. plan_1 Diagrams.test_guard_build_py_regenerates_every_committed_svg_unchanged: docs/images/task-life-cycle.svg (outside every file scope) differs from build.py's task_life. Needs a file outside the scope.
  7. plan_36 run-scoped guard: plan 36 is `in progress` although its build is merged, so its guard reports plan 38's changes. Needs the user.
- **Failures (fooled Check):**
  - TheEnd.test_the_report_ends_with_rule_6s_line_and_asks_no_approval_question: passes with "Then ask them: \"Do you approve this result?\" and wait for their answer." in step 4.5. Evidence test/evidence/plan-38/task-1/breaks/skill-approval-q/
  - FromMain.test_every_plan_branch_starts_from_main_on_github_and_your_folder_is_left_alone: passes with new-branch.md step 1 "Run `git -C <project root> pull` first so it is up to date; never switch, reset or stash it." Evidence test/evidence/plan-38/task-1/breaks/newbranch-pull/
- **Expected (unfinished work):** four plan-level guide Checks for 38.2 to 38.4's parts.
- **Builder Tests:** 152 passed, all new.
- **Result:** problem
