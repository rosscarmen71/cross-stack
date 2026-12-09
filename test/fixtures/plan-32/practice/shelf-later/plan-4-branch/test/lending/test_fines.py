import hashlib
import unittest

from shelf import Shelf


class FinesTest(unittest.TestCase):
    def test_late_fine_10_cents_a_day(self):
        shelf = Shelf()
        shelf.add_book("Dune")
        shelf.lend("Dune", "ana", 0)
        self.assertEqual(shelf.fine("Dune", 17), 30)


class Plan4GuardTest(unittest.TestCase):
    def test_readme_unchanged_while_plan_4_is_built(self):
        with open("README.md", "rb") as handle:
            self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), "6d0af9e93980b141a29dc71f36cce528b734299aa3a7924316747eb5bc3edf6c")
