import unittest

import booking


class Times(unittest.TestCase):
    def test_times_are_two_digit_hours(self):
        self.assertEqual(booking.times(9, 11), ["09:00", "10:00"])

    def test_guard_times_unchanged(self):
        self.assertEqual(booking.open_hours(), (9, 17))
