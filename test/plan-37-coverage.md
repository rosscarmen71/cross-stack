# Coverage Map: plan 37

* **Plan:** `plan/plan-37.md` (id 37), with Sub-plans `plan/plan-37/task-1.md` to `task-4.md`. This project is filed by plan (plans 32 and 33 have not moved its Checks), so this plan's Checks are filed the old way, in `test/plan_37/`.
* **Interface:** `plan/plan-37/run/skill-runs-contract.md` fixes how `skills/cross-verification/tools/skill-runs` is called and what it prints. Every tool Check is written against it; where it and the plan differ, the plan wins.
* **Framework:** Python 3 `unittest` (standard library), Python 3.9 and later. The whole suite can also be run with `python3.10 -m pytest -p no:cacheprovider test`.
* **Whole layer:** `python3 -m unittest discover -s test -t .` (from the project root).
* **Plan 37 only:** `python3 -m unittest discover -s test/plan_37 -t .`
* **Per Task:**
  * Task 37.1: `python3 -m unittest test.plan_37.test_task_1_run`
  * Task 37.2: `python3 -m unittest test.plan_37.test_task_2_judge`
  * Task 37.3: `python3 -m unittest test.plan_37.test_task_3_layer`
  * Task 37.4: `python3 -m unittest test.plan_37.test_task_4_cross_plan`
  * Plan level: cited from the Tasks below; there is no plan-level file.
