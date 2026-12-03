"""Task 4.4: /cross-execute reuses saved prototypes (plan/plan-4/task-4.md,
task-4-demos/01-execute-playbook-edits.spec.md, plan how Q9 and N10).

skills/cross-execute/playbooks/prototype.md must be the baseline (bfce77c) plus exactly three additions: a step 1b
line right after step 1, a sentence at the end of step 3 and a sentence at the end of step 6. "At the end of step N"
is read as either appended to that step's line (after one space) or as the line right after it; both keep every
baseline line and remove nothing."""
import os
import re
import unittest

from test.helpers.base import Check, path, run_scoped
from test.plan_4 import (EXECUTE_1B, EXECUTE_PROTOTYPE, EXECUTE_STEP_3, EXECUTE_STEP_6, baseline_text, snapshot,
                         sha)


def step_index(lines, n):
    return next(i for i, l in enumerate(lines) if l.startswith("%d. " % n))


class ExecutePlaybook(Check):
    PLAN = "4"
    GROUP = "task-4"

    def lines(self):
        return self.require(EXECUTE_PROTOTYPE).split("\n")

    def strip_addition(self, lines, step, sentence):
        """Remove one sentence added at the end of baseline step `step` (appended or on the next line). Returns the
        lines without it, or None when the sentence is not at the end of that step."""
        try:
            i = step_index(lines, step)
        except StopIteration:
            return None
        if lines[i].endswith(" " + sentence):
            return lines[:i] + [lines[i][:-len(" " + sentence)]] + lines[i + 1:]
        if i + 1 < len(lines) and lines[i + 1].strip() == sentence:
            return lines[:i + 1] + lines[i + 2:]
        return None

    def test_step_1b_follows_step_1_word_for_word(self):
        """Spec Rule 1 / behavior 1 / example 1: after step 1, a new step "1b. Check `plan/plan-<id>/prototypes/*/README.md`.
        If one already answers this decision, use its verdict and skip to Report." (use the verdict, build nothing)."""
        lines = self.lines()
        i = step_index(lines, 1)
        nxt = next((l for l in lines[i + 1:] if l.strip()), "")
        self.note("line after step 1: %r" % nxt)
        self.assertEqual(nxt.strip(), EXECUTE_1B, "step 1 is not followed by the exact step 1b")

    def test_step_3_ends_with_the_real_dummy_and_verdict_sentence(self):
        """Spec Rule 2 / behavior 2 / example 2: at the end of step 3, "Mark every part REAL or DUMMY, and write the
        verdict in the format of `skills/cross-prototype/templates/prototype-readme.md`."."""
        self.assertIsNotNone(self.strip_addition(self.lines(), 3, EXECUTE_STEP_3), "step 3 does not end with the "
                             "REAL/DUMMY and verdict-format sentence")

    def test_step_6_ends_with_the_call_cross_prototype_sentence(self):
        """Spec Rule 3 / behavior 3: at the end of step 6, "Or call `/cross-prototype` instead, which pauses the run to
        ask the user."."""
        self.assertIsNotNone(self.strip_addition(self.lines(), 6, EXECUTE_STEP_6), "step 6 does not end with the "
                             "call-/cross-prototype sentence")

    def test_diff_is_only_the_three_additions(self):
        """Spec Rules ("exactly three additions, and no line removed") / Task FV / N10: removing the three additions
        gives back the baseline byte for byte."""
        lines = self.lines()
        for step, sentence in ((6, EXECUTE_STEP_6), (3, EXECUTE_STEP_3)):
            stripped = self.strip_addition(lines, step, sentence)
            self.note("step %d sentence found: %s" % (step, stripped is not None))
            self.assertIsNotNone(stripped, "step %d's addition is missing" % step)
            lines = stripped
        i = step_index(lines, 1)
        rest = [k for k in range(i + 1, len(lines)) if lines[k].strip() == EXECUTE_1B]
        self.assertEqual(len(rest), 1, "step 1b is missing or repeated")
        k = rest[0]
        lines = lines[:k] + lines[k + 1:]
        now = "\n".join(lines)
        want = baseline_text(EXECUTE_PROTOTYPE)
        self.save("without-the-three-additions.md", now)
        self.note("equal to the baseline once the additions are removed: %s" % (now == want))
        self.assertEqual(now, want, "prototype.md changed beyond the three additions")

    @run_scoped
    def test_guard_no_other_cross_execute_file_changes(self):
        """Spec Rules / Task out of scope: no other /cross-execute file (other playbooks, SKILL.md) changes, and none is
        added. Run-scoped: compares with bfce77c."""
        snap = snapshot()["tracked_sha256"]
        before = {f: d for f, d in snap.items() if f.startswith("skills/cross-execute/") and f != EXECUTE_PROTOTYPE}
        changed = sorted(f for f, d in before.items() if sha(f) != d)
        now = []
        for dirpath, _, files in os.walk(path("skills/cross-execute")):
            for f in files:
                rel = os.path.relpath(os.path.join(dirpath, f), path("")).replace(os.sep, "/")
                if f != ".DS_Store" and "__pycache__" not in rel:
                    now.append(rel)
        added = sorted(set(now) - set(snap))
        self.note("guarded %d; changed %r; added %r" % (len(before), changed, added))
        self.assertEqual((changed, added), ([], []), "other /cross-execute files changed or were added")


if __name__ == "__main__":
    unittest.main()
