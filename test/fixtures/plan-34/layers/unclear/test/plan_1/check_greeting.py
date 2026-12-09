"""The Checks of plan 1 in a sample layer for plan 34's Non-negotiable 1.

One Check passes. The other four are the cases plan 34 says are never a pass: one crashes, one is marked skip,
one skips itself because the tool it needs is missing, and one is the 🟡 item only the user can judge."""
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EVIDENCE = os.path.join(ROOT, "test", "evidence", "plan-1", "task-1")
TOOL = "cross-sample-greeting-linter"


def greet(*args):
    return subprocess.run([sys.executable, os.path.join(ROOT, "greet.py"), *args], capture_output=True, text=True)


class Greeting(unittest.TestCase):
    def test_prints_hello_sam(self):
        out = greet("Sam").stdout.strip()
        self.assertEqual(out, "Hello, Sam!", "expected 'Hello, Sam!', found %r" % out)

    def test_reads_the_name_from_the_command_line(self):
        log = open(os.path.join(ROOT, "greetings.log"))          # crashes: no such file
        self.assertIn("Sam", log.read())

    @unittest.skip("not written yet")
    def test_logs_each_greeting_with_its_time(self):
        self.fail("never reached")

    def test_greeting_passes_the_linter(self):
        if shutil.which(TOOL) is None:
            self.skipTest("could not run: %s not found" % TOOL)
        subprocess.run([TOOL, os.path.join(ROOT, "greet.py")], check=True)

    def test_greeting_feels_friendly(self):
        """🟡 item: saves a picture of what the user sees next to the demo's name, and reports needs-human."""
        os.makedirs(EVIDENCE, exist_ok=True)
        picture = os.path.join(EVIDENCE, "01-greeting.txt")
        with open(picture, "w") as handle:
            handle.write("$ python3 greet.py Sam\n" + greet("Sam").stdout)
        self.fail("needs-human: compare %s with plan/plan-1/demos/01-greeting.md" % picture)


if __name__ == "__main__":
    unittest.main()
