import unittest

from shelf import Shelf


class ReturnsTest(unittest.TestCase):
    def test_return_makes_book_available(self):
        shelf = Shelf()
        shelf.add_book("Dune")
        shelf.lend("Dune", "ana", "C1")
        shelf.return_book("Dune")
        shelf.lend("Dune", "ben", "C2")
        self.assertEqual(shelf.books["Dune"], "ben")


if __name__ == "__main__":
    unittest.main()
