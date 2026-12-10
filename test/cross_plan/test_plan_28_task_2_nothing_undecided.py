"""Task 28.2: nothing left undecided (plan/plan-28/task-2.md)."""
import re
import unittest

from test.helpers.base import run_scoped, section
from test.helpers.plan_28 import PLAN_TEMPLATE, SKILL, PlanViewCheck, other_specs, prose


def headings(text, level):
    return [l[level + 1:].strip() for l in text.splitlines() if re.match(r"^#{%d}\s" % level, l)]


class NothingUndecided(PlanViewCheck):
    GROUP = "task-2"

    @run_scoped
    def test_changed_passages_match_other_specs_word_for_word(self):
        self.assertPassagesWordForWord(other_specs(2) + prose(2))

    def test_step_2_studies_unfamiliar_code_with_how_first(self):
        """Altered for plan 31 (plan/plan-31.md How): step 2 may end with its two added steps, 4 (read the other
        unfinished plans) and 5 (write the Depends-on Plans list); steps 0 to 3 stay as they were."""
        step = section(self.require(SKILL), r"^2\. Identify The Delta", level=2) or ""
        items = re.findall(r"^(\d)\. ", step, re.M)
        self.note(step)
        self.assertIn(items, (["0", "1", "2", "3"], ["0", "1", "2", "3", "4", "5"]), "step 2 items")
        if len(items) == 6:
            self.assertRegex(step, r"(?m)^4\. \*\*Read the other unfinished plans\.\*\*")
            self.assertRegex(step, r"(?m)^5\. \*\*Write the `Depends-on Plans` list\.\*\*")
        self.assertIn("open `../how/SKILL.md`", step)
        self.assertIn("`principle-shaping-or-settled-work`", self.principles_line("## 2. Identify The Delta"))

    def test_throwaway_code_note_sits_between_step_3_goals_and_steps(self):
        step = section(self.require(SKILL), r"^3\. Scope The", level=2) or ""
        head = step.split("### 3.", 1)[0]
        self.note(head)
        note = head.find("throwaway code in the system's temp folder, never in the project")
        self.assertGreater(note, head.find("GOALS:"), "the note is not after step 3's GOALS")
        self.assertLess(note, head.find("STEPS:"), "the note is not before step 3's STEPS:")

    def test_step_3_1_cannot_end_with_an_undecided_gap(self):
        step = section(self.require(SKILL), r"^3\.1\.", level=3) or ""
        self.note(step)
        self.assertEqual(re.findall(r"^(\d)\. ", step, re.M), ["0", "1", "2", "3"], "step 3.1 items")
        self.assertIn("Do not leave 3.1 while an item of `current delta` has no decision", step)
        self.assertIn("`principle-ask-only-real-choices`", self.principles_line("### 3.1. Grill The `How`"))

    def test_plan_review_opens_with_what_changes_from_before(self):
        step = section(self.require(SKILL), r"^6\.2\.", level=3) or ""
        first = re.search(r"^1\. (.*)$", step, re.M).group(1)
        self.note(first)
        self.assertTrue(first.startswith("Show the user the plan created in step 0, starting with `What Changes From Before`"))

    def test_template_puts_what_changes_from_before_right_after_current_delta(self):
        order = headings(self.require(PLAN_TEMPLATE), 2)
        self.note(order)
        self.assertIn("What Changes From Before", order)
        self.assertEqual(order[order.index("Current Delta") + 1], "What Changes From Before")

    def test_plan_view_shows_the_what_changes_from_before_section(self):
        found, text = self.rendered("plan/plan-77.md", "plan-view-what-changes.png")
        self.assertIn("What Changes From Before", found, "the Plan View has no What Changes From Before heading")
        self.assertIn("Approving the plan approves this list.", text)


if __name__ == "__main__":
    unittest.main()
