"""Plan 2, Task 2.2: the sample bookings, and a guard that held while plan 2 was built."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def plan_done(plan_id):
    with open(os.path.join(ROOT, "plan", "plan-%s.md" % plan_id)) as handle:
        return re.search(r"\*\*Status:\*\*\s*done", handle.read()) is not None


class T(unittest.TestCase):
    def test_h(self):
        """Plan 2's sample bookings file lists three bookings."""
        with open(os.path.join(ROOT, "plan", "plan-2", "sample-bookings.txt")) as handle:
            self.assertEqual(len(handle.read().split()), 3)

    @unittest.skipIf(plan_done("2"), "run-scoped guard: plan 2 is done")
    def test_guard(self):
        """booking.py keeps its four functions while plan 2 is built."""
        with open(os.path.join(ROOT, "booking.py")) as handle:
            self.assertEqual(len(re.findall(r"^def ", handle.read(), re.M)), 4)


if __name__ == "__main__":
    unittest.main()
