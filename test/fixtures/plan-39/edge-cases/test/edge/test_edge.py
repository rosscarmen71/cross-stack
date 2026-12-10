import subprocess
import unittest

LONG = "expected the receipt to read " + "abcdefghij" * 40 + ", found it empty"


class Outcomes(unittest.TestCase):
    """Catches: this class docstring is not a Check's description.
    Misses: nothing.
    """

    def test_assert_equal_with_a_message(self):
        self.assertEqual(1, 2, "expected one seat, found two")

    def test_catches_only_on_the_class(self):
        self.assertTrue(True)

    @unittest.expectedFailure
    def test_expected_failure(self):
        self.assertEqual(1, 2)

    def test_file_named_in_a_failure(self):
        self.fail("plan/plan-3/task-3-demos/01-cross-plan-revision-loop.html does not exist")

    def test_key_error(self):
        heading = {}
        heading["h1"]

    def test_long_message(self):
        self.fail(LONG)

    def test_script_by_its_path(self):
        subprocess.run(["./tools/missing-script.sh"], check=True)

    def test_skipped_for_a_missing_tool(self):
        self.skipTest("could not run: pandoc not found")

    def test_subtests(self):
        for row in (1, 2, 3):
            with self.subTest(row=row):
                self.assertTrue(row == 1, "expected row %d to add up, found it did not" % row)

    @unittest.expectedFailure
    def test_unexpected_success(self):
        self.assertEqual(1, 1)

    def test_value_error(self):
        raise ValueError("bad price: -3")


class BrokenFixture(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        raise RuntimeError("no database")

    def test_first(self):
        self.assertTrue(True)

    def test_second(self):
        self.assertTrue(True)
