"""Task 3.1: Build the tree template (plan/plan-3/task-1.md).

The template is checked by filling it with the data block of each Task 3.1 test demo (as the specs say:
"must hold when the same data is put into the finished template") and driving the result from disk in
headless Chrome at 1280px."""
import json
import os
import re
import unittest

from test.helpers import tree_demo as td
from test.helpers.base import path
from test.helpers.plan_3 import TEMPLATE, TreeCheck, spec_of

# The two Task 3.1 test demos were deleted from plan/plan-3/ in 4e91c8f. These are copies restored from 4e91c8f^,
# unchanged, so the template is still filled with the same data and checked the same way.
TEST_DECISION = "test/fixtures/plan-3/restored/plan/plan-3/task-1-demos/01-test-decision-tree.html"
TEST_BEHAVIOR = "test/fixtures/plan-3/restored/plan/plan-3/task-1-demos/02-test-behavior-tree.html"

CONTROL = ("sequence", "fallback", "parallel", "repeat")


class TemplateFile(TreeCheck):
    GROUP = "task-1"

    def test_template_differs_from_each_test_demo_only_in_the_data_block(self):
        """Final verification: a diff of the template against each test demo, with the data block removed, is
        empty. (The comment that explains the fields sits directly above the block and counts as part of it.)"""
        template = td.without_data_block(self.template())
        for rel in (TEST_DECISION, TEST_BEHAVIOR):
            demo = td.without_data_block(self.require(rel))
            same = template == demo
            self.note("%s outside the data block: %s" % (rel, "identical" if same else "DIFFERENT"))
            if not same:
                import difflib
                diff = "".join(difflib.unified_diff(demo.splitlines(True), template.splitlines(True), rel, TEMPLATE))
                self.save("diff-%s.txt" % os.path.basename(rel), diff)
            self.assertTrue(same, "%s differs from %s outside the tree-data block" % (TEMPLATE, rel))

    def test_data_block_format_placeholder_and_field_comment(self):
        """Final verification: the block holds title, style (decision|behavior), optional onFailure, tree (id, type,
        label with | line breaks, children, answer) and paths (answers, text); it ships with a small placeholder
        example and a comment above it that explains every field."""
        template = self.template()
        found = td.data_block(template)
        self.assertIsNotNone(found, "no <script type=\"application/json\" id=\"tree-data\"> block")
        self.assertRegex(re.search(r"<script\b[^>]*id=[\"']tree-data[\"'][^>]*>", template).group(0),
                         r"type=[\"']application/json[\"']", "the tree-data block is not type=application/json")
        comment, body = found
        self.note("comment above the block:\n%s" % comment)
        d = json.loads(body)
        self.save("data-block.json", json.dumps(d, indent=1, ensure_ascii=False))
        for key in ("title", "style", "tree", "paths"):
            self.assertIn(key, d, "the placeholder data has no %r" % key)
        self.assertIn(d["style"], ("decision", "behavior"))
        self.assertTrue(d["paths"], "the placeholder has no behaviors")
        for p in d["paths"]:
            self.assertEqual(sorted(p), ["answers", "text"], "a path is not {answers, text}: %r" % p)
        n_nodes = len(td.Tree(d).nodes())
        self.note("placeholder nodes: %d" % n_nodes)
        self.assertLessEqual(n_nodes, 12, "the placeholder example is not small")
        self.assertTrue(comment.strip(), "no comment directly above the tree-data block")
        self.assertContainsAll(comment, [r"\btitle\b", r"\bstyle\b", r"\bdecision\b", r"\bbehavior\b", r"\bonFailure\b",
                                         r"\btree\b", r"\bid\b", r"\btype\b", r"\blabel\b", r"\|", r"\bchildren\b",
                                         r"\banswer\b", r"\bpaths\b", r"\banswers\b", r"\btext\b"],
                               "the comment above the tree-data block")
        self.assertContainsAll(comment, [r"question", r"outcome", r"action", r"condition", r"sequence", r"fallback",
                                         r"parallel", r"repeat"], "the comment's list of node types")

    def test_self_contained_no_external_reference(self):
        """Non-negotiable: one self-contained HTML file, no `http` in any src=/href=, no build step."""
        html = self.template()
        refs = td.static_external_refs(html)
        self.note("external references: %r" % refs)
        self.assertEqual(refs, [], "the template references outside files")
        self.assertNotRegex(html, r"<script\b[^>]*\bsrc=", "the template loads a script file")
        self.assertNotRegex(html, r"<link\b[^>]*rel=[\"']?stylesheet", "the template loads a stylesheet file")

    def test_one_tree_per_file_and_no_tabs(self):
        """Task out of scope / plan how: one tree per HTML file, with no tabs."""
        html = self.template()
        self.assertNotRegex(html, r"class=[\"'][^\"']*\btabs?\b|role=[\"']tab", "the template has tabs")
        with td.TreePage(self.save("page.html", html)) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "template.png"))
        self.note("svg elements: %r" % probe.get("svgCount"))
        self.assertEqual(probe.get("svgCount"), 1, "the page draws more or less than one tree")
        self.note("JSON data blocks: %r" % probe.get("dataBlocks"))
        self.assertEqual(probe.get("dataBlocks"), 1, "not exactly one tree-data block")

    def test_template_opens_from_disk_without_errors_and_shows_its_tree(self):
        """No page errors, no external requests, works from file://; every node shows its label."""
        html = self.template()
        tree = td.Tree(td.data(html))
        with td.TreePage(self.save("page.html", html)) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "template.png"))
        self.assert_no_errors(probe, "template")
        shown = sorted(n["label"] for n in probe["nodes"])
        self.note("labels shown: %r" % shown)
        self.assertEqual(shown, sorted(n["label"] for n in tree.nodes()), "node labels shown differ from the data")


