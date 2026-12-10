"""Task 27.5 (plan/plan-27/task-5.md): the guides, the glossary and ADRs 0016 and 0037 name six kinds of research and
the two small skills, changing only their research lines (task-5-demos/01-guides-and-words.spec.md)."""
import hashlib
import os
import re
import unittest

from test.helpers.base import Check, path, section

KINDS = ["answer", "options", "best-practice", "principles", "explanation", "examples"]
SMALL = ["find-best-practice", "research-options"]
GONE = ["conjure-best-practices.md", "conjure-standards.md", "conjure-options.md"]
SEVEN = re.compile(r"(?i)\b(seven|7)\s+(output\s+types|kinds|forms|types)\b")
ADR16 = "docs/adr/0016-a-camp-challenger-on-a-different-model-looks-for-missed-schools-of-thought.md"
ADR37 = "docs/adr/0037-best-and-standard-practice-are-one-kind-of-research.md"
# sha256 of each ADR before Task 27.5 (commit f432fd2). Without its one new line, the ADR must hash the same.
ADR_SHA = {ADR16: "22074718c5801d579672768037c37781cee06efd704cf898e6ec430a447efd13",
           ADR37: "052aab742973ff5ba738afb8f9eb2903aded1bd84c9e83bb6636bd03cebafe36"}
ADR_LINE = {ADR16: "`skills/cross-research/source-rules.md`", ADR37: "`skills/find-best-practice/`"}
# Folders the final-check sweep skips: plans and fixtures (spec Rules), generated Evidence, caches, nested worktrees,
# and this plan's own Checks, which name the deleted playbooks to look for them.
SKIP = {"plan", "test/fixtures", "test/evidence", ".git", ".claude/worktrees", "research",
        "test/helpers/plan_27.py", "test/cross_research/test_plan_27_task_1_source_rules.py",
        "test/cross_research/test_plan_27_task_2_find_best_practice.py",
        "test/cross_research/test_plan_27_task_3_research_options.py",
        "test/cross_research/test_plan_27_task_4_cross_research.py", "test/guides/test_plan_27_task_5_guides.py"}


