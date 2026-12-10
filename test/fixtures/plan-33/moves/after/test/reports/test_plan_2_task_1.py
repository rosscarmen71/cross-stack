"""Plan 2, Task 2.1: the rooms page."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGE = os.path.join(ROOT, "test", "fixtures", "plan-2", "restored", "plan", "plan-2", "demos", "rooms.html")


class T(unittest.TestCase):
    def test_f(self):
        import booking
        self.assertEqual(sorted(booking.ROOMS), ["large", "small"])

    def test_g(self):
        """Every room of the app is on plan 2's rooms page."""
        import booking
        with open(PAGE) as handle:
            page = handle.read()
        for room in booking.ROOMS:
            self.assertIn(room, page)


if __name__ == "__main__":
    unittest.main()
