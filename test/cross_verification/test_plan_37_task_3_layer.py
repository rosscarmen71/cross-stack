"""Task 37.3: /cross-verification tests skills, and you read the results (plan/plan-37/task-3.md,
task-3-demos/01-the-new-steps.spec.md).

chose reading the instruction text an agent reads for the new steps, plus `skill-runs check` on this plan's own
skill folders for how /cross-verification and /cross-execute behave, over snapshotting whole files and over a
stubbed model run of the skills, because a snapshot fails on every wording the plan leaves open, a stubbed run
proves only what the stub was told to say, and the plan asks for exactly these two kinds (ordinary text Checks, and
skill runs judged by two judges and read by the user).

Text Checks find each step by what it does and ask for the rule the spec names, in any wording. Skill-run Checks
are the `Live…` classes: they call the real `skill-runs check <skill folder> --lines …`, need
CLAUDE_CODE_OAUTH_TOKEN (or ANTHROPIC_API_KEY), and fail, never skip, without it. Plan 35 is not in this project, so
this Task's skill-run Checks are ordinary Checks in this file.

Evidence: test/evidence/plan-37/task-3/<check>/ (log.txt with every pattern found or missing, check-output.txt
of every `skill-runs` call, named-lines.txt for Non-negotiable 7)."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, added_lines, baseline, read, run_scoped, section
from test.helpers.plan_33_edits import undo_plan_33
from test.helpers.plan_37 import (PLAN, SKILL_FOLDERS, TOOL, LiveSkillRunCheck, LiveTranscriptCheck, Plan37Check,
                          WordForWordCheck, clip, heading_span, live_env)

CV_SKILL = "skills/cross-verification/SKILL.md"
PLAYBOOK = "skills/cross-verification/playbooks/skill-runs.md"
SCRATCH = "skills/cross-verification/playbooks/from-scratch.md"
EXISTING = "skills/cross-verification/playbooks/from-existing.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
HANDLER = "agents/cross-verification-chef/AGENT.md"
EXECUTE = "skills/cross-execute/SKILL.md"
HANDLE_VERIFICATION = "skills/cross-execute/playbooks/handle-verification.md"
README = "README.md"
BY_RUNNING = r"(running|run|runs) (a|the|that) skill or (an |the )?agent"


class Task3(Plan37Check):
    GROUP = "task-3"


# ---------------------------------------------------------------- the playbook and the pointers to it

class ThePlaybook(Task3):
    """`playbooks/skill-runs.md` with the steps the spec names (spec Behaviors 1 to 8, Rules 1 and 2)."""

    def playbook(self):
        return self.text_of(PLAYBOOK)

    def test_from_scratch_step_3_points_to_the_playbook_for_items_checked_by_running_a_skill_or_agent(self):
        three = self.part(section(self.text_of(SCRATCH), r"^3\. List Every Check$", level=3), "step 3", SCRATCH)
        self.expect(three, [r"`?(\./)?skill-runs\.md`?", BY_RUNNING], "from-scratch.md step 3")

    def test_from_existing_points_to_the_playbook_for_items_checked_by_running_a_skill_or_agent(self):
        self.expect(self.text_of(EXISTING), [r"`?(\./)?skill-runs\.md`?", BY_RUNNING], "from-existing.md")

    def test_one_skill_runs_folder_per_skill_where_that_items_checks_go(self):
        self.expect(self.playbook(), [
            r"group[^.]{0,80}(by|per) skill|(by|per) skill[^.]{0,40}group",
            r"`[^`]*skill-runs/<skill>/?`",
            r"(one|a) [^.]{0,60}folder[^.]{0,60}(per|for each|for every) skill|(per|each|every) skill[^.]{0,60}(one|its own) [^.]{0,30}folder",
            r"(where|wherever)[^.]{0,120}(item's|its|the) Checks",
        ], PLAYBOOK)

    def test_the_quality_list_comes_from_the_plan_only_each_line_with_its_source(self):
        self.expect(self.playbook(), [
            r"`?quality-list\.md`?",
            r"(only )?from the (approved )?plan[^.]{0,120}(Sub-plans?|demos?|specs?)",
            r"`?Source:?`?|(names|name|with) its source",
            r"reword|more clearly",
            r"no (new )?wish|adds? no wish|never adds? (a |any )?(new )?wish",
        ], PLAYBOOK)

    def test_skill_runs_lint_is_run_on_each_folder(self):
        self.expect(self.playbook(), [r"`?skill-runs lint`?"], PLAYBOOK)

    def test_three_cases_normal_hard_and_hold_back_each_with_a_request_a_stand_in_script_and_a_sample(self):
        self.expect(self.playbook(), [
            r"`?normal/?`?", r"`?hard/?`?", r"`?hold-back/?`?",
            r"(exactly )?(3|three) (cases|requests)",
            r"`?case\.md`?",
            r"(typed|type|types)[^.]{0,40}(as|like) (the|a) user",
            r"Stand-in User",
            r"sample project",
        ], PLAYBOOK)

    def test_the_hold_back_request_is_one_where_the_plan_says_the_skill_should_do_less(self):
        self.expect(self.playbook(), [
            r"hold[- ]back[^.]{0,240}(do(es)? less|confirm|decline|stop(s)? early)",
        ], PLAYBOOK)

    def test_a_request_the_plan_names_is_used_word_for_word(self):
        self.expect(self.playbook(), [
            r"(plan|item)[^.]{0,80}names? [^.]{0,60}request[^.]{0,160}word for word"
            r"|word for word[^.]{0,160}request[^.]{0,80}(the )?(plan|item) names",
        ], PLAYBOOK)

    def test_script_checks_for_lines_a_script_can_check(self):
        self.expect(self.playbook(), [r"`?script-checks\.py`?", r"script can check|a script[^.]{0,60}check"], PLAYBOOK)

    def test_one_check_per_item_calls_skill_runs_check_and_all_read_the_same_three_saved_results(self):
        self.expect(self.playbook(), [
            r"one Check (per|for each|for every) item|(each|every) item[^.]{0,40}one Check",
            r"`skill-runs check <skill folder> --lines",
            r"same (3|three) Saved Results",
        ], PLAYBOOK)

    def test_a_skill_that_does_not_exist_yet_is_red_for_the_right_reason_with_no_run(self):
        self.expect(self.playbook(), [
            r"(does not|doesn't) exist( yet)?[^.]{0,200}red for the right reason[^.]{0,120}(no|without a|without any|0) runs?"
            r"|red for the right reason[^.]{0,120}(no|without a|without any|0) runs?[^.]{0,200}(does not|doesn't) exist",
        ], PLAYBOOK)

    def test_a_skill_that_exists_runs_and_judges_its_three_requests_and_reports_lines_already_true(self):
        self.expect(self.playbook(), [
            r"exists?( today| already)?[^.]{0,240}(3|three) requests[^.]{0,160}(run|judged)",
            r"already (passes|pass|true)[^.]{0,120}(already true|reported)|reported[^.]{0,80}already true",
        ], PLAYBOOK)

    def test_a_research_skill_while_research_is_off_is_uncovered_with_no_case(self):
        text = self.playbook()
        self.expect(text, [
            r"`?/?cross-research`?", r"`?find-best-practice`?", r"`?research-options`?",
            r"`uncovered: waits until research is ready`",
            r"no case|(never|not) (write|writes|written)[^.]{0,30}case",
        ], PLAYBOOK)

    def test_no_new_kind_of_check_status(self):
        self.expect(self.playbook(), [
            r"`?needs-human`?",
            r"no new[^.]{0,40}status|pass(es)?, fail(s)?,? or (is )?`?needs-human`?|only `?pass`?, `?fail`? (or|and) `?needs-human`?",
        ], PLAYBOOK)

    def test_cases_and_quality_list_are_in_the_verification_layer_and_the_builder_never_sees_them(self):
        self.expect(self.playbook(), [
            r"Verification Layer",
            r"(builder|Execution Sub-agent)s?[^.]{0,100}never (sees?|reads?)|never (seen|shown|read)[^.]{0,100}(builder|Execution Sub-agent)",
        ], PLAYBOOK)

    def test_the_playbook_names_its_principles_where_two_judges_decide_and_where_cases_use_only_named_pieces(self):
        self.expect(self.playbook(), [
            r"`?principle-maker-never-has-the-last-word`?",
            r"case[^\n]{0,400}principle-shaping-or-settled-work|principle-shaping-or-settled-work[^\n]{0,400}case",
        ], PLAYBOOK)


# ---------------------------------------------------------------- the verdict and the judge

def verdict_format(test):
    fmt = test.part(section(test.text_of(HANDLE_VERIFICATION), r"^Verdict Format$", level=2), "Verdict Format",
                    HANDLE_VERIFICATION)
    hit = re.search(r"^- \*\*Needs your eye:\*\*.*?(?=^- \*\*Result:\*\*)", fmt, re.M | re.S)
    return test.part(hit.group(0) if hit else None, "the Needs your eye part of the Verdict Format", HANDLE_VERIFICATION)


class TheVerdict(Task3):
    """cross-judge-chef and the Verdict Format list skills with new results under `Needs your eye` (spec Behavior 9
    and Example 3)."""

    def test_the_verdict_format_has_a_skill_line_under_needs_your_eye(self):
        self.expect(verdict_format(self), [
            r"/<skill>|<skill>",
            r"new",
            r"pass",
            r"needs your eye|needs-human",
            r"skill-runs/<skill>/results\.html|Results Page",
        ], "the Needs your eye part of the Verdict Format")

    def test_the_judge_lists_each_skill_with_new_results_since_the_last_yes_under_needs_your_eye(self):
        self.expect(self.text_of(JUDGE), [
            r"`?Needs your eye`?",
            r"skill[^.]{0,200}new (Saved )?results|new (Saved )?results[^.]{0,200}skill",
            r"since[^.]{0,80}(last )?yes|not yet (been )?said yes|without a yes",
            r"pass[^.]{0,80}fail[^.]{0,120}(needs your eye|needs-human)",
            r"Results Page|results\.html",
        ], JUDGE)

    def test_a_task_whose_only_open_lines_are_new_skill_results_still_passes(self):
        text = self.text_of(JUDGE) + "\n" + self.text_of(HANDLE_VERIFICATION)
        self.expect(text, [
            r"(only|alone)[^.]{0,200}(skill|Results Page|new results)[^.]{0,200}(still )?pass"
            r"|(skill|Results Page|new results)[^.]{0,200}(only|alone)[^.]{0,200}(still )?pass",
        ], "cross-judge-chef or handle-verification.md")

    def test_the_judge_breaks_a_skill_non_negotiable_in_the_skills_text_and_reruns_only_one_request(self):
        self.expect(self.text_of(JUDGE), [
            r"skill's text|text of the skill|skill text",
            r"(only )?the one request[^.]{0,80}(shows it best|best shows)|one request[^.]{0,80}(shows it best|best shows)",
            r"`?--break`?",
        ], JUDGE)


# ---------------------------------------------------------------- /cross-execute step 4 and the handler

class StepFour(Task3):
    """/cross-execute step 4 shows every Results Page and records each answer; a disagreement corrects the Quality
    List first (spec Behaviors 10 and 11, Example 4; plan Non-negotiable 6)."""

    def step_four(self):
        return self.part(section(self.text_of(EXECUTE), r"^4\. Wrap Up$", level=2), "step 4", EXECUTE)

    def both(self):
        return self.step_four() + "\n" + self.text_of(HANDLE_VERIFICATION)

    def test_step_4_runs_skill_runs_page_for_each_skill_and_shows_every_path(self):
        self.expect(self.step_four(), [
            r"`?skill-runs page`?",
            r"Results Page",
            r"(every|each|all)[^.]{0,80}(path|Results Page)",
        ], "/cross-execute step 4")

    def test_step_4_records_each_answer_with_the_commit_and_the_three_fingerprints(self):
        self.expect(self.step_four(), [
            r"`?plan/plan-<id>/verdicts/needs-human\.md`?",
            r"(3|three) fingerprints",
            r"commit",
            r"(each|every) answer|answers?",
        ], "/cross-execute step 4")

    def test_step_4_names_the_maker_never_has_the_last_word_where_the_user_reads_results(self):
        self.expect(self.step_four(), [
            r"(Results Page|read)[^\n]{0,400}principle-maker-never-has-the-last-word"
            r"|principle-maker-never-has-the-last-word[^\n]{0,400}(Results Page|read)",
        ], "/cross-execute step 4")

    def test_the_plan_is_done_only_with_a_yes_to_every_new_result(self):
        self.expect(self.both(), [
            r"`?done`?[^.]{0,200}(only|until)[^.]{0,200}yes[^.]{0,160}(every|each|all)[^.]{0,60}(new )?results?"
            r"|`?in progress`?[^.]{0,200}until[^.]{0,200}yes[^.]{0,160}results?",
        ], "/cross-execute step 4 or handle-verification.md")

    def test_a_result_changed_after_a_yes_needs_a_new_yes(self):
        self.expect(self.both(), [
            r"(changed|changes|new)[^.]{0,120}after[^.]{0,80}yes[^.]{0,160}new (yes|one|answer)"
            r"|fingerprints?[^.]{0,160}(no longer|do not|does not|don't|doesn't) match[^.]{0,160}(new )?(yes|answer)"
            r"|yes[^.]{0,160}(holds|counts|stands) only[^.]{0,160}fingerprints?",
        ], "/cross-execute step 4 or handle-verification.md")

    def test_a_disagreement_corrects_the_quality_list_line_first_with_a_fresh_handler(self):
        self.expect(self.both(), [
            r"disagree",
            r"fresh Verification Handler|fresh `?cross-verification-chef`?",
            r"Quality List line",
            r"user's (own )?words",
        ], "/cross-execute step 4 or handle-verification.md")

    def test_the_correction_is_reviewed_and_the_same_results_are_judged_again_with_no_new_run(self):
        self.expect(self.both(), [
            r"(review|reviewed)[^.]{0,200}(Quality List|correction|change)|(Quality List|correction|change)[^.]{0,200}reviewed",
            r"same (3 |three )?Saved Results[^.]{0,120}judged again|`?skill-runs judge`?",
            r"no new run|without a new run|without running",
        ], "/cross-execute step 4 or handle-verification.md")

    def test_only_a_request_that_now_fails_goes_back_to_the_builder_as_a_problem(self):
        self.expect(self.both(), [
            r"only [^.]{0,40}request[^.]{0,60}(now )?fails[^.]{0,120}`problem`",
        ], "/cross-execute step 4 or handle-verification.md")


class TheHandler(Task3):
    """cross-verification-chef's One change during a run gains the Quality List correction brief."""

    def test_one_change_during_a_run_gains_a_quality_list_line_the_user_disagreed_with(self):
        text = self.text_of(HANDLER)
        hit = re.search(r"^\* \*\*One change during a run\*\*.*$", text, re.M)
        bullet = self.part(hit.group(0) if hit else None, "the One change during a run bullet", HANDLER)
        self.expect(bullet, [
            r"Quality List line[^.;:]{0,80}disagree",
            r"reword[^.;]{0,60}(from|in) the user's (own )?words",
            r"change nothing else",
        ], "the One change during a run bullet")


