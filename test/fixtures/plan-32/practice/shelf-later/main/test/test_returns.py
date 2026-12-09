import unittest

from shelf import Shelf


class ReturnsTest(unittest.TestCase):
    def test_return_makes_book_available(self):
        shelf = Shelf()
        shelf.add_book("Dune")
        shelf.lend("Dune", "ana")
        shelf.return_book("Dune")
        shelf.lend("Dune", "ben")
        self.assertEqual(shelf.books["Dune"], "ben")
