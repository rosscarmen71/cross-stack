"""Task 3.2: Write the playbook and pointers (plan/plan-3/task-2.md, spec
plan/plan-3/task-2-demos/01-playbook-and-pointers.spec.md).

The playbook is Markdown an agent follows, so its observable surface is its text: these Checks assert the
instructions an agent reads, section by section."""
import hashlib
import json
import os
import re
import unittest

from test.helpers.base import FIXTURES, ROOT, Check, baseline, section, run_scoped
from test.plan_3 import (CROSS_PLAN, NEW_FILES, PLAYBOOK, PLAYBOOK_TEMPLATE, POINTER, POINTER_LINES, TEMPLATE)

HEADINGS = ["# Demo Playbook: Decision Tree", "## When To Use", "## Output", "## Creation Steps",
            "## Show User Steps", "## Spec File"]


def headings(text):
    return [l.rstrip() for l in text.splitlines() if re.match(r"^#{1,6}\s", l)]


def steps(body):
    """The top-level numbered items of a section, each with its continuation lines."""
    items, cur = [], None
    for line in (body or "").splitlines():
        m = re.match(r"^(\d+)\.\s+(.*)$", line)
        if m:
            cur = [m.group(2)]
            items.append(cur)
        elif cur is not None and (line.startswith((" ", "\t")) and line.strip()):
            cur.append(line.strip())
    return [" ".join(i) for i in items]


