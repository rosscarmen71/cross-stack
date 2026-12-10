"""Task 28.3: design first (plan/plan-28/task-3.md)."""
import re
import unittest

from test.helpers.base import path, read, section
from test.helpers.plan_28 import SKILL, Plan28Check, other_specs, prose

STEP_HEADING = re.compile(r"^(##|###)\s+(\d)(?:\.(\d))?\.?\s")


class DesignFirst(Plan28Check):
    GROUP = "task-3"

    def test_changed_passages_match_other_specs_word_for_word(self):
        self.assertPassagesWordForWord(other_specs(3) + prose(3))

    def test_step_3_0_comes_right_before_3_1(self):
        heads = [l for l in self.require(SKILL).splitlines() if STEP_HEADING.match(l)]
        self.note("\n".join(heads))
        at = heads.index("### 3.0. Design First?")
        self.assertEqual(heads[at - 1], "## 3. Scope The `How`")
        self.assertEqual(heads[at + 1], "### 3.1. Grill The `How`")

    def test_step_3_0_names_its_rules_once(self):
        step = section(self.require(SKILL), r"^3\.0\.", level=3) or ""
        lines = [l for l in step.splitlines() if l.startswith("Principles:")]
        self.note(lines)
        self.assertEqual(lines, ["Principles: `principle-shaping-or-settled-work`, `principle-ask-only-real-choices`."])

    def test_step_4_4_points_back_to_3_0_before_its_first_item(self):
        step = section(self.require(SKILL), r"^4\.4\.", level=3) or ""
        after = step.split("STEPS:\n", 1)[1]
        self.note(after[:400])
        self.assertTrue(after.startswith(">**Note: a big design choice that first turns up while writing a `Sub-plan` gets step 3.0"))
        self.assertLess(after.find("step 3.0"), after.find("\n1. "))

    def test_waits_on_plan_25_cross_design_and_its_agent_playbook_exist(self):
        """WAITS ON PLAN 25: step 3.0 opens `../cross-design/SKILL.md` and its `playbooks/when-an-agent-asks.md`,
        which plan 25 writes. Red until it lands."""
        missing = [rel for rel in ("skills/cross-design/SKILL.md", "skills/cross-design/playbooks/when-an-agent-asks.md")
                   if not (read(rel) or "").strip()]
        self.note("missing: %r (looked under %s)" % (missing, path("skills")))
        self.assertEqual(missing, [], "plan 25's files are missing")


if __name__ == "__main__":
    unittest.main()
