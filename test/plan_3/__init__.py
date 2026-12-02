"""Checks of plan/plan-3.md (Decision Tree demo playbook). See test/plan-3-coverage.md.

Shared pieces: the paths the plan names, and TreeCheck, a Check that opens a tree demo in headless Chrome at
1280px from disk and asserts what a user sees (see test/helpers/tree_demo.py)."""
import collections
import os

from test.helpers import tree_demo as td
from test.helpers.base import Check, path

TEMPLATE = "skills/cross-plan/templates/decision-tree-demo.html"
PLAYBOOK = "skills/cross-plan/playbooks-demos/decision-tree.md"
PLAYBOOK_TEMPLATE = "skills/cross-plan/templates/playbook-demo.md"
CROSS_PLAN = "skills/cross-plan/SKILL.md"
POINTER = "If the logic branches (if this, then that, otherwise something else), use `decision-tree.md` instead."
# (file, 1-based line) that gain the pointer sentence at their end (plan `how` and Current Delta).
POINTER_LINES = [("skills/cross-plan/playbooks-demos/spec.md", 4),
                 ("skills/cross-plan/playbooks-demos/interactive-prototype.md", 6),
                 ("skills/cross-plan/playbooks-demos/slides.md", 4)]
# Files plan 3 adds outside plan/ (Road Map file scopes of Tasks 3.1 and 3.2).
NEW_FILES = [TEMPLATE, PLAYBOOK]
# Every file under skills/cross-plan/ that plan 3 changes or adds. Used by plan 1's guards (altered for plan 3).
CROSS_PLAN_DELTA = sorted(NEW_FILES + [f for f, _ in POINTER_LINES])

TEST_DECISION = "plan/plan-3/task-1-demos/01-test-decision-tree.html"
TEST_BEHAVIOR = "plan/plan-3/task-1-demos/02-test-behavior-tree.html"
SAMPLE_1 = "plan/plan-3/task-3-demos/01-cross-plan-revision-loop.html"
SAMPLE_2 = "plan/plan-3/task-3-demos/02-task-agent-loop.html"
PROTOTYPE = "plan/plan-3/demos/01-decision-tree-demo.html"


def spec_of(html_rel):
    return html_rel[:-len(".html")] + ".spec.md"


