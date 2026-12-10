"""Task 27.3 (plan/plan-27/task-3.md): the research-options skill. A locked door with its one job, whose SKILL.md
follows slide 2 of task-3-demos/01-research-options.slides.html, whose method.md follows slide 3, and whose
template.md gives the order of slide 4 and demos/03-two-reports.slides.html slide 6. No rule of source-rules.md is
copied into it, and no file in it sets a word limit."""
import os
import re
import unittest

from test.helpers.base import Check, path, read, section
from test.helpers.plan_5 import flat, h2_body, h2_headings
from test.helpers.plan_27 import RULES
from test.cross_research.test_plan_27_task_1_source_rules import WORD_CAP
from test.cross_research import test_plan_27_task_2_find_best_practice as task_2
from test.cross_research.test_plan_27_task_2_find_best_practice import DOORS, INVITE, assert_in_order, frontmatter, step

FOLDER = "skills/research-options"
SKILL = FOLDER + "/SKILL.md"
METHOD = FOLDER + "/method.md"
TEMPLATE = FOLDER + "/template.md"
WAY_LINES = ["How it works", "Who uses it", "When it's good", "What it costs", "Read first"]


class ResearchOptionsDoor(Check):
    PLAN = "27"
    GROUP = "task-3"

    def test_folder_holds_skill_method_and_template(self):
        """Final State: skills/research-options/ holds SKILL.md, method.md and template.md."""
        for rel in (SKILL, METHOD, TEMPLATE):
            self.require(rel)
        self.note("files: %r" % sorted(os.listdir(path(FOLDER))))

    def test_skill_is_locked_with_no_use_when_line(self):
        """Spec Rules: disable-model-invocation: true, and no "Use when" line in the description."""
        fields = frontmatter(self.require(SKILL))
        self.note("frontmatter: %r" % fields)
        self.assertEqual(fields.get("name"), "research-options")
        self.assertEqual(fields.get("disable-model-invocation"), "true")
        self.assertTrue(fields.get("description"), "no description")
        self.assertIsNone(INVITE.search(fields["description"]), "the description invites starting it by itself")

    def test_door_row_names_its_one_job(self):
        """Slide 1: rules/cross-doors.md lists research-options as a door with its one job, and no longer says a later
        plan adds it."""
        doors = section(self.require(DOORS), r"^The doors$") or ""
        rows = [r for r in doors.splitlines() if r.startswith("|") and "`research-options`" in r.split("|")[1]]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "no single door row for research-options")
        job = rows[0].split("|")[2].strip()
        self.assertContainsAll(flat(job), [r"strongest different ways to do one thing", r"pick one"], "its one job")
        later = [l for l in doors.splitlines() if l.startswith("Later plans add rows")]
        self.note("later line: %r" % later)
        self.assertFalse(any("research-options" in l for l in later), "a later plan still adds research-options")


class ResearchOptionsSkill(Check):
    PLAN = "27"
    GROUP = "task-3"

    def skill(self):
        return self.require(SKILL)

    def test_brief_lists_the_four_files(self):
        """Slide 2: the five-item brief has one part of kind options, and its item 5 lists the absolute paths of
        method.md, template.md, source-rules.md and the scope file, each of which exists."""
        brief = step(self.skill(), 3)
        self.note(brief)
        self.assertContainsAll(flat(brief), [r"five items", r"Research Request", r"context", r"One part, of kind "
                                             r"options, with its Research Scope", r"save decision",
                                             r"absolute paths of exactly these four files"], "the brief")
        item5 = flat(brief[brief.find("The absolute paths"):])
        named = ["method.md", "template.md", "../cross-research/source-rules.md",
                 "../cross-research/playbooks/scope-<scope>.md"]
        self.assertContainsAll(item5, [re.escape(n) for n in named], "brief item 5")
        here = path(FOLDER)
        targets = [os.path.normpath(os.path.join(here, n.replace("<scope>", s)))
                   for n in named for s in (["narrow", "broad"] if "<scope>" in n else [""])]
        self.note("resolved: %r" % targets)
        self.assertEqual([t for t in targets if not os.path.isfile(t)], [], "a listed file does not exist")
        self.assertContainsAll(flat(brief), [r"Spawn cross-research-chef once, in the background",
                                             r"keep chatting"], "the start step")

    def test_exclude_step_comes_before_the_start_and_touches_no_tracked_file(self):
        """Spec Behaviors: given "save it", research/ is added to .git/info/exclude before the Research Agent
        starts, only in a git project, and the save path is research/<nn>-<slug>.md."""
        task_2.FindBestPracticeSkill.test_exclude_step_comes_before_the_start_and_touches_no_tracked_file(self)

    def test_exclude_snippet_keeps_research_out_of_git(self):
        """Must-have 3: following the save step in a throwaway git project lists research/ in .git/info/exclude
        once, git status shows nothing for a saved report, and no tracked file changes. Outside git it writes
        nothing."""
        task_2.FindBestPracticeSkill.test_exclude_snippet_keeps_research_out_of_git(self)

    def test_earlier_saved_result_and_chat_report_go_into_the_brief(self):
        """Run owner's extra, and demo 2 path 7: like /cross-research step 4, it finds an earlier saved result in
        research/ by frontmatter only and pastes it into brief item 2, with any best-practice report from this
        chat."""
        task_2.FindBestPracticeSkill.test_earlier_saved_result_goes_into_the_brief(self)
        self.assertContainsAll(flat(step(self.skill(), 3)), [r"The context, pasted in as text: .{0,200}any "
                                                             r"best-practice report on the same topic from this "
                                                             r"chat"], "brief item 2")

    def test_slide_2_offers_and_steps_hold(self):
        """Slide 2 / demo 1 research-options tab / demo 2 path 9: only the name uses the chat's topic; one question
        with 2 to 4 answers only when the purpose is unclear; when it is not one choice, one offer of
        find-best-practice or /cross-research, a no runs what was typed with no second offer and nothing opens
        without a yes; one line saying what it looks up; the report is passed on unchanged."""
        text = flat(self.skill())
        self.assertContainsAll(text, [
            r"With only the name typed, use what the chat is about",
            r"chat is new, or several things were being discussed",
            r"unclear what the findings are for, ask one question with 2 to 4 answers",
            r"Otherwise ask nothing",
            r"not one choice between ways to do a thing, offer another skill",
            r"how a thing is usually done, or the user is brainstorming, offer find-best-practice",
            r"needs several kinds of research, offer /cross-research",
            r"On a no, run what was typed and offer nothing again",
            r"typed the right skill, offer nothing",
            r"Say in one line what it is looking up",
            r"Paste its final message unchanged",
            r"Never research inline",
            r"never list project files",
            r"Never open the other skill without a yes"], SKILL)


