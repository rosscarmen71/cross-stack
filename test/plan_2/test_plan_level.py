"""Plan-level items of plan/plan-2.md that no single Task owns."""
import json
import os
import re
import unittest

from test.helpers.base import FIXTURES, Check, added_lines, baseline, missing_in_order, path, read, section, run_scoped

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
        """Guard (non-negotiable): grill-how and grill-how-with-docs unchanged except added Principles: lines.
        Narrowed for plan 4 (plan 4 how N11): skills/grill-how/SKILL.md may also gain exactly one line, the
        "Offer a prototype" bullet word for word, once; grill-how-with-docs gains nothing but Principles: lines."""
        from test.plan_4 import GRILL_HOW, GRILL_HOW_BULLET
        for rel in ("skills/grill-how/SKILL.md", "skills/grill-how-with-docs/SKILL.md"):
            old = baseline("2", rel).splitlines()
            new = (read(rel) or "").splitlines()
            missing = missing_in_order(old, new)
            extra = [l for l in added_lines(old, new) if l.strip() and not PRINCIPLES_LINE.match(l)]
            bullet = [l for l in extra if rel == GRILL_HOW and l == GRILL_HOW_BULLET]
            if len(bullet) == 1:
                extra.remove(GRILL_HOW_BULLET)
            self.note("%s: missing %r, plan 4 bullet added %d time(s), other added non-Principles lines %r" % (
                rel, missing, len(bullet), extra))
            self.assertEqual(missing, [], "%s lost or changed lines" % rel)
            self.assertEqual(extra, [], "%s gained lines other than Principles: lines and plan 4's one bullet" % rel)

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
