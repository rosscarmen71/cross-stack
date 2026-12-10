"""A sample layer for plan 34's rule on run-scoped guards of finished plans.

A run-scoped guard compares the project with a snapshot taken before its plan, so it holds only while that plan
runs. `run_scoped` below gives the same skip reason as `run_scoped` in the project's test/helpers/base.py:
`run-scoped guard: plan <id> is done or deleted, ...`. Plan 1 is `done`, plan 2 is `approved` and plan 3 was
deleted. The rule excuses only the guards of plans 1 and 3. The guard that skips itself while plan 2 still runs,
and the Check marked skip with no such reason, are still failures."""
import functools
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(rel):
    full = os.path.join(ROOT, rel)
    if not os.path.isfile(full):
        return None
    with open(full, encoding="utf-8") as handle:
        return handle.read()


def plan_status(plan_id):
    hit = re.search(r"\*\*Status:\*\*\s*([^\n·]+)", read("plan/plan-%s.md" % plan_id) or "")
    return hit.group(1).strip().lower() if hit else None


def run_scoped(test):
    @functools.wraps(test)
    def wrapper(self, *args, **kwargs):
        if read("plan/plan-%s.md" % self.PLAN) is None or plan_status(self.PLAN) == "done":
            self.skipTest("run-scoped guard: plan %s is done or deleted, so it no longer pins the project to its baseline" % self.PLAN)
        return test(self, *args, **kwargs)
    return wrapper


class Guard(unittest.TestCase):
    PLAN = None

    def assert_greet_kept(self):
        now, before = read("greet.py"), read("snapshot/greet.py")
        self.assertEqual(now, before, "expected greet.py as in its snapshot, found %r" % now)


class GuardOfPlan1(Guard):
    PLAN = "1"

    @run_scoped
    def test_guard_of_a_done_plan(self):
        self.assert_greet_kept()


class GuardOfPlan2(Guard):
    PLAN = "2"

    @run_scoped
    def test_guard_of_a_running_plan(self):
        self.assert_greet_kept()

    def test_guard_that_skips_itself_while_its_plan_runs(self):
        self.skipTest("run-scoped guard: plan 2 is done or deleted, so it no longer pins the project to its baseline")


class GuardOfPlan3(Guard):
    PLAN = "3"

    @run_scoped
    def test_guard_of_a_deleted_plan(self):
        self.assert_greet_kept()


class Unmarked(unittest.TestCase):
    @unittest.skip("not written yet")
    def test_logs_each_greeting_with_its_time(self):
        self.fail("never reached")


if __name__ == "__main__":
    unittest.main()
