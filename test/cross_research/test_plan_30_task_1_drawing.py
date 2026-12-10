"""Task 30.1 (plan/plan-30/task-1.md): every camp, way or direction explained in full starts with a plain-text
drawing block of one of four kinds. Nothing else in plan 27's layout files or methods changes (must-have 7)."""
import difflib
import os
import re
import unittest

from test.helpers.base import Check, baseline, path
from test.helpers.plan_5 import flat, h2_body, h2_headings
from test.helpers.plan_30 import (BEST_TEMPLATE, DRAWINGS, KEPT_TEMPLATES, KINDS, LAYOUTS, METHODS, OPTIONS_TEMPLATE, RULES,
                          drawing_problems, drawings_in)

THIS = "test/cross_research/test_plan_30_task_1_drawing.py"
KIND_RULES = {
    "steps": r"`steps`: .{0,80}One line of items joined by `->`",
    "tree": r"`tree`: .{0,80}One item per line, indented by two spaces per level",
    "before-after": r"`before-after`: .{0,60}Exactly two lines, the first starting `before:` and the second `after:`",
    "screen": r"`screen`: .{0,80}One line per row, with each box written as `\[ text \]`",
}


class DrawingBlockRules(Check):
    PLAN = "30"
    GROUP = "task-1"

    def block(self):
        text = self.require(RULES)
        self.assertIn("Drawing Block", h2_headings(text), "no ## Drawing Block section in %s" % RULES)
        return h2_body(text, "Drawing Block")

    def test_the_four_kinds_are_exactly_steps_tree_before_after_and_screen(self):
        """FV: the four kinds are exactly steps, tree, before-after and screen, written as the spec says."""
        block = self.block()
        self.note(block)
        self.assertContainsAll(block, list(KIND_RULES.values()) + [r"one of exactly these four",
                                                                   r"```` ```drawing <kind> ````"], RULES)
        named = re.findall(r"^  \* `([\w-]+)`:", block, re.M)
        self.note("kinds listed: %r" % named)
        self.assertEqual(named, KINDS)

    def test_who_gets_one_and_who_does_not(self):
        """Spec Behaviors: camps in full, the one way when nearly everyone agrees, each options way and each
        brainstorm direction get one, first. A one-line disagreement, a one-fact answer and a hardly-anyone
        part get none. It shows only what How it works says, and one disagreement uses one kind."""
        self.assertContainsAll(flat(self.block()), [
            r"Every camp explained in full, the one way when nearly everyone agrees, each way of an options section, "
            r"and each direction when brainstorming", r"It comes first",
            r"A disagreement given one line, a one-fact answer and a part where hardly anyone has written about it "
            r"get no drawing block", r"Only what that camp's \"How it works\" says, never anything new",
            r"uses the same kind"], RULES)

    def test_the_example_in_the_rules_follows_its_own_kind(self):
        found = drawings_in(self.block())
        self.note("examples: %r" % found)
        self.assertTrue(found, "the Drawing Block section has no example block")
        for kind, body in found:
            self.assertEqual(drawing_problems(kind, body), [], body)

    def test_camp_block_puts_the_drawing_before_how_it_works(self):
        """How: the drawing part is added once, where plan 27 defines a camp's parts, before How it works."""
        camp = h2_body(self.require(RULES), "Camp Block")
        self.note(camp)
        at_name, at_drawing, at_how = (camp.find(s) for s in ("**Camp <n>: <a short name>**", "<its drawing block>",
                                                               "- How it works:"))
        self.assertTrue(0 <= at_name < at_drawing < at_how, "order: name %d, drawing %d, how %d"
                        % (at_name, at_drawing, at_how))
        self.assertIn("after its drawing block (`## Drawing Block`)", camp)

    def test_the_checklist_asks_for_the_drawing(self):
        checks = flat(h2_body(self.require(RULES), "Checks"))
        self.assertContainsAll(checks, [r"starts with a drawing block of one of the four kinds"], RULES)


class LayoutsPointToIt(Check):
    PLAN = "30"
    GROUP = "task-1"

    def test_best_practice_layout_draws_directions_and_points_to_the_rules(self):
        text = self.require(BEST_TEMPLATE)
        directions = text.split("#### Directions people take", 1)[1]
        self.note(directions[:300])
        self.assertLess(directions.find("<the direction's drawing block>"),
                        directions.find("<Finding F<n>: one direction"), "the drawing does not come first")
        self.assertGreaterEqual(directions.find("<the direction's drawing block>"), 0)
        self.assertContainsAll(flat(text), [r"each direction when brainstorming and the one way when nearly everyone "
                                            r"agrees", r"\.\./cross-research/source-rules\.md \(## Drawing Block\)"],
                               BEST_TEMPLATE)

    def test_options_layout_draws_each_way_first(self):
        text = self.require(OPTIONS_TEMPLATE)
        way = text.split("#### A · <the way> ✔ pick for you", 1)[1]
        self.assertLess(way.find("<the way's drawing block>"), way.find("How it works:"))
        self.assertGreaterEqual(way.find("<the way's drawing block>"), 0)
        self.assertContainsAll(flat(text), [r"each way starts with its drawing block, before its five lines, and "
                                            r"every way uses the same kind",
                                            r"\.\./cross-research/source-rules\.md \(## Drawing Block\)"],
                               OPTIONS_TEMPLATE)