class TreeCheck(Check):
    PLAN = "3"
    # Classes whose method names repeat in another class of the same Task file their Evidence under
    # <ClassName>.<method>, so one never overwrites the other.
    EVIDENCE_BY_CLASS = False

    def setUp(self):
        super().setUp()
        if self.EVIDENCE_BY_CLASS:
            import shutil
            self._log.close()
            shutil.rmtree(self.evidence_dir)
            self.evidence_dir = os.path.join(os.path.dirname(self.evidence_dir),
                                             "%s.%s" % (type(self).__name__, self._testMethodName))
            if os.path.isdir(self.evidence_dir):
                shutil.rmtree(self.evidence_dir)
            os.makedirs(self.evidence_dir)
            self._log = open(os.path.join(self.evidence_dir, "log.txt"), "w", encoding="utf-8")
            self.note("check: %s.%s" % (type(self).__name__, self._testMethodName))

    # ---- building the page under test -------------------------------------------------------------------
    def template(self):
        return self.require(TEMPLATE)

    def filled(self, data_rel):
        """The finished template filled with the data block of data_rel (a Task 3.1 test demo), saved as Evidence
        and returned as a path to open from disk."""
        template = self.template()
        source = self.require(data_rel)
        self.assertIsNotNone(td.data_block(template), "%s has no tree-data block" % TEMPLATE)
        html = td.fill(template, source)
        self.note("page under test: %s filled with the tree-data block of %s" % (TEMPLATE, data_rel))
        return self.save("page.html", html)

    def sample(self, rel):
        """A worked sample as committed; it must exist."""
        self.require(rel)
        return path(rel)

    def tree_of(self, file_path):
        with open(file_path, encoding="utf-8") as handle:
            html = handle.read()
        d = td.data(html)
        self.assertIsNotNone(d, "%s has no tree-data block" % file_path)
        return td.Tree(d), d

    # ---- driving ----------------------------------------------------------------------------------------
    def assert_walked_behavior_marked(self, page_probe, fresh, data, answers, what):
        """After a walk, the behavior whose answers were walked is the one item marked in the behavior list."""
        i = [p["answers"] for p in data["paths"]].index(answers)
        got = td.selected_behaviors(page_probe, fresh)
        self.note("%s: behaviors marked %r, expected [%d]" % (what, got, i))
        self.assertEqual(got, [i], "%s: behavior %d is not the one marked after the walk" % (what, i + 1))

    def walk(self, page, tree, answers, shot=None):
        """Answer each question the page asks, in the order the tree reaches them, and return the final probe."""
        given = {}
        while True:
            expected = tree.walk(given)
            if expected["pending"] is None:
                break
            node = expected["pending"]
            probe = page.probe()
            self.assertIn(td.label(node), probe["walkText"] or "",
                          "the walk card does not ask %r next" % td.label(node))
            given[node["id"]] = answers[node["id"]]
            self.note("  answer %r -> %r" % (td.label(node), answers[node["id"]]))
            page.answer(answers[node["id"]])
        probe = page.probe()
        if shot:
            page.screenshot(os.path.join(self.evidence_dir, shot))
        return probe, expected

    def assert_walk_state(self, probe, tree, expected, what):
        """The path is highlighted (decision) or the ticked nodes are highlighted with their ✓/✗ (behavior),
        and the outcome is shown in words."""
        want_hot = collections.Counter(tree.by_id[i]["label"] for i in expected["nodes"])
        got_hot = collections.Counter(td.highlighted(probe))
        self.note("  highlighted: %r\n  expected:    %r" % (sorted(got_hot.elements()), sorted(want_hot.elements())))
        self.assertEqual(got_hot, want_hot, "%s: highlighted nodes differ from the path" % what)
        outcome = td.outcome_of(probe)
        self.note("  outcome shown: %r, expected %r" % (outcome, expected["outcome"]))
        self.assertEqual(outcome, expected["outcome"], "%s: outcome in words differs" % what)
        if tree.style == "behavior":
            want = sorted((tree.by_id[i]["label"], "✓" if s == "S" else "✗") for i, s in expected["status"].items())
            got = td.badges(probe)
            self.note("  badges: %r\n  expected: %r" % (got, want))
            self.assertEqual(got, want, "%s: ✓/✗ on ticked nodes differ" % what)

    def assert_no_errors(self, probe, what):
        self.note("%s: page errors %r, external requests %r" % (what, probe.get("errors"), probe.get("external")))
        self.assertEqual(probe.get("errors"), [], "%s: page errors" % what)
        self.assertEqual(probe.get("external"), [], "%s: external requests" % what)

    def assert_readable_at_1280(self, probe, what, must_scroll=None):
        """Node text ≥ 11px; the page never scrolls sideways; the tree scrolls only when it cannot fit at 11px
        (then its text sits at the 11px floor). must_scroll True/False pins the expected case."""
        self.note("%s: min node text %.3fpx, tree scrolls %s, page scrolls %s"
                  % (what, probe["minFont"] or -1, probe["treeScrolls"], probe["pageScrolls"]))
        self.assertIsNotNone(probe["minFont"], "%s: no node text" % what)
        self.assertGreaterEqual(probe["minFont"], 10.95, "%s: node text below 11px" % what)
        self.assertFalse(probe["pageScrolls"], "%s: the page itself scrolls sideways" % what)
        if probe["treeScrolls"]:
            self.assertLess(probe["minFont"], 11.6, "%s: the tree scrolls although it would fit at 11px" % what)
        if must_scroll is not None:
            self.assertEqual(probe["treeScrolls"], must_scroll,
                             "%s: tree area %s sideways" % (what, "does not scroll" if must_scroll else "scrolls"))

    def walk_every_path(self, file_path, data):
        """Walk every real path of the tree by its answer buttons; each lands on its outcome with no errors."""
        tree = td.Tree(data)
        paths = tree.paths()
        self.note("real paths: %d" % len(paths))
        for n, answers in enumerate(paths, 1):
            with td.TreePage(file_path) as page:
                self.note("path %d: %r" % (n, answers))
                probe, expected = self.walk(page, tree, answers, shot="walk-%02d.png" % n)
                self.assert_walk_state(probe, tree, expected, "path %d" % n)
                self.assert_no_errors(probe, "path %d" % n)
        return paths

    def walk_behavior(self, file_path, data, i):
        """Behavior i (0-based) of the data block: walk its answers; check path, outcome, ✓/✗ and no errors."""
        tree = td.Tree(data)
        answers = data["paths"][i]["answers"]
        self.note("behavior %d: %s\nanswers: %r" % (i + 1, data["paths"][i]["text"], answers))
        with td.TreePage(file_path) as page:
            probe, expected = self.walk(page, tree, answers, shot="walk.png")
            self.assert_walk_state(probe, tree, expected, "behavior %d" % (i + 1))
            self.assert_no_errors(probe, "behavior %d" % (i + 1))
        return expected