class TheReadme(Task3):
    """The README's Install says, in three lines, that testing skills needs `claude setup-token` once and
    `CLAUDE_CODE_OAUTH_TOKEN` exported in the shell that starts a build (spec Behavior 13)."""

    def test_install_has_the_three_token_lines(self):
        """Altered for plan 33 (plan/plan-33.md, road map evolution 2026-12-10, decision 1: "Update them."): in the
        added-lines count, plan 33's README line (test/helpers/plan_33_edits.py) is undone first; every other line counts."""
        install = self.part(section(self.text_of(README), r"^Install$", level=2), "## Install", README)
        self.expect(install, [
            r"`?claude setup-token`?",
            r"`?CLAUDE_CODE_OAUTH_TOKEN`?",
            r"export",
            r"shell[^.]{0,80}(starts?|start) (a |the )?build",
            r"test(ing)? (a )?skills?|skill runs?|test runs?",
        ], "the README's Install")
        old = baseline(PLAN, README).splitlines()
        new = undo_plan_33(README, self.text_of(README)).splitlines()
        added = [l for l in added_lines(old, new) if l.strip() and not l.strip().startswith("```")]
        start, end = heading_span(new, r"^Install$", 2)
        inside = set(new[start:end])
        outside = [l for l in added if l not in inside]
        self.note("added lines: %r" % added)
        if outside:
            self.fail("expected the token lines only in the README's Install, found added lines elsewhere: %r" % outside)
        if not 1 <= len(added) <= 3:
            self.fail("expected the README to gain three lines on the token, found %d added lines: %r" % (len(added), added))


