"""Plan-level items of plan/plan-2.md that no single Task owns."""
import json
import os
import re
import unittest

from test.helpers.base import FIXTURES, Check, added_lines, baseline, missing_in_order, path, read, section, run_scoped
from test.plan_26 import changed_lines

PRINCIPLES_LINE = re.compile(r"^\s*(\*\*Principles:\*\*|\*\*Principles\*\*:|Principles:)\s*(.*)$")



def machinery(line):
    """True when a clause of the line asks for a to-do list, checklist or hook (a clause that negates
    the keyword itself, such as "no hook" or "without a to-do tool", does not count)."""
    for clause in re.split(r"[.;:,!?]", line):
        if re.search(r"to-?do|check-?list|\bhooks?\b", clause, re.I) and not re.search(
                r"(\b(no|not|never|without)\b|n[’']t\b)[^.;:,]*?(to-?do|check-?list|\bhooks?\b)", clause, re.I):
            return True
    return False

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

    @run_scoped
    def test_guard_grill_how_files_gain_only_principles_lines(self):
        """Guard (non-negotiable): grill-how unchanged except added Principles: lines. Altered for plan 26: the
        wrapper skill this guard also held is removed by plan/plan-26/task-3.md, so only grill-how is left.
        Altered for plan 26 (plan/plan-26/task-1.md How): grill-how may also lose and gain exactly the lines plan 26
        replaces and adds, as test/plan_26 spells them out."""
        for rel in ("skills/grill-how/SKILL.md",):
            old = baseline("2", rel).splitlines()
            new = (read(rel) or "").splitlines()
            gone, added = changed_lines(rel)
            missing = [l for l in missing_in_order(old, new) if l not in gone]
            extra = [l for l in added_lines(old, new) if l.strip() and not PRINCIPLES_LINE.match(l) and l not in added]
            self.note("%s: missing %r, added non-Principles lines %r" % (rel, missing, extra))
            self.assertEqual(missing, [], "%s lost or changed lines" % rel)
            self.assertEqual(extra, [], "%s gained lines other than Principles: lines" % rel)

    @run_scoped
    def test_guard_no_step_checklist_or_hook_machinery_added(self):
        """Guard: no step checklist, to-do requirement or hook that proves steps ran is added."""
        with open(os.path.join(FIXTURES, "plan-2", "baseline", "snapshot.json")) as handle:
            hooks_before = json.load(handle)["agents_hooks"]
        hooks_now = sorted("agents/hooks/" + f for f in os.listdir(path("agents/hooks"))
                           if not f.startswith("."))
        self.note("agents/hooks before: %s\nagents/hooks now: %s" % (hooks_before, hooks_now))
        self.assertEqual(hooks_now, hooks_before, "a hook was added or removed")
        settings = {rel: bool(re.search(r'"hooks"', read(rel) or "")) for rel in (".claude/settings.json", ".claude/settings.local.json")}
        self.note("hooks in project .claude settings: %r" % settings)
        self.assertFalse(any(settings.values()), "a hook was added to the project's .claude settings")
        offenders = []
        for rel in ("skills/cross-plan/SKILL.md", "skills/grill-what/SKILL.md"):
            extra = added_lines(baseline("2", rel).splitlines(), (read(rel) or "").splitlines())
            hits = [l for l in extra if machinery(l)]
            self.note("%s: offending added lines %r" % (rel, hits))
            offenders += hits
        for name in os.listdir(path("skills")):
            if name.startswith("principle-"):
                text = read("skills/%s/SKILL.md" % name) or ""
                if re.search(r"^hooks:", text, re.M):
                    offenders.append("hooks: frontmatter in " + name)
        self.assertEqual(offenders, [], "step checklist / to-do / hook text added: %r" % offenders)


if __name__ == "__main__":
    unittest.main()
