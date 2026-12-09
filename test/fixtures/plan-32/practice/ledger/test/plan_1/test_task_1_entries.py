import unittest

from ledger import Ledger


class Entries(unittest.TestCase):
    def test_balance_is_the_sum_of_entries(self):
        ledger = Ledger()
        ledger.add(5)
        ledger.add(7)
        self.assertEqual(ledger.balance(), 12)


if __name__ == "__main__":
    unittest.main()
