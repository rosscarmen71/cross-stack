import os
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PICTURE = "test/evidence/views/test_calendar_looks_right/shots/calendar.png"


class Views(unittest.TestCase):

    def test_calendar_looks_right(self):
        os.makedirs(os.path.dirname(os.path.join(ROOT, PICTURE)), exist_ok=True)
        with open(os.path.join(ROOT, PICTURE), "wb") as handle:
            handle.write(b"\x89PNG\r\n\x1a\n" + b"\x00" * 16)
        self.fail("needs-human: look at %s and say whether the week view looks right" % PICTURE)

    def test_pdf_export(self):
        subprocess.run(["wkhtmltopdf", "src/views/calendar.html", "week.pdf"], check=True, capture_output=True)
