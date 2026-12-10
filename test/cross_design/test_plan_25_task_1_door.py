"""Task 25.1 (plan/plan-25/task-1.md): the door, SKILL.md's routing, the two playbooks for sessions with the user,
the self-updating page, and the rows in the door list and the guides."""
import os
import re

from test.helpers.base import Check, path, section
from test.helpers.plan_25 import FOLDER, NEW, ONE, PAGE, PLAYBOOKS, SKILL, flat, h2

DOORS = "rules/cross-doors.md"
CATALOGUE = "docs/skill-catalogue.md"
PICKING = "docs/picking-a-skill.md"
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


class TheDoor(Check):
    PLAN = "25"
    GROUP = "task-1"

    def test_it_is_a_locked_door_with_no_use_when(self):
        """NN8: disable-model-invocation: true and no "Use when" in its description."""
        fields = frontmatter(self.require(SKILL))
        self.note("frontmatter: %r" % fields)
        self.assertEqual(fields.get("name"), "cross-design")
        self.assertEqual(fields.get("disable-model-invocation"), "true")
        self.assertTrue(fields.get("description"), "no description")
        self.assertIsNone(INVITE.search(fields["description"]), "the description invites starting it by itself")

    def test_door_list_has_its_row_and_no_later_plan_adds_it(self):
        """NN8: rules/cross-doors.md lists /cross-design as a door with its one job."""
        doors = section(self.require(DOORS), r"^The doors$") or ""
        rows = [r for r in doors.splitlines() if r.startswith("|") and "`/cross-design`" in r.split("|")[1]]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "no single door row for /cross-design")
        self.assertRegex(rows[0].split("|")[2], r"(?i)system or architecture question")
        later = [l for l in doors.splitlines() if l.startswith("Later plans add rows")]
        self.assertFalse(any("/cross-design" in l for l in later), "a later plan still adds /cross-design")

    def test_it_reads_the_professional_principle_at_its_start(self):
        """Task 25.1: SKILL.md reads principle-work-like-a-professional at its start (plan 23's 15-line window)."""
        text = self.require(SKILL)
        body = text.split("---", 2)[2].split("\n")[:15]
        self.note("start: %r" % body)
        self.assertIn("principle-work-like-a-professional", "\n".join(body))

    def test_it_routes_to_all_four_playbooks_and_each_exists(self):
        """Task 25.1: SKILL.md links to the four playbooks, and every link opens a real file."""
        text = self.require(SKILL)
        links = set(re.findall(r"\]\((playbooks/[^)]+)\)", text))
        self.note("links: %r" % sorted(links))
        want = {os.path.relpath(p, FOLDER) for p in PLAYBOOKS}
        self.assertEqual(want - links, set(), "SKILL.md does not link these playbooks")
        for rel in links:
            self.assertTrue(os.path.isfile(path(os.path.join(FOLDER, rel))), "%s links %s, which is missing" % (SKILL, rel))

    def test_its_principles_come_in_the_agreed_order(self):
        """Demo 01 spec Rules: the user decides; easy to use beats tidy inside; a lot inside, little to learn;
        design as if known from the start; remove before adding; only real needs; show, don't lecture."""
        body = flat(h2(self.require(SKILL), r"^Principles") or "")
        needles = [r"user decides", r"easy to use beats tidy inside", r"a lot inside, little to learn",
                   r"known from the start", r"remove before adding", r"only real needs", r"show, don't lecture"]
        at = [re.search(n, body, re.I) for n in needles]
        self.note("positions: %r" % [(n, m.start() if m else None) for n, m in zip(needles, at)])
        self.assertNotIn(None, at, "Principles lack: %r" % [n for n, m in zip(needles, at) if not m])
        self.assertEqual([m.start() for m in at], sorted(m.start() for m in at), "Principles are out of order")
        self.assertIn("principle-shaping-or-settled-work", body)


class WrongDoor(Check):
    PLAN = "25"
    GROUP = "task-1"

    def test_not_a_design_question_says_so_names_what_fits_and_stops(self):
        """NN5: a bug, how a screen looks or a step of a plan gets one reply naming what fits, and nothing else."""
        step = flat(h2(self.require(SKILL), r"Is It A Design Question") or "")
        self.note(step)
        self.assertContainsAll(step, [r"\bbug\b", r"how a screen looks", r"step of a plan",
                                      r"one message", r"what fits better", r"haven't done anything",
                                      r"stop\. read no project file beyond this skill and `principle-work-like-a-professional`, and start nothing"],
                               "step 1")
        replies = [r for r in step.split("|") if "haven't done anything" in r]
        self.note("replies: %r" % replies)
        self.assertGreaterEqual(len(replies), 3)
        for reply in replies:
            self.assertRegex(reply, r"`/cross-[a-z]+`|asking for", "a reply names nothing that fits: %r" % reply)

    def test_wrong_door_step_comes_before_any_playbook(self):
        """NN5: the check happens before routing, so a wrong-door request opens no playbook."""
        text = self.require(SKILL)
        self.assertLess(text.index("## 1. Is It A Design Question"), text.index("## 2. Which Kind"))


