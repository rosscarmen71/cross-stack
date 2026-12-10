# Verdict: final verification of plan 37

- **Verified:** worktree-plan-37 at 186601f, by fresh cross-judge-chef agents (599610d for 37.1, 37.2 and the existing suite; 186601f for 37.3 and 37.4).
- **Baseline:** `verdicts/V1-V2.md`, and the existing suite at 4f507a5: 935 Checks, 70 failing before the plan.
- **Checks:**
  - 37.1 `test_task_1_run`: 60/60 non-Live pass. 1 Live fails (no token).
  - 37.2 `test_task_2_judge`: 50/51 non-Live pass, SlowJudgeTimeout included (907 s). 4 Live fail (no token).
  - 37.3 `test_task_3_layer`: 33/33 non-Live pass. 13 Live fail (no token, no live transcripts).
  - 37.4 `test_task_4_cross_plan`: 20/20 non-Live pass. 8 Live fail (no token, no live transcripts).
  - Existing suite: the same 70 fail at base and head. No regressions.
  - Non-negotiable 7: every line at a46567a of the 10 changed files outside `test/` and `plan/` is still there in order, except the `cross-verification-chef` bullet the plan names.
- **Failures:**
  - Checks that contradict each other: `CheckCommand.test_check_exits_1_with_expected_and_found_for_a_failed_line` wants the Quality List line printed as written (`expected Never asks how…`); `ScriptChecksFirst.test_a_failing_script_line_fails_the_request_and_check_says_expected_and_found` wants it lower-cased (`expected every question…`, as spec 01-judging.spec.md L32 shows). The tool prints it as written, as the contract says. The user decides which form is wanted.
- **Needs your eye:** none. No live run happened, so no skill has new results.
- **needs-human:** the 26 Live Checks need `CLAUDE_CODE_OAUTH_TOKEN` exported in the shell that runs them; the Check pair above.
- **Result:** problem (needs-human only; no code problem open)
