import unittest

import booking


class Hours(unittest.TestCase):
    def test_shop_opens_at_nine(self):
        self.assertEqual(booking.open_hours()[0], 9)

    def test_shop_closes_at_five(self):
        self.assertEqual(booking.open_hours()[1], 17)
