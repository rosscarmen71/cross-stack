"""Task 27.2 (plan/plan-27/task-2.md): the find-best-practice skill. A locked door with its one job, whose SKILL.md
follows slide 2 of task-2-demos/01-find-best-practice.slides.html, whose method.md follows slide 3, and whose
template.md gives the section order of demos/03-two-reports.slides.html slides 1 to 5. No rule of source-rules.md is
copied into it, and no file in it sets a word limit."""
import os
import re
import shutil
import subprocess
import tempfile
import unittest

from test.helpers.base import Check, path, read, section
from test.helpers.plan_5 import flat, h2_body, h2_headings
from test.helpers.plan_27 import RULES
from test.cross_research.test_plan_27_task_1_source_rules import CAMP_PARTS, WORD_CAP

FOLDER = "skills/find-best-practice"
SKILL = FOLDER + "/SKILL.md"
METHOD = FOLDER + "/method.md"
TEMPLATE = FOLDER + "/template.md"
DOORS = "rules/cross-doors.md"
INVITE = re.compile(r"\bUse (?:when|for)\b")


def frontmatter(text):
    lines = text.split("\n")
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return {}
    fields = {}
    for line in lines[1:lines.index("---", 1)]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def step(text, number):
    """The body of h2 section `<number>. ...` of SKILL.md."""
    title = next(h for h in h2_headings(text) if h.startswith("%d. " % number))
    return h2_body(text, title)


def assert_in_order(check, text, needles, where):
    at = [re.search(n, text, re.I | re.M) for n in needles]
    check.note("positions in %s: %r" % (where, [(n, m.start() if m else None) for n, m in zip(needles, at)]))
    check.assertNotIn(None, at, "%s lacks: %r" % (where, [n for n, m in zip(needles, at) if not m]))
    starts = [m.start() for m in at]
    check.assertEqual(starts, sorted(starts), "%s is out of order: %r" % (where, needles))


class FindBestPracticeDoor(Check):
    PLAN = "27"
    GROUP = "task-2"

    def test_folder_holds_skill_method_and_template(self):
        """Final State: skills/find-best-practice/ holds SKILL.md, method.md and template.md."""
        for rel in (SKILL, METHOD, TEMPLATE):
            self.require(rel)
        self.note("files: %r" % sorted(os.listdir(path(FOLDER))))

    def test_skill_is_locked_with_no_use_when_line(self):
        """Spec Rules: disable-model-invocation: true, and no "Use when" line in the description."""
        fields = frontmatter(self.require(SKILL))
        self.note("frontmatter: %r" % fields)
        self.assertEqual(fields.get("name"), "find-best-practice")
        self.assertEqual(fields.get("disable-model-invocation"), "true")
        self.assertTrue(fields.get("description"), "no description")
        self.assertIsNone(INVITE.search(fields["description"]), "the description invites starting it by itself")

    def test_door_row_names_its_one_job(self):
        """Spec Rules: rules/cross-doors.md lists find-best-practice as a door with one job, and no longer says a
        later plan adds it."""
        doors = section(self.require(DOORS), r"^The doors$") or ""
        rows = [r for r in doors.splitlines() if r.startswith("|") and "`find-best-practice`" in r.split("|")[1]]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "no single door row for find-best-practice")
        job = rows[0].split("|")[2].strip()
        self.assertContainsAll(flat(job), [r"camps", r"which to follow", r"official rules"], "its one job")
        later = [l for l in doors.splitlines() if l.startswith("Later plans add rows")]
        self.note("later line: %r" % later)
        self.assertFalse(any("find-best-practice" in l for l in later), "a later plan still adds find-best-practice")