def plain(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[`*]", "", text)).strip()


def table(text):
    """First cell -> the other cells, for every table row of text."""
    out = {}
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [plain(c) for c in line.strip().strip("|").split("|")]
            out.setdefault(cells[0], cells[1:])
    return out


def raw_row(text, first):
    return next((l for l in text.splitlines() if l.startswith("|") and plain(l.strip("|").split("|")[0]) == first), "")


class Guides(Check):
    PLAN = "27"
    GROUP = "task-5"

    def test_skill_catalogue_names_six_kinds_and_both_small_skills(self):
        """Spec Examples: docs/skill-catalogue.md has rows for find-best-practice and research-options; the
        /cross-research row names the six kinds (demo slide 1)."""
        text = self.require("docs/skill-catalogue.md")
        part = text[text.find("**The cross skills**"):text.find("**Interview skills**")]
        rows = table(part)
        self.note("cross skills rows: %r" % sorted(rows))
        research = rows.get("cross-research", [""])[0]
        self.assertEqual(re.findall(r"\b(?:%s)\b" % "|".join(map(re.escape, KINDS)), research.split(":", 1)[-1]),
                         KINDS, "the cross-research row does not list the six kinds in order")
        self.assertIn("six kinds", research)
        for skill in SMALL:
            self.assertIn(skill, rows, "no row for %s" % skill)
            self.assertIn("../skills/%s/SKILL.md" % skill, raw_row(part, skill), "the %s row does not link it" % skill)
            self.assertIn("same report as cross-research", rows[skill][0])

    def test_picking_a_skill_sends_each_request_to_its_skill(self):
        """Spec Behaviors: how a thing is usually done -> find-best-practice; choosing between ways ->
        research-options; otherwise /cross-research (demo slide 2)."""
        text = self.require("docs/picking-a-skill.md")
        rows = table(section(text, r"^The skills you call yourself$", level=2) or "")
        want = {
            "/cross-research": ["You want something found out with sources, and aren't sure which kind of research",
                                "One report"],
            "/find-best-practice": ["You want to know how a thing is usually done, and which way to follow",
                                    "A report with the camps and a pick"],
            "/research-options": ["You are choosing between ways to do one thing", "The strongest ways and one pick"],
        }
        got = {k: rows.get(k) for k in want}
        self.note("rows: %r" % got)
        self.assertEqual(got, want)
        order = [k for k in rows if k in want]
        self.assertEqual(order, list(want), "the three research rows are not together in this order")

    def test_architecture_says_the_research_agent_reads_source_rules_and_the_small_skills(self):
        """Demo slide 1: the Research Agent also reads source-rules.md and the small skills' methods."""
        text = self.require("docs/architecture.md")
        line = next((l for l in text.splitlines() if re.search(r"Research Agent reads only its brief", l)), "")
        self.note(line)
        for word in ["source-rules.md", "find-best-practice", "research-options", "adr/0008-"]:
            self.assertIn(word, line)

    def test_readme_research_row_says_git_skips_saved_reports(self):
        """Spec Rules: the README's /cross-research row reads the agreed wording."""
        rows = table(section(self.require("README.md"), r"^Overview$", level=2) or "")
        self.note("row: %r" % rows.get("/cross-research"))
        self.assertEqual((rows.get("/cross-research") or [""])[-1], "The key points in chat, with a link, and the whole "
                         "report as a drawn Report Page that opens by itself; another skill gets the text only. Saved "
                         "to research/ on request or with \"save that\" later, which git skips on this computer")

    def test_glossary_output_type_has_six_kinds_and_no_kind_entry(self):
        """Spec Behaviors: Output Type lists exactly the six kinds and says which skill does best-practice and
        options. Spec Rules: no Kind entry."""
        lines = self.require("GLOSSARY.md").splitlines()
        self.assertNotIn("**Kind**:", lines, "GLOSSARY.md still has a Kind entry")
        entry = lines[lines.index("**Output Type**:") + 1]
        self.note(entry)
        self.assertEqual(re.findall(r"`([a-z-]+)`", entry), KINDS)
        self.assertIn("six kinds", entry)
        self.assertRegex(entry, r"find-best-practice does best-practice")
        self.assertRegex(entry, r"research-options does options")
        scope = lines[lines.index("**Research Scope**:") + 1]
        self.assertTrue("`narrow`" in scope and "`broad`" in scope, scope)

    def test_adrs_0016_and_0037_each_gain_one_line(self):
        """Spec Rules: each ADR gains one line, and nothing else in it changes."""
        for rel, digest in ADR_SHA.items():
            text = self.require(rel)
            added = [l for l in text.splitlines() if l.startswith("Changed on 2026-12-09:")]
            self.note("%s: %r" % (rel, added))
            self.assertEqual(len(added), 1, "%s does not have exactly one 'Changed on 2026-12-09' line" % rel)
            self.assertIn(ADR_LINE[rel], added[0])
            rest = text.replace(added[0] + "\n\n", "", 1)
            self.assertEqual(hashlib.sha256(rest.encode("utf-8")).hexdigest(), digest,
                             "%s changed beyond its one new line" % rel)

    def test_nothing_outside_plans_says_seven_kinds_or_names_a_deleted_playbook(self):
        """Spec Rules: no file outside plan/ and test/fixtures/ says research has seven kinds, or names
        conjure-best-practices.md, conjure-standards.md or conjure-options.md."""
        root = path("")
        hits = []
        for dirpath, dirnames, filenames in os.walk(root):
            rel_dir = os.path.relpath(dirpath, root).replace(os.sep, "/")
            dirnames[:] = [d for d in dirnames if d != "__pycache__"
                           and (d if rel_dir == "." else "%s/%s" % (rel_dir, d)) not in SKIP]
            for f in filenames:
                rel = os.path.relpath(os.path.join(dirpath, f), root).replace(os.sep, "/")
                if rel in SKIP:
                    continue
                try:
                    with open(os.path.join(dirpath, f), encoding="utf-8") as handle:
                        text = handle.read()
                except (UnicodeDecodeError, OSError):
                    continue
                for n, line in enumerate(text.splitlines(), 1):
                    if SEVEN.search(line) or any(g in line for g in GONE):
                        hits.append("%s:%d: %s" % (rel, n, line.strip()[:120]))
        self.note("\n".join(hits) or "no hits")
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