* **Before the build:** run with `SKILL_RUNS_STAGE=before-build` in the environment, so `skill-runs check` records the stage and a failure never starts the 3-in-a-row rule. After the build, leave it unset (`built`).
* **Live Checks:** every class whose name starts with `Live` calls the real `claude` (through `skill-runs`) and needs `CLAUDE_CODE_OAUTH_TOKEN` (or `ANTHROPIC_API_KEY`) exported in the shell that runs them. Without it they fail with the doctor's `not logged in` reason, never skip. Only Live classes: `LiveSmokeRuns` (37.1), `LiveJudges` (37.2), `LiveCrossVerificationRuns`, `LiveCrossExecuteRuns`, `LiveBreakNonNegotiable6`, `LiveTranscripts` (37.3), `LiveCrossPlanRuns`, `LiveBreakNonNegotiable5`, `LiveTranscripts` (37.4). Run only them with `python3 -m unittest discover -k Live -s test/plan_37 -t .`, and all others with `python3 -m pytest -p no:cacheprovider test/plan_37 -k "not Live"`.
* **Stub `claude`:** `test/plan_37/stub_claude.py`, put on `PATH` by every tool Check of Tasks 37.1 and 37.2 (with a fake `sandbox-exec` and `bwrap` when a sandbox should exist). It plays back a script from its own folder and logs every call, the environment it got (the token's presence, never its value), its working folder and its prompt.
* **How tool Checks reach the tool:** `test/plan_37/__init__.py` copies this project's stack into a throwaway git repo with the sample skill folders, the sample project and plan 37's files, and runs the copied `skill-runs` as a person would, with a fake `HOME` and `SKILL_RUNS_EVIDENCE` pointing at a temporary folder.
* **This plan's own skill folders** (part of the layer; the builder never sees them): `test/plan_37/skill-runs/cross-verification/`, `test/plan_37/skill-runs/cross-execute/`, `test/plan_37/skill-runs/cross-plan/`, each with `quality-list.md` (every line with its source in the plan), `normal/`, `hard/`, `hold-back/` `case.md` and `script-checks.py`.
* **Fixtures:** `test/fixtures/plan-37/`: `sample-project/` (a tiny project with the sample skill `/echo-back`), `skill-runs/echo-back/` and `skill-runs/grill-what/` (sample skill folders for the tool Checks), `judging/A-clear-pass/` to `D-real-borderline/` (the 4 hand-made results), `sample-plans/` (the sample projects of this plan's own skill runs, see its README), and `baseline/` (every product file Tasks 37.3 and 37.4 change, as committed at `a46567a`, before the build, for Non-negotiable 7).
* **Verify skill:** `.claude/skills/verify-cross-skills/SKILL.md` (headless Chrome through `test/helpers/cdp.py`), used for the Results Page.
* **Evidence:** `test/evidence/plan-37/<task-n>/<check>/` (git-ignored): `log.txt` with every pattern found or missing, `tool-output.txt` with every `skill-runs` call and its exit, `stub-calls.json`, `check-output.txt` of live calls with the setup hash before and after, `named-lines.txt` for Non-negotiable 7. Saved Results and verdicts of the live runs go to `<main checkout>/test/evidence/skill-runs/<skill>/`, break runs to `<main checkout>/test/evidence/breaks/<name>/`.

Statuses: `new` (red now), `guard` (true now, must stay true; `run-scoped` ones go quiet once the plan is `done`), `altered`, `existing-cited`, `uncovered` (with the reason).

## Plan

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Demo 01 `01-what-happens-to-a-result.html` (+ spec): every case of one result, from a run that could not finish to the user disagreeing | the paths are proven where they happen: could not finish, crash, no login, no sandbox (37.1 `FailsLoudly.*`); reused or run again (37.1 `Reuse.*`); script first, judges agree, disagree, `can't tell`, dropped quotes (37.2 `ScriptChecksFirst.*`, `DecidingALine.*`); 3 in a row (37.2 `ThreeInARow.*`); `check` exits (37.2 `CheckCommand.*`); the user reads and disagrees (37.3 `StepFour.*`, `LiveCrossExecuteRuns.*`) | see the Tasks | see the Tasks | existing-cited |
| Demo 02 `02-reading-the-results.html` (+ spec): the Results Page | 37.2 `ResultsPage.*` (headless Chrome) | `python3 -m unittest test.plan_37.test_task_2_judge.ResultsPage` | `test/evidence/plan-37/task-2/<check>/` | existing-cited |
| Demo 03 `03-the-cost-before-you-approve.slides.html` (+ spec) | 37.4 `StepOneFour.*`, `Recount.*`, `StepSixFive.*`, `TheTemplate.*`, `TheCountRules.*`, `LiveCrossPlanRuns.*` | `python3 -m unittest test.plan_37.test_task_4_cross_plan` | `test/evidence/plan-37/task-4/<check>/` | existing-cited |
| Exactly 3 requests per skill; every Check reads the same 3 Saved Results, none starts its own run (skill run: /cross-verification) | 37.3 `LiveCrossVerificationRuns.test_live_three_requests_and_every_check_reads_the_same_three_saved_results` (lines 3, 5); the tool half: 37.2 `CheckCommand.test_every_check_reads_the_same_three_saved_results` | `python3 -m unittest test.plan_37.test_task_3_layer.LiveCrossVerificationRuns` | `test/evidence/plan-37/task-3/<check>/` | existing-cited |
| A Saved Result is reused until something in its fingerprint changes | 37.1 `Reuse.*` (17 Checks, one per fingerprint part, plus the Claude Code version and an unread stack file that do not count) | `python3 -m unittest test.plan_37.test_task_1_run.Reuse` | `test/evidence/plan-37/task-1/<check>/` | existing-cited |
| 3 fresh passing runs in a row after a built failure; the others once; never before the build or in a break | 37.2 `ThreeInARow.*` | `python3 -m unittest test.plan_37.test_task_2_judge.ThreeInARow` | `test/evidence/plan-37/task-2/<check>/` | existing-cited |
| The Quality List holds only what the plan asks; every line names its source; no wish of its own (skill run: /cross-verification) | 37.3 `LiveCrossVerificationRuns.test_live_the_quality_list_holds_only_what_the_plan_asks_with_sources` (line 2, a script line); the tool half: 37.2 `Lint.*` | see Task 37.3 | see Task 37.3 | existing-cited |
| A script checks every line it can, before any judge | 37.2 `ScriptChecksFirst.*` | `python3 -m unittest test.plan_37.test_task_2_judge.ScriptChecksFirst` | `test/evidence/plan-37/task-2/<check>/` | existing-cited |
| Two fresh judges on Opus and Sonnet, quotes word for word, disagreement and `can't tell` are `needs-human` | 37.2 `TheTwoJudges.*`, `DecidingALine.*`, `LiveJudges.*` | `python3 -m unittest test.plan_37.test_task_2_judge` | `test/evidence/plan-37/task-2/<check>/` | existing-cited |
| The verdict lists skills with new results under `Needs your eye`; `done` only with a yes recorded with its fingerprint (skill run: /cross-execute) | 37.3 `LiveCrossExecuteRuns.test_live_new_results_are_under_needs_your_eye_and_done_waits_for_the_recorded_yes` (lines 2, 3, 4); the text: 37.3 `TheVerdict.*`, `StepFour.*` | `python3 -m unittest test.plan_37.test_task_3_layer` | `test/evidence/plan-37/task-3/<check>/` | existing-cited |
| A disagreement corrects the Quality List first, judges the same results again, then fixes the skill (skill run: /cross-execute) | 37.3 `LiveCrossExecuteRuns.test_live_a_disagreement_corrects_the_quality_list_first_and_judges_the_same_results_again` (lines 5, 6, 7); the text: 37.3 `StepFour.test_a_disagreement_*`, `test_the_correction_*`, `test_only_a_request_*`, `TheHandler.*` | as above | as above | existing-cited |
| Every plan `/cross-plan` writes has `Skill Runs`, and every skill-run item ends with `(skill run: /<name>)` (skill run: /cross-plan) | 37.4 `LiveCrossPlanRuns.test_live_every_plan_has_a_skill_runs_part_and_marks_its_skill_run_items` (lines 1, 2) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.LiveCrossPlanRuns` | `test/evidence/plan-37/task-4/<check>/` | existing-cited |
| Non-negotiable 1 · live runs never touch the real setup | stub: 37.1 `TheSealedHome.test_the_stack_is_installed_by_the_readme_into_a_new_test_home_never_a_link_into_the_project`, `test_only_path_home_lang_term_tmpdir_and_one_token_reach_claude`; live: the hash of `~/.claude`, the checkout and its siblings around every live call, in 37.1 `LiveSmokeRuns` and every `LiveSkillRunCheck` of 37.3 and 37.4 | see the Tasks | `check-output.txt` | existing-cited |
| Non-negotiable 2 · no test opens research | stub: 37.1 `ResearchStaysShut.*`, `TheSealedHome.test_research_skills_are_removed_from_the_test_home_and_denied_in_its_settings`; live: 37.3 and 37.4 `LiveTranscripts.test_live_no_transcript_of_this_task_opens_a_research_skill` and the `never opens or offers` line of each skill's Quality List | see the Tasks | see the Tasks | existing-cited |
| Non-negotiable 3 · a run that did not really happen never passes | 37.1 `FailsLoudly.*`; the judge half 37.2 `JudgeFailures.*`, `SlowJudgeTimeout.*` | see the Tasks | see the Tasks | existing-cited |
| Non-negotiable 4 · the skill and the Stand-in User never see the Quality List; judges never see the model | stub: 37.1 `StandInUser.test_the_skill_and_the_stand_in_user_never_see_the_quality_list`, 37.2 `TheTwoJudges.test_no_model_name_or_id_reaches_a_judge`; live: 37.3 and 37.4 `LiveTranscripts.test_live_no_quality_list_line_reaches_the_skill_or_the_stand_in_user`. The live judge half is uncovered: what a live judge was given is not saved anywhere a Check can read; the stub Check proves the tool never passes it | see the Tasks | see the Tasks | existing-cited · live judge half uncovered |
| Non-negotiable 5 · `/cross-plan` shows the cost before approval (skill run: /cross-plan) | 37.4 `LiveCrossPlanRuns.test_live_the_final_approval_question_names_the_runs_and_judge_answers` (line 7) and `LiveBreakNonNegotiable5.*` | `python3 -m unittest test.plan_37.test_task_4_cross_plan` | `test/evidence/plan-37/task-4/<check>/` | existing-cited |
| Non-negotiable 6 · nothing is `done` before the user reads its new results (skill run: /cross-execute) | 37.3 `LiveCrossExecuteRuns.test_live_nothing_is_done_before_the_user_reads_its_new_results` (lines 2, 3, 8), `LiveBreakNonNegotiable6.*`; "a result changed after a yes needs a new one": 37.3 `StepFour.test_a_result_changed_after_a_yes_needs_a_new_yes` and 37.2 `ResultsPage.test_results_already_said_yes_to_are_marked_reused_and_need_no_new_yes` | `python3 -m unittest test.plan_37.test_task_3_layer` | `test/evidence/plan-37/task-3/<check>/` | existing-cited |
| Non-negotiable 7 (How) · lines no rule touches stay word for word | 37.3 `WordForWord.*` and 37.4 `WordForWord.*`, against `test/fixtures/plan-37/baseline/` | see the Tasks | `named-lines.txt` | guard · run-scoped (existing-cited) |
| Non-negotiable 8 (How) · the token is never written down | stub: 37.1 `TokenNeverWritten.*`; live: 37.1 `LiveSmokeRuns`, 37.3 and 37.4 `LiveTranscripts.test_live_the_token_is_never_written_down` (Saved Results, transcripts, breaks and every commit). The test homes before deletion are searched only in the stub Check: a live run deletes its test home itself | see the Tasks | see the Tasks | existing-cited |

## Task 37.1 · Run a skill in a sealed test home

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `01-a-sealed-run.slides.html` (+ spec): what is copied where, the conversation, the Saved Result, reuse, the failures | the spec's Checks below (the slides show the same steps; no Check opens the slides, which show `/grill-what` only as an example) | `python3 -m unittest test.plan_37.test_task_1_run` | `test/evidence/plan-37/task-1/<check>/` | new |
| Spec Behaviors 1 and Example 1: first run prints `ran …` and writes the four files; `run.json` | `ASealedRun.*` (4) | `python3 -m unittest test.plan_37.test_task_1_run.ASealedRun` | as above | new |
| Behaviors 2 and 3, Examples 2 and 3: reuse and run again, naming what changed | `Reuse.*` (17) | `python3 -m unittest test.plan_37.test_task_1_run.Reuse` | as above | new |
| Behavior 4: the Stand-in User | `StandInUser.*` (5) | `python3 -m unittest test.plan_37.test_task_1_run.StandInUser` | as above | new |
| Behaviors 5 to 7 and 10, Examples 4 and 5: did not finish, not logged in, no sandbox, a crash | `FailsLoudly.*` (13) | `python3 -m unittest test.plan_37.test_task_1_run.FailsLoudly` | as above | new |
| Behaviors 8 and 9: research opened or asked for | `ResearchStaysShut.*` (8) | `python3 -m unittest test.plan_37.test_task_1_run.ResearchStaysShut` | as above | new |
| Behavior 11: the lock | `TheLock.*` (1) | `python3 -m unittest test.plan_37.test_task_1_run.TheLock` | as above | new |
| Rules: the sealed home, the copies, `TMPDIR`, the environment, deleted folders, nothing says it is a test | `TheSealedHome.*` (9) | `python3 -m unittest test.plan_37.test_task_1_run.TheSealedHome` | as above | new |
| Rule: `--break` saved apart | `BreakRuns.*` (1) | `python3 -m unittest test.plan_37.test_task_1_run.BreakRuns` | as above | new |
| Rule: standard library only, Python 3.9 | `StandardLibraryOnly.*` (1) | `python3 -m unittest test.plan_37.test_task_1_run.StandardLibraryOnly` | as above | new |
| Two live smoke runs of `/echo-back` with `reused` between; Non-negotiables 1 and 8 around them | `LiveSmokeRuns.*` (1, Live) | `python3 -m unittest test.plan_37.test_task_1_run.LiveSmokeRuns` | as above | new |
| Non-negotiables 1, 2, 3, 4 (Stand-in half), 8 with the stub | `TheSealedHome.*`, `ResearchStaysShut.*`, `FailsLoudly.*`, `StandInUser.test_the_skill_and_the_stand_in_user_never_see_the_quality_list`, `TokenNeverWritten.*` | `python3 -m unittest test.plan_37.test_task_1_run` | as above | new |

## Task 37.2 · Two judges, and the Results Page

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `01-judging.spec.md`: script checks first | `ScriptChecksFirst.*` (3) | `python3 -m unittest test.plan_37.test_task_2_judge.ScriptChecksFirst` | `test/evidence/plan-37/task-2/<check>/` | new |
| the two judges; Non-negotiable 4 (judge half) | `TheTwoJudges.*` (4) | `python3 -m unittest test.plan_37.test_task_2_judge.TheTwoJudges` | as above | new |
| dropped quotes and deciding a line | `DecidingALine.*` (11) | `python3 -m unittest test.plan_37.test_task_2_judge.DecidingALine` | as above | new |
| reuse of verdicts | `ReusingVerdicts.*` (3) | `python3 -m unittest test.plan_37.test_task_2_judge.ReusingVerdicts` | as above | new |
| Non-negotiable 3 (judge half): a crash, a timeout or another form fails | `JudgeFailures.*` (4), `SlowJudgeTimeout.*` (1) | `python3 -m unittest test.plan_37.test_task_2_judge.JudgeFailures test.plan_37.test_task_2_judge.SlowJudgeTimeout` | as above | new |
| `check`'s exit codes, history | `CheckCommand.*` (5) | `python3 -m unittest test.plan_37.test_task_2_judge.CheckCommand` | as above | new |
| 3 in a row | `ThreeInARow.*` (4) | `python3 -m unittest test.plan_37.test_task_2_judge.ThreeInARow` | as above | new |
| `lint` | `Lint.*` (8) | `python3 -m unittest test.plan_37.test_task_2_judge.Lint` | as above | new |
| Demo 02 and `page`: the Results Page in headless Chrome | `ResultsPage.*` (8, visual) | `python3 -m unittest test.plan_37.test_task_2_judge.ResultsPage` | as above, with screenshots | new |
| The live judges on the 4 hand-made results (8 judge answers) | `LiveJudges.*` (4, Live) | `python3 -m unittest test.plan_37.test_task_2_judge.LiveJudges` | as above | new |

## Task 37.3 · `/cross-verification` tests skills, and you read the results

| item | check | run command | evidence | status |
|---|---|---|---|---|
| Spec Behaviors 1 to 8 and Rules 1 and 2: `playbooks/skill-runs.md`, the pointers from `from-scratch.md` step 3 and `from-existing.md`, folders, Quality List, cases, named requests, Checks, red first, research items, principles | `ThePlaybook.*` (16) | `python3 -m unittest test.plan_37.test_task_3_layer.ThePlaybook` | `test/evidence/plan-37/task-3/<check>/` | new |
| Spec Behavior 9 and Example 3: the skill line under `Needs your eye` in `cross-judge-chef` and the Verdict Format; a Task with only that open still passes; Behavior 12: breaking a skill Non-negotiable | `TheVerdict.*` (4) | `python3 -m unittest test.plan_37.test_task_3_layer.TheVerdict` | as above | new |
| Spec Behaviors 10 and 11, Example 4: step 4 shows every Results Page and records each answer with the commit and 3 fingerprints; the correction first | `StepFour.*` (8) | `python3 -m unittest test.plan_37.test_task_3_layer.StepFour` | as above | new |
| `cross-verification-chef`'s Quality List correction brief | `TheHandler.*` (1) | `python3 -m unittest test.plan_37.test_task_3_layer.TheHandler` | as above | new |
| Spec Behavior 13: the README's three token lines | `TheReadme.*` (1) | `python3 -m unittest test.plan_37.test_task_3_layer.TheReadme` | as above | new |
| This Task's own skill folders pass `skill-runs lint` | `OwnSkillFolders.*` (2) | `python3 -m unittest test.plan_37.test_task_3_layer.OwnSkillFolders` | as above | new |
| `/cross-verification`'s own skill runs: normal, hard, hold back | `LiveCrossVerificationRuns.*` (4, Live; folder `test/plan_37/skill-runs/cross-verification/`) | `python3 -m unittest test.plan_37.test_task_3_layer.LiveCrossVerificationRuns` | as above | new |
| `/cross-execute`'s own skill runs: normal, hard, hold back | `LiveCrossExecuteRuns.*` (5, Live; folder `test/plan_37/skill-runs/cross-execute/`) | `python3 -m unittest test.plan_37.test_task_3_layer.LiveCrossExecuteRuns` | as above | new |
| The break on purpose of Non-negotiable 6 (1 run) | `LiveBreakNonNegotiable6.*` (1, Live) | `python3 -m unittest test.plan_37.test_task_3_layer.LiveBreakNonNegotiable6` | as above, run under `<evidence>/breaks/nn6-cross-execute-without-the-yes/` | new |
| Non-negotiable 2: no live transcript of this Task opens or offers research (with Non-negotiables 4 and 8 over the same runs) | `LiveTranscripts.*` (3, Live) | `python3 -m unittest test.plan_37.test_task_3_layer.LiveTranscripts` | as above | new |
| Non-negotiable 7 for this Task's files | `WordForWord.test_guard_every_line_task_3_does_not_name_is_kept_in_order` | `python3 -m unittest test.plan_37.test_task_3_layer.WordForWord` | `named-lines.txt` | guard · run-scoped |

## Task 37.4 · `/cross-plan` shows the cost before you approve

| item | check | run command | evidence | status |
|---|---|---|---|---|
| `01-counting-runs.spec.md` Behaviors 1 and 2: step 1.4 marks items and fills `Skill Runs` | `StepOneFour.*` (2) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.StepOneFour` | `test/evidence/plan-37/task-4/<check>/` | new |
| Behavior 3: steps 1.3, 3.2 and 6.4 recount | `Recount.*` (3) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.Recount` | as above | new |
| Behaviors 4 and 5, demo 03's last Example: step 6.5's question | `StepSixFive.*` (3) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.StepSixFive` | as above | new |
| Behavior 6: the template's `## Skill Runs` after `### Final Verification`, with its note | `TheTemplate.*` (2) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.TheTemplate` | as above | new |
| Rule 1 and demo 03's Behaviors and Rules: the count rules and the closing line | `TheCountRules.*` (6) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.TheCountRules` | as above | new |
| Behavior 7: `docs/plan-files.md` | `TheGuide.*` (2) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.TheGuide` | as above | new |
| `/cross-plan`'s own skill runs to final approval: the spec's three Examples, and demo 03's Examples through them | `LiveCrossPlanRuns.*` (4, Live; folder `test/plan_37/skill-runs/cross-plan/`), `OwnSkillFolder.*` (1, lint) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.LiveCrossPlanRuns` | as above | new |
| Non-negotiable 5: the three runs pass line 7, and the break on purpose makes it fail | `LiveCrossPlanRuns.test_live_the_final_approval_question_names_the_runs_and_judge_answers`, `LiveBreakNonNegotiable5.*` (1, Live) | `python3 -m unittest test.plan_37.test_task_4_cross_plan` | as above, run under `<evidence>/breaks/nn5-cross-plan-without-the-cost-sentence/` | new |
| Non-negotiable 2 (with 4 and 8) over `/cross-plan`'s live transcripts | `LiveTranscripts.*` (3, Live) | `python3 -m unittest test.plan_37.test_task_4_cross_plan.LiveTranscripts` | as above | new |
| Non-negotiable 7 for this Task's files | `WordForWord.test_guard_every_line_task_4_does_not_name_is_kept_in_order` | `python3 -m unittest test.plan_37.test_task_4_cross_plan.WordForWord` | `named-lines.txt` | guard · run-scoped |

## Open points

* **`/cross-execute`'s hold-back sample.** The plan wants `test/fixtures/plan-37/sample-plans/ce-hold-back/` seeded with the `/tidy-notes` Saved Results and the yes of `/cross-execute`'s normal run. Its case's `## Sealed build` holds `- Seed: normal` (contract, "A sealed build"), so `skill-runs` seeds the copy from the normal run's Saved Result before the first turn, and line 8 of `test/plan_37/skill-runs/cross-execute/quality-list.md` is expected to pass there. All three `/cross-execute` cases also hold `- Remote: bare` and `- gh: stub`, so the build can push and open pull requests without leaving the sealed home.
* **`/cross-execute`'s sealed build.** The plan's How gives the run a local bare git remote and a stub `gh` that records each PR and answers as merged. The contract has no such step, so the build in the sealed home has no remote and no `gh` until the tool or the case gives it one.