class Playbook(Check):
    PLAN = "3"
    GROUP = "task-2"

    def text(self):
        return self.require(PLAYBOOK)

    def sec(self, name):
        body = section(self.text(), r"^%s\s*$" % re.escape(name), level=2)
        self.note("## %s:\n%s" % (name, body))
        self.assertIsNotNone(body, "%s has no ## %s" % (PLAYBOOK, name))
        return body

    # ---- structure ------------------------------------------------------------------------------------
    def test_rule_exactly_the_template_headings_in_order(self):
        """Rule / non-negotiable: exactly the headings of templates/playbook-demo.md, in order."""
        template = [h for h in headings(self.require(PLAYBOOK_TEMPLATE)) if h.startswith("## ")]
        self.note("template ## headings: %r" % template)
        self.assertEqual(template, HEADINGS[1:], "templates/playbook-demo.md changed its sections")
        got = headings(self.text())
        self.note("playbook headings: %r" % got)
        self.assertEqual(got, HEADINGS)

    # ---- When To Use ----------------------------------------------------------------------------------
    def test_behavior_1_when_to_use_picks_it_for_branching_logic_instead_of_spec_only(self):
        """Behavior 1 (and global spec behavior 1, global example "retry up to 2 times, then ask")."""
        body = self.sec("When To Use")
        self.assertContainsAll(body, [r"branch(ing|es)", r"decision logic",
                                      r"(instead of|in place of|over|rather than|to)\s+(an?\s+)?(spec-only|`?spec\.md`?)\s+demos?"],
                               "When To Use")

    def test_rule_when_to_use_names_the_example_domains(self):
        body = self.sec("When To Use")
        self.assertContainsAll(body, [r"agent logic", r"skill flows?", r"routing rules?", r"game AI",
                                      r"validation rules?"], "When To Use examples")

    def test_rule_when_to_use_covers_decision_and_behavior_trees(self):
        """Both styles: decision trees (one pass, one outcome) and behavior trees (a repeating agent: sequence,
        fallback, parallel, repeat). Also the non-negotiable: the playbook names each node type."""
        body = self.sec("When To Use")
        self.assertContainsAll(body, [r"decision trees?", r"one pass", r"one outcome", r"behaviou?r trees?",
                                      r"repeating agent", r"\bsequence\b", r"\bfallback\b", r"\bparallel\b",
                                      r"\brepeat\b"], "When To Use styles")

    def test_rule_when_to_use_may_sit_alongside_other_demos(self):
        """Also global spec behavior 2 and the checkout example (prototype for the page + tree for the rules)."""
        body = self.sec("When To Use")
        self.assertContainsAll(body, [r"alongside|together with|combined with|in addition to",
                                      r"other (demos?|playbooks?)|another (demo|playbook)|interactive-prototype|a prototype"],
                               "When To Use: combined with other demos")

    def test_rule_when_to_use_not_for_linear_flows(self):
        """Also the global example: a settings page with a toggle has no branching logic, so it is not chosen."""
        body = self.sec("When To Use")
        self.assertContainsAll(body, [r"not (for|use)[^.]*linear|linear[^.]*no branch"], "When To Use: not for")

    # ---- Output ---------------------------------------------------------------------------------------
    def test_rule_output_one_self_contained_html_and_spec_one_tree_per_file(self):
        body = self.sec("Output")
        self.assertContainsAll(body, [r"self-contained", r"\.html", r"`<nn>-<slug>\.html`",
                                      r"`<nn>-<slug>\.spec\.md`", r"`plan/plan-<id>/demos/`",
                                      r"`plan/plan-<id>/task-<n>-demos/`", r"one tree per (html )?file"],
                               "Output")
        self.assertRegex(body, r"(?im)^- \*\*Files:\*\*", "Output does not follow the template's bullets")
        self.assertRegex(body, r"(?im)^- \*\*Naming:\*\*")
        self.assertRegex(body, r"(?im)^- \*\*Location:\*\*")

    # ---- Creation Steps -------------------------------------------------------------------------------
    def test_rule_creation_steps_in_order(self):
        """The 7 Creation Steps, in order."""
        items = steps(self.sec("Creation Steps"))
        for i, s in enumerate(items, 1):
            self.note("step %d: %s" % (i, s))
        want = [
            [r"branch points?", r"answers?", r"outcomes?", r"control nodes?", r"conditions?", r"actions?", r"`?what`?"],
            [r"more than 12 leaves", r"sub-?trees?"],
            [r"copy", r"decision-tree-demo\.html|template"],
            [r"only", r"tree-data", r"behaviou?r"],
            [r"open", r"counter", r"✓"],
            [r"every path", r"playwright", r"by hand", r"outcome", r"page errors?"],
            [r"spec", r"word for word"],
        ]
        self.assertEqual(len(items), len(want), "Creation Steps has %d steps, not 7" % len(items))
        for i, (item, needles) in enumerate(zip(items, want), 1):
            self.assertContainsAll(item, needles, "Creation Step %d" % i)

    def test_behavior_2_creation_steps_copy_the_template_and_edit_only_the_data_block(self):
        body = self.sec("Creation Steps")
        self.assertContainsAll(body, [r"cop(y|ies)[^.]*`?skills/cross-plan/templates/decision-tree-demo\.html`?|"
                                      r"cop(y|ies)[^.]*`?(\.\./)?templates/decision-tree-demo\.html`?",
                                      r"only[^.]*`?tree-data`?"], "Creation Steps: copy the template")

    def test_behavior_3_more_than_12_leaves_split_into_sub_tree_demos(self):
        """Behavior 3 and the non-negotiable: split trees with more than 12 leaves into sub-trees, each its own demo."""
        body = self.sec("Creation Steps")
        self.assertContainsAll(body, [r"more than 12 leaves", r"sub-?trees?", r"(each|its) own demo|`01-…`|01-"],
                               "Creation Steps: splitting")

    def test_behavior_4_self_check_paths_counter_and_word_for_word(self):
        """Behavior 4 and plan how: Playwright if available, otherwise by hand; counter ✓; spec Behaviors match the
        data block word for word."""
        body = self.sec("Creation Steps")
        self.assertContainsAll(body, [r"playwright", r"(otherwise|if not)[^.]*by hand", r"every path",
                                      r"counter[^.]*✓|✓[^.]*counter", r"word for word"], "Creation Steps: self-check")

    def test_rule_never_edit_the_template_report_a_bug(self):
        """The playbook never tells the agent to edit the template; a template bug is reported, not patched."""
        text = self.text()
        self.assertContainsAll(text, [r"(never|do not|don't)[^.]*(edit|change|patch)[^.]*template|"
                                      r"template[^.]*(never|not)[^.]*(edit|change|patch)",
                                      r"report"], "the playbook's rule about template bugs")
        bad = [l for l in text.splitlines()
               if re.search(r"\b(edit|change|patch|fix)\b[^.]*\btemplate\b", l, re.I)
               and not re.search(r"\b(never|not|don't|only)\b", l, re.I)]
        self.note("lines that tell the agent to edit the template: %r" % bad)
        self.assertEqual(bad, [], "the playbook tells the agent to edit the template")

    # ---- Show User Steps ------------------------------------------------------------------------------
    def test_rule_show_user_steps(self):
        items = steps(self.sec("Show User Steps"))
        for i, s in enumerate(items, 1):
            self.note("step %d: %s" % (i, s))
        self.assertEqual(len(items), 3, "Show User Steps has %d steps, not 3" % len(items))
        self.assertContainsAll(items[0], [r"`open <path>`|`open [^`]+`"], "Show User Step 1")
        self.assertContainsAll(items[1], [r"numbered list", r"walk", r"(each|every|per) main branch", r"behaviou?r"],
                               "Show User Step 2")
        self.assertContainsAll(items[2], [r"spec", r"path", r"summar"], "Show User Step 3")

    # ---- Spec File ------------------------------------------------------------------------------------
    def test_rule_spec_file_one_behavior_per_path_and_none_without_a_path(self):
        """Non-negotiable: exactly one Given/When/Then behavior per root-to-leaf path, and no behavior without a
        path; for a behavior tree, per reachable set of condition results."""
        body = self.sec("Spec File")
        self.assertContainsAll(body, [r"exactly one", r"given", r"when", r"then", r"root-to-leaf path",
                                      r"no behaviou?r without a path|no behaviou?r that does not match a path",
                                      r"behaviou?r tree[^.]*(reachable )?set of condition results|condition results"],
                               "Spec File")

    def test_rule_spec_file_copies_behaviors_word_for_word_and_follows_spec_md(self):
        body = self.sec("Spec File")
        self.assertContainsAll(body, [r"word for word", r"data block|tree-data", r"`?\./playbooks-demos/spec\.md`?"],
                               "Spec File")

    def test_global_rules_about_the_playbook_all_appear(self):
        """Task final verification: every global-spec rule about the playbook (when to use it, output, both tree
        styles, splitting above 12 leaves, one behavior per path, word-for-word copy) appears in decision-tree.md."""
        text = self.text()
        self.assertContainsAll(text, [r"branch", r"self-contained", r"decision trees?", r"behaviou?r trees?",
                                      r"more than 12 leaves", r"exactly one", r"root-to-leaf", r"word for word",
                                      r"all CSS and JavaScript inline|inline|no external requests?"],
                               PLAYBOOK)


