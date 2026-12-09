"""Task 30.3 (plan/plan-30/task-3.md): a person gets the key points in chat and a Report Page that opens by itself,
"save that" works later in the chat, a stopped run is marked, and another skill still gets only the text."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from test.helpers.base import FIXTURES, Check, path
from test.plan_5 import flat, h2_body, h2_headings
from test.plan_27.test_task_4_cross_research import dedent, snippet
from test.plan_30 import AGENT, BEST_SKILL, OPTIONS_SKILL, SAMPLES, SCRIPT, SKILL, sample

CHATS = os.path.join(FIXTURES, "plan-30", "chats")
LINK_LINE = re.compile(r'^📄 Full report: \[[^\]]+\]\(file://[^)]+\.html\) · (not saved \(say "save that" to keep it\)|'
                       r'saved in `?research/`?)$')
CHAT_WORDS = {"follow", "agreed", "nearly", "everyone", "people", "disagree", "things", "directions", "strong",
              "because", "stopped", "partway", "finished", "again", "small", "change", "login"}
GUIDES = ["README.md", "docs/skill-catalogue.md", "docs/picking-a-skill.md", "docs/architecture.md",
          ".claude/skills/verify-cross-skills/features/research-reports.md"]
KIND = {"login": "most", "login-stopped": "most", "agreed": "most", "unknown": "most", "brainstorm": "brainstorm",
        "options": "options", "tiny": "fact"}
PART_TWO = {"most": r"^\*\*(I'd follow|I'd try \(a guess\)):\*\* .+\bbecause\b",
            "brainstorm": r"^\*\*\d+ directions people take:\*\*$",
            "options": r"^\*\*My pick: [A-Z], .+\*\*, because ", "fact": r"^\*\*[^*]+\*\*, "}


def step7(text):
    return h2_body(text, next(h for h in h2_headings(text) if h.startswith("7. ")))


def item(body, n):
    m = re.search(r"(?ms)^%d\. \*\*.*?(?=^\d+\. \*\*|\Z)" % n, body)
    return m.group(0) if m else ""


def chat(name):
    with open(os.path.join(CHATS, name + ".md"), encoding="utf-8") as handle:
        return handle.read().strip().splitlines()


def git(project, *args):
    return subprocess.run(["git", "-C", project] + list(args), capture_output=True, text=True, check=True).stdout


class StepSevenSplitsByCaller(Check):
    PLAN = "30"
    GROUP = "task-3"

    def body(self):
        return step7(self.require(SKILL))

    def test_a_skill_caller_gets_the_text_unchanged_and_no_page(self):
        """Must-have 3: the agent-caller item returns the final message unchanged, makes no page and opens nothing,
        and names no command; make-page.py and the open command appear only in the person's items."""
        body = self.body()
        first = item(body, 1)
        self.note(first)
        self.assertContainsAll(flat(first), [r"An agent caller gets the text", r"Paste its final message unchanged",
                                             r"Never summarise, shorten or reword it", r"Make no page and open nothing"],
                               "step 7 item 1")
        self.assertNotRegex(first, r"make-page|xdg-open|`open`")
        later = "".join(item(body, n) for n in range(2, 7))
        self.assertContainsAll(later, [r"A human caller", r"make-page\.py", r"xdg-open"], "step 7 items 2 to 6")
        self.assertContainsAll(flat(self.require(SKILL)), [r"Only a person gets a page\. A calling skill gets the "
                                                           r"text alone, and nothing opens"], SKILL)

    def test_a_person_gets_the_page_from_the_temp_folder_opened_when_done(self):
        self.assertContainsAll(flat(self.body()), [
            r"<temp>/cross-research/<YYYYMMDD-HHMMSS>-<slug>\.md", r"the system's temp folder",
            r"python3 <this folder>/report-page/make-page\.py <the \.md>", r"adding --saved when it is saved",
            r"open on macOS, xdg-open on Linux, start on Windows", r"when the research is done and never before",
            r"Each request opens its own tab", r"a request with several kinds still makes one page"], "step 7")
        self.assertTrue(os.path.isfile(path(SCRIPT)), SCRIPT)

    def test_the_key_points_hold_the_parts_of_task_3_demo_01(self):
        """Spec task-3-demos/01-chat-message: the parts for each kind, and the link line in every message."""
        self.assertContainsAll(flat(self.body()), [
            r"from the report only, so the message makes sense without the page", r"the topic and \"done\"",
            r"one fact, which starts with the answer",
            r"starts with \"stopped partway\" and how many parts are done, names the missing part and says to ask "
            r"again", r"what it would follow and why, what is agreed in one line, each disagreement in one line, and "
            r"what to change in the user's idea, when they gave one",
            r"each direction people take, with one line on why, and no pick",
            r"the pick and why, the strong ways in one line, and how many were left out",
            r"Last line, always: 📄 Full report: \[<topic>\]\(<link>\) · not saved \(say \"save that\" to keep it\)",
            r"· saved in research/"], "step 7 item 5")

    def test_save_that_works_later_in_the_same_chat(self):
        self.assertContainsAll(flat(item(self.body(), 6)), [
            r"\"save that\", or any clear ask to keep it, at any later point in the same chat",
            r"with the snippet of step 4", r"research/<nn>-<slug>\.md", r"Copy the temp \.md there unchanged",
            r"with --saved", r"research/<nn>-<slug>\.html", r"Reply with both paths", r"never reach GitHub",
            r"Change no tracked file"], "step 7 item 6")

    def test_save_when_asking_still_saves_and_gets_a_page(self):
        text = self.require(SKILL)
        self.assertContainsAll(flat(item(self.body(), 2)), [r"When Save: was yes, check the saved file exists at the "
                                                            r"save path, and use it"], "step 7 item 2")
        self.assertIn("<nn>-<slug>.html", text)
        self.assertContainsAll(flat(text), [r"save: no \(the default when absent\), yes"], SKILL)

    def test_a_stopped_run_is_kept_and_marked(self):
        text = self.require(SKILL)
        six = h2_body(text, next(h for h in h2_headings(text) if h.startswith("6. ")))
        self.assertContainsAll(flat(six), [r"When it stops before every part is back",
                                           r"keep the parts it returned and go on to step 7 with the missing parts "
                                           r"named"], "step 6")
        self.assertIn('`**⚠ Stopped partway**: <k> of <n> parts are done. Not finished: Part <m>, "<its question>". '
                      'Ask again in the chat to fill it in.`', item(self.body(), 2))

    def test_the_agent_hands_its_text_to_a_skill_and_the_page_to_a_person(self):
        self.assertContainsAll(flat(self.require(AGENT)), [r"passes this message on unchanged to a calling skill",
                                                           r"For a person, it gives the key points in chat and makes "
                                                           r"the Report Page"], AGENT)

    def test_the_small_skills_follow_step_7_when_typed(self):
        for rel in (BEST_SKILL, OPTIONS_SKILL):
            self.assertContainsAll(flat(self.require(rel)), [
                r"into the text file of /cross-research step 7 \(\.\./cross-research/SKILL\.md\), and follow that step "
                r"as for a person", r"the Report Page opens by itself", r"\"save that\" later in the chat saves",
                r"No file is written in the project unless the user said to save it"], rel)


