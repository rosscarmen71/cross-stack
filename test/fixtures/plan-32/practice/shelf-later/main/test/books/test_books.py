import unittest

from shelf import Shelf


class BooksTest(unittest.TestCase):
    def test_list_books_a_to_z(self):
        shelf = Shelf()
        for title in ("Emma", "Dune", "Ulysses"):
            shelf.add_book(title)
        self.assertEqual(shelf.list_books(), ["Dune", "Emma", "Ulysses"])

    def test_titles_trimmed(self):
        shelf = Shelf()
        shelf.add_book("  Dune ")
        self.assertEqual(shelf.list_books(), ["Dune"])
