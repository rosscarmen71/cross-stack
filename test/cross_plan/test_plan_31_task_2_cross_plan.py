"""Task 31.2: /cross-plan reads the other unfinished plans (plan/plan-31/task-2.md, task-2-demos/01-cross-plan-chats,
demos/02-writing-a-plan)."""
import re
import unittest

from test.helpers.base import added_lines, baseline, missing_in_order, run_scoped, section
from test.helpers.plan_31 import RULES, SKILLS, Plan31Check

SKILL = SKILLS["cross-plan"]


def step(text, heading, level):
    return section(text, r"^%s$" % re.escape(heading), level) or ""


class CrossPlan(Plan31Check):
    GROUP = "task-2"

    def added(self):
        return [l for l in added_lines(baseline("31", SKILL).splitlines(), self.require(SKILL).splitlines()) if l.strip()]

    @run_scoped
    def test_must_have_4_every_old_line_kept_in_order_and_no_heading_changes(self):
        old, new = baseline("31", SKILL).splitlines(), self.require(SKILL).splitlines()
        self.assertEqual(missing_in_order(old, new), [])
        heads = lambda lines: [l for l in lines if l.startswith("#")]
        self.assertEqual(heads(old), heads(new))
        self.note("\n".join(self.added()))
        self.assertEqual(len(self.added()), 4)

    def test_step_0_asks_about_dropped_plans_right_after_the_plan_view_opens(self):
        lines = step(self.require(SKILL), "0. Setup", 2).splitlines()
        view = next(i for i, l in enumerate(lines) if "**Open the Plan View.**" in l)
        line = lines[view + 1]
        self.note(line)
        self.assertIn("tools/plan-waits reminders", line)
        self.assertIn("`./plans-that-wait.md`", line)
        self.assertIn("A needed plan was dropped", line)
        self.assertIn("before anything else", line)

    def test_step_2_reads_every_other_unfinished_plan_after_the_delta_is_recorded(self):
        body = step(self.require(SKILL), "2. Identify The Delta", 2)
        items = re.findall(r"^(\d)\. (.*)$", body, re.M)
        self.assertEqual([n for n, _ in items], ["0", "1", "2", "3", "4", "5"])
        read = items[4][1]
        self.note(read)
        for needle in ("not `done` or `discarded`", "`goal`", "`final verification`", "`how`",
                       "`What Changes From Before`", "`road map`", "which wins, with a recommendation",
                       "before this plan is approved", "Plan View", "dated line", "`road map evolution`",
                       "never changed", "lists it in `Depends-on Plans`", "changes that part back itself",
                       "fit together raise no question", "`domain-modeling`"):
            self.assertIn(needle, read)

    def test_step_2_writes_the_list_and_runs_the_checker_for_loops(self):
        items = re.findall(r"^(\d)\. (.*)$", step(self.require(SKILL), "2. Identify The Delta", 2), re.M)
        line = items[5][1]
        self.note(line)
        for needle in ("`Depends-on Plans`", "`- plan <id> (<title>): <why it is needed>`", "`- none`",
                       "only edit the same files never go on it", "tools/plan-waits check <id>", "loop",
                       "which plan gives way", "recommendation", "before this plan is approved",
                       "Approving the plan approves the list"):
            self.assertIn(needle, line)

    def test_step_6_5_drops_the_plan_and_asks_about_every_plan_that_needed_it(self):
        body = step(self.require(SKILL), "6.5. Final Approval", 3)
        line = next(l for l in body.splitlines() if l.startswith("4."))
        self.note(line)
        for needle in ("drops the plan", "`discarded`", "A needed plan was dropped", "`./plans-that-wait.md`",
                       "every unfinished plan that lists it"):
            self.assertIn(needle, line)

    @run_scoped
    def test_new_lines_point_to_the_rules_or_the_checker_and_copy_none_of_the_rules(self):
        rules = self.require(RULES)
        for line in self.added():
            self.assertTrue("plans-that-wait.md" in line or "tools/plan-waits" in line, line)
            for copied in ("Move the missing part", "~~plan", "gave up its turn", "can start now"):
                self.assertNotIn(copied, line)
        self.assertIn("Move the missing part", rules)

    def test_no_start_anyway(self):
        self.assertNotRegex(self.require(SKILL), r"(?i)start anyway")

    def test_demo_02_loop_through_any_number_of_plans_is_found(self):
        out, code = self.checker("19-long-loop", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Loop 31 → 32 → 33 → 31", out)

    def test_demo_02_plan_that_only_edits_the_same_file_needs_nothing(self):
        out, code = self.checker("08-approved-shares", "check", "31")
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