class DecisionTestDemo(TreeCheck):
    """plan/plan-3/task-1-demos/01-test-decision-tree.spec.md, on the template filled with that demo's data."""
    GROUP = "task-1"
    EVIDENCE_BY_CLASS = True
    SOURCE = TEST_DECISION

    def page(self):
        return self.filled(self.SOURCE), td.data(self.require(self.SOURCE))

    def behavior(self, i):
        f, d = self.page()
        self.walk_behavior(f, d, i)

    def test_behavior_1_english_urgent_pages_on_call_and_urgent_en_queue(self):
        self.behavior(0)

    def test_behavior_2_english_not_urgent_standard_en_queue(self):
        self.behavior(1)

    def test_behavior_3_spanish_es_queue(self):
        self.behavior(2)

    def test_behavior_4_other_language_auto_translated_standard_en_queue(self):
        self.behavior(3)

    def test_rule_uses_every_decision_node_type(self):
        """Rule: question (with 2 and 3 answers), action and outcome, all drawn with their labels."""
        f, d = self.page()
        tree = td.Tree(d)
        kinds = sorted(set(n["type"] for n in tree.nodes()))
        fanout = sorted(len(n["children"]) for n in tree.nodes() if n["type"] == "question")
        self.note("node types %r, question answer counts %r" % (kinds, fanout))
        self.assertEqual(kinds, ["action", "outcome", "question"])
        self.assertEqual(fanout, [2, 3])
        with td.TreePage(f) as page:
            probe = page.probe()
        self.assertEqual(sorted(n["label"] for n in probe["nodes"]), sorted(n["label"] for n in tree.nodes()))
        self.assertEqual(sorted(probe["answerButtons"]), ["English", "Spanish", "other"],
                         "the first question does not offer its 3 answers")

    def test_rule_counter_reads_4_paths_4_behaviors_check(self):
        f, _ = self.page()
        with td.TreePage(f) as page:
            probe = page.probe()
        self.note("counter: %r" % probe["counter"])
        self.assertEqual(probe["counter"], "4 root-to-leaf paths · 4 behaviors · 1 behavior per path ✓")

    def test_rule_clicking_each_behavior_lights_its_path_and_names_its_outcome(self):
        f, d = self.page()
        tree = td.Tree(d)
        for i, p in enumerate(d["paths"]):
            with td.TreePage(f) as page:
                fresh = page.probe()
                page.click_behavior(i)
                probe = page.probe()
                page.screenshot(os.path.join(self.evidence_dir, "behavior-%d.png" % (i + 1)))
            expected = tree.walk(p["answers"])
            self.note("behavior %d: %s" % (i + 1, p["text"]))
            self.assert_walk_state(probe, tree, expected, "behavior %d" % (i + 1))
            then = td.plain(p["text"]).lower().split("**then**")[-1]
            self.assertIn(expected["outcome"].lower(), then, "behavior %d's then does not name its outcome" % (i + 1))
            self.assertEqual(td.selected_behaviors(probe, fresh), [i], "behavior %d is not the one item marked as selected" % (i + 1))

    def test_rule_1280_text_at_least_11px_and_no_sideways_scroll(self):
        f, _ = self.page()
        with td.TreePage(f) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "1280.png"))
        self.assert_readable_at_1280(probe, "decision test tree", must_scroll=False)

    def test_rule_no_page_errors_no_external_requests(self):
        f, d = self.page()
        self.walk_every_path(f, d)

    def test_example_walk_english_yes_urgent_en_queue_path_1(self):
        f, d = self.page()
        with td.TreePage(f) as page:
            fresh = page.probe()
            probe, expected = self.walk(page, td.Tree(d), {"q1": "English", "q2": "yes"}, shot="walk.png")
        self.assertEqual(td.outcome_of(probe), "Urgent EN queue")
        self.assert_walked_behavior_marked(probe, fresh, d, {"q1": "English", "q2": "yes"}, "English → yes")
        self.assertEqual(d["paths"][0]["answers"], {"q1": "English", "q2": "yes"}, "this walk is not path 1")
        self.assert_walk_state(probe, td.Tree(d), expected, "English → yes")

    def test_example_walk_other_standard_en_queue_path_4(self):
        f, d = self.page()
        with td.TreePage(f) as page:
            fresh = page.probe()
            probe, expected = self.walk(page, td.Tree(d), {"q1": "other"}, shot="walk.png")
        self.assertEqual(td.outcome_of(probe), "Standard EN queue")
        self.assert_walked_behavior_marked(probe, fresh, d, {"q1": "other"}, "other")
        self.assertEqual(d["paths"][3]["answers"], {"q1": "other"}, "this walk is not path 4")
        self.assert_walk_state(probe, td.Tree(d), expected, "other")

    def test_example_remove_one_behavior_turns_the_counter_red(self):
        assert_counter_red_when_a_behavior_is_removed(self, self.SOURCE)

    def test_visual_walks_match_test_demo_01(self):
        """Visual: the filled template and demo 01, side by side at the same points (start, each example walk)."""
        visual_side_by_side(self, self.SOURCE, [{"q1": "English", "q2": "yes"}, {"q1": "other"}])