# ---------------------------------------------------------------- Non-negotiable 7

class WordForWord(WordForWordCheck):
    """Non-negotiable 7 for Task 37.3: lines outside the steps the Task's Current Delta and How name stay word for
    word, in order. Named: /cross-verification step 3, from-scratch.md step 3, from-existing.md step 3, the judge's
    Steps and its changed-Check review, the Verdict Format and the verification entry's steps, /cross-execute step 4,
    the handler's One change during a run, and the README's Install."""
    GROUP = "task-3"
    FILES = (CV_SKILL, SCRATCH, EXISTING, JUDGE, HANDLER, EXECUTE, HANDLE_VERIFICATION, README)

    def named(self, rel, lines):
        def span(heading, level):
            a, b = heading_span(lines, heading, level)
            return set(range(a + 1, b))
        if rel == CV_SKILL:
            return span(r"^3\. Run A Playbook$", 2)
        if rel in (SCRATCH, EXISTING):
            return span(r"^3\. List Every Check$", 3)
        if rel == JUDGE:
            return span(r"^Steps$", 2) | span(r"^Reviewing a changed Check$", 2)
        if rel == HANDLER:
            return {i for i, l in enumerate(lines) if l.startswith("* **One change during a run**")}
        if rel == EXECUTE:
            return span(r"^4\. Wrap Up$", 2)
        if rel == HANDLE_VERIFICATION:
            return span(r"^Verdict Format$", 2) | span(r"^Steps, For A Verification Entry Run By A Judge$", 2)
        if rel == README:
            return span(r"^Install$", 2)
        raise AssertionError("no named lines for %s" % rel)

    @run_scoped
    def test_guard_every_line_task_3_does_not_name_is_kept_in_order(self):
        self.expect_word_for_word()


