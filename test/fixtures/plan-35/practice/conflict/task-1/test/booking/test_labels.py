import unittest

import booking


class Labels(unittest.TestCase):
    def test_label_has_two_digits(self):
        self.assertEqual(booking.label(9), "09:00")
