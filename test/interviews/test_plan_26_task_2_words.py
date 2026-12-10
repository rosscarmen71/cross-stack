"""Task 26.2: words wait in the plan (plan/plan-26/task-2.md, task-2-demos/01-the-new-text.spec.md)."""
import os
import shutil
import unittest

from test.helpers.base import FIXTURES, Check, added_lines, read, run_scoped, section
from test.helpers.cdp import Browser
from test.helpers.plan_35_edits import undo_plan_35
from test.helpers.plan_view import Server, free_port
from test.helpers.plan_26 import (DM_ADR_NEW, DM_GLOSSARY_NEW, EXECUTE_STOPGAP, TEMPLATE_SECTION, baseline_text,
                          expected_text, files_of)

COLOR_TAG = """
### Glossary: Color Tag (new)

**Color Tag**: the one color a user gives an event, shown wherever the event appears.
_Avoid_: label, category
"""


class WordsWait(Check):
    PLAN = "26"
    GROUP = "task-2"

    @run_scoped
    def test_every_changed_file_is_its_baseline_with_only_the_named_passages_changed(self):
        """Must-have 1 for this Task's files."""
        bad = []
        for rel in files_of("26.2"):
            same = (read(rel) or "") == expected_text(rel)
            self.note("%s: %s" % (rel, "as specified" if same else "DIFFERS"))
            if not same:
                bad.append(rel)
        self.assertEqual(bad, [])

    def test_domain_modeling_never_writes_the_glossary_while_a_plan_is_written(self):
        text = self.require("skills/domain-modeling/SKILL.md")
        self.assertIn(DM_GLOSSARY_NEW, text)
        self.assertIn(DM_ADR_NEW, text)
        self.assertNotIn("update `GLOSSARY.md` right there", text)
        self.assertIn("`GLOSSARY.md` should be totally devoid of implementation details", text)
        tests = section(text, r"^Offer ADRs sparingly$") or ""
        self.assertEqual([l for l in tests.splitlines() if l[:2] in ("1.", "2.", "3.")],
                         [l for l in (section(baseline_text("skills/domain-modeling/SKILL.md"), r"^Offer ADRs sparingly$") or "").splitlines()
                          if l[:2] in ("1.", "2.", "3.")], "the three tests for a big decision changed")

    def test_unfinished_plans_are_read_for_clashes_before_saving(self):
        """Done when 5."""
        text = self.require("skills/domain-modeling/SKILL.md")
        self.assertIn("read the same section of every other plan in `plan/` whose status is not `done` or `discarded`", text)
        self.assertIn("ask the user which is right first", text)

    def test_with_no_plan_nothing_is_written_without_a_yes(self):
        text = self.require("skills/domain-modeling/SKILL.md")
        self.assertIn("all, none, or only some", text)
        self.assertIn("On a no, write nothing and don't ask again.", text)

    def test_the_plan_template_ends_with_the_section(self):
        text = self.require("skills/cross-plan/templates/plan.md")
        self.assertTrue(text.endswith("### Road map evolution\n" + TEMPLATE_SECTION), "the template does not end with New Words And Decisions")

    @run_scoped
    def test_cross_execute_gains_only_the_stopgap_entry(self):
        """Must-have 4: skills/cross-execute/ gains only the stopgap bullet. Altered for plan 31 (plan/plan-31.md
        How): the lines plan 31 adds after its own baseline (test/fixtures/plan-31/baseline/) are set aside first.
        Altered for plan 35 (plan/plan-35.md What Changes From Before: "Older guards that freeze the text of
        `/cross-execute` ... allow this plan's lines"; the user's decision of 2026-12-09): before that, plan 35's edits
        (test/helpers/plan_35_edits.py) are undone, block by block; nothing else is."""
        old = baseline_text("skills/cross-execute/SKILL.md").splitlines(True)
        new = undo_plan_35("skills/cross-execute/SKILL.md", self.require("skills/cross-execute/SKILL.md")).splitlines(True)
        plan_31 = os.path.join(FIXTURES, "plan-31", "baseline", "skills", "cross-execute", "SKILL.md")
        if os.path.isfile(plan_31):
            with open(plan_31, encoding="utf-8") as handle:
                for line in added_lines(handle.read().splitlines(True), new):
                    new.remove(line)
        extra = list(new)
        for line in old:
            if line in extra:
                extra.remove(line)
        self.note("added lines: %r" % extra)
        self.assertEqual(extra, [EXECUTE_STOPGAP])
        self.assertEqual(len(new), len(old) + 1)

    def test_plan_view_shows_a_pretend_plans_waiting_words(self):
        """Try it: a pretend plan that settles "Color Tag" shows it under New Words And Decisions in the Plan
        View, and the project's GLOSSARY.md is untouched."""
        import tempfile
        project = tempfile.mkdtemp(prefix="cross-check-plan26-")
        try:
            os.makedirs(os.path.join(project, "plan"))
            template = self.require("skills/cross-plan/templates/plan.md")
            with open(os.path.join(project, "plan", "plan-90.md"), "w", encoding="utf-8") as handle:
                handle.write(template + COLOR_TAG)
            glossary = "# Glossary\n\n**Event**: something on the calendar.\n"
            with open(os.path.join(project, "GLOSSARY.md"), "w", encoding="utf-8") as handle:
                handle.write(glossary)
            server = Server(project, port=free_port())
            server.start()
            try:
                with Browser() as browser:
                    browser.goto("%s/plan-view.html?plan=plan/plan-90.md" % server.base, settle=2.5)
                    browser.screenshot(os.path.join(self.evidence_dir, "plan-90.png"), full_page=True)
                    probe = browser.eval("""(function(){var q=function(s){return Array.prototype.map.call(
                        document.querySelectorAll(s),function(e){return e.textContent.trim();});};
                        return {h2:q('h2'),h3:q('h3'),strong:q('strong')};})()""")
            finally:
                server.stop()
            self.note("probe: %r" % probe)
            self.assertEqual(probe["h2"][-1], "New Words And Decisions")
            self.assertIn("Glossary: Color Tag (new)", probe["h3"])
            self.assertIn("Color Tag", probe["strong"])
            with open(os.path.join(project, "GLOSSARY.md"), encoding="utf-8") as handle:
                self.assertEqual(handle.read(), glossary)
        finally:
            shutil.rmtree(project, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
