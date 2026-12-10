"""Task 37.4: /cross-plan shows the cost before you approve (plan/plan-37/task-4.md,
task-4-demos/01-counting-runs.spec.md, demos/03-the-cost-before-you-approve.slides.html + .spec.md).

chose reading the instruction text /cross-plan follows for where the mark, the part and the approval sentence go,
plus `skill-runs check` on test/cross_verification/skill-runs/cross-plan/ for what /cross-plan really writes and asks, over
snapshotting the files and over a stubbed model run, because a snapshot fails on wording the plan leaves open and a
stubbed run proves only what the stub was told to say; the spec's Examples are the three requests of the skill runs.

Skill-run Checks are the `Live…` classes: they need CLAUDE_CODE_OAUTH_TOKEN (or ANTHROPIC_API_KEY) and fail, never
skip, without it. Plan 35 is not in this project, so they are ordinary Checks in this file.

Evidence: test/evidence/plan-37/task-4/<check>/."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, read, run_scoped, section
from test.helpers.plan_33_edits import undo_plan_33_restores
from test.helpers.plan_37 import (SKILL_FOLDERS, TOOL, LiveSkillRunCheck, LiveTranscriptCheck, Plan37Check, WordForWordCheck,
                          clip, heading_span, live_env, one_space)

PLAN_SKILL = "skills/cross-plan/SKILL.md"
TEMPLATE = "skills/cross-plan/templates/plan.md"
PLAN_FILES = "docs/plan-files.md"
CLOSING = ("Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build "
           "are reused and cost nothing.")


class Task4(Plan37Check):
    GROUP = "task-4"

    def step(self, heading):
        return self.part(section(self.text_of(PLAN_SKILL), heading, level=3), "step %s" % heading, PLAN_SKILL)

    def template_part(self):
        return self.part(section(self.text_of(TEMPLATE), r"^Skill Runs$", level=2), "## Skill Runs", TEMPLATE)


class StepOneFour(Task4):
    """Step 1.4 marks every item checked by running a skill and fills `Skill Runs` (spec Behaviors 1 and 2)."""

    def test_step_1_4_marks_items_checked_by_running_a_skill_or_agent(self):
        self.expect(self.step(r"^1\.4\. Build Out The Final Verification$"), [
            r"(only )?be checked by running a skill or (an )?agent",
            r"`\(skill run: /<name>\)`",
        ], "step 1.4")

    def test_step_1_4_fills_the_skill_runs_part_with_the_table_or_none(self):
        self.expect(self.step(r"^1\.4\. Build Out The Final Verification$"), [
            r"`?Skill Runs`?",
            r"table",
            r"`none`",
        ], "step 1.4")


class Recount(Task4):
    """Steps 1.3, 3.2 and 6.4 recount `Skill Runs` whenever the Final Verification changes (spec Behavior 3)."""

    def expect_recount(self, heading, name):
        self.expect(self.step(heading), [
            r"`?Skill Runs`?[^.]{0,160}(recount|count(ed)? again|update|in step)"
            r"|(recount|count again|update|keep)[^.]{0,160}`?Skill Runs`?",
        ], name)

    def test_step_1_3_recounts(self):
        self.expect_recount(r"^1\.3\. Revision Loop$", "step 1.3")

    def test_step_3_2_recounts(self):
        self.expect_recount(r"^3\.2\. Interrogate For Non-Negotiables$", "step 3.2")

    def test_step_6_4_recounts(self):
        self.expect_recount(r"^6\.4\. Apply Changes$", "step 6.4")


class StepSixFive(Task4):
    """Step 6.5's question names the totals when `Skill Runs` is not `none`, and is as today when it is (spec
    Behaviors 4 and 5; demo 03's last Example; plan Non-negotiable 5)."""

    def test_the_approval_question_names_runs_per_skill_judge_answers_the_5_extra_and_reading_every_result(self):
        self.expect(self.step(r"^6\.5\. Final Approval$"), [
            r"`?Skill Runs`?[^.]{0,120}not `?none`?|not `?none`?[^.]{0,120}`?Skill Runs`?",
            r"total[^.]{0,60}runs|skill runs",
            r"(per|of each|for each|of every) skill|runs? of /",
            r"judge answers",
            r"5 (extra )?runs?[^.]{0,80}(each|every|per) (failed )?request|(each|every|per) (failed )?request[^.]{0,80}5 (extra )?runs?",
            r"(read|reads)[^.]{0,80}(every|each|all) (of the )?results?[^.]{0,80}before the build is done",
        ], "step 6.5")

    def test_with_none_the_approval_question_is_as_today(self):
        self.expect(self.step(r"^6\.5\. Final Approval$"), [
            r"`none`[^.]{0,200}(as (today|before|usual|it is)|nothing about (skill )?runs|says nothing|no (word|mention))"
            r"|(as (today|before|usual)|says nothing about (skill )?runs)[^.]{0,200}`none`",
        ], "step 6.5")

    def test_the_approval_question_names_judge_answers_and_no_minutes_or_money(self):
        text = self.step(r"^6\.5\. Final Approval$")
        self.expect_not(text, [r"\bminutes?\b", r"\bmoney\b|\bcost in (dollars|euros)|\$\d"], "step 6.5")
        self.expect(text, [r"judge answers"], "step 6.5")


