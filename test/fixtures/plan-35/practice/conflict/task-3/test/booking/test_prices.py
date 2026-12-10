import unittest


class Prices(unittest.TestCase):
    def test_price_before_noon(self):
        import prices
        self.assertEqual(prices.price(9), 10)
