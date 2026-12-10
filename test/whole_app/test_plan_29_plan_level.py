"""Plan-level items of plan/plan-29.md that no single Task owns."""
import glob
import hashlib
import os
import re

from test.helpers.base import ROOT, path, run_scoped
from test.helpers.plan_29 import SkillText

PSTACK_HELPERS = {
    "skills/blast-radius/SKILL.md": "0d28117b6fd23ab51f6fa35c6baf512e1652eb61784f0f31b6096ada6819ec75",
    "skills/interrogate/SKILL.md": "6c48a82c94c7c5129f9a13b39a9e6043a1b0189cec44227f1d839ae707d2de44",
    "skills/swarm/SKILL.md": "383e42e0ed0ae8d7a859ad9ec6de1c69169f5def3b8eed121c2c1a802b8aae7a",
}
CRITIQUE_FILES = ["SKILL.md", "playbooks/code.md", "playbooks/skill.md", "playbooks/tickets.md"]
DEMOS = ["01-the-tickets", "02-a-whole-run", "03-the-design-handoff", "04-critiquing-a-skill", "05-is-it-proven",
         "06-what-happens-to-a-proven-problem"]


class PlanLevel(SkillText):
    GROUP = "plan"

    @run_scoped
    def test_nn11_interrogate_swarm_and_blast_radius_stay_as_they_are(self):
        found = {}
        for folder in ("interrogate", "swarm", "blast-radius"):
            for full in glob.glob(os.path.join(ROOT, "skills", folder, "**", "*"), recursive=True):
                if os.path.isfile(full) and "__pycache__" not in full:
                    with open(full, "rb") as handle:
                        found[os.path.relpath(full, ROOT)] = hashlib.sha256(handle.read()).hexdigest()
        self.note("found: %r" % found)
        self.assertEqual(found, PSTACK_HELPERS)

    @run_scoped
    def test_cross_critique_holds_only_its_four_files(self):
        root = path("skills/cross-critique")
        files = sorted(os.path.relpath(f, root) for f in glob.glob(os.path.join(root, "**", "*"), recursive=True)
                       if os.path.isfile(f))
        self.note("files: %r" % files)
        self.assertEqual(files, CRITIQUE_FILES)

    def test_nn9_never_opens_cross_research(self):
        bad = []
        for rel in CRITIQUE_FILES:
            for line in self.require("skills/cross-critique/" + rel).splitlines():
                if "/cross-research" in line and not re.search(r"\b[Nn]ever\b", line):
                    bad.append("%s: %s" % (rel, line))
        self.assertEqual(bad, [], "a line names /cross-research without 'never'")

    def test_final_verification_demos_exist(self):
        for name in DEMOS:
            self.require("plan/plan-29/demos/%s.html" % name)
            self.require("plan/plan-29/demos/%s.spec.md" % name)

    def test_glossary_coverage_grid_has_one_row_per_kind_for_one_part(self):
        glossary = self.require("GLOSSARY.md")
        entry = re.search(r"\*\*Coverage Grid\*\*:\n(.+)\n", glossary)
        self.note("entry: %r" % (entry and entry.group(1)))
        self.assertTrue(entry)
        self.assertTrue(entry.group(1).endswith("With one part, it is one row per `Attack Area`."))