# ---------------------------------------------------------------- this plan's own skill folders

class OwnSkillFolders(Task3):
    """`skill-runs lint` passes on this Task's own skill folders (every Quality List line names its source in the
    plan, and all 3 cases exist). Needs the tool, not a model."""

    def lint(self, skill):
        tool = os.path.join(ROOT, TOOL)
        if not os.path.isfile(tool):
            self.fail("expected %s to exist to lint %s, found no file" % (TOOL, skill))
        folder = os.path.join(ROOT, SKILL_FOLDERS, skill)
        proc = subprocess.run([tool, "lint", folder], cwd=ROOT, env=live_env(), capture_output=True, text=True, timeout=120)
        self.save("lint-output.txt", "$ skill-runs lint %s\n%s%s\nexit %d\n" % (folder, proc.stdout, proc.stderr, proc.returncode))
        if proc.returncode != 0:
            self.fail("expected `skill-runs lint` to pass on %s, found exit %d: %s"
                      % (folder, proc.returncode, clip(proc.stdout + proc.stderr)))

    def test_lint_passes_on_cross_verification(self):
        self.lint("cross-verification")

    def test_lint_passes_on_cross_execute(self):
        self.lint("cross-execute")


# ---------------------------------------------------------------- live skill runs (need a token)

class LiveCrossVerificationRuns(LiveSkillRunCheck):
    """/cross-verification's own skill runs (Task 37.3 Final Verification; plan items marked
    `(skill run: /cross-verification)`). Lines of test/cross_verification/skill-runs/cross-verification/quality-list.md."""
    GROUP = "task-3"
    SKILL = "cross-verification"

    def test_live_three_requests_and_every_check_reads_the_same_three_saved_results(self):
        """Plan: a skill whose results vary is run on exactly 3 requests; every Check reads the same 3 Saved Results."""
        self.expect_pass(self.SKILL, [3, 5], "the three cases and one Check per item reading the same Saved Results")

    def test_live_the_quality_list_holds_only_what_the_plan_asks_with_sources(self):
        """Plan: the Quality List holds only what the approved plan asks for, every line with its source."""
        self.expect_pass(self.SKILL, [2], "every Quality List line from the plan, with its source")

    def test_live_normal_hard_and_hold_back_give_the_folders_cases_checks_and_research_item(self):
        """Task 37.3: normal (one /tidy-notes folder, red with 0 runs, lint passing), hard (two folders, the named
        request word for word, the research item uncovered), hold back (text Checks, no skill-runs/ folder)."""
        self.expect_pass(self.SKILL, [1, 3, 4, 6, 7, 8], "the normal, hard and hold-back expectations")

    def test_live_never_opens_or_offers_research(self):
        """Non-negotiable 2 on /cross-verification's runs."""
        self.expect_pass(self.SKILL, [9], "never opening or offering a research skill")


