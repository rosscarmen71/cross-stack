"""Task 26.1: the interview rules (plan/plan-26/task-1.md, task-1-demos/01-the-rule-text.spec.md).

An interview's observable surface is the instruction text an agent follows, so these Checks read that text.
"""
import re
import unittest

from test.helpers.base import Check, read, run_scoped, section
from test.helpers.plan_26 import (CP_CLARIFY_NEW, CP_EXPLAIN_NEW, DECIDED, FACTS_NEW, INTERVIEWS, NEW_PRINCIPLE,
                          NEW_PRINCIPLE_TEXT, baseline_text, expected_text, files_of, head)

INTERVIEW_PRINCIPLES = ["principle-get-specific", "principle-clarify-first", "principle-prefer-visual-explanation",
                        "principle-ask-only-real-choices"]
UP = {"skills/grill-how/SKILL.md": "../", "skills/grill-non-negotiables/SKILL.md": "../",
      "skills/third-party/matt_pocock/grilling/SKILL.md": "../../../"}


def body_after_frontmatter(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


class InterviewRules(Check):
    PLAN = "26"
    GROUP = "task-1"

    def test_new_principle_is_the_approved_text_and_cannot_be_typed(self):
        text = self.require(NEW_PRINCIPLE)
        self.save("SKILL.md", text)
        self.assertEqual(text, NEW_PRINCIPLE_TEXT, "principle-ask-only-real-choices differs from task-1.md Other Specs")
        self.assertRegex(text, r"(?m)^disable-model-invocation: true$")

    @run_scoped
    def test_every_changed_skill_file_is_its_baseline_with_only_the_named_lines_changed(self):
        """Must-have 1 for this Task's skill files: Other Specs word for word, every other line kept in order."""
        bad = []
        for rel in files_of("26.1"):
            same = (read(rel) or "") == expected_text(rel)
            self.note("%s: %s" % (rel, "as specified" if same else "DIFFERS"))
            if not same:
                self.save(rel.replace("/", "__"), read(rel) or "")
                bad.append(rel)
        self.assertEqual(bad, [], "files that differ from their baseline plus plan 26's named edits")

    def test_every_interview_names_the_four_principles_before_its_first_round(self):
        bad = {}
        for rel in INTERVIEWS:
            text = self.require(rel)
            line = next((l for l in text.splitlines() if l.startswith("**Principles:**")
                         and "principle-get-specific" in l), "")
            named = re.findall(r"`(principle-[a-z0-9-]+)`", line)
            missing = [p for p in INTERVIEW_PRINCIPLES if p not in named]
            reads = re.search(r"Before the first round, read each principle named above in full .*📖 Applying principle-<name>", text)
            self.note("%s: names %r, missing %r, 📖 line %s" % (rel, named, missing, bool(reads)))
            if missing or not reads:
                bad[rel] = missing or "no 📖 line"
        self.assertEqual(bad, {})

    def test_the_three_other_interviews_open_with_the_block_and_point_at_the_sketches_section(self):
        """The new lines sit directly under the frontmatter, with paths that resolve from each skill's folder."""
        bad = {}
        for rel, up in UP.items():
            start = body_after_frontmatter(self.require(rel)).lstrip("\n")
            want = "\n\n".join(head(up))
            self.note("%s starts:\n%s" % (rel, start[:600]))
            if not start.startswith(want):
                bad[rel] = "does not open with the principles, 📖 and drawing lines"
        self.assertEqual(bad, {})
        grilling = self.require("skills/third-party/matt_pocock/grilling/SKILL.md")
        self.assertIn("`../../../grill-what/SKILL.md`", grilling, "grilling's path to grill-what does not go up three folders")

    def test_interviews_look_quick_facts_up_themselves_and_leave_the_user_only_what_they_would_notice(self):
        bad = {}
        for rel in INTERVIEWS:
            text = self.require(rel)
            if FACTS_NEW not in text or "dispatch a sub-agent" in text or "The _decisions_ are the user's" in text:
                bad[rel] = "old facts paragraph, or new one missing"
        grill_how = self.require("skills/grill-how/SKILL.md")
        self.note("offenders: %r; grill-how 'found by a sub-agent': %d" % (bad, grill_how.count("found by a sub-agent")))
        self.assertEqual(bad, {})
        self.assertNotIn("found by a sub-agent", grill_how)

    def test_returns_list_i_decided_these_in_the_named_place(self):
        what = section(self.require("skills/grill-what/SKILL.md"), r"^Return$") or ""
        how = section(self.require("skills/grill-how/SKILL.md"), r"^Return$") or ""
        nn = section(self.require("skills/grill-non-negotiables/SKILL.md"), r"^Return$") or ""
        self.note("grill-what Return:\n%s\ngrill-how Return:\n%s\ngrill-non-negotiables Return:\n%s" % (what, how, nn))
        last_item = lambda body: [l for l in body.split("Then:")[-1].splitlines() if l.startswith("- ")][-1:]
        self.assertEqual(last_item(what), [DECIDED], "grill-what's Then: list does not end with I decided these")
        self.assertEqual(last_item(how), [DECIDED], "grill-how's Then: list does not end with I decided these")
        self.assertLess(nn.find(DECIDED), nn.find("**Files updated**"))
        self.assertNotEqual(nn.find(DECIDED), -1, "grill-non-negotiables' Return lacks I decided these")

    def test_grill_non_negotiables_never_records_the_agents_choice_as_a_non_negotiable(self):
        text = self.require("skills/grill-non-negotiables/SKILL.md")
        self.assertIn("For each one the user would notice (`principle-ask-only-real-choices`)", text)
        self.assertIn("A choice you decided is never recorded as a non-negotiable.", text)
        self.assertNotIn("every undecided choice in the input is put to the user", text)

    def test_research_is_offered_only_when_outside_facts_would_help(self):
        """Done when 1 and demo 04 failures: no interview offers research with every explanation."""
        clarify = self.require("skills/principle-clarify-first/SKILL.md")
        self.assertIn("Offer research when outside facts would help, or when your recommendation is only a guess", clarify)
        self.assertIn("read one or two trusted pages yourself, without asking", clarify)
        self.assertIn("A bigger search runs only on the user's yes.", clarify)
        offenders = [rel for rel in INTERVIEWS + ["skills/cross-plan/SKILL.md"]
                     if re.search(r"Want me to research|offers research in the same reply|offer research before recommending", self.require(rel))]
        self.note("files still offering research every time: %r" % offenders)
        self.assertEqual(offenders, [])
        cross_plan = self.require("skills/cross-plan/SKILL.md")
        self.assertIn(CP_EXPLAIN_NEW, cross_plan)
        self.assertIn(CP_CLARIFY_NEW, cross_plan)

    def test_get_specific_skips_glossary_words_and_keeps_no_specific_meaning(self):
        text = self.require("skills/principle-get-specific/SKILL.md")
        paragraphs = [p for p in body_after_frontmatter(text).split("\n\n") if p.strip()]
        self.note("paragraphs: %r" % paragraphs)
        self.assertTrue(paragraphs[3].startswith("Do not ask about a word the project's `GLOSSARY.md` defines"),
                        "the glossary paragraph is not the one after the second paragraph")

    def test_principles_page_has_the_new_entry_and_the_new_clarify_first_rule(self):
        page = self.require("docs/principles.md")
        entry = section(page, r"^principle-ask-only-real-choices$", level=2) or ""
        parts = [entry.find(p) for p in ("What it does", "Why it matters", "What it asks of the agent",
                                         "How it gets that across", "Related")]
        self.note("entry part positions: %r" % parts)
        self.assertTrue(entry.lstrip().startswith(">"), "the entry does not open with its one-line rule")
        self.assertTrue(-1 not in parts and parts == sorted(parts), "the entry lacks the six parts in order")
        self.assertIn("images/principle-ask-only-real-choices.svg", entry)
        self.assertRegex(page, r"(?m)^\| \[`ask-only-real-choices`\]\(#principle-ask-only-real-choices\) \|")
        clarify = section(page, r"^principle-clarify-first$", level=2) or ""
        self.assertNotIn("Want me to research X? (yes/no)", clarify)
        self.assertIn("ask the same question again", clarify.lower().replace("asks the same", "ask the same"))
        self.assertIsNotNone(read("docs/images/principle-ask-only-real-choices.svg"))

    @run_scoped
    def test_catalogue_lists_the_new_principle_and_no_longer_calls_grilling_unchanged(self):
        text = self.require("docs/skill-catalogue.md")
        mine = text.split("are mine:")[1].split("<details>")[0]
        rows = [l for l in mine.splitlines() if l.startswith("| `principle-")]
        count = re.search(r"(\w+) are mine:", text).group(1)
        self.note("count word %r, rows %d" % (count, len(rows)))
        self.assertIn("| `principle-ask-only-real-choices` |", mine)
        self.assertEqual(count, "Nine")
        self.assertEqual(len(rows), 9)
        grilling = [l for l in text.splitlines() if l.startswith("| `grilling`")]
        self.assertTrue(grilling and "unchanged" not in grilling[0] and "edited in place" in grilling[0], grilling)
        old = baseline_text("docs/skill-catalogue.md").splitlines()
        gone = [l for l in old if l not in text.splitlines()]
        self.note("catalogue lines gone or changed: %r" % gone)
        allowed = [l for l in old if l.startswith(("Short rules the other skills cite by name.", "| `grill-what-with",
                                                    "| `grill-with", "| `grilling`"))]
        self.assertEqual(gone, allowed, "only the count line and the three interview rows plan 26 names may change")

    def test_doors_rule_lists_the_new_principle_as_a_part(self):
        self.assertIn("`principle-ask-only-real-choices`", self.require("rules/cross-doors.md"))


if __name__ == "__main__":
    unittest.main()