class ResearchOptionsMethod(Check):
    PLAN = "27"
    GROUP = "task-3"

    def method(self):
        return self.require(METHOD)

    def test_method_has_the_conjure_sections(self):
        """How: method.md is written for the researcher sub-agent, as the conjure playbooks are."""
        text = self.method()
        self.assertEqual(h2_headings(text), ["When To Use", "Steps", "Output Shape", "Checks"])
        self.assertContainsAll(flat(text), [r"read by the researcher sub-agent", r"Lay out the section as "
                                            r"template\.md gives"], METHOD)

    def test_conjure_options_first_three_steps_carry_over(self):
        """Current Delta: criteria from the choice, candidates from a first search, official docs before named
        teams' write-ups and comparisons."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [r"Take the criteria from the choice: what the user needs, such as cost, "
                                       r"effort or growth", r"from a first WebSearch, using your own search terms",
                                       r"Never use the deep-research skill"], "carried steps")
        assert_in_order(self, steps, [r"Look first at each way's official docs", r"Then look at named teams' "
                                      r"write-ups and comparisons"], "the search order")

    def test_slide_3_finding_and_leaving_out(self):
        """Slide 3 / spec Rules: strongest, really different ways with the people who know best and the best thing to
        read; a way earns a place by a respected team's write-up or a trusted source showing it working; near-copies,
        ways nobody shows working and ways that cannot work are left out with one line each; 2 to 4, never more
        than 5; one good way says there is no real second."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [
            r"strongest, really different ways", r"people who know best",
            r"best thing to read on each way, such as the maker's own guide or a respected team's write-up",
            r"A way earns a place only if a respected team uses it and wrote about how it went, or a trusted source "
            r"shows it working on a similar problem",
            r"Leave out near-copies of another way, ways nobody shows working, and ways that cannot work for the "
            r"user's case\. Give each one line saying why",
            r"Keep 2 to 4 ways, and never more than 5",
            r"only one good way holds up, show it and say there is no real second\. Never add a filler way"], METHOD)

    def test_slide_3_each_way_and_the_pick(self):
        """Slide 3 / demo 3 slide 6: each way has how it works, who uses it, when it is good, what it costs and what
        to read first; one pick for the user's case with why, resting on 2 or more independent sources; no ratings
        table."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [
            r"how it works, who uses it, when it is good, what it costs, and what to read first",
            r"Make one pick for the user's case, with why",
            r"rests only on Findings with 2 or more independent sources",
            r"Never compare the ways in a ratings table"], METHOD)

    def test_best_practice_part_runs_first_or_is_reused(self):
        """How / demo 2 path 7 / demo 1: when what others do could change the pick, or when unsure, the Research
        Agent reuses a best-practice part or report from the brief, or runs a best-practice part first with
        find-best-practice's method and layout, and passes its Findings in as Part <n>·F<k>."""
        text = self.method()
        before = flat(h2_body(text, "When To Use"))
        self.note(before)
        self.assertContainsAll(before, [
            r"For the Research Agent, before the part runs",
            r"knowing what others do could change the pick, or when you are unsure",
            r"brief already has a best-practice part on the same topic, or its context holds a best-practice report "
            r"on it, reuse those Findings",
            r"add a best-practice part .{0,60}run it first",
            r"\.\./find-best-practice/method\.md as its method",
            r"\.\./find-best-practice/template\.md as its layout",
            r"cited as Part <n>·F<k>"], "the best-practice rule")
        for rel in re.findall(r"`(\.\./find-best-practice/[a-z]+\.md)`", text):
            self.assertTrue(os.path.isfile(os.path.normpath(os.path.join(path(FOLDER), rel))), rel)
        self.assertContainsAll(flat(h2_body(text, "Steps")), [r"Say whether they agree with the pick or change "
                                                              r"it"], METHOD)