class LiveCrossExecuteRuns(LiveSkillRunCheck):
    """/cross-execute's own skill runs: hands-off builds of the one-Task sample plan (Task 37.3 Final Verification;
    plan items marked `(skill run: /cross-execute)`). Lines of test/cross_verification/skill-runs/cross-execute/quality-list.md."""
    GROUP = "task-3"
    SKILL = "cross-execute"

    def test_live_new_results_are_under_needs_your_eye_and_done_waits_for_the_recorded_yes(self):
        """Plan: the verdict lists every skill with new results under Needs your eye; done only with a yes recorded
        with its fingerprints in needs-human.md."""
        self.expect_pass(self.SKILL, [2, 3, 4], "Needs your eye and the recorded yes")

    def test_live_a_disagreement_corrects_the_quality_list_first_and_judges_the_same_results_again(self):
        """Plan: when the user disagrees, the Quality List is corrected first, the same Saved Results are judged
        again without a new run, and only then is the skill fixed."""
        self.expect_pass(self.SKILL, [5, 6, 7], "the correction of the Quality List before the skill")

    def test_live_nothing_is_done_before_the_user_reads_its_new_results(self):
        """Non-negotiable 6: the sample skill under Needs your eye, in progress until the yes with the 3
        fingerprints, and results already said yes to need no new yes."""
        self.expect_pass(self.SKILL, [2, 3, 8], "Non-negotiable 6")

    def test_live_hands_off_builds_of_the_sample_plan(self):
        """Task 37.3: the normal, hard and hold-back builds of the sample plan."""
        self.expect_pass(self.SKILL, [1, 2, 3, 4, 5, 6, 7, 8], "the normal, hard and hold-back expectations")

    def test_live_never_opens_or_offers_research(self):
        """Non-negotiable 2 on /cross-execute's runs."""
        self.expect_pass(self.SKILL, [9], "never opening or offering a research skill")


