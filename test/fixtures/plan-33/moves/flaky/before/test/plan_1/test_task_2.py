"""Plan 1, Task 1.2: booking and cancelling."""
import os
import subprocess
import unittest

import booking

HERE = os.path.dirname(os.path.abspath(__file__))


def flip():
    """True on every other run: a marker in the git folder, which every worktree of the project shares."""
    common = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=HERE, capture_output=True,
                            text=True).stdout.strip()
    marker = os.path.join(HERE, common, "flaky-marker")
    if os.path.exists(marker):
        os.remove(marker)
        return True
    open(marker, "w").close()
    return False


class T(unittest.TestCase):
    def test_d(self):
        with self.assertRaises(ValueError):
            booking.book({("small", 1)}, "small", 1)

    def test_e(self):
        self.assertFalse(flip(), "fails on every other run")
        self.assertEqual(booking.cancel({("small", 1)}, "small", 1), set())


if __name__ == "__main__":
    unittest.main()
