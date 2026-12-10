"""House rules, written by hand before any plan."""
import unittest

import booking


class Rules(unittest.TestCase):
    def test_i(self):
        self.assertTrue(all(booking.price(room, 1) > 0 for room in booking.ROOMS))

    def test_j(self):
        self.assertEqual(booking.book(set(), "large", 3), {("large", 3)})


if __name__ == "__main__":
    unittest.main()