class BehaviorTestDemo(TreeCheck):
    """plan/plan-3/task-1-demos/02-test-behavior-tree.spec.md, on the template filled with that demo's data."""
    GROUP = "task-1"
    EVIDENCE_BY_CLASS = True
    SOURCE = TEST_BEHAVIOR

    def page(self):
        return self.filled(self.SOURCE), td.data(self.require(self.SOURCE))

    def behavior(self, i):
        f, d = self.page()
        self.walk_behavior(f, d, i)

    def test_behavior_1_no_open_pr_loop_stops(self):
        self.behavior(0)

    def test_behavior_2_lint_and_tests_pass_merges(self):
        self.behavior(1)

    def test_behavior_3_lint_passes_tests_fail_requests_changes(self):
        self.behavior(2)

    def test_behavior_4_lint_fails_tests_pass_requests_changes(self):
        self.behavior(3)

    def test_behavior_5_both_fail_requests_changes(self):
        self.behavior(4)

    def test_rule_uses_every_behavior_node_type(self):
        f, d = self.page()
        tree = td.Tree(d)
        kinds = sorted(set(n["type"] for n in tree.nodes()))
        self.note("node types %r" % kinds)
        self.assertEqual(kinds, ["action", "condition", "fallback", "parallel", "repeat", "sequence"])
        with td.TreePage(f) as page:
            probe = page.probe()
        self.assertEqual(sorted(n["label"] for n in probe["nodes"]), sorted(n["label"] for n in tree.nodes()))

    def _walk(self, answers, shot, marked=False):
        f, d = self.page()
        tree = td.Tree(d)
        with td.TreePage(f) as page:
            fresh = page.probe()
            probe, expected = self.walk(page, tree, answers, shot=shot)
        self.assert_walk_state(probe, tree, expected, repr(answers))
        if marked:
            self.assert_walked_behavior_marked(probe, fresh, d, answers, repr(answers))
        return dict(td.badges(probe)), probe

    def test_rule_sequence_stops_at_its_first_failing_child(self):
        """Open PR = no: the outer sequence fails at its condition; nothing after it is ticked."""
        shown, probe = self._walk({"c0": "no"}, "sequence.png")
        self.note("badges: %r" % shown)
        self.assertEqual(shown.get("Open pull|request?"), "✗")
        self.assertEqual(shown.get("→ Sequence"), "✗")
        for label in ("? Fallback", "⇉ Parallel", "Lint passes?", "Tests pass?", "Merge it", "Request changes"):
            self.assertNotIn(label, shown, "%s was ticked after the sequence failed" % label)

    def test_rule_fallback_stops_at_its_first_succeeding_child(self):
        """Lint and tests pass: the fallback's first child succeeds, so "Request changes" is never ticked."""
        shown, probe = self._walk({"c0": "yes", "c1": "yes", "c2": "yes"}, "fallback.png")
        self.assertEqual(shown.get("? Fallback"), "✓")
        self.assertEqual(shown.get("Merge it"), "✓")
        self.assertNotIn("Request changes", shown, "the fallback ticked a child after one succeeded")

    def test_rule_parallel_ticks_all_children_and_succeeds_only_if_all_succeed(self):
        """Lint fails, tests pass: both conditions are ticked (all children), and the parallel node fails."""
        shown, probe = self._walk({"c0": "yes", "c1": "no", "c2": "yes"}, "parallel-fail.png")
        self.assertEqual(shown.get("Lint passes?"), "✗")
        self.assertEqual(shown.get("Tests pass?"), "✓", "the parallel node stopped at its first failure")
        self.assertEqual(shown.get("⇉ Parallel"), "✗")
        shown, probe = self._walk({"c0": "yes", "c1": "yes", "c2": "yes"}, "parallel-pass.png")
        self.assertEqual(shown.get("⇉ Parallel"), "✓")

    def test_rule_repeat_ticks_its_child_again_until_it_fails(self):
        """A succeeding tick says it repeats; a failing tick ends the loop with the onFailure text."""
        shown, probe = self._walk({"c0": "yes", "c1": "yes", "c2": "yes"}, "repeat-again.png")
        self.assertEqual(td.outcome_of(probe), "Merge it, then ↺ repeat with the next tick.")
        self.assertEqual(shown.get("↺ Repeat"), "✓")
        shown, probe = self._walk({"c0": "no"}, "repeat-stops.png")
        self.assertEqual(td.outcome_of(probe), "Loop stops: no open pull requests.")
        self.assertEqual(shown.get("↺ Repeat"), "✗")

    def test_rule_each_ticked_node_shows_success_or_failure(self):
        f, d = self.page()
        tree = td.Tree(d)
        for n, answers in enumerate(tree.paths(), 1):
            with td.TreePage(f) as page:
                probe, expected = self.walk(page, tree, answers)
            ticked = sorted(tree.by_id[i]["label"] for i in expected["status"])
            self.note("path %d: ticked %r, badges %r" % (n, ticked, td.badges(probe)))
            self.assertEqual(sorted(l for l, _ in td.badges(probe)), ticked, "path %d: a ticked node has no ✓/✗" % n)

    def test_rule_counter_reads_5_paths_5_behaviors_check(self):
        f, _ = self.page()
        with td.TreePage(f) as page:
            probe = page.probe()
        self.note("counter: %r" % probe["counter"])
        self.assertEqual(probe["counter"], "5 root-to-leaf paths · 5 behaviors · 1 behavior per path ✓")

    def test_rule_1280_text_at_least_11px_only_tree_area_scrolls(self):
        f, _ = self.page()
        with td.TreePage(f) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "1280.png"))
        self.assert_readable_at_1280(probe, "behavior test tree")

    def test_rule_no_page_errors_no_external_requests(self):
        f, d = self.page()
        self.walk_every_path(f, d)

    def test_example_walk_yes_yes_no_requests_changes_path_3(self):
        shown, probe = self._walk({"c0": "yes", "c1": "yes", "c2": "no"}, "walk.png", marked=True)
        self.assertEqual(shown.get("⇉ Parallel"), "✗")
        self.assertIn(("→ Sequence", "✗"), td.badges(probe), "the inner sequence is not ✗")
        self.assertEqual(shown.get("? Fallback"), "✓")
        self.assertEqual(td.outcome_of(probe), "Request changes, then ↺ repeat with the next tick.")
        self.assertEqual(td.data(self.require(self.SOURCE))["paths"][2]["answers"], {"c0": "yes", "c1": "yes", "c2": "no"})

    def test_example_walk_no_loop_stops_path_1(self):
        shown, probe = self._walk({"c0": "no"}, "walk.png", marked=True)
        self.assertEqual(td.outcome_of(probe), "Loop stops: no open pull requests.")
        self.assertEqual(td.data(self.require(self.SOURCE))["paths"][0]["answers"], {"c0": "no"})

    def test_example_remove_one_behavior_turns_the_counter_red(self):
        assert_counter_red_when_a_behavior_is_removed(self, self.SOURCE)

    def test_visual_walks_match_test_demo_02(self):
        visual_side_by_side(self, self.SOURCE, [{"c0": "yes", "c1": "yes", "c2": "no"}, {"c0": "no"}])