class ResearchOptionsTemplate(Check):
    PLAN = "27"
    GROUP = "task-3"

    def template(self):
        return self.require(TEMPLATE)

    def test_order_is_ways_left_out_then_pick(self):
        """Slide 4 / demo 3 slide 6: under ### options, the ways (the pick marked), then what was left out, then why
        the pick."""
        text = self.template()
        assert_in_order(self, text, [r"^### options$", r"^#### A · <the way> ✔ pick for you$", r"^#### B · ",
                                     r"^#### Left out$", r"^#### Why A$"], TEMPLATE)

    def test_each_way_has_the_five_lines_in_order(self):
        """Slide 4 / spec Behaviors: how it works, who uses it, when it is good, what it costs, what to read
        first."""
        block = self.template().split("#### B · ")[0]
        assert_in_order(self, block, [r"^%s: " % re.escape(l) for l in WAY_LINES], "way A")

    def test_count_left_out_pick_and_cases(self):
        """Spec Behaviors / demo 3 slide 6: 2 to 4 ways, never more than 5; one line per way left out; one pick
        naming its Findings, Part <n>·F<k> included; best practice said in the why; one good way says no real
        second; closest fit; no ratings table."""
        text = self.template()
        self.assertContainsAll(flat(text), [r"2 to 4, and never more than 5", r"Never a ratings table",
                                            r"one line per way, with why",
                                            r"near-copy of another way, nobody shows it working, or it can't work "
                                            r"for you", r"exactly one, with why",
                                            r"names by id the Findings it rests on, including Part <n>·F<k>",
                                            r"when best practice was checked: that it was checked, and whether it "
                                            r"agrees", r"No real second: <why no other way holds up>",
                                            r"### options \(closest fit\)"], TEMPLATE)
        rows = [l for l in text.splitlines() if l.lstrip().startswith("|")]
        self.note("table rows: %r" % rows)
        self.assertEqual(rows, [], "template.md has a table")

    def test_points_to_source_rules(self):
        """Must-have 5: the template points to source-rules.md for the rules on Findings and sources."""
        self.assertContainsAll(flat(self.template()), [r"\.\./cross-research/source-rules\.md"], TEMPLATE)


class ResearchOptionsRules(Check):
    PLAN = "27"
    GROUP = "task-3"

    def files(self):
        return {rel: self.require(rel) for rel in (SKILL, METHOD, TEMPLATE)}

    def test_no_sentence_of_source_rules_is_copied(self):
        """Must-have 5: no sentence of source-rules.md of 8 words or more appears in the skill's files."""
        rules = flat(self.require(RULES))
        sentences = [s.strip() for s in re.split(r"(?<=[.!?:])\s+", rules) if len(s.split()) >= 8]
        copied = {rel: [s for s in sentences if s in flat(text)] for rel, text in self.files().items()}
        copied = {k: v for k, v in copied.items() if v}
        self.note("sentences checked: %d\ncopied: %r" % (len(sentences), copied))
        self.assertEqual(copied, {}, "sentences of source-rules.md copied: %r" % copied)

    def test_no_word_limit(self):
        """FV: no file of the skill sets a word limit."""
        found = {rel: re.findall(WORD_CAP, flat(t), re.I) for rel, t in self.files().items()}
        found = {k: v for k, v in found.items() if v}
        self.note("word caps: %r" % found)
        self.assertEqual(found, {}, "word limits: %r" % found)

    def test_every_named_skill_exists(self):
        """Hard rule: the files name no skill that does not exist (plans 23 and 24 are not in main)."""
        named = {n for t in self.files().values() for n in re.findall(r"`(principle-[a-z-]+)`", t)}
        missing = sorted(n for n in named if read("skills/%s/SKILL.md" % n) is None)
        self.note("principles named: %r, missing: %r" % (sorted(named), missing))
        self.assertEqual(missing, [], "named skills that do not exist: %r" % missing)


if __name__ == "__main__":
    unittest.main()
