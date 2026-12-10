"""Task 28.4: Tasks you can use (plan/plan-28/task-4.md)."""
import re
import unittest

from test.helpers.base import run_scoped, section
from test.helpers.plan_28 import PLAN_TEMPLATE, SKILL, SUB_TEMPLATE, PlanViewCheck, other_specs, prose


class UsableTasks(PlanViewCheck):
    GROUP = "task-4"

    @run_scoped
    def test_changed_passages_match_other_specs_word_for_word(self):
        self.assertPassagesWordForWord(other_specs(4) + prose(4))

    def test_step_4_1_rules_in_order(self):
        step = section(self.require(SKILL), r"^4\.1\.", level=3) or ""
        rules = re.findall(r"^   \* \*\*([^*]+)\.\*\*", step, re.M)
        self.note(rules)
        self.assertEqual(rules, ["Own Checks", "Own demo", "File scope", "Task scope", "Usable", "Worth attacking"])
        self.assertIn("`principle-shaping-or-settled-work`", self.principles_line("### 4.1. Break Down Into Tasks"))

    def test_task_list_shows_what_you_can_do_and_no_file_scopes(self):
        step = section(self.require(SKILL), r"^4\.3\.", level=3) or ""
        first = re.search(r"^1\. (.*)$", step, re.M).group(1)
        self.note(first)
        self.assertContainsAll(first, [r"what they can do after it", r"what it waits for", r"Worth attacking",
                                       r"list of PRs", r"File scopes stay in the road map"], "4.3 item 1")
        self.assertNotRegex(first, r"title, goal, file scope", "4.3 still shows file scopes")
        self.assertIn("`principle-ask-only-real-choices`", self.principles_line("### 4.3. Approve The Breakdown"))

    def test_the_agent_writes_every_sub_plan_itself(self):
        step = section(self.require(SKILL), r"^4\.4\.", level=3) or ""
        self.note(step[:600])
        self.assertIn("For each `Task`, in id order, write the `Sub-plan` yourself, with no helpers drafting it "
                      "(`principle-use-helpers-on-purpose`):", step.splitlines())

    def test_road_map_column_after_title(self):
        header = next(l for l in self.require(PLAN_TEMPLATE).splitlines() if l.startswith("| id |"))
        cells = [c.strip() for c in header.strip("|").split("|")]
        self.note(cells)
        self.assertEqual(cells[cells.index("Title") + 1], "After this you can")
        rows = [l for l in (section(self.require(PLAN_TEMPLATE), r"^Road Map$", level=2) or "").splitlines()
                if l.startswith("|")]
        self.assertEqual({len(r.strip("|").split("|")) for r in rows}, {len(cells)}, "road map rows differ in width")

    def test_sub_plan_template_lines_sit_under_depends_on(self):
        lines = [l for l in self.require(SUB_TEMPLATE).splitlines() if l.strip()]
        at = next(i for i, l in enumerate(lines) if l.startswith("**depends-on:**"))
        self.note(lines[at:at + 3])
        self.assertTrue(lines[at + 1].startswith("**After this you can:**"))
        self.assertTrue(lines[at + 2].startswith("**Worth attacking:**"))

    def test_plan_view_shows_the_new_column_and_sub_plan_lines(self):
        found, _ = self.rendered("plan/plan-77.md", "plan-view-road-map.png")
        self.assertIn("After this you can", found, "the road map has no After this you can column")
        _, text = self.rendered("plan/plan-77/task-1.md", "plan-view-sub-plan.png")
        self.assertIn("After this you can:", text)
        self.assertIn("Worth attacking:", text)


if __name__ == "__main__":
    unittest.main()