class TemplateBehavior(TreeCheck):
    """Template rules that no single test demo owns."""
    GROUP = "task-1"

    def test_counter_flags_missing_orphan_and_duplicate_behaviors_in_red(self):
        """Final verification: ✓ only when each path has exactly one behavior and each behavior matches a path;
        otherwise red, naming paths without a behavior, behaviors without a path, and duplicates."""
        template = self.template()
        d = td.data(self.require(TEST_DECISION))
        cases = {
            "orphan": dict(d, paths=d["paths"] + [{"answers": {"q1": "French"}, "text": "orphan"}]),
            "duplicate": dict(d, paths=d["paths"] + [dict(d["paths"][0])]),
        }
        for name, data in cases.items():
            html = td.fill(template, '<script type="application/json" id="tree-data">%s</script>' % json.dumps(data))
            with td.TreePage(self.save("%s.html" % name, html)) as page:
                probe = page.probe()
                page.screenshot(os.path.join(self.evidence_dir, "%s.png" % name))
            self.note("%s: counter %r colour %r" % (name, probe["counter"], probe["counterColour"]))
            self.assertIn("✗", probe["counter"] or "", "%s: the counter does not show ✗" % name)
            self.assertNotIn("✓", probe["counter"] or "")
            self.assertTrue(is_red(probe["counterColour"]), "%s: the counter is not red" % name)
            if name == "orphan":
                self.assertRegex(probe["counter"], r"\b1 behaviou?r\(?s?\)? without a path")
            else:
                self.assertRegex(probe["counter"], r"\b1 duplicate")

    def test_node_colours_follow_docs_images(self):
        """Amber pills for questions and conditions, blue for actions, green for outcomes, purple for control
        nodes, with the exact fill/stroke pairs of docs/images/build.py."""
        palette = td.docs_palette(self.require(td.DOCS_PALETTE))
        want = {"question": palette["you"], "condition": palette["you"], "action": palette["step"],
                "outcome": palette["file"]}
        for t in CONTROL:
            want[t] = palette["judge"]
        self.note("palette from %s: %r" % (td.DOCS_PALETTE, want))
        for rel in (TEST_DECISION, TEST_BEHAVIOR):
            check_colours(self, self.filled(rel), td.data(self.require(rel)), want)