class OnlyTheDrawingChanges(Check):
    """Must-have 7: what a report says, and its order, are plan 27's. The only change to plan 27's layout files
    and methods is the drawing part and its rules."""
    PLAN = "30"
    GROUP = "task-1"

    def changes(self, rel):
        old, new = baseline("30", rel).splitlines(), self.require(rel).splitlines()
        out = []
        drawing_section = set()
        inside = False
        for i, line in enumerate(new):
            if line.startswith("## "):
                inside = line == "## Drawing Block"
            if inside:
                drawing_section.add(i)
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if op != "equal":
                out.append((op, old[a1:a2], [(j, new[j]) for j in range(b1, b2)], drawing_section))
        return out

    def test_every_change_is_the_drawing_part_or_its_rules(self):
        bad = {}
        for rel in LAYOUTS:
            for op, removed, added, section in self.changes(rel):
                self.note("%s %s\n  - %r\n  + %r" % (rel, op, removed, [l for _, l in added]))
                if op == "delete":
                    bad.setdefault(rel, []).append(("deleted", removed))
                for j, line in added:
                    if j not in section and not re.search(r"drawing", line, re.I) and line.strip():
                        bad.setdefault(rel, []).append(("not about the drawing", line))
                if op == "replace" and len(removed) != 1:
                    bad.setdefault(rel, []).append(("replaced more than one line", removed))
        self.assertEqual(bad, {}, "changes that are not the drawing part: %r" % bad)

    def test_replaced_lines_keep_every_old_word_in_order(self):
        """A changed line only gains words: the old line's text is kept, in order, in the new one."""
        bad = []
        for rel in LAYOUTS:
            for op, removed, added, _ in self.changes(rel):
                if op != "replace":
                    continue
                new_text = " ".join(l for _, l in added)
                at = 0
                for word in removed[0].split():
                    at = new_text.find(word.rstrip(".,:;"), at)
                    if at < 0:
                        bad.append((rel, removed[0]))
                        break
                    at += len(word)
        self.note("lines that lost words: %r" % bad)
        self.assertEqual(bad, [])

    def test_methods_and_the_four_kept_layouts_are_byte_for_byte_plan_27s(self):
        same = {rel: self.require(rel) == baseline("30", rel) for rel in METHODS + KEPT_TEMPLATES}
        self.note("unchanged: %r" % same)
        self.assertEqual([r for r, ok in same.items() if not ok], [])


class SampleDrawings(Check):
    """How: sample text for the four kinds lives in test/helpers/plan_30.py, and Task 30.2 reuses it."""
    PLAN = "30"
    GROUP = "task-1"

    def test_one_sample_per_kind_and_each_follows_its_rules(self):
        self.assertEqual(sorted(DRAWINGS), sorted(KINDS))
        for kind, body in DRAWINGS.items():
            self.note("%s:\n%s" % (kind, body))
            self.assertEqual(drawing_problems(kind, body), [], kind)

    def test_the_rule_reader_rejects_broken_blocks(self):
        broken = {"steps": 'Tap "Sign in" Fingerprint', "tree": "recipes/\n mains/",
                  "before-after": "before: a", "screen": "Sign in with fingerprint", "map": "x -> y"}
        for kind, body in broken.items():
            problems = drawing_problems(kind, body)
            self.note("%s %r -> %r" % (kind, body, problems))
            self.assertTrue(problems, "%s %r passed" % (kind, body))


class NoResearchRuns(Check):
    """Must-have 1: no test, Check or build step of this plan runs /cross-research, find-best-practice or
    research-options."""
    PLAN = "30"
    GROUP = "task-1"

    def test_no_plan_30_file_starts_a_model_or_names_a_research_skill_in_a_command(self):
        bad = []
        roots = [path("test/cross_research"), path("test/helpers"), path("skills/cross-research/report-page")]
        for root in roots:
            for dirpath, _, files in os.walk(root):
                for f in files:
                    rel = os.path.relpath(os.path.join(dirpath, f), path(""))
                    if not f.endswith((".py", ".html", ".sh")) or rel == THIS:
                        continue
                    if rel.startswith("test/") and "plan_30" not in f:
                        continue
                    with open(os.path.join(dirpath, f), encoding="utf-8") as handle:
                        text = handle.read()
                    if re.search(r"""\[\s*["']claude["']|["']claude -p\b|research_run""", text):
                        bad.append((rel, "starts a model or a research run"))
                    for line in text.splitlines():
                        if re.search(r"subprocess\.|os\.system|Popen|webbrowser", line) and \
                                any(s in line for s in ("/cross-research", "find-best-practice", "research-options",
                                                        "cross-research-chef")):
                            bad.append((rel, line.strip()))
        self.note("bad: %r" % bad)
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