class SessionsWithTheUser(Check):
    PLAN = "25"
    GROUP = "task-1"

    def test_every_session_ends_on_picture_and_story_before_agree_then_offers_cross_plan(self):
        """NN9 and Final Verification: picture plus a story of one concrete change, then "Agree?", then /cross-plan."""
        end = flat(h2(self.require(SKILL), r"How Every Session") or "")
        self.note(end)
        order = [r"picture plus a short story", r"one concrete change", r"Only then ask \"Agree\?\"",
                 r"Offer `/cross-plan`"]
        at = [re.search(n, end) for n in order]
        self.assertNotIn(None, at, "the ending lacks: %r" % [n for n, m in zip(order, at) if not m])
        self.assertEqual([m.start() for m in at], sorted(m.start() for m in at), "the ending is out of order")
        self.assertContainsAll(end, [r"For the plan", r"code-level sketch", r"in the same chat"], "the ending")

    def test_new_and_one_question_give_the_right_number_of_designs(self):
        """Final Verification: something new gets 2 or 3 really different designs, or 1, also when the designers converge;
        one question gets 2 to 4, or 1."""
        new, one = flat(self.require(NEW)), flat(self.require(ONE))
        self.assertContainsAll(new, [r"2 or 3", r"really different", r"recommended first", r"keep 1", r"all land on one shape, keep 1", r"Never make up a second",
                                     r"good", r"bad"], NEW)
        self.assertContainsAll(one, [r"2 to 4", r"clearly different", r"recommended first", r"give 1"], ONE)

    def test_push_back_once_then_the_users_pick_and_redraw_on_no(self):
        """NN3: one push back on a less organized or harder pick, then theirs; all turned down, ask why and redraw."""
        picks = flat(h2(self.require(NEW), r"The User Picks") or "")
        self.note(picks)
        self.assertContainsAll(picks, [r"less organized or harder to use", r"push back once",
                                       r"go with it", r"never push back on that choice again",
                                       r"turned down:\*\* ask what is wrong", r"draw new ones"], "new.md step 5")
        self.assertIn("playbooks/new.md", flat(h2(self.require(ONE), r"The User Picks") or ""))

    def test_architect_is_used_for_thinking_only(self):
        """NN6: new.md uses only architect's Phase A and B and arena's frame and fan out, keeps designer folders in
        the session folder, never a worktree, and never runs architect's Phase C, D or E. The files it points to exist."""
        design = flat(h2(self.require(NEW), r"^3\. Design") or "")
        self.note(design)
        self.assertContainsAll(design, [r"only Phase A .* and Phase B", r"<session folder>/designer-<n>/",
                                        r"Never a git worktree", r"Never architect's Phase C going straight on, its Phase D or Phase E",
                                        r"only arena's Phase A .* and Phase B .*, never its Phase C .*, D .* or E",
                                        r"principle-use-helpers-on-purpose"], "new.md step 3")
        for rel in re.findall(r"`(\.\./\.\./[^`]+)`", design):
            self.assertTrue(os.path.isfile(path(os.path.normpath(os.path.join(FOLDER, "playbooks", rel)))),
                            "new.md points to %s, which is missing" % rel)


class Guides(Check):
    PLAN = "25"
    GROUP = "task-1"

    def test_catalogue_row_in_the_cross_skills(self):
        text = self.require(CATALOGUE)
        block = text.split("**The cross skills**", 1)[1].split("\n**", 1)[0] if "**The cross skills**" in text else ""
        rows = [r for r in block.splitlines() if "skills/cross-design/SKILL.md" in r]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "no /cross-design row in 'The cross skills'")
        self.assertTrue(os.path.isfile(path("skills/cross-design/SKILL.md")))

    def test_picking_a_skill_row_in_the_skills_you_call_yourself(self):
        body = section(self.require(PICKING), r"^The skills you call yourself$") or ""
        rows = [r for r in body.splitlines() if r.startswith("| `/cross-design`")]
        self.note("rows: %r" % rows)
        self.assertEqual(rows, ["| `/cross-design` | You have a system or architecture question | Designs to choose "
                                "from, or help with one decision, ending on a design you agree on |"])
