"""Plan-level items of plan/plan-28.md: Must-haves 1 and 4, Done-when 3 and 4."""
import difflib
import os
import subprocess
import unittest

from test.helpers.base import FIXTURES, ROOT, added_lines, baseline, read, section
from test.helpers.plan_35_edits import undo_plan_35
from test.plan_28 import (CHANGED, FILE_SCOPE, OLD_TESTS, PRINCIPLE_ENTRIES, PRINCIPLES_LINES, PROSE, REPLACED, SKILL,
                          TABLE_ROWS, Plan28Check, other_specs)

BASE = "08e60a1"
OWN = ("test/plan_28/", "test/fixtures/plan-28/")


def diff(old, new):
    """(old lines gone, new lines added), from a real line diff: a greedy in-order match would pair a replaced line
    with a later identical one, such as 4.4's and 6.3's "For each `Task`, in id order:"."""
    gone, added = [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op != "equal":
            gone += old[i1:i2]
            added += new[j1:j2]
    return gone, added


def plan_28_files():
    """Every file a plan-28 commit touched since the base, plus uncommitted changes, so other plans merged later do
    not count."""
    log = subprocess.run(["git", "log", "--name-only", "--format=", "--grep=(plan-28)", "--fixed-strings",
                          "%s..HEAD" % BASE], cwd=ROOT, capture_output=True, text=True)
    now = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, capture_output=True,
                         text=True)
    if log.returncode != 0:
        raise AssertionError("git log failed in %s: %s" % (ROOT, log.stderr))
    files = set(log.stdout.split()) | {l[3:] for l in now.stdout.splitlines()}
    return sorted(f for f in files if "__pycache__" not in f and not f.startswith("test/evidence/"))


class PlanLevel(Plan28Check):
    GROUP = "plan"

    def test_must_have_1_untouched_lines_stay_word_for_word_in_order(self):
        """Altered for plan 31 (plan/plan-31.md How): the lines plan 31 adds to these files after its own baseline
        (test/fixtures/plan-31/baseline/) are allowed too; nothing else is. Altered for plan 35 (plan/plan-35.md What
        Changes From Before: "Older guards that freeze the text of ... the guides allow this plan's lines"; the user's
        decision of 2026-12-09): plan 35's edits (test/helpers/plan_35_edits.py) are undone first, block by block."""
        allowed = {l for task in (1, 2, 3, 4) for p in other_specs(task) for l in p.text.splitlines()}
        for rel in CHANGED:
            if os.path.isfile(os.path.join(FIXTURES, "plan-31", "baseline", rel)):
                allowed |= set(added_lines(baseline("31", rel).splitlines(), self.require(rel).splitlines()))
        allowed |= set(PRINCIPLE_ENTRIES.values()) | set(TABLE_ROWS) | set(PRINCIPLES_LINES)
        problems = {}
        for rel in CHANGED:
            old, new = baseline("28", rel).splitlines(), undo_plan_35(rel, self.require(rel)).splitlines()
            gone, added = diff(old, new)
            unnamed = [l for l in gone if not any(l.startswith(r) for r in REPLACED[rel])]
            kept = [r for r in REPLACED[rel] if not any(l.startswith(r) for l in gone)]
            prose = [line for _, f, line in PROSE if f == rel]
            extra = [l for l in added
                     if l.strip() and l not in allowed and not any(p in l for p in prose)]
            self.note("%s: %d lines gone, unnamed %r, named but kept %r, unexpected additions %r"
                      % (rel, len(gone), unnamed, kept, extra))
            if unnamed or kept or extra:
                problems[rel] = {"gone but not named": unnamed, "named but unchanged": kept, "added": extra}
        self.assertEqual(problems, {}, "lines changed other than those the plan names: %r" % problems)

    def test_must_have_4_only_the_named_files_change(self):
        changed = plan_28_files()
        outside = [f for f in changed if f not in FILE_SCOPE + OLD_TESTS and not f.startswith(OWN)]
        self.note("changed since %s:\n%s\noutside the plan: %r" % (BASE, "\n".join(changed), outside))
        self.assertEqual(outside, [], "files outside the plan's scope changed")

    def test_principles_list_names_every_step_that_names_a_rule(self):
        end = section(self.require(SKILL), r"^Principles$", level=2) or ""
        lines = end.splitlines()
        for name, entry in PRINCIPLE_ENTRIES.items():
            self.note(entry)
            self.assertIn(entry, lines, "the %s entry" % name)
        named = {"## 2. Identify The Delta": "principle-shaping-or-settled-work",
                 "### 3.0. Design First?": "principle-shaping-or-settled-work",
                 "### 4.1. Break Down Into Tasks": "principle-shaping-or-settled-work"}
        for heading, rule in named.items():
            self.assertIn("`%s`" % rule, self.principles_line(heading), heading)

    def test_every_old_test_it_changes_is_listed_in_what_changes_from_before(self):
        listed = section(read("plan/plan-28.md") or "", r"^What Changes From Before$", level=2) or ""
        old = [f for f in plan_28_files() if f.startswith("test/") and not f.startswith(OWN)]
        self.note("old tests changed: %r" % old)
        self.assertEqual([f for f in old if "`%s`" % f not in listed], [], "old tests changed but not listed")
        self.assertTrue(set(old) <= set(OLD_TESTS))


if __name__ == "__main__":
    unittest.main()
