"""Task 25.2 (plan/plan-25/task-2.md): "is this a mess?" looks where things keep changing and opens the page with
at most 5 improvements, most important first, or "Nothing is wrong"."""
import re

from test.helpers.base import Check
from test.helpers.plan_25 import EXISTS, PAGE, SKILL, flat, h2


class WhereItLooks(Check):
    PLAN = "25"
    GROUP = "task-2"

    def test_a_named_part_only_that_part_otherwise_weighted_by_git_history(self):
        """Task 25.2 How: a named part, only that part; no part named, the whole project weighted by how often git
        history shows each part changing, read-only."""
        look = flat(h2(self.require(EXISTS), r"Where To Look") or "")
        self.note(look)
        self.assertContainsAll(look, [r"A part is named:\*\* look only at that part",
                                      r"No part is named:\*\* look at the whole project",
                                      r"most weight on what changes most", r"git history, read-only",
                                      r"git log [^`]*--name-only", r"no git history, weigh every part the same"],
                               "exists.md step 1")

    def test_a_fresh_agent_walks_the_code_and_writes_nothing(self):
        """Task 25.2 How: a fresh agent walks the code, read only, most-changed parts first."""
        walk = flat(h2(self.require(EXISTS), r"Walk The Code") or "")
        self.note(walk)
        self.assertContainsAll(walk, [r"fresh agent with its own context", r"most-changed parts first",
                                      r"read only and write nothing", r"real files",
                                      r"principle-use-helpers-on-purpose"], "exists.md step 2")


class AtMostFive(Check):
    PLAN = "25"
    GROUP = "task-2"

    def test_at_most_five_most_important_first_or_nothing_is_wrong(self):
        """NN4: at most 5 improvements, most important first, never padded, and "Nothing is wrong" when none is worth it."""
        choose = flat(h2(self.require(EXISTS), r"^3\. Choose") or "")
        self.note(choose)
        self.assertContainsAll(choose, [r"Keep at most 5", r"Most important first", r"\"Nothing is wrong\"",
                                        r"Never pad the list", r"real files"], "exists.md step 3")
        self.assertNotRegex(choose, r"(?i)at least \d|exactly \d", "a minimum number of improvements invites padding")

    def test_the_page_has_where_it_looked_the_big_picture_and_now_after_story_cards(self):
        """Demo 02: where it looked, the big picture, numbered cards with now, after and a story, or "What I found"."""
        page = flat(h2(self.require(EXISTS), r"^4\. The Page") or "")
        self.note(page)
        self.assertContainsAll(page, [r"Where I looked", r"The big picture", r"most important first",
                                      r"a now and an after picture", r"story of one concrete change",
                                      r"What I found:\*\* \"Nothing is wrong\"", r"page is temporary and nothing changed",
                                      r"which one to talk through"], "exists.md step 4")
        template = self.require(PAGE)
        for section_id in ("looked", "big-picture", "choices", "nothing"):
            self.assertRegex(template, r'<section id="%s"' % section_id, "the page template lacks #%s" % section_id)


class NoGlossaryOrRecords(Check):
    PLAN = "25"
    GROUP = "task-2"

    def test_talking_one_through_goes_on_as_new_and_never_offers_glossary_or_records(self):
        """Task 25.2 How and NN1: picking one goes on as new.md does; Matt Pocock's glossary and decision record
        offers are dropped."""
        text = self.require(EXISTS)
        through = flat(h2(text, r"Talk One Through") or "")
        self.note(through)
        self.assertContainsAll(through, [r"playbooks/new\.md", r"end as `SKILL\.md` says",
                                         r"Never offer to write glossary words or a decision record"], "exists.md step 5")
        offers = [l for l in text.splitlines()
                  if re.search(r"(?i)\b(offer|write|add|update)\b.*\b(glossary|decision record|ADR)", l)
                  and not re.search(r"(?i)\b(never|without|no)\b", l)]
        self.note("offers: %r" % offers)
        self.assertEqual(offers, [], "exists.md offers glossary words or decision records")

    def test_skill_routes_what_exists_here(self):
        rows = [r for r in (h2(self.require(SKILL), r"Which Kind") or "").splitlines() if "playbooks/exists.md" in r]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1)
        self.assertRegex(rows[0], r"is this a mess")
