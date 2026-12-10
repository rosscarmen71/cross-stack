"""Task 2.3: grill-what's new rules (plan/plan-2/task-3.md, task-3-demos/01-grill-what-rules.spec.md).

grill-what is a skill file: its observable surface is the instruction text an agent follows. These Checks
assert that the text instructs each new behavior, and that the old blocks are kept line for line.
"""
import re
import unittest

from test.helpers.base import Check, baseline, missing_in_order, section, run_scoped

FILE = "skills/grill-what/SKILL.md"


class GrillWhat(Check):
    GROUP = "task-3"

    def test_names_the_five_principles_and_the_applying_instruction(self):
        text = self.require(FILE)
        self.assertContainsAll(text, [r"principle-get-specific", r"principle-get-measurable", r"principle-get-sharp",
                                      r"principle-clarify-first", r"principle-prefer-visual-explanation",
                                      r"📖 Applying principle-"], FILE, flags=0)
        principles_line = [l for l in text.splitlines() if re.search(r"Principles:", l)]
        self.note("Principles: lines: %r" % principles_line)
        self.assertTrue(principles_line, "%s has no 'Principles:' line" % FILE)
        before = [l for l in text.splitlines() if "📖 Applying principle-" in l and re.search(r"before", l, re.I)
                  and re.search(r"(first round|round|ask)", l, re.I)]
        self.note("📖 instruction placed before the first round: %r" % before)
        self.assertTrue(before, "the 📖 Applying instruction does not say it is printed before the first round")

    def test_sketches_ascii_by_default_html_page_when_more_than_3_or_layout_color_motion(self):
        text = self.require(FILE)
        self.assertContainsAll(text, [r"sketch", r"ASCII", r"(more than (3|three)|>\s*3)", r"layout", r"colou?r",
                                      r"motion", r"plan/plan-<id>/demos/sketch-<nn>-<slug>\.html", r"`open"], FILE)

    def test_ok_ends_follow_ups_on_that_question_only_and_marks_it_yellow(self):
        text = self.require(FILE)
        self.assertContainsAll(text, [r"\bok\b", r"\bfine\b", r"good enough", r"((that|this|one) question only|only (on|for|to) (that|this|one) question)",
                                      r"🟡", r"continu"], FILE)
        rule = [l for l in text.splitlines() if re.search(r"good enough", l, re.I) and "🟡" in l]
        self.note("lines with 'good enough' and 🟡: %r" % rule)
        self.assertTrue(rule, "no rule ties 'good enough' to the 🟡 mark")

    def test_ends_only_on_full_coverage_and_confirmed_read_back_or_explicit_stop(self):
        text = self.require(FILE)
        self.assertContainsAll(text, [r"\busers\b", r"\bsuccess\b", r"\bfailure\b", r"edge cases", r"\bexamples\b",
                                      r"coverage", r"✅", r"❌", r"(every|all|each)( \w+)? (coverage )?areas?", r"confirm", r"explicit(ly)?\b[^\n]*\bstop",
                                      r"❌[^\n]*\bopen\b|\bopen\b[^\n]*❌"], FILE)
        lines = text.splitlines()
        areas = [l for l in lines if all(re.search(w, l, re.I) for w in (r"\busers\b", r"\bsuccess\b", r"\bfailure\b", r"edge cases", r"\bexamples\b"))]
        ending = [l for l in lines if re.search(r"✅", l) and re.search(r"confirm", l, re.I)]
        done = [l for l in lines if re.search(r"Done when", l) and "🟡" in l and not l.lstrip().startswith("- **Accepted")]
        self.note("coverage-area line: %r\nending rule (✅ + confirm): %r\nDone when with 🟡: %r" % (areas, ending, done))
        self.assertTrue(areas, "no line lists the five coverage areas together")
        self.assertTrue(ending, "no rule ties finishing to every area ✅ and the user's confirmation")
        self.assertTrue(done, "the read-back does not show the Done when list with 🟡 items marked")

    def test_explain_elaborate_options_get_a_visual_and_a_research_offer(self):
        """Altered for plan 26 (plan/plan-26/task-1.md Other Specs): the visual is followed by the same question
        again, and research is offered only as principle-clarify-first says, not with every explanation."""
        text = self.require(FILE)
        self.assertContainsAll(text, [r"explain", r"elaborate", r"options", r"get in the weeds", r"direct question",
                                      r"I don[’']t understand", r"visual", r"research"], FILE)
        rule = [l for l in text.splitlines() if re.search(r"(explain|elaborate)", l, re.I) and re.search(r"visual", l, re.I)
                and re.search(r"ask the same question again", l, re.I)
                and re.search(r"research only as `principle-clarify-first` says", l)]
        self.note("lines stating the rule together: %r" % rule)
        self.assertTrue(rule, "no rule ties explain/elaborate to a visual, the same question again, and research only as clarify-first says")
        every_time = [l for l in text.splitlines() if re.search(r"Want me to research", l)]
        self.note("lines offering research with every explanation: %r" % every_time)
        self.assertEqual(every_time, [], "grill-what still offers research with every explanation")

    def test_return_lists_accepted_as_given(self):
        text = self.require(FILE)
        ret = section(text, r"^Return$") or ""
        self.note("Return section:\n" + ret)
        self.assertRegex(ret, r"\*\*Accepted as given:\*\*", "the Return list lacks **Accepted as given:**")
        self.assertIn("🟡", ret, "the Return does not say Accepted as given lists the 🟡 items")


if __name__ == "__main__":
    unittest.main()
