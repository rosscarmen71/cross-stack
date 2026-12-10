"""Plan-level items of plan/plan-5.md that no single Task owns: the 9 playbooks are written and reachable from the
brief, and nothing else outside the Verification Layer changes. The Evidence-run Checks (the 6 live
/cross-research runs) are in research_run_checks.py."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, run_scoped
from test.helpers.plan_5 import AGENT, NINE, PROTOTYPES, SKILL, sha, snapshot


class PlanLevel(Check):
    PLAN = "5"
    GROUP = "plan"

    def test_nine_playbooks_non_empty_and_reachable_from_the_brief(self):
        """FV Files: the 9 playbooks are non-empty and each is reachable from the brief the skill builds (its name
        matches `scope-<scope>.md` or `conjure-<type>.md` for a scope and an Output Type SKILL.md names)."""
        skill = self.require(SKILL)
        types = re.findall(r"^\s+\* `([a-z-]+)`: ", skill.split("## 3. Split Into Parts")[1].split("## 4.")[0], re.M)
        self.note("Output Types in SKILL.md step 3.3: %r" % types)
        self.assertIn("playbooks/scope-<scope>.md", skill, "SKILL.md step 5 no longer names scope-<scope>.md")
        self.assertIn("playbooks/conjure-<type>.md", skill, "SKILL.md step 5 no longer names conjure-<type>.md")
        problems = []
        for rel in NINE:
            name = os.path.basename(rel)
            m = re.match(r"^(scope|conjure)-([a-z-]+)\.md$", name)
            reachable = bool(m) and ((m.group(1) == "scope" and m.group(2) in ("narrow", "broad")) or
                                     (m.group(1) == "conjure" and m.group(2) in types))
            size = os.path.getsize(path(rel)) if os.path.isfile(path(rel)) else None
            self.note("%-50s size %s, reachable %s" % (rel, size, reachable))
            if not size:
                problems.append("%s is %s" % (name, "missing" if size is None else "empty (0 bytes)"))
            if not reachable:
                problems.append("%s is not reachable from the brief" % name)
        self.assertEqual(problems, [], "the playbooks hold no research method yet: %s" % "; ".join(problems))


if __name__ == "__main__":
    unittest.main()
