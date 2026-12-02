"""Task 3.3: Make the two worked samples (plan/plan-3/task-3.md, spec
plan/plan-3/task-3-demos/03-sample-contents.spec.md).

Each sample is opened from disk in headless Chrome at 1280px and walked through its answer buttons."""
import os
import re
import unittest

from test.helpers import tree_demo as td
from test.helpers.base import section
from test.plan_3 import CROSS_PLAN, SAMPLE_1, SAMPLE_2, TEMPLATE, TreeCheck, spec_of

CONTENTS_SPEC = "plan/plan-3/task-3-demos/03-sample-contents.spec.md"
CONTROL = ("sequence", "fallback", "parallel", "repeat")


def norm(text):
    text = text.replace("|", " ")
    text = re.sub(r"[‘’“”\"']", "'", text)
    return re.sub(r"\s+", " ", text).strip()


def shape(node):
    """(type, label) for leaves and questions/conditions/actions; control nodes by type only."""
    label = None if node["type"] in CONTROL else norm(node["label"])
    kids = node.get("children", [])
    return (node["type"], label, node.get("answer"), tuple(shape(c) for c in kids))


def chain(*items):
    """A decision-tree chain of (type, label) where each node is the only child of the one before."""
    node = None
    for t, l in reversed(items):
        node = (t, norm(l), None, (node,) if node else ())
    return node


class SampleCheck(TreeCheck):
    GROUP = "task-3"
    EVIDENCE_BY_CLASS = True
    SAMPLE = None
    N_PATHS = None

    def opened(self):
        f = self.sample(self.SAMPLE)
        return f, td.data(self.require(self.SAMPLE))

    def contents_behaviors(self):
        """Sample <n>'s behaviors in 03-sample-contents.spec.md (the bullets after its **Sample <n>:** line)."""
        body = section(self.require(CONTENTS_SPEC), r"^Behaviors\s*$", level=2)
        n = 1 if self.SAMPLE == SAMPLE_1 else 2
        part = re.split(r"^\*\*Sample \d:\*\*", body, flags=re.M)[n]
        return [td.plain(l) for l in part.splitlines() if re.match(r"^\s*[-*]\s+", l)]

    def run_differs_only_in_data_block(self):
        template = td.without_data_block(self.require(TEMPLATE))
        sample = td.without_data_block(self.require(self.SAMPLE))
        same = template == sample
        self.note("%s outside the data block equals %s: %s" % (self.SAMPLE, TEMPLATE, same))
        if not same:
            import difflib
            self.save("diff.txt", "".join(difflib.unified_diff(template.splitlines(True), sample.splitlines(True),
                                                               TEMPLATE, self.SAMPLE)))
        self.assertTrue(same, "%s differs from the template outside the tree-data block" % self.SAMPLE)

    def run_behaviors_match_word_for_word(self):
        """The sample's .spec.md Behaviors, its data block behaviors and 03-sample-contents.spec.md's list are the
        same, word for word (markup normalised: <b>x</b> = **x**)."""
        _, d = self.opened()
        in_data = [td.plain(p["text"]) for p in d["paths"]]
        in_spec = td.spec_behaviors(self.require(spec_of(self.SAMPLE)))
        wanted = self.contents_behaviors()
        self.note("data block:\n  %s\nsample spec:\n  %s\n03-sample-contents:\n  %s"
                  % ("\n  ".join(in_data), "\n  ".join(in_spec or []), "\n  ".join(wanted)))
        self.assertEqual(in_spec, in_data, "the sample spec's Behaviors differ from its data block")
        self.assertEqual(in_data, wanted, "the behaviors differ from 03-sample-contents.spec.md")

    def run_spec_follows_spec_md(self):
        text = self.require(spec_of(self.SAMPLE))
        got = [l.strip() for l in text.splitlines() if re.match(r"^#{1,2}\s", l)]
        self.note("spec headings: %r" % got)
        self.assertRegex(got[0] if got else "", r"^# Spec: \S")
        self.assertEqual(got[1:], ["## Behaviors", "## Rules", "## Examples", "## Not shown in the demo"])

    def run_counter(self):
        f, _ = self.opened()
        with td.TreePage(f) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "start.png"))
        self.note("counter: %r" % probe["counter"])
        n = self.N_PATHS
        self.assertEqual(probe["counter"], "%d root-to-leaf paths · %d behaviors · 1 behavior per path ✓" % (n, n))

    def run_every_path(self):
        f, d = self.opened()
        paths = self.walk_every_path(f, d)
        self.assertEqual(len(paths), self.N_PATHS)

    def run_behavior(self, i):
        f, d = self.opened()
        self.assertEqual(len(d["paths"]), self.N_PATHS, "the sample does not have %d behaviors" % self.N_PATHS)
        self.assertEqual(td.plain(d["paths"][i]["text"]), self.contents_behaviors()[i],
                         "behavior %d is not the one 03-sample-contents.spec.md gives" % (i + 1))
        return self.walk_behavior(f, d, i)

    def run_click_and_start_over(self):
        """Global spec: clicking a behavior lights up its path; "Start over" clears all highlighting and answers."""
        f, d = self.opened()
        tree = td.Tree(d)
        for i, p in enumerate(d["paths"]):
            with td.TreePage(f) as page:
                fresh = page.probe()
                page.click_behavior(i)
                probe = page.probe()
                page.screenshot(os.path.join(self.evidence_dir, "behavior-%d.png" % (i + 1)))
                self.note("behavior %d clicked" % (i + 1))
                self.assert_walk_state(probe, tree, tree.walk(p["answers"]), "behavior %d" % (i + 1))
                self.assertEqual(td.selected_behaviors(probe, fresh), [i], "behavior %d is not marked as picked" % (i + 1))
                page.start_over()
                after = page.probe()
                page.screenshot(os.path.join(self.evidence_dir, "behavior-%d-start-over.png" % (i + 1)))
            self.note("after Start over: highlighted %r, badges %r, outcome %r"
                      % (td.highlighted(after), td.badges(after), td.outcome_of(after)))
            self.assertEqual(td.highlighted(after), td.highlighted(fresh), "Start over left highlighting")
            self.assertEqual(td.badges(after), td.badges(fresh), "Start over left ✓/✗ badges")
            self.assertIsNone(td.outcome_of(after), "Start over left an outcome")
            self.assertEqual(td.selected_behaviors(after, fresh), [], "Start over left a behavior picked")
            self.assertEqual(after["walkText"], fresh["walkText"], "Start over did not clear the answers")

    def run_readable(self, must_scroll=None):
        f, _ = self.opened()
        with td.TreePage(f) as page:
            probe = page.probe()
            page.screenshot(os.path.join(self.evidence_dir, "1280.png"))
        self.assert_readable_at_1280(probe, self.SAMPLE, must_scroll=must_scroll)
        return probe

    def run_colours(self):
        from test.plan_3.test_task_1_template import check_colours
        palette = td.docs_palette(self.require(td.DOCS_PALETTE))
        want = {"question": palette["you"], "condition": palette["you"], "action": palette["step"],
                "outcome": palette["file"]}
        want.update({t: palette["judge"] for t in CONTROL})
        f, d = self.opened()
        check_colours(self, f, d, want)

    def run_static(self):
        html = self.require(self.SAMPLE)
        refs = td.static_external_refs(html)
        self.note("external references: %r" % refs)
        self.assertEqual(refs, [], "the sample references outside files")


