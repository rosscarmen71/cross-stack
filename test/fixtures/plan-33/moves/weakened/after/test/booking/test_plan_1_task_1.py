"""Plan 1, Task 1.1: prices."""
import unittest

import booking
from test.helpers.plan_1_offline import guest


class T(unittest.TestCase):
    def test_a(self):
        self.assertEqual(booking.price("small", 2), 120)

    def test_b(self):
        self.assertEqual(guest("Ada"), "Guest Ada")
        self.assertEqual(booking.price("large", 1), 100)

    def test_c(self):
        self.assertEqual(booking.discount(400), 360)


if __name__ == "__main__":
    unittest.main()
