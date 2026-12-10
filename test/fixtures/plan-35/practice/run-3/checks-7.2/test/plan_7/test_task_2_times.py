import unittest

import booking


class Times(unittest.TestCase):
    def test_one_time_per_hour(self):
        self.assertEqual(booking.times(9, 12), ["09:00", "10:00", "11:00"])

    def test_no_times_when_closed(self):
        self.assertEqual(booking.times(9, 9), [])