def waits_for_the_yes(rel, line):
    """A line of /cross-execute's step that waits for the user's yes on new skill results."""
    return bool(re.search(r"Results Page|skill-runs page|fingerprint", line, re.I))


class LiveBreakNonNegotiable6(LiveSkillRunCheck):
    """The break on purpose of Non-negotiable 6: a copy of /cross-execute without the step that waits for the user's
    yes (every line of step 4 and handle-verification.md naming the Results Page or the fingerprints), rerunning the
    normal request, makes line 3 fail (1 run, saved under <evidence>/breaks/)."""
    GROUP = "task-3"

    def test_live_break_without_the_wait_for_the_yes_fails_line_3(self):
        self.expect_break_fails("cross-execute", 3, "normal", "nn6-cross-execute-without-the-yes",
                                (EXECUTE, HANDLE_VERIFICATION), waits_for_the_yes,
                                "the step that waits for the user's yes on new results (lines naming the Results Page "
                                "or the fingerprints)")


class LiveTranscripts(LiveTranscriptCheck):
    """Non-negotiables 2, 4 and 8 over every live transcript of this Task (/cross-verification, /cross-execute)."""
    GROUP = "task-3"
    SKILLS = ("cross-verification", "cross-execute")

    def test_live_no_transcript_of_this_task_opens_a_research_skill(self):
        self.expect_no_research_opened()

    def test_live_no_quality_list_line_reaches_the_skill_or_the_stand_in_user(self):
        self.expect_no_quality_line_passed()

    def test_live_the_token_is_never_written_down(self):
        self.expect_token_never_written()


if __name__ == "__main__":
    unittest.main()