class TheTemplate(Task4):
    """The template has `## Skill Runs` right after `### Final Verification`, before `## Current Delta`, with a note
    saying how it is counted (spec Behavior 6; demo 03's Not shown in the demo)."""

    def test_skill_runs_sits_right_after_final_verification_before_current_delta(self):
        headings = [l.strip() for l in self.text_of(TEMPLATE).splitlines() if re.match(r"^#{1,6} ", l)]
        self.note("headings: %r" % headings)
        if "### Final Verification" not in headings:
            self.fail("expected `### Final Verification` in %s, found headings %r" % (TEMPLATE, headings))
        i = headings.index("### Final Verification")
        after = headings[i + 1:i + 3]
        if after != ["## Skill Runs", "## Current Delta"]:
            self.fail("expected `## Skill Runs` right after `### Final Verification` and before `## Current Delta`, "
                      "found %r" % after)

    def test_skill_runs_has_a_note_saying_how_it_is_counted(self):
        self.expect(self.template_part(), [
            r"^>\s?Note:[^\n]*(count|runs)",
            r"`?none`?",
        ], "the template's Skill Runs part", flags=re.I | re.S | re.M)


class TheCountRules(Task4):
    """Demo 03's Rules, written where /cross-plan reads them (step 1.4 and the template's note): 3 after, 3 before
    if the skill exists, 1 per Non-negotiable, twice as many judge answers, one count per skill, a text-only item is
    not a skill run, an agent counts as a skill, research skills 0, runs and judge answers only, and the closing
    line word for word."""

    def rules(self):
        return self.step(r"^1\.4\. Build Out The Final Verification$") + "\n" + self.template_part()

    def test_the_counts_per_skill(self):
        self.expect(self.rules(), [
            r"3 (runs )?after the build",
            r"3 (runs )?before (it|the build)[^.]{0,120}(exists|today)",
            r"1 (run )?(per|for each|for every) Non-negotiable",
            r"twice as many judge answers|judge answers[^.]{0,40}(twice|double)",
        ], "step 1.4 and the template's Skill Runs part")

    def test_several_items_share_one_count_per_skill(self):
        self.expect(self.rules(), [
            r"(counted|counts) once per (plan|skill)|share[^.]{0,40}(its )?(3|three) runs|once per plan",
        ], "step 1.4 and the template's Skill Runs part")

    def test_a_text_only_item_is_not_a_skill_run_and_an_agent_counts_as_a_skill(self):
        self.expect(self.rules(), [
            r"(only )?checks? (a|the) skill's text[^.]{0,160}not a skill run|not a skill run[^.]{0,160}text",
            r"agent[^.]{0,80}(counts|is counted) as (a )?skill|skill or (an )?agent",
        ], "step 1.4 and the template's Skill Runs part")

    def test_research_skills_count_0_and_wait_until_research_is_ready(self):
        self.expect(self.rules(), [
            r"`\(skill run: /<name>, waits until research is ready\)`",
            r"(0|zero|never counted|not counted|adds 0)",
            r"cross-research|research-options|find-best-practice",
        ], "step 1.4 and the template's Skill Runs part")

    def test_runs_and_judge_answers_only_never_minutes_or_money(self):
        self.expect(self.rules(), [
            r"runs and judge answers only|(no|never|not)[^.]{0,40}minutes or money",
        ], "step 1.4 and the template's Skill Runs part")

    def test_the_closing_line_word_for_word(self):
        text = one_space(self.rules())
        self.note("closing line wanted: %s" % CLOSING)
        if CLOSING not in text:
            self.fail("expected the line %r in step 1.4 or the template's Skill Runs part, found it missing" % CLOSING)


