import unittest


def setUpModule():
    raise RuntimeError("no server")


class Served(unittest.TestCase):

    def test_page(self):
        self.assertTrue(True)
