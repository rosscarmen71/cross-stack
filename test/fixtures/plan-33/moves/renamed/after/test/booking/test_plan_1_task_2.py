"""Plan 1, Task 1.2: booking and cancelling."""
import unittest

import booking


class T(unittest.TestCase):
    def test_d_now(self):
        with self.assertRaises(ValueError):
            booking.book({("small", 1)}, "small", 1)

    def test_e(self):
        self.assertEqual(booking.cancel({("small", 1)}, "small", 1), set())


if __name__ == "__main__":
    unittest.main()