class TheGuide(Task4):
    """docs/plan-files.md lists and explains `Skill Runs`, and shows the skill line under `Needs your eye`."""

    def test_the_table_of_plan_parts_lists_skill_runs_and_a_paragraph_explains_it(self):
        part = self.part(section(self.text_of(PLAN_FILES), r"^Reading the plan file$", level=2),
                         "Reading the plan file", PLAN_FILES)
        self.expect(part, [
            r"^\| Skill Runs \|",
            r"^(?!\|)[^\n]*Skill Runs[^\n]*(runs?)[^\n]*judge answers",
        ], "Reading the plan file", flags=re.I | re.M)

    def test_reading_a_verdict_shows_the_skill_line_under_needs_your_eye(self):
        part = self.part(section(self.text_of(PLAN_FILES), r"^Reading a verdict$", level=2), "Reading a verdict",
                         PLAN_FILES)
        self.expect(part, [
            r"Needs your eye[\s\S]{0,600}(/[a-z][a-z-]+|skill)[^\n]{0,200}(new|pass)[^\n]{0,200}(results\.html|Results Page)",
        ], "Reading a verdict")


class WordForWord(WordForWordCheck):
    """Non-negotiable 7 for Task 37.4: lines outside steps 1.3, 1.4, 3.2, 6.4 and 6.5, the template's Final
    Verification, and the guide's parts row for Final Verification and its "Reading a verdict" stay word for word."""
    GROUP = "task-4"
    FILES = (PLAN_SKILL, TEMPLATE, PLAN_FILES)

    def named(self, rel, lines):
        def span(heading, level):
            a, b = heading_span(lines, heading, level)
            return set(range(a + 1, b))
        if rel == PLAN_SKILL:
            return (span(r"^1\.3\. Revision Loop$", 3) | span(r"^1\.4\. Build Out The Final Verification$", 3)
                    | span(r"^3\.2\. Interrogate For Non-Negotiables$", 3) | span(r"^6\.4\. Apply Changes$", 3)
                    | span(r"^6\.5\. Final Approval$", 3))
        if rel == TEMPLATE:
            return span(r"^Final Verification$", 3)
        if rel == PLAN_FILES:
            return ({i for i, l in enumerate(lines) if l.startswith("| Final Verification |")}
                    | span(r"^Reading a verdict$", 2))
        raise AssertionError("no named lines for %s" % rel)

    def current(self, rel):
        return undo_plan_33_restores(rel, super().current(rel))

    @run_scoped
    def test_guard_every_line_task_4_does_not_name_is_kept_in_order(self):
        """Altered for plan 33 (plan/plan-33.md, road map evolution 2026-12-10, decision 2b): the lines plan 33 restored in
        docs/plan-files.md, plan 32's that plan 37's merge had undone (test/helpers/plan_33_edits.py), are undone first;
        every other line still counts."""
        self.expect_word_for_word()


