"""Task 29.3: /cross-design's side (plan/plan-29/task-3.md, demo 03 and task-3-demos/01).

What /cross-design does with a /cross-critique ticket: starts from one the user brings, links to an open one, points
out a closed one on unchanged code, looks again at changed code, and comments once on agreement."""
import glob
import hashlib
import os
import re

from test.helpers.base import ROOT, run_scoped
from test.helpers.plan_29 import DESIGN, DESIGN_EXISTS, TICKETS, SkillText

READ_ONLY_GIT = re.compile(r"^git (log|blame|show|diff|status)\b")
PLAN_25_OWNS = {
    "skills/cross-design/playbooks/new.md": "7d4cd50b9ad2fbfbddbcee37795f0a767afc212b512e628d359103e8cb79e8b5",
    "skills/cross-design/playbooks/one-question.md": "9a21841855282db2e513979b481aab2894c504bec9bb48ab59cc361a75e58a06",
    "skills/cross-design/playbooks/when-an-agent-asks.md":
        "8a6734f0c8ba9634ae899df1936fd98a97158bfba9e3410fd1bdb237ef46ae92",
    "skills/cross-design/templates/page.html": "0579ba2e6fae049295f3b72347444689ed5138f3f20ab320663712198bed0ce4",
}


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class FindingTickets(SkillText):
    GROUP = "task-3"

    def test_a_brought_ticket_routes_to_the_exists_playbook(self):
        kinds = self.sec(DESIGN, r"Which Kind")
        rows = [r for r in kinds.splitlines() if "playbooks/exists.md" in r]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1)
        self.assertRegex(rows[0], r"`/cross-critique` ticket they bring")

    def test_it_reads_tickets_where_cross_critique_writes_them(self):
        """Demo 03 "not shown": it reads the project's critique tickets, or critique/ without GitHub, in the layout
        tickets.md writes."""
        body = flat(self.sec(DESIGN_EXISTS, r"^Critique Tickets$"))
        self.assertContainsAll(body, [r"`/cross-critique`", r"titled `Critique: …`", r"--state all",
                                      r"issues/<number>/sub_issues", r"`critique/<nn>-<slug>/`",
                                      r"`Status: open` or `Status: closed`", r"Read them only"], DESIGN_EXISTS)
        tickets = flat(self.require(TICKETS))
        self.assertContainsAll(tickets, [r"titled `Critique: <what it looked at>`", r"`critique/<nn>-<slug>/`",
                                         r"`Status: open`", r"`Status: closed`", r"/sub_issues"],
                               "tickets.md no longer writes what /cross-design reads")

    def test_unchanged_is_decided_with_read_only_git(self):
        body = self.sec(DESIGN_EXISTS, r"^Critique Tickets$")
        cmds = re.findall(r"`(git [^`]+)`", body)
        self.note("git commands: %r" % cmds)
        self.assertTrue(any(c.startswith("git log --since=") for c in cmds), "no git log since the ticket")
        self.assertEqual([c for c in cmds if not READ_ONLY_GIT.match(c)], [])


class TheFourCases(SkillText):
    GROUP = "task-3"

    def body(self):
        return flat(self.sec(DESIGN_EXISTS, r"^Critique Tickets$"))

    def test_a_brought_ticket_is_the_start_and_only_its_code_is_read(self):
        self.assertRegex(self.body(), r"user brings a ticket:\*\* say you are starting from it, so you won't search "
                                      r"the whole project again\. Read the ticket and only the code it names\. "
                                      r"Skip steps 1 to 4 and go to step 5")

    def test_an_open_ticket_is_linked_in_the_first_reply(self):
        self.assertRegex(self.body(), r"code an open ticket covers:\*\* your first reply links to the ticket and says "
                                      r"you start from it")

    def test_a_closed_ticket_on_unchanged_code_is_named_with_its_date_and_asked_about(self):
        body = self.body()
        self.assertRegex(body, r"unchanged code a ticket they closed covers:\*\* link to it, say they closed it and on "
                               r"what date, give the same verdict it gave, and ask whether to talk it through anyway "
                               r"\(yes/no\)\. On a no, stop\.")
        self.assertRegex(body, r"Never contradict an unchanged ticket without saying so and why")

    def test_changed_code_is_looked_at_again(self):
        self.assertRegex(self.body(), r"code changed since the ticket:\*\* read it again, say in a line or two what "
                                      r"changed")

    def test_tickets_are_checked_before_the_project_is_searched(self):
        text = self.require(DESIGN_EXISTS)
        self.assertLess(text.index("## Critique Tickets"), text.index("## 1. Where To Look"))


class OneComment(SkillText):
    GROUP = "task-3"

    def test_one_comment_after_the_yes_with_the_picture_and_one_line(self):
        end = flat(self.sec(DESIGN, r"How Every Session"))
        self.assertInOrder(end, [r"Only then ask \"Agree\?\"",
                                 r"On a yes in a session that started from a critique ticket, add one comment to that "
                                 r"ticket, once: the picture .{0,60}and one line",
                                 r"`gh issue comment <number> --body-file <session folder>/comment\.md`",
                                 r"Without GitHub, add it at the end of the ticket's file in `critique/`",
                                 r"Offer `/cross-plan`"], DESIGN)
        self.assertRegex(end, r"the ticket's one comment when the session started from a ticket")

    def test_the_comment_in_critique_is_the_one_exception(self):
        rules = flat(self.sec(DESIGN, r"Non-Negotiables"))
        self.assertRegex(rules, r"Never change a file in the project\..{0,300}The one exception: without GitHub, the "
                                r"one comment on a critique ticket .{0,80}goes in that ticket's file in `critique/`")
        self.assertEqual(len(re.findall(r"(?i)exception", rules)), 1, "more than one exception to the rule")


class RestOfCrossDesign(SkillText):
    GROUP = "task-3"

    @run_scoped
    def test_the_rest_plan_25_owns_is_unchanged(self):
        """Final Verification: plan 25's live runs still pass, because nothing else in /cross-design changed."""
        found = {}
        for full in glob.glob(os.path.join(ROOT, "skills", "cross-design", "**", "*"), recursive=True):
            rel = os.path.relpath(full, ROOT)
            if os.path.isfile(full) and rel not in (DESIGN, DESIGN_EXISTS):
                with open(full, "rb") as handle:
                    found[rel] = hashlib.sha256(handle.read()).hexdigest()
        self.note("found: %r" % found)
        self.assertEqual(found, PLAN_25_OWNS)