def is_red(colour):
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)", colour or "")
    return bool(m) and int(m.group(1)) > 150 and int(m.group(2)) < 100 and int(m.group(3)) < 100


def check_colours(check, file_path, data, want):
    tree = td.Tree(data)
    with td.TreePage(file_path) as page:
        page.start_over()
        probe = page.probe()
    by_label = {}
    for n in tree.nodes():
        by_label.setdefault(n["label"], set()).add(n["type"])
    for shown in probe["nodes"]:
        for t in by_label.get(shown["label"], ()):
            fill, stroke = want[t]
            check.note("%-30s %-10s fill %s stroke %s rx %s" % (shown["label"], t, shown["fill"], shown["stroke"], shown["rx"]))
            check.assertEqual(shown["fill"], td.rgb(fill), "%s (%s) fill" % (shown["label"], t))
            pill = shown["rx"] >= shown["height"] / 2 - 0.5
            check.assertEqual(pill, t in ("question", "condition"), "%s (%s): pill shape" % (shown["label"], t))
    plain_nodes = [n for n in probe["nodes"] if n["label"] not in td.highlighted(probe) and n["dash"] in ("none", "")]
    for shown in plain_nodes:
        types = by_label.get(shown["label"], set())
        if len(types) == 1:
            check.assertEqual(shown["stroke"], td.rgb(want[next(iter(types))][1]), "%s outline" % shown["label"])


