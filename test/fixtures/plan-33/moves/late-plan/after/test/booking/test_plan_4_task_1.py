"""Plan 4, Task 4.1: longer stays."""
import unittest

import booking


class T(unittest.TestCase):
    def test_k(self):
        self.assertEqual(booking.price("large", 2), 200)

    def test_l(self):
        self.assertEqual(booking.discount(200), 200)


if __name__ == "__main__":
    unittest.main()
