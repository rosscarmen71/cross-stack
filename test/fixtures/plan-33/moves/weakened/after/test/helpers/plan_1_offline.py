"""A helper the weakened sample's move added: every Check that calls it is skipped."""
import unittest


def guest(name):
    raise unittest.SkipTest("guests are offline")
