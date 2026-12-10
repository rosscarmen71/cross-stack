"""Plan-level must-haves of plan/plan-26.md that no single Task owns."""
import hashlib
import json
import os
import unittest

from test.helpers.base import Check, path, read, run_scoped
from test.helpers.plan_35_edits import PLAN_35_EDITS, undo_plan_35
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
        """skills/cross-map/, agents/, the pstack skills, GLOSSARY.md and docs/adr/ are as before the build. Altered
        for plan 35 (plan/plan-35.md What Changes From Before: "Older guards that freeze the text of ... the three
        agents, the hook ... allow this plan's lines"; the user's decision of 2026-12-09): plan 35's edits to the agents
        and the hook (test/helpers/plan_35_edits.py) are undone first, block by block; every other byte counts."""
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
                        data = handle.read()
                    if rel in PLAN_35_EDITS:
                        data = undo_plan_35(rel, data.decode("utf-8")).encode("utf-8")
                    now[rel] = hashlib.sha256(data).hexdigest()
        if os.path.isfile(path("GLOSSARY.md")):
            with open(path("GLOSSARY.md"), "rb") as handle:
                now["GLOSSARY.md"] = hashlib.sha256(handle.read()).hexdigest()
        changed = sorted(k for k in set(before) | set(now) if before.get(k) != now.get(k))
        self.note("files checked: %d, changed, added or removed: %r" % (len(now), changed))
        self.assertEqual(changed, [])


if __name__ == "__main__":
    unittest.main()
