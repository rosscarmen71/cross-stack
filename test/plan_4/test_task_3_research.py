"""Task 4.3: /cross-research hands off to /cross-prototype (plan/plan-4/task-3.md,
task-3-demos/01-research-edits.spec.md, plan how Q8, N10 and the rule on /cross-research's 7 Output Types).

The expected SKILL.md is built from the baseline at bfce77c with exactly the spec's five line edits, so any other
change, and any missing edit, turns the Check red."""
import os
import re
import unittest

from test.helpers.base import Check, path, run_scoped
from test.plan_4 import (CONJURE_PROTOTYPES, RESEARCH_EDITS, RESEARCH_SKILL, SEVEN_TYPES, baseline_text, flat,
                         frontmatter, snapshot, sha)

POINTER = 'This needs /cross-prototype: <the question>'


def expected_skill():
    """skills/cross-research/SKILL.md as the spec's Rules table says it must read."""
    lines = baseline_text(RESEARCH_SKILL).split("\n")
    out = []
    for i, line in enumerate(lines, start=1):
        if i == 3:
            assert ", examples, prototypes)" in line
            out.append(line.replace(", examples, prototypes)", ", examples)"))
        elif i == 110:
            assert line.endswith(" → `answer` → `prototypes`.")
            out.append(line.replace(" → `answer` → `prototypes`.", " → `answer`."))
        elif i in RESEARCH_EDITS and RESEARCH_EDITS[i] is not None:
            before, after = RESEARCH_EDITS[i]
            assert line == before, "baseline line %d is not %r" % (i, before)
            if after is not None:
                out.append(after)
        else:
            out.append(line)
    return "\n".join(out)


class Research(Check):
    PLAN = "4"
    GROUP = "task-3"

    def skill(self):
        return self.require(RESEARCH_SKILL)

    def test_skill_md_is_the_baseline_with_exactly_the_five_line_edits(self):
        """Spec Rules table / Task FV / N10: the diff of SKILL.md touches only lines 3, 93, 101 (deleted), 108 and 110,
        each exactly as the spec gives it; no other line changes."""
        want, now = expected_skill(), self.skill()
        self.save("expected-SKILL.md", want)
        self.save("actual-SKILL.md", now)
        import difflib
        diff = "\n".join(difflib.unified_diff(want.split("\n"), now.split("\n"), "expected", "actual", lineterm=""))
        self.save("expected-vs-actual.diff", diff)
        self.note("differences from the expected file:\n%s" % (diff or "(none)"))
        self.assertEqual(now, want, "skills/cross-research/SKILL.md is not the baseline with exactly the five line edits "
                                    "(see expected-vs-actual.diff)")

    def test_description_type_list_and_run_order_have_seven_types_without_prototypes(self):
        """Plan rule: /cross-research lists 7 Output Types; `prototypes` is gone from its description, type list,
        inference rules and run order; "These are the only 7"."""
        text = self.skill()
        desc = frontmatter(text).get("description", "")
        m = re.search(r"Output Types \(([^)]*)\)", desc)
        listed = [t.strip() for t in m.group(1).split(",")] if m else []
        self.note("description types: %r" % listed)
        self.assertEqual(sorted(listed), sorted(SEVEN_TYPES), "the description does not list exactly the 7 types")
        self.assertIn("These are the only 7:", text, "step 3 does not say 'These are the only 7:'")
        step_3 = text.split("These are the only")[1].split("4. **Keep the given types")[0] if "These are the only" in text else ""
        typed = re.findall(r"^\s+\* `([a-z-]+)`: ", step_3, re.M)
        self.note("type list: %r" % typed)
        self.assertEqual(sorted(typed), sorted(SEVEN_TYPES), "the type list is not the 7 types")
        order = [l for l in text.splitlines() if "**Order the types in each part**" in l]
        self.note("run order: %r" % order)
        self.assertTrue(order and order[0].rstrip().endswith("→ `answer`."), "the run order does not end at `answer`")

    def test_try_it_rule_points_to_cross_prototype_and_asks_yes_no(self):
        """Spec behaviors 1-2 / examples: a "try it" or "build a quick version" request makes no prototypes part; the
        report's last line is "This needs /cross-prototype: <the question>" and the main agent asks the user yes/no.
        `Outputs: prototypes` is no longer a valid type, so it falls to the same rule."""
        rule = [l for l in self.skill().splitlines() if '"try it"' in l]
        self.note("try-it rule: %r" % rule)
        self.assertEqual(len(rule), 1, "no single 'try it' inference rule")
        self.assertIn(POINTER, rule[0], "the try-it rule does not end the report with the /cross-prototype pointer")
        self.assertRegex(rule[0], r"not research", "the rule does not say a try-it request is not research")
        self.assertRegex(rule[0], r"main agent asks the user \(yes/no\)", "the rule does not have the main agent ask yes/no")

    def test_word_prototypes_gone_except_inside_the_pointer(self):
        """Spec Rules: the word `prototypes` no longer appears in SKILL.md, except inside the pointer text
        (/cross-prototype)."""
        hits = [l for l in self.skill().splitlines() if re.search(r"\bprototypes\b", l)]
        self.note("lines with 'prototypes': %r" % hits)
        self.assertEqual(hits, [], "SKILL.md still names `prototypes`")

    def test_conjure_prototypes_md_is_deleted(self):
        """Spec Rules / plan Permissions / Task FV: skills/cross-research/playbooks/conjure-prototypes.md no longer
        exists."""
        exists = os.path.exists(path(CONJURE_PROTOTYPES))
        self.note("%s exists: %s" % (CONJURE_PROTOTYPES, exists))
        self.assertFalse(exists, "conjure-prototypes.md still exists")

    @run_scoped
    def test_guard_every_other_cross_research_file_unchanged(self):
        """Spec Rules / Task FV / plan out of scope: no other file in skills/cross-research/ changes (the empty
        playbooks included), and no file is added there. Run-scoped: compares with bfce77c."""
        snap = snapshot()["tracked_sha256"]
        before = {f: d for f, d in snap.items() if f.startswith("skills/cross-research/")
                  and f not in (RESEARCH_SKILL, CONJURE_PROTOTYPES)}
        changed = sorted(f for f, d in before.items() if sha(f) != d)
        now = []
        for dirpath, _, files in os.walk(path("skills/cross-research")):
            for f in files:
                rel = os.path.relpath(os.path.join(dirpath, f), path("")).replace(os.sep, "/")
                if f != ".DS_Store" and "__pycache__" not in rel:
                    now.append(rel)
        added = sorted(set(now) - set(snap))
        self.note("guarded %d files; changed %r; added %r" % (len(before), changed, added))
        self.assertEqual((changed, added), ([], []), "other /cross-research files changed or were added")


if __name__ == "__main__":
    unittest.main()
