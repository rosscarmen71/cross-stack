"""Task 3.3: Make the two worked samples (plan/plan-3/task-3.md, spec
plan/plan-3/task-3-demos/03-sample-contents.spec.md).

Each sample is opened from disk in headless Chrome at 1280px and walked through its answer buttons."""
import collections
import os
import re
import unittest

from test.helpers import tree_demo as td
from test.helpers.base import section
from test.helpers.plan_3 import CROSS_PLAN, SAMPLE_1, SAMPLE_2, TEMPLATE, TreeCheck, spec_of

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
    BEHAVIORS_FROM = CONTENTS_SPEC  # where the wanted behaviors come from, for messages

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
        self.note("data block:\n  %s\nsample spec:\n  %s\n%s:\n  %s"
                  % ("\n  ".join(in_data), "\n  ".join(in_spec or []), self.BEHAVIORS_FROM, "\n  ".join(wanted)))
        self.assertEqual(in_spec, in_data, "the sample spec's Behaviors differ from its data block")
        self.assertEqual(in_data, wanted, "the behaviors differ from %s" % self.BEHAVIORS_FROM)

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
                         "behavior %d is not the one %s gives" % (i + 1, self.BEHAVIORS_FROM))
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
        from test.cross_plan.test_plan_3_task_1_template import check_colours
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
    """Sample 1: decision tree of cross-plan step 1.3, steps 1-6, as SKILL.md reads on cross/plan-3 at 2345779.

    User decision of 2026-12-02 (plan/plan-3.md, Log): Sample 1 covers §1.3 steps 1-6, including "offer new demos",
    the "another, or enough?" choice, and only "enough" leading on to step 1.4. This overrides the 2-behavior list
    for Sample 1 in 03-sample-contents.spec.md, so the behaviors below are the Check's own list."""
    SAMPLE = SAMPLE_1
    N_PATHS = 4
    BEHAVIORS_FROM = "the Sample 1 list of the user's decision (plan/plan-3.md, Log, 2026-12-02)"
    QUESTION = "Is the user satisfied with the demos?"
    ACTIONS = ["Ask what they want changed", "Ask what does not reflect the final state",
               "Run /grill-what on both answers", "Add reasons to 'why this result'", "Update the demo",
               "Show the updated demo"]
    OFFER = "Offer the good new demo ideas, 1 to 4, each with its playbook"
    CHOICE = "Another, or enough?"
    BUILD = ["Build the picked idea with steps 1–3 of 1.2", "Show the new demo"]
    # answers of the choice: (answer label, chain under it)
    ENOUGH = ("enough", [("outcome", "Go to step 1.4")])
    ANOTHER = ("another", [("action", a) for a in BUILD] + [("outcome", "↺ Repeat from step 1")])
    NOT_ENOUGH = ("ok / looks good", [("outcome", "↺ Repeat from step 5")])
    BEHAVIORS = [
        '**Given** the user is satisfied with the demos and has been offered the good new demo ideas, if any, **when** '
        'they say "enough", **then** cross-plan moves on to step 1.4.',
        '**Given** the demos from step 1.2 have been shown, **when** the user says they are not satisfied, **then** '
        'cross-plan asks what they want changed, asks what does not reflect the intended final state, runs '
        '`/grill-what` on both answers, adds any reasons to "why this result", updates the demo, shows it again and '
        'repeats from step 1.',
        '**Given** the user is satisfied with the demos and has been offered the good new demo ideas, if any, **when** '
        'they pick another, **then** cross-plan builds it with steps 1–3 of 1.2, shows it and repeats from step 1 '
        'to revise it.',
        '**Given** the user is satisfied with the demos and has been offered the good new demo ideas, if any, **when** '
        'they only say "ok", "yeah" or "looks good", **then** the loop does not end and cross-plan offers new demos '
        'again from step 5.',
    ]
    # behavior i -> (answers by question label, outcome, a node only its path passes)
    WALKS = [({QUESTION: "yes", CHOICE: "enough"}, "Go to step 1.4", OFFER),
             ({QUESTION: "no"}, "↺ Repeat from step 1", "Show the updated demo"),
             ({QUESTION: "yes", CHOICE: "another"}, "↺ Repeat from step 1", "Show the new demo"),
             ({QUESTION: "yes", CHOICE: "ok / looks good"}, "↺ Repeat from step 5", OFFER)]

    def contents_behaviors(self):
        return [td.plain(b) for b in self.BEHAVIORS]

    def want_tree(self):
        def branch(answer, items):
            node = chain(*items)
            return node[:2] + (answer,) + node[3:]

        def sort(node):
            return node[:3] + (tuple(sorted((sort(c) for c in node[3]), key=lambda c: str(c[2]))),)
        choice = ("question", norm(self.CHOICE), None,
                  tuple(branch(a, items) for a, items in (self.ENOUGH, self.ANOTHER, self.NOT_ENOUGH)))
        offer = (("action", norm(self.OFFER), "yes", (choice,)))
        no = branch("no", [("action", a) for a in self.ACTIONS] + [("outcome", "↺ Repeat from step 1")])
        return sort(("question", norm(self.QUESTION), None, (offer, no)))

    def run_sample1_behavior(self, i):
        """Behavior i walks the answers and reaches the outcome of WALKS[i], through the node only its path passes."""
        f, d = self.opened()
        answers, outcome, through = self.WALKS[i]
        by_label = {norm(td.label(n)): n["id"] for n in td.Tree(d).nodes() if n["type"] == "question"}
        want = {by_label.get(norm(q), q): a for q, a in answers.items()}
        self.note("behavior %d answers: %r, expected %r" % (i + 1, d["paths"][i]["answers"] if len(d["paths"]) > i
                                                            else None, want))
        expected = self.run_behavior(i)
        self.assertEqual(d["paths"][i]["answers"], want, "behavior %d is not walked by %r" % (i + 1, answers))
        self.assertEqual(expected["outcome"], outcome)
        tree = td.Tree(d)
        passed = [norm(td.label(tree.by_id[n])) for n in expected["nodes"]]
        self.assertIn(norm(through), passed, "behavior %d does not pass %r" % (i + 1, through))
        return expected

    def test_differs_from_the_template_only_in_the_data_block(self):
        self.run_differs_only_in_data_block()

    def test_rule_tree_is_the_step_1_3_revision_loop(self):
        """Rule (user decision, §1.3 steps 1-6): question "Is the user satisfied with the demos?".
        no -> the 6 revision actions in order, then "↺ Repeat from step 1".
        yes -> "Offer the good new demo ideas, 1 to 4, each with its playbook" -> question "Another, or enough?":
          enough -> "Go to step 1.4"; another -> "Build the picked idea with steps 1–3 of 1.2" -> "Show the new
          demo" -> "↺ Repeat from step 1"; ok / looks good -> "↺ Repeat from step 5".
        The order of sibling branches is free; labels compare with | read as a space."""
        _, d = self.opened()
        self.assertEqual(d.get("style"), "decision")
        got = shape(d["tree"])

        def sort(node):
            return node[:3] + (tuple(sorted((sort(c) for c in node[3]), key=lambda c: str(c[2]))),)
        got, want = sort(got), self.want_tree()
        self.note("tree: %r\nwant: %r" % (got, want))
        self.assertEqual(got, want)

    def test_rule_matches_cross_plan_step_1_3(self):
        """Non-negotiable: every branch and action of SKILL.md §1.3 steps 1-6 appears, and nothing that §1.3 lacks.
        Each node and each answer is traced to the §1.3 sentence it comes from; along every root-to-leaf path the
        nodes follow §1.3's order (the loop-back outcomes excepted); every §1.3 step 1-6 is reached; only "enough"
        leads to step 1.4."""
        skill = section(self.require(CROSS_PLAN), r"^1\.3\. Revision Loop", level=3)
        self.assertIsNotNone(skill, "SKILL.md has no ### 1.3. Revision Loop")
        skill = skill[skill.index("STEPS:"):] if "STEPS:" in skill else skill
        steps = {int(m.group(1)): m.start() for m in re.finditer(r"^(\d)\. ", skill, re.M)}
        self.assertEqual(sorted(steps), [1, 2, 3, 4, 5, 6], "§1.3 no longer has steps 1-6")

        def step_of(pos):
            return max([k for k, v in steps.items() if v <= pos] or [0])
        # (tree label pattern, §1.3 text pattern, loop-back?, times it appears in the tree)
        trace = [
            (r"satisfied with the demos", r"ask the user if they are satisfied with the demos", False, 1),
            (r"want changed", r"ask the user what they want changed", False, 1),
            (r"not reflect[^ ]* .*final state", r"what about the demo does not reflect the intended final state",
             False, 1),
            (r"/grill-what", r"/grill-what", False, 1),
            (r"why this result", r"\"why this result\"", False, 1),
            (r"^update the demo", r"update the demo", False, 1),
            (r"show the updated demo", r"show the updated demo", False, 1),
            (r"repeat from step 1$", r"repeat steps 1.4 of 1\.3", True, 2),
            (r"offer the good new demo ideas, 1 to 4, each with its playbook",
             r"offer the good new demo ideas, 1 to 4, each with its playbook", False, 1),
            (r"another, or enough", r"ask \"another, or enough\?\"", False, 1),
            (r"build the picked idea with steps 1.3 of 1\.2", r"build each new idea the user picks with steps 1.3 of 1\.2",
             False, 1),
            (r"show the new demo", r"show it, and revise it with steps 1.4", False, 1),
            (r"repeat from step 5", r"answer with step 5", True, 1),
            (r"go to step 1\.4", r"move on to step 1\.4 only when the user explicitly says \"enough\"", False, 1),
        ]
        answers = [  # (answer, §1.3 text pattern)
            ("yes", r"satisfied with a demo is not the end of the loop: keep running step 5"),
            ("no", r"if the user is not satisfied"),
            ("enough", r"only when the user explicitly says \"enough\""),
            ("another", r"want another demo"),
            ("ok / looks good", r"\"ok\", \"yeah\" or \"looks good\" do not end it"),
        ]
        _, d = self.opened()
        tree = td.Tree(d)
        used = collections.Counter()
        where = {}
        for n in tree.nodes():
            label = norm(td.label(n)).lower()
            hits = [i for i, t in enumerate(trace) if re.search(t[0], label, re.I)]
            self.note("node %-55r <- %s" % (label, [trace[i][1] for i in hits] or "NOT IN §1.3"))
            self.assertEqual(len(hits), 1, "tree node %r is not exactly one step of §1.3" % label)
            used[hits[0]] += 1
            where[n["id"]] = hits[0]
            if n.get("answer") is not None:
                self.assertIn(n["answer"], [a for a, _ in answers], "answer %r is not a §1.3 choice" % n["answer"])
        for i, (tree_pat, skill_pat, _, times) in enumerate(trace):
            m = re.search(skill_pat, skill, re.I)
            self.assertIsNotNone(m, "§1.3 no longer says %r" % skill_pat)
            self.assertEqual(used[i], times, "the tree has %r %d time(s), §1.3 wants %d" % (tree_pat, used[i], times))
        for a, skill_pat in answers:
            self.assertIsNotNone(re.search(skill_pat, skill, re.I), "§1.3 no longer says %r" % skill_pat)
        reached = set()
        for k, path in enumerate(tree.paths(), 1):
            nodes = tree.walk(path)["nodes"]
            pos, names = -1, []
            for nid in nodes:
                tree_pat, skill_pat, loop, _ = trace[where[nid]]
                m = re.search(skill_pat, skill, re.I)
                reached.add(step_of(m.start()))
                names.append("%s [step %d]" % (td.label(tree.by_id[nid]), step_of(m.start())))
                if not loop:
                    self.assertGreater(m.start(), pos, "path %d: %r is out of §1.3's order"
                                       % (k, td.label(tree.by_id[nid])))
                    pos = m.start()
            self.note("path %d %r:\n    %s" % (k, path, "\n    ".join(names)))
            end = norm(td.label(tree.by_id[nodes[-1]])).lower()
            if re.search(r"step 1\.4", end):
                choice = [tree.by_id[q] for q in path if re.search(r"enough", norm(td.label(tree.by_id[q])), re.I)]
                self.assertTrue(choice and path[choice[0]["id"]] == "enough",
                                "path %d reaches step 1.4 without the user saying \"enough\"" % k)
        self.note("§1.3 steps reached: %r" % sorted(reached))
        self.assertEqual(sorted(reached - {0}), [1, 2, 3, 4, 5, 6], "the tree misses a §1.3 step")

    def test_rule_behaviors_word_for_word_in_spec_data_and_contents_spec(self):
        """The sample spec's Behaviors equal the data block's word for word, and both equal BEHAVIORS."""
        self.run_behaviors_match_word_for_word()

    def test_spec_follows_the_spec_playbook_structure(self):
        self.run_spec_follows_spec_md()

    def test_counter_reads_4_paths_4_behaviors_check(self):
        """User decision (§1.3 steps 1-6): Sample 1, 4 paths, 4 behaviors, 1 behavior per path."""
        self.run_counter()

    def test_behavior_1_satisfied_then_enough_moves_on_to_step_1_4(self):
        self.run_sample1_behavior(0)

    def test_behavior_2_not_satisfied_runs_the_revision_steps_and_repeats(self):
        self.run_sample1_behavior(1)

    def test_behavior_3_satisfied_then_another_builds_shows_and_repeats(self):
        self.run_sample1_behavior(2)

    def test_behavior_4_satisfied_but_only_ok_offers_new_demos_again(self):
        self.run_sample1_behavior(3)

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