class NothingLandsUnlessSaved(Check):
    """Must-have 4: in a throwaway git project an unsaved run leaves git status empty, and after "save that" the 2
    files exist, git status is still empty and no tracked file changed. Runs step 4's snippet and make-page.py."""
    PLAN = "30"
    GROUP = "task-3"

    def setUp(self):
        super().setUp()
        self.base = tempfile.mkdtemp(prefix="plan-30-save-")
        self.project = os.path.join(self.base, "project")
        self.temp = os.path.join(self.base, "temp", "cross-research")
        os.makedirs(self.temp)
        os.makedirs(self.project)
        git(self.project, "init", "-q")
        for name, text in (("app.py", "print('recipes')\n"), (".gitignore", "*.pyc\n")):
            with open(os.path.join(self.project, name), "w") as handle:
                handle.write(text)
        git(self.project, "add", ".")
        git(self.project, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "start")

    def tearDown(self):
        shutil.rmtree(self.base, ignore_errors=True)
        super().tearDown()

    def make_page(self, report, saved=False):
        subprocess.run([sys.executable, path(SCRIPT), report] + (["--saved"] if saved else []), check=True,
                       capture_output=True, timeout=60)

    def exclude(self):
        text = self.require(SKILL)
        code = snippet(h2_body(text, next(h for h in h2_headings(text) if h.startswith("4. "))))
        self.assertIsNotNone(code, "step 4 has no sh snippet")
        subprocess.run(["sh", "-c", dedent(code)], cwd=self.project, check=True, timeout=30)

    def status(self):
        return git(self.project, "status", "--porcelain", "--untracked-files=all")

    def test_unsaved_then_save_that(self):
        report = os.path.join(self.temp, "20261209-141500-login.md")
        shutil.copy(os.path.join(FIXTURES, "plan-30", "samples", "login.md"), report)
        self.make_page(report)
        self.note("temp folder: %r" % sorted(os.listdir(self.temp)))
        self.assertEqual(self.status(), "", "an unsaved run changed the project")
        self.assertTrue(os.path.isfile(report[:-3] + ".html"))

        self.exclude()
        os.makedirs(os.path.join(self.project, "research"), exist_ok=True)
        saved = os.path.join(self.project, "research", "01-how-should-people-log.md")
        shutil.copy(report, saved)
        self.make_page(saved, saved=True)
        files = sorted(os.listdir(os.path.join(self.project, "research")))
        self.note("research/: %r\nstatus: %r\ndiff: %r" % (files, self.status(), git(self.project, "diff")))
        self.assertEqual(files, ["01-how-should-people-log.html", "01-how-should-people-log.md"])
        self.assertEqual(self.status(), "")
        self.assertEqual(git(self.project, "diff", "HEAD", "--name-only"), "")
        with open(saved[:-3] + ".html", encoding="utf-8") as handle:
            self.assertIn('"saved": true', handle.read())

    def test_saying_save_when_asking_also_keeps_the_page_out_of_git(self):
        self.exclude()
        os.makedirs(os.path.join(self.project, "research"))
        saved = os.path.join(self.project, "research", "01-metric.md")
        shutil.copy(os.path.join(FIXTURES, "plan-30", "samples", "agreed.md"), saved)
        self.make_page(saved, saved=True)
        self.assertTrue(os.path.isfile(saved[:-3] + ".html"))
        self.assertEqual(self.status(), "")


