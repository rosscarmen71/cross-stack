import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUNS = os.path.join(ROOT, "test", "evidence", "ok", "test_first_time_only", "runs.txt")


class Ok(unittest.TestCase):

    def test_adds(self):
        self.assertEqual(2 + 2, 4)

    def test_first_time_only(self):
        os.makedirs(os.path.dirname(RUNS), exist_ok=True)
        with open(RUNS, "a") as handle:
            handle.write("ran\n")
        with open(RUNS) as handle:
            runs = len(handle.read().split())
        self.assertEqual(runs, 1, "expected the first run, found run %d" % runs)

    @unittest.expectedFailure
    def test_known_bug(self):
        self.assertEqual(1, 2)

    def test_not_today(self):
        self.skipTest("not today")
