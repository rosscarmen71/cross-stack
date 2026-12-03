"""Task 4.2: /grill-how offers /cross-prototype (plan/plan-4/task-2.md, task-2-demos/01-grill-how-bullet.spec.md,
plan how Q7 and N10). The bullet is skill text an agent follows, so the Checks assert the file against the baseline
at bfce77c (test/fixtures/plan-4/baseline/)."""
import unittest

from test.helpers.base import Check, added_lines, missing_in_order, run_scoped
from test.plan_4 import GRILL_HOW, GRILL_HOW_BULLET, GRILL_HOW_WITH_DOCS, baseline_text, body_under, sha


class GrillHow(Check):
    PLAN = "4"
    GROUP = "task-2"

    def test_bullet_is_the_last_item_of_non_negotiables_word_for_word(self):
        """Spec Rules: the bullet is appended as the last item of `## Non-Negotiables`, with exactly the spec's text.
        It carries the trigger (2+ real approaches and no codebase pattern, or "not sure" / "options" / "try it"), the
        yes/no, never without a yes, and the four call labels (spec Behaviors 1-4, Examples)."""
        text = self.require(GRILL_HOW)
        body = body_under(text, r"^Non-Negotiables$", 2)
        self.assertIsNotNone(body, "skills/grill-how/SKILL.md has no ## Non-Negotiables")
        bullets = [l for l in body.splitlines() if l.startswith("- ")]
        self.note("Non-Negotiables bullets:\n" + "\n".join(bullets))
        self.assertTrue(bullets, "no bullets in Non-Negotiables")
        self.assertEqual(bullets[-1], GRILL_HOW_BULLET, "the last Non-Negotiable is not the exact 'Offer a prototype' bullet")
        self.assertEqual(text.count(GRILL_HOW_BULLET), 1, "the bullet appears more than once")

    def test_diff_is_exactly_one_added_line_and_nothing_removed(self):
        """Spec Rules / Task FV / N10: `git diff skills/grill-how/SKILL.md` shows exactly one added line (the bullet) and
        no removed line, placed right after the last baseline Non-Negotiable."""
        old = baseline_text(GRILL_HOW).splitlines()
        new = (self.require(GRILL_HOW)).splitlines()
        missing, added = missing_in_order(old, new), added_lines(old, new)
        self.note("removed or changed: %r\nadded: %r" % (missing, added))
        self.assertEqual(missing, [], "grill-how lost or changed lines")
        self.assertEqual(added, [GRILL_HOW_BULLET], "grill-how's diff is not exactly the one bullet")
        last_nn = max(i for i, l in enumerate(old) if l.startswith("- **Always ask why**"))
        self.assertEqual(new[last_nn + 1], GRILL_HOW_BULLET, "the bullet does not follow the last Non-Negotiable")

    @run_scoped
    def test_guard_grill_how_with_docs_byte_for_byte_unchanged(self):
        """Spec Rules / plan rule / Task out of scope: skills/grill-how-with-docs/SKILL.md is byte-for-byte unchanged (it
        calls /grill-how, so it gets the offer without an edit). Run-scoped: compares with bfce77c."""
        import hashlib
        want = hashlib.sha256(baseline_text(GRILL_HOW_WITH_DOCS).encode("utf-8")).hexdigest()
        now = sha(GRILL_HOW_WITH_DOCS)
        self.note("baseline %s now %s" % (want, now))
        self.assertEqual(now, want, "grill-how-with-docs/SKILL.md changed")
        text = self.require(GRILL_HOW_WITH_DOCS)
        self.assertRegex(text, r'"grill-how"|/grill-how(?!-)',
                         "grill-how-with-docs no longer calls /grill-how, so it would not inherit the offer")


if __name__ == "__main__":
    unittest.main()
