"""Plan 1, Task 1.3: nights and rates."""
import os
import unittest

import booking

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class T(unittest.TestCase):
    def test_m(self):
        """A night before night 1 cannot be booked."""
        with self.assertRaises(ValueError):
            booking.book(set(), "small", 0)

    def test_n(self):
        """The rates page names every room."""
        with open(os.path.join(ROOT, "docs", "rates.txt")) as handle:
            rates = handle.read()
        for room in booking.ROOMS:
            self.assertIn(room, rates)


if __name__ == "__main__":
    unittest.main()