class PretendChats(Check):
    """Must-have 5: the chat message written by step 7 for each of the 7 samples has the topic line, what to
    follow and why (or the directions, the pick or the answer), and the link line last. Its key points come from
    the report."""
    PLAN = "30"
    GROUP = "task-3"

    def check_chat(self, name):
        lines, report = chat(name), sample(name)
        kind = KIND[name]
        self.note("\n".join(lines))
        self.assertRegex(lines[-1], LINK_LINE, "the link line is not last")
        if kind != "fact":
            self.assertRegex(lines[0], r"^\*\*.+: (done|stopped partway)\.\*\*", "no topic line")
        two = [l for l in lines[:3] if re.search(PART_TWO[kind], l)]
        self.assertTrue(two, "part 2 missing")
        if name == "login-stopped":
            self.assertIn("2 of 3 parts are done", lines[0])
            self.assertRegex(lines[1], r'Not finished:\*\* "How long people should stay signed in"\. Ask again')
        if kind == "brainstorm":
            directions = [l for l in lines if l.startswith("- **")]
            self.assertEqual(len(directions), len(re.findall(r"^```drawing", report, re.M)))
            self.assertNotRegex("\n".join(lines), r"(?i)\bpick\b|I'd follow")
        if kind == "options":
            self.assertIn("Left out 2", "\n".join(lines))
        words = set(re.findall(r"[a-z]{5,}", "\n".join(lines[:-1]).lower()))
        unknown = sorted(w for w in words - CHAT_WORDS if w not in report.lower())
        self.note("words not in the report: %r" % unknown)
        self.assertEqual(unknown, [], "the key points say things the report does not")


for _name in SAMPLES:
    setattr(PretendChats, "test_chat_%s" % _name.replace("-", "_"), lambda self, n=_name: self.check_chat(n))


class Guides(Check):
    """FV: the guides describe the key points and the Report Page, not a pasted report."""
    PLAN = "30"
    GROUP = "task-3"

    def test_guides_describe_the_key_points_and_the_page(self):
        found = {}
        for rel in GUIDES:
            text = flat(self.require(rel))
            found[rel] = bool(re.search(r"key points|the pick in chat", text, re.I)) and \
                bool(re.search(r"Report Page|a page", text, re.I))
        self.note("describes key points and page: %r" % found)
        self.assertEqual([r for r, ok in found.items() if not ok], [])

    def test_no_guide_says_a_person_gets_the_report_pasted_in_chat(self):
        hits = []
        for rel in GUIDES:
            for line in self.require(rel).splitlines():
                if re.search(r"Findings as one or more \*\*Output Types\*\*, in chat|A person reads it in chat|"
                             r"\| One report \||Gives the same report as", line):
                    hits.append((rel, line.strip()[:100]))
        self.note("old wording: %r" % hits)
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
