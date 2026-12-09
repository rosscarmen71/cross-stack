import unittest

import booking


class Hours(unittest.TestCase):
    def test_open_hours_are_nine_to_five(self):
        self.assertEqual(booking.open_hours(), (9, 17))