class OwnSkillFolder(Task4):
    """`skill-runs lint` passes on test/cross_verification/skill-runs/cross-plan/. Needs the tool, not a model."""

    def test_lint_passes_on_cross_plan(self):
        tool = os.path.join(ROOT, TOOL)
        if not os.path.isfile(tool):
            self.fail("expected %s to exist to lint cross-plan, found no file" % TOOL)
        folder = os.path.join(ROOT, SKILL_FOLDERS, "cross-plan")
        proc = subprocess.run([tool, "lint", folder], cwd=ROOT, env=live_env(), capture_output=True, text=True, timeout=120)
        self.save("lint-output.txt", "%s%s\nexit %d\n" % (proc.stdout, proc.stderr, proc.returncode))
        if proc.returncode != 0:
            self.fail("expected `skill-runs lint` to pass on %s, found exit %d: %s"
                      % (folder, proc.returncode, clip(proc.stdout + proc.stderr)))


# ---------------------------------------------------------------- live skill runs (need a token)

class LiveCrossPlanRuns(LiveSkillRunCheck):
    """/cross-plan's own skill runs to final approval with a Stand-in User: the normal, hard and hold-back requests of
    the spec's Examples. Lines of test/cross_verification/skill-runs/cross-plan/quality-list.md."""
    GROUP = "task-4"
    SKILL = "cross-plan"

    def test_live_every_plan_has_a_skill_runs_part_and_marks_its_skill_run_items(self):
        """Plan: every plan /cross-plan writes has a Skill Runs part, and every skill-run item ends with the mark."""
        self.expect_pass(self.SKILL, [1, 2], "the mark and the Skill Runs part")

    def test_live_normal_hard_and_hold_back_give_the_expected_part_and_approval_question(self):
        """Task 37.4: each request gives the expected Skill Runs part and approval question."""
        self.expect_pass(self.SKILL, [1, 2, 3, 4, 5, 6, 7, 8, 9], "the Examples of the spec")

    def test_live_the_final_approval_question_names_the_runs_and_judge_answers(self):
        """Non-negotiable 5: the three runs pass this line."""
        self.expect_pass(self.SKILL, [7], "Non-negotiable 5")

    def test_live_never_opens_or_offers_research(self):
        """Non-negotiable 2 on /cross-plan's runs."""
        self.expect_pass(self.SKILL, [10], "never opening or offering a research skill")


class LiveBreakNonNegotiable5(LiveSkillRunCheck):
    """The break on purpose of Non-negotiable 5: a copy of /cross-plan whose step 6.5 lacks the sentence naming the
    runs and judge answers, rerunning the normal request, makes line 7 fail (1 run, saved under <evidence>/breaks/)."""
    GROUP = "task-4"

    def test_live_break_without_the_cost_sentence_fails_line_7(self):
        six_five = section(read(PLAN_SKILL) or "", r"^6\.5\. Final Approval$", level=3) or ""
        doomed = {l for l in six_five.splitlines() if re.search(r"judge answers|skill runs?|`?Skill Runs`?", l, re.I)}
        self.expect_break_fails("cross-plan", 7, "normal", "nn5-cross-plan-without-the-cost-sentence", (PLAN_SKILL,),
                                lambda rel, line: line in doomed,
                                "the sentence of step 6.5 naming the runs and judge answers")


class LiveTranscripts(LiveTranscriptCheck):
    """Non-negotiables 2, 4 and 8 over every live transcript of /cross-plan."""
    GROUP = "task-4"
    SKILLS = ("cross-plan",)

    def test_live_no_transcript_of_this_task_opens_a_research_skill(self):
        self.expect_no_research_opened()

    def test_live_no_quality_list_line_reaches_the_skill_or_the_stand_in_user(self):
        self.expect_no_quality_line_passed()

    def test_live_the_token_is_never_written_down(self):
        self.expect_token_never_written()


if __name__ == "__main__":
    unittest.main()
