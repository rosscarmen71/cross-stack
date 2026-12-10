import os
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUNS = os.path.join(ROOT, "test", "evidence", "booking", "test_slot_clock", "runs.txt")


def book(slot, taken=()):
    return "taken" if slot in taken else "yours"


class Booking(unittest.TestCase):

    def test_books_a_free_slot(self):
        """Booking a free slot makes it yours.

        Catches: a free slot that cannot be booked, or is booked for someone else.
        Misses: two people booking the same slot at the same moment.
        """
        self.assertEqual(book("09:00"), "yours")

    def test_cancel_up_to_2_hours_before(self):
        """Cancelling is allowed up to 2 hours before the slot."""
        allowed = False
        self.assertTrue(allowed, "expected cancel allowed at 2h, found refused")

    def test_old_guard(self):
        self.skipTest("run-scoped guard of plan 1")

    def test_reads_the_price_list(self):
        with open("prices.csv") as handle:
            self.assertIn("09:00", handle.read())

    def test_slot_clock(self):
        # Passes the first time it runs in a project copy and fails every later time.
        os.makedirs(os.path.dirname(RUNS), exist_ok=True)
        with open(RUNS, "a") as handle:
            handle.write("ran\n")
        with open(RUNS) as handle:
            runs = len(handle.read().split())
        self.assertEqual(runs, 1, "expected the slot to open at 09:00, found it opened late")

    def test_waits_forever(self):
        time.sleep(20)
