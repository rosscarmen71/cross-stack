import unittest

from shelf import Shelf


def shelf_with(*titles):
    shelf = Shelf()
    for title in titles:
        shelf.add_book(title)
    return shelf


class LendingTest(unittest.TestCase):
    def test_already_lent_refused(self):
        shelf = shelf_with("Dune")
        shelf.lend("Dune", "ana")
        with self.assertRaises(ValueError):
            shelf.lend("Dune", "ben")

    def test_limit_5(self):
        shelf = shelf_with(*"ABCDEF")
        for title in "ABCDE":
            shelf.lend(title, "ana")
        with self.assertRaises(ValueError):
            shelf.lend("F", "ana")

    def test_due_date(self):
        shelf = shelf_with("Dune")
        shelf.lend("Dune", "ana", 3)
        self.assertEqual(shelf.due["Dune"], 17)

    def test_reserved_book_only_for_member(self):
        shelf = shelf_with("Dune")
        shelf.reserve("Dune", "ana")
        with self.assertRaises(ValueError):
            shelf.lend("Dune", "ben")
        shelf.lend("Dune", "ana")

    def test_cancel_reservation(self):
        shelf = shelf_with("Dune")
        shelf.reserve("Dune", "ana")
        shelf.cancel_reservation("Dune")
        shelf.lend("Dune", "ben")
