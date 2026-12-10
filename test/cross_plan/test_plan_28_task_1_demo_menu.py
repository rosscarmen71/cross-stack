"""Task 28.1: a demo menu with no filler (plan/plan-28/task-1.md)."""
import os
import re
import unittest

from test.helpers.base import ROOT, read, run_scoped, section
from test.helpers.plan_28 import BUILD, SKILL, SVG, Plan28Check, other_specs, prose

STEP_6 = ('6. **Only "enough" ends the loop.** The demo loop ends only when the user explicitly says "enough" or an '
          'explicit equivalent, such as "no more demos". Approving one demo, "ok", "yeah" or "looks good" do not end '
          'it: answer with step 5.')
# Plan 28's own Checks, which name the old demands to look for them: the files that were in test/plan_28/.
OWN = {"test/helpers/plan_28.py", "test/cross_plan/plan_28_practice_run.py", "test/whole_app/test_plan_28_plan_level.py",
       "test/cross_plan/test_plan_28_task_1_demo_menu.py", "test/cross_plan/test_plan_28_task_2_nothing_undecided.py",
       "test/cross_plan/test_plan_28_task_3_design_first.py", "test/cross_plan/test_plan_28_task_4_usable_tasks.py"}
OLD_DEMAND = re.compile(r"at least (3|three|2|two)\b[^\n]{0,40}\b(demo )?ideas|(at least|≥)\s*\d[^\n]{0,15}new demo ideas", re.I)


class DemoMenu(Plan28Check):
    GROUP = "task-1"

    @run_scoped
    def test_changed_passages_match_other_specs_word_for_word(self):
        self.assertPassagesWordForWord(other_specs(1) + prose(1))

    def test_steps_1_2_and_1_3_name_principle_ask_only_real_choices(self):
        for heading in ("### 1.2. Create Global Demo", "### 1.3. Revision Loop"):
            line = self.principles_line(heading)
            self.note("%s -> %s" % (heading, line))
            self.assertIn("`principle-ask-only-real-choices`", line, heading)

    def test_menu_offers_1_to_4_good_ideas_and_says_when_there_is_none(self):
        text = self.require(SKILL)
        menu = section(text, r"^1\.2\.", level=3) or ""
        loop = section(text, r"^1\.3\.", level=3) or ""
        self.note(menu + "\n----\n" + loop)
        self.assertContainsAll(menu, [r"good, clearly different demo ideas, 1 to 4", r"only one good idea, say so"], "1.2")
        self.assertContainsAll(loop, [r"good new demo ideas, 1 to 4", r"I have no other demo that would show you something new",
                                      r"another, or enough"], "1.3")
        self.assertNotRegex(menu + loop, r"at least \d", "1.2 or 1.3 still asks for a fixed number of ideas")

    def test_only_enough_ends_the_loop_unchanged(self):
        lines = self.require(SKILL).splitlines()
        self.assertIn(STEP_6, lines, "1.3 step 6 changed")

    def test_no_test_demands_at_least_3_or_2_demo_ideas(self):
        hits = []
        tests = os.path.join(ROOT, "test")
        for dirpath, dirnames, filenames in os.walk(tests):
            dirnames[:] = [d for d in dirnames if d not in ("__pycache__", "evidence", "fixtures")]
            for f in filenames:
                if f.endswith(".py"):
                    full = os.path.join(dirpath, f)
                    if os.path.relpath(full, ROOT).replace(os.sep, "/") in OWN:
                        continue
                    for n, line in enumerate(open(full, encoding="utf-8"), 1):
                        if OLD_DEMAND.search(line):
                            hits.append("%s:%d %s" % (os.path.relpath(full, ROOT), n, line.strip()[:100]))
        self.note("\n".join(hits) or "none")
        self.assertEqual(hits, [], "tests still demand a fixed number of demo ideas")

    def test_svg_says_only_good_ideas_and_build_py_draws_it(self):
        words = " ".join(re.findall(r"<text[^>]*>([^<]*)</text>", self.require(SVG)))
        self.note(words)
        self.assertIn("Demo menu: only good ideas", words)
        self.assertNotIn("at least 3", words)
        self.assertIn('"Demo menu: only good ideas"', self.require(BUILD))

    def test_waits_on_plan_26_principle_ask_only_real_choices_exists(self):
        """WAITS ON PLAN 26: the principle the changed steps name is written by plan 26."""
        text = read("skills/principle-ask-only-real-choices/SKILL.md")
        self.note("skills/principle-ask-only-real-choices/SKILL.md: %s" % ("present" if text else "missing"))
        self.assertTrue(text and text.strip(), "skills/principle-ask-only-real-choices/SKILL.md is missing (plan 26)")


if __name__ == "__main__":
    unittest.main()
