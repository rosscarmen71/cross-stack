"""Plan-level must-haves of plan/plan-26.md that no single Task owns."""
import hashlib
import json
import os
import unittest

from test.helpers.base import Check, path, read, run_scoped
from test.helpers.plan_26 import BASELINE, EDITS, expected_text


class PlanLevel(Check):
    PLAN = "26"
    GROUP = "plan"

    @run_scoped
    def test_must_have_1_every_other_line_stays_word_for_word(self):
        bad = [rel for rel in sorted(EDITS) if (read(rel) or "") != expected_text(rel)]
        self.note("files checked: %d, differing: %r" % (len(EDITS), bad))
        self.assertEqual(bad, [])

    @run_scoped
    def test_must_have_2_and_4_untouched_areas_stay_byte_for_byte(self):
        """skills/cross-map/, agents/, the pstack skills, GLOSSARY.md and docs/adr/ are as before the build."""
        with open(os.path.join(BASELINE, "snapshot.json")) as handle:
            before = json.load(handle)["untouched_sha256"]
        now = {}
        for top in ("skills/cross-map", "agents", "skills/third-party/pstack", "docs/adr"):
            for dirpath, dirnames, filenames in os.walk(path(top)):
                dirnames[:] = [d for d in dirnames if d != "__pycache__"]
                for f in filenames:
                    if f == ".DS_Store" or f.endswith(".pyc"):
                        continue
                    rel = os.path.relpath(os.path.join(dirpath, f), path("")).replace(os.sep, "/")
                    with open(os.path.join(dirpath, f), "rb") as handle:
                        now[rel] = hashlib.sha256(handle.read()).hexdigest()
        if os.path.isfile(path("GLOSSARY.md")):
            with open(path("GLOSSARY.md"), "rb") as handle:
                now["GLOSSARY.md"] = hashlib.sha256(handle.read()).hexdigest()
        changed = sorted(k for k in set(before) | set(now) if before.get(k) != now.get(k))
        self.note("files checked: %d, changed, added or removed: %r" % (len(now), changed))
        self.assertEqual(changed, [])


if __name__ == "__main__":
    unittest.main()