class Sample1(SampleCheck):
    """Sample 1: decision tree of cross-plan step 1.3."""
    SAMPLE = SAMPLE_1
    N_PATHS = 2
    ACTIONS = ["Ask what they want changed", "Ask what does not reflect the final state",
               "Run /grill-what on both answers", "Add reasons to 'why this result'", "Update the demo",
               "Show the updated demo"]

    def test_differs_from_the_template_only_in_the_data_block(self):
        self.run_differs_only_in_data_block()

    def test_rule_tree_is_the_step_1_3_revision_loop(self):
        """Rule: question "Is the user satisfied with the demos?"; yes -> "Go to step 1.4"; no -> the 6 actions in
        order, then "↺ Repeat from step 1"."""
        _, d = self.opened()
        self.assertEqual(d.get("style"), "decision")
        got = shape(d["tree"])
        got = got[:3] + (tuple(sorted(got[3], key=lambda c: str(c[2]))),)  # the order of yes/no is free
        no = chain(*[("action", a) for a in self.ACTIONS] + [("outcome", "↺ Repeat from step 1")])
        want = ("question", norm("Is the user satisfied with the demos?"), None,
                (("outcome", norm("Go to step 1.4"), "yes", ()), no[:2] + ("no",) + no[3:]))
        want = want[:3] + (tuple(sorted(want[3], key=lambda c: str(c[2]))),)
        self.note("tree: %r\nwant: %r" % (got, want))
        self.assertEqual(got, want)

    def test_rule_matches_cross_plan_step_1_3(self):
        """Non-negotiable: every branch and action of SKILL.md §1.3 appears, in SKILL.md's order, and nothing that
        §1.3 lacks. Each node is traced to the §1.3 sentence it comes from."""
        skill = section(self.require(CROSS_PLAN), r"^1\.3\. Revision Loop", level=3)
        self.assertIsNotNone(skill, "SKILL.md has no ### 1.3. Revision Loop")
        skill = skill[skill.index("STEPS:"):] if "STEPS:" in skill else skill
        _, d = self.opened()
        labels = []
        n = d["tree"]
        labels.append(norm(n["label"]))
        yes = [c for c in n["children"] if c.get("answer") == "yes"]
        no = [c for c in n["children"] if c.get("answer") == "no"]
        self.assertTrue(yes and no, "the question has no yes/no branches")
        labels.append(norm(yes[0]["label"]))
        k = no[0]
        while k:
            labels.append(norm(k["label"]))
            k = (k.get("children") or [None])[0]
        trace = [  # (tree label pattern, §1.3 text pattern)
            (r"satisfied", r"ask the user if they are satisfied with the demos"),
            (r"step 1\.4", r"if the user is satisfied, skip to step 1\.4"),
            (r"want changed", r"ask the user what they want changed"),
            (r"not reflect[^ ]* .*final state", r"what about the demo does not reflect the intended final state"),
            (r"/grill-what", r"/grill-what"),
            (r"why this result", r"\"why this result\""),
            (r"update the demo", r"update the demo"),
            (r"show the updated demo", r"show the updated demo"),
            (r"repeat from step 1", r"repeat steps 1.4 of 1\.3"),
        ]
        self.note("tree, in order: %r" % labels)
        self.assertEqual(len(labels), len(trace), "the tree has %d nodes, step 1.3 (steps 1-4) has %d"
                         % (len(labels), len(trace)))
        pos = -1
        for label, (tree_pat, skill_pat) in zip(labels, trace):
            m = re.search(skill_pat, skill, re.I)
            self.note("%-45s <- %s" % (label, m.group(0) if m else "NOT IN §1.3"))
            self.assertRegex(label.lower(), tree_pat, "tree node %r is not the next step of §1.3" % label)
            self.assertIsNotNone(m, "§1.3 no longer says %r" % skill_pat)
            if tree_pat != r"repeat from step 1":
                self.assertGreater(m.start(), pos, "%r is out of §1.3's order" % label)
                pos = m.start()

    def test_rule_behaviors_word_for_word_in_spec_data_and_contents_spec(self):
        self.run_behaviors_match_word_for_word()

    def test_spec_follows_the_spec_playbook_structure(self):
        self.run_spec_follows_spec_md()

    def test_counter_reads_2_paths_2_behaviors_check(self):
        """Global example: Sample 1, 2 paths, 2 behaviors."""
        self.run_counter()

    def test_behavior_1_satisfied_moves_on_to_step_1_4(self):
        expected = self.run_behavior(0)
        self.assertEqual(expected["outcome"], "Go to step 1.4")

    def test_behavior_2_not_satisfied_runs_the_revision_steps_and_repeats(self):
        expected = self.run_behavior(1)
        self.assertEqual(expected["outcome"], "↺ Repeat from step 1")

    def test_every_path_walks_to_its_outcome_without_page_errors(self):
        self.run_every_path()

    def test_example_walk_no_passes_all_6_actions_and_highlights_behavior_2(self):
        f, d = self.opened()
        tree = td.Tree(d)
        q = d["tree"]["id"]
        with td.TreePage(f) as page:
            fresh = page.probe()
            probe, expected = self.walk(page, tree, {q: "no"}, shot="walk-no.png")
        self.assert_walk_state(probe, tree, expected, "walk no")
        hot = [norm(l) for l in td.highlighted(probe)]
        for a in self.ACTIONS:
            self.assertIn(norm(a), hot, "%r is not on the highlighted path" % a)
        self.assertEqual(td.outcome_of(probe), "↺ Repeat from step 1")
        self.assertEqual(td.selected_behaviors(probe, fresh), [1], "behavior 2 is not highlighted")

    def test_click_behavior_lights_path_and_start_over_clears(self):
        self.run_click_and_start_over()

    def test_1280_text_at_least_11px_no_page_scroll(self):
        self.run_readable()

    def test_node_colours_follow_docs_images(self):
        self.run_colours()

    def test_self_contained_no_external_reference(self):
        self.run_static()