def assert_counter_red_when_a_behavior_is_removed(check, source_rel):
    """Example: remove one behavior from the data block -> counter red `✗ 1 path(s) without a behavior …`."""
    d = td.data(check.require(source_rel))
    template = check.template()
    data = dict(d, paths=d["paths"][1:])
    html = td.fill(template, '<script type="application/json" id="tree-data">%s</script>' % json.dumps(data))
    with td.TreePage(check.save("one-behavior-removed.html", html)) as page:
        probe = page.probe()
        page.screenshot(os.path.join(check.evidence_dir, "counter-red.png"))
    check.note("counter: %r colour %r" % (probe["counter"], probe["counterColour"]))
    check.assertRegex(probe["counter"] or "", r"✗ 1 path\(s\) without a behavior")
    check.assertTrue(is_red(probe["counterColour"]), "the counter is not red")


def visual_side_by_side(check, source_rel, walks):
    """Screenshots of the filled template next to the demo it must match, at the start and after each walk."""
    real = check.filled(source_rel)
    tree = td.Tree(td.data(check.require(source_rel)))
    demo = path(source_rel)
    for name, f in (("real", real), ("demo", demo)):
        with td.TreePage(f) as page:
            probe = page.probe()
            page.screenshot(os.path.join(check.evidence_dir, "%s-0-start.png" % name))
            check.assert_no_errors(probe, "%s start" % name)
        for k, answers in enumerate(walks, 1):
            with td.TreePage(f) as page:
                probe, expected = check.walk(page, tree, answers, shot="%s-%d-walk.png" % (name, k))
                check.note("%s walk %d %r -> %r" % (name, k, answers, td.outcome_of(probe)))
                check.assert_walk_state(probe, tree, expected, "%s walk %d" % (name, k))
    check.note("compare real-*.png with demo-*.png in this folder")


if __name__ == "__main__":
    unittest.main()