class Pointers(Check):
    PLAN = "3"
    GROUP = "task-2"

    def assert_pointer(self, rel, line_no):
        old = baseline("3", rel).splitlines(True)
        new = self.require(rel).splitlines(True)
        expected = list(old)
        body = expected[line_no - 1].rstrip("\n")
        expected[line_no - 1] = body + " " + POINTER + "\n"
        self.note("line %d before: %s" % (line_no, body))
        self.note("line %d now:    %s" % (line_no, new[line_no - 1].rstrip("\n") if len(new) >= line_no else None))
        self.note("expected:       %s" % expected[line_no - 1].rstrip("\n"))
        self.assertEqual(new, expected, "%s is not its committed text with only the pointer sentence appended to "
                                        "line %d" % (rel, line_no))

    def test_spec_md_line_4_ends_with_the_pointer_sentence(self):
        """Spec example `spec.md:4` before/after, and behavior 5."""
        self.assert_pointer(*POINTER_LINES[0])

    def test_interactive_prototype_md_line_6_ends_with_the_pointer_sentence(self):
        self.assert_pointer(*POINTER_LINES[1])

    def test_slides_md_line_4_ends_with_the_pointer_sentence(self):
        self.assert_pointer(*POINTER_LINES[2])

    @run_scoped
    def test_guard_video_md_and_cross_plan_skill_unchanged(self):
        """Guard: `git diff -- skills/cross-plan/playbooks-demos/video.md skills/cross-plan/SKILL.md` is empty."""
        for rel in ("skills/cross-plan/playbooks-demos/video.md", CROSS_PLAN):
            same = self.require(rel) == baseline("3", rel)
            self.note("%s unchanged: %s" % (rel, same))
            self.assertTrue(same, "%s changed" % rel)

    @run_scoped
    def test_guard_nothing_else_in_skills_cross_plan_changes(self):
        """Guard (non-negotiable): `git diff` of skills/cross-plan/ shows only the three pointer sentences besides
        the new files decision-tree.md and decision-tree-demo.html."""
        with open(os.path.join(FIXTURES, "plan-3", "baseline", "snapshot.json")) as handle:
            before = json.load(handle)["skills/cross-plan"]
        now = {}
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "skills/cross-plan")):
            for f in filenames:
                if f == ".DS_Store" or f.endswith(".pyc") or "__pycache__" in dirpath:
                    continue
                full = os.path.join(dirpath, f)
                rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
                with open(full, "rb") as handle:
                    now[rel] = hashlib.sha256(handle.read()).hexdigest()
        allowed = set(NEW_FILES) | set(f for f, _ in POINTER_LINES)
        changed = sorted(k for k in set(before) | set(now) if before.get(k) != now.get(k) and k not in allowed)
        removed = sorted(k for k in allowed if k in before and k not in now)
        self.note("changed, added or removed outside the plan's delta: %r\nremoved pointer files: %r" % (changed, removed))
        self.assertEqual(changed, [], "skills/cross-plan changed outside plan 3's delta")
        self.assertEqual(removed, [], "a pointer file was removed")


if __name__ == "__main__":
    unittest.main()