class Sample2(SampleCheck):
    """Sample 2: behavior tree of a Task-running agent loop."""
    SAMPLE = SAMPLE_2
    N_PATHS = 4

    def test_differs_from_the_template_only_in_the_data_block(self):
        self.run_differs_only_in_data_block()

    def test_rule_tree_is_the_task_agent_loop(self):
        """Rule: Repeat -> Sequence [condition "Tasks left in the queue?", action "Pick next Task", action "Run the
        Task", Fallback [Sequence [condition "Verification passes?", action "Mark Task done"], Sequence [condition
        "Retried fewer than 2 times?", action "Retry the Task"], action "Ask the user"]]; onFailure "Loop stops: all
        Tasks are done."."""
        _, d = self.opened()
        self.assertEqual(d.get("style"), "behavior")
        self.assertEqual(d.get("onFailure"), "Loop stops: all Tasks are done.")

        def n(t, label=None, *kids):
            return (t, norm(label) if label else None, None, tuple(kids))
        want = n("repeat", None, n("sequence", None,
                 n("condition", "Tasks left in the queue?"), n("action", "Pick next Task"), n("action", "Run the Task"),
                 n("fallback", None,
                   n("sequence", None, n("condition", "Verification passes?"), n("action", "Mark Task done")),
                   n("sequence", None, n("condition", "Retried fewer than 2 times?"), n("action", "Retry the Task")),
                   n("action", "Ask the user"))))
        got = shape(d["tree"])
        self.note("tree: %r\nwant: %r" % (got, want))
        self.assertEqual(got, want)

    def test_rule_behaviors_word_for_word_in_spec_data_and_contents_spec(self):
        self.run_behaviors_match_word_for_word()

    def test_spec_follows_the_spec_playbook_structure(self):
        self.run_spec_follows_spec_md()

    def test_counter_reads_4_paths_4_behaviors_check(self):
        """Global example: Sample 2, 4 paths, 4 behaviors."""
        self.run_counter()

    def test_behavior_1_no_tasks_left_loop_stops(self):
        expected = self.run_behavior(0)
        self.assertEqual(expected["outcome"], "Loop stops: all Tasks are done.")

    def test_behavior_2_verification_passes_marks_done_and_repeats(self):
        expected = self.run_behavior(1)
        self.assertEqual(expected["outcome"], "Mark Task done, then ↺ repeat with the next tick.")

    def test_behavior_3_fails_with_fewer_than_2_retries_retries(self):
        expected = self.run_behavior(2)
        self.assertEqual(expected["outcome"], "Retry the Task, then ↺ repeat with the next tick.")

    def test_behavior_4_fails_after_2_retries_asks_the_user(self):
        expected = self.run_behavior(3)
        self.assertEqual(expected["outcome"], "Ask the user, then ↺ repeat with the next tick.")

    def test_every_path_walks_to_its_outcome_without_page_errors(self):
        self.run_every_path()

    def test_example_walk_yes_no_yes_retries(self):
        f, d = self.opened()
        tree = td.Tree(d)
        ids = {td.label(n): n["id"] for n in tree.nodes()}
        answers = {ids["Tasks left in the queue?"]: "yes", ids["Verification passes?"]: "no",
                   ids["Retried fewer than 2 times?"]: "yes"}
        with td.TreePage(f) as page:
            probe, expected = self.walk(page, tree, answers, shot="walk-yes-no-yes.png")
        self.assert_walk_state(probe, tree, expected, "yes / no / yes")
        self.assertEqual(td.outcome_of(probe), "Retry the Task, then ↺ repeat with the next tick.")

    def test_example_8_leaves_at_1280_text_11px_only_tree_area_scrolls(self):
        """Global and Task examples: 8 leaves; node text 11px; the tree area scrolls sideways, the page does not."""
        _, d = self.opened()
        leaves = [n for n in td.Tree(d).nodes() if not n.get("children")]
        self.note("leaves: %d" % len(leaves))
        self.assertEqual(len(leaves), 8)
        probe = self.run_readable(must_scroll=True)
        self.assertLess(probe["minFont"], 11.6, "node text is not at the 11px floor")

    def test_click_behavior_lights_path_and_start_over_clears(self):
        self.run_click_and_start_over()

    def test_node_colours_follow_docs_images(self):
        self.run_colours()

    def test_self_contained_no_external_reference(self):
        self.run_static()


if __name__ == "__main__":
    unittest.main()