class FindBestPracticeSkill(Check):
    PLAN = "27"
    GROUP = "task-2"

    def skill(self):
        return self.require(SKILL)

    def test_brief_lists_the_four_files(self):
        """How / spec Behaviors: the five-item brief's item 5 lists the absolute paths of method.md, template.md,
        source-rules.md and the scope file, and each named file exists."""
        brief = step(self.skill(), 3)
        self.note(brief)
        self.assertContainsAll(flat(brief), [r"five items", r"Research Request", r"context", r"One part, of kind "
                                             r"best-practice, with its Research Scope", r"save decision",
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
        starts, only in a git project, and the brief names research/<nn>-<slug>.md."""
        text = self.skill()
        save = step(text, 2)
        self.note(save)
        self.assertContainsAll(flat(save), [r"unless the user said to save", r"git project only",
                                            r"add the line research/ to \.git/info/exclude if it is not there",
                                            r"Change no tracked file", r"research/<nn>-<slug>\.md"], "the save step")
        assert_in_order(self, flat(text), [r"## 2\. Prepare The Save", r"## 3\. Start The Research Agent"],
                        "SKILL.md")
        self.assertNotIn(".gitignore", save, "the save step names .gitignore")

    def test_exclude_snippet_keeps_research_out_of_git(self):
        """Must-have 3: following the save step in a throwaway git project lists research/ in .git/info/exclude
        once, git status shows nothing for a saved report, and no tracked file changes. Outside git it writes
        nothing."""
        code = re.search(r"```sh\n(.*?)```", step(self.skill(), 2), re.S)
        self.assertIsNotNone(code, "the save step has no sh block")
        tmp = tempfile.mkdtemp()
        try:
            repo = os.path.join(tmp, "repo")
            git = lambda *a: subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, check=True)
            os.makedirs(repo)
            git("init", "-q")
            with open(os.path.join(repo, ".gitignore"), "w") as handle:
                handle.write("*.log\n")
            git("add", ".")
            git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
            exclude = os.path.join(repo, ".git", "info", "exclude")
            with open(exclude, "a") as handle:
                handle.write("no-newline-at-end")
            for _ in range(2):
                subprocess.run(["sh", "-c", code.group(1)], cwd=repo, check=True)
            os.makedirs(os.path.join(repo, "research"))
            with open(os.path.join(repo, "research", "01-x.md"), "w") as handle:
                handle.write("report\n")
            with open(exclude) as handle:
                lines = handle.read().splitlines()
            status = git("status", "--porcelain").stdout
            self.note("exclude: %r\nstatus: %r" % (lines[-3:], status))
            self.assertEqual(lines.count("research/"), 1, "research/ is not listed exactly once")
            self.assertIn("no-newline-at-end", lines, "the last old line was joined to research/")
            self.assertEqual(status, "", "git status lists something")
            outside = os.path.join(tmp, "nogit")
            os.makedirs(outside)
            subprocess.run(["sh", "-c", code.group(1)], cwd=outside, check=True,
                           env=dict(os.environ, GIT_CEILING_DIRECTORIES=tmp))
            self.assertEqual(os.listdir(outside), [], "it wrote something outside git")
        finally:
            shutil.rmtree(tmp)

    def test_earlier_saved_result_goes_into_the_brief(self):
        """Run owner's extra: like /cross-research step 4, it lists research/, reads only frontmatter to decide,
        reads the one matching file in full and pastes it into brief item 2, before the Research Agent starts."""
        text = self.skill()
        read_request = flat(step(text, 1))
        self.note(read_request)
        self.assertContainsAll(read_request, [r"Check earlier results", r"List research/ in the project",
                                              r"If it does not exist, there is no earlier result",
                                              r"Read only each file's frontmatter \(date, request, output-types, "
                                              r"scope, caller\), never a body",
                                              r"Only that file is read in full, and it goes into the brief "
                                              r"\(item 2\)"], "the earlier-result step")
        self.assertContainsAll(flat(step(text, 3)), [r"The context, pasted in as text: .{0,120}the earlier saved "
                                                     r"result from step 1"], "brief item 2")

    def test_slide_2_steps_hold(self):
        """Slide 2 / demo 1 find-best-practice tab / demo 2 path 6: only the name uses the chat's topic and asks
        only in a new chat or when several things were discussed; one question with 2 to 4 answers only when the
        purpose is unclear; one offer of research-options or /cross-research, a no runs what was typed with no
        second offer; one line saying what it looks up; the report is passed on unchanged."""
        text = flat(self.skill())
        self.assertContainsAll(text, [
            r"With only the name typed, use what the chat is about",
            r"chat is new, or several things were being discussed",
            r"unclear what the findings are for, ask one question with 2 to 4 answers",
            r"Otherwise ask nothing",
            r"really one choice .{0,60}offer research-options",
            r"needs several kinds of research, offer /cross-research",
            r"On a no, run what was typed and offer nothing again",
            r"typed the right skill, offer nothing",
            r"Say in one line what it is looking up",
            r"Paste its final message unchanged",
            r"Never research inline",
            r"never list project files",
            r"Never open the other skill without a yes"], SKILL)


class FindBestPracticeMethod(Check):
    PLAN = "27"
    GROUP = "task-2"

    def method(self):
        return self.require(METHOD)

    def test_method_has_the_conjure_sections(self):
        """How: method.md is written for the researcher sub-agent, as the conjure playbooks are."""
        text = self.method()
        self.assertEqual(h2_headings(text), ["When To Use", "Steps", "Output Shape", "Checks"])
        self.assertContainsAll(flat(text), [r"read by the researcher sub-agent", r"Lay out the section as "
                                            r"template\.md gives"], METHOD)

    def test_search_order_and_camps_first(self):
        """Slide 3 / spec Rules: camps first; official rules and standards, then the maker's guide, then named
        teams' write-ups and talks; forums only confirm that something is common."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [r"Look for the camps first", r"where people disagree .{0,40}as well as for "
                                       r"what they do"], "camps first")
        assert_in_order(self, steps, [r"Official rules and standards", r"The maker's own guide",
                                      r"Named teams' write-ups and talks", r"Forums, only to confirm that "
                                      r"something is common"], "the search order")

    def test_sorting_camps_and_what_it_would_follow(self):
        """Slide 3 / demo 3 slides 2 and 3: three groups with official rules apart; camps told from conflicts by
        source-rules.md's test; each camp fills the camp block with how common and how good its reasons are; what
        it would follow when common and recommended differ, or when each camp wins in different cases; brainstorming
        gets directions and no pick."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [
            r"mostly agreed, each disagreement with its camps, and the official rules, kept apart from advice",
            r"tell camps from conflicts with the test in source-rules\.md",
            r"camp block needs \(source-rules\.md, ## Camp Block\), including how common it is and how good its "
            r"reasons are",
            r"would picking the other side change what the user does",
            r"common and what is recommended differ, name both, and say which it would follow and why",
            r"which camp fits the user's case, or when to use each",
            r"brainstorming, make no pick\. List the directions people take, each with why"], METHOD)

    def test_no_camps_cases(self):
        """Slide 3 / demo 3 slide 5: say first which case it is; nearly everyone agrees never invents a second camp;
        hardly anyone wrote about it gives where it looked, the closest thing, a labelled guess and what would
        change its mind."""
        steps = flat(h2_body(self.method(), "Steps"))
        self.assertContainsAll(steps, [r"no camps, say which case it is first", r"Nearly everyone agrees",
                                       r"same parts as a camp", r"where you looked for people who disagree",
                                       r"Never invent a second camp", r"Hardly anyone has written about it",
                                       r"closest thing \(marked as similar, not the same\)",
                                       r"what you would try \(marked as a guess\)", r"what would change your mind"],
                               "no camps")

    def test_plan_gets_exactly_the_five_comments(self):
        """Spec Rules / demo 3 slide 4: one of five comments beside each question; matches with a link; change it
        when the reason behind the usual way is true for the user, keep it when not; one line at the top."""
        steps = flat(h2_body(self.method(), "Steps"))
        comments = re.findall(r"^\s*\* \*\*(.+?)\*\*:", h2_body(self.method(), "Steps"), re.M)
        self.note("comments: %r" % comments)
        self.assertEqual([c for c in comments if c in ("Matches", "Change it", "Keep it", "People disagree",
                                                       "Nothing to compare with")],
                         ["Matches", "Change it", "Keep it", "People disagree", "Nothing to compare with"])
        self.assertContainsAll(steps, [r"exactly one of these five comments", r"beside the question it belongs to",
                                       r"Matches: .{0,60}Always give a link to someone who does it",
                                       r"Change it: .{0,60}reason behind the usual way is true for the user",
                                       r"Keep it: .{0,60}reason behind the usual way is not true for the user",
                                       r"People disagree: name the camp it is closest to",
                                       r"neither a mistake nor a match", r"one line on the whole plan"], "the plan")


class FindBestPracticeTemplate(Check):
    PLAN = "27"
    GROUP = "task-2"

    def template(self):
        return self.require(TEMPLATE)

    def test_sections_come_in_the_demo_3_order(self):
        """Demo 3 slide 1 / spec Behaviors: what it would follow, what is mostly agreed, each disagreement, official
        rules, under ### best-practice."""
        text = self.template()
        assert_in_order(self, text, [r"^### best-practice$", r"^#### What it would follow$",
                                     r"^#### What is mostly agreed$", r"^#### Where people disagree",
                                     r"^#### Official rules \(kept apart from advice\)$"], TEMPLATE)

    def test_points_to_the_camp_block_without_copying_it(self):
        """How: template.md points to the camp block in source-rules.md instead of copying it."""
        text = self.template()
        self.assertContainsAll(flat(text), [r"camp block in \.\./cross-research/source-rules\.md \(## Camp "
                                            r"Block\)"], TEMPLATE)
        copied = [p for p in CAMP_PARTS if re.search(r"^\s*- %s:" % re.escape(p), text, re.M)]
        self.note("camp parts written out: %r" % copied)
        self.assertEqual(copied, [], "template.md copies the camp block")

    def test_plan_brainstorming_and_no_camps_shapes(self):
        """Demo 3 slides 2, 4 and 5 / demo 2 path 4: the Overall line and one Your idea line beside each question
        with the five comments; brainstorming gets directions and no pick; the no-camps cases come first with a
        labelled guess and a labelled similar thing."""
        text = flat(self.template())
        self.assertContainsAll(text, [r"Overall: <one line on the user's whole plan, and what to change>",
                                      r"Your idea: .{0,40}beside the question it belongs to",
                                      r"Matches \(with a link to someone who does it\), Change it, Keep it, People "
                                      r"disagree \(with the camp it is closest to\), or Nothing to compare with",
                                      r"#### Not covered", r"Brainstorming: no pick",
                                      r"#### Directions people take", r"opens with which case it is",
                                      r"#### Nearly everyone agrees", r"Where it looked for people who disagree",
                                      r"#### Hardly anyone has written about it",
                                      r"Closest thing \(similar, not the same\)", r"What it would try \(a guess\)",
                                      r"What would change its mind",
                                      r"common and what is recommended differ, it names both and says which it "
                                      r"would follow and why", r"never mixed into advice",
                                      r"### best-practice \(closest fit\)"], TEMPLATE)


class FindBestPracticeRules(Check):
    PLAN = "27"
    GROUP = "task-2"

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
