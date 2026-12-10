import unittest

from booking import slots


class Slots(unittest.TestCase):
    def test_one_slot_per_opening_hour(self):
        self.assertEqual(slots(9, 12), [9, 10, 11])
