"""Plan-level items of plan/plan-2.md that no single Task owns."""
import json
import os
import re
import unittest

from test.helpers.base import FIXTURES, Check, added_lines, baseline, missing_in_order, path, read, section, run_scoped

class PlanLevel(Check):
    GROUP = "plan"

    def test_research_stand_in_is_a_web_research_sub_agent(self):
        """Demo 01 rule: until /cross-research exists, research is a web-research sub-agent."""
        hits = {}
        for rel in ("skills/principle-clarify-first/SKILL.md", "skills/cross-plan/SKILL.md", "skills/grill-what/SKILL.md"):
            text = read(rel) or ""
            lines = [l for l in re.split(r"\n\s*\n", text)
                     if "cross-research" in l and re.search(r"sub-?agent", l, re.I) and re.search(r"web", l, re.I)]
            hits[rel] = lines
            self.note("%s: %r" % (rel, lines))
        self.assertTrue(any(hits.values()), "no skill says research is done by a web-research sub-agent until /cross-research exists")


if __name__ == "__main__":
    unittest.main()
