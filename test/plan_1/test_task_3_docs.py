"""Task 1.3: docs, glossary and ADR (plan/plan-1/task-3.md, task-3-demos/01-docs.spec.md)."""
import os
import re
import unittest

from test.helpers.base import FIXTURES, Check, missing_in_order, path, read, section, run_scoped
from test.plan_1 import AGENT, OUTPUT_TYPES, SKILL, sha, snapshot
from test.plan_4 import SEVEN_TYPES

ADR8 = "docs/adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md"
TERMS = ["Research Request", "Research Agent", "Output Type", "Research Scope"]


def plain(text):
    """The text a reader sees in a table cell: links reduced to their text, no code or emphasis marks."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[`*]", "", text)).strip()


def rows(text):
    return [l for l in text.splitlines() if l.startswith("|")]


def cells(row):
    return [plain(c) for c in row.strip().strip("|").split("|")]


def base(rel):
    with open(os.path.join(FIXTURES, "plan-1", "baseline", rel), encoding="utf-8") as handle:
        return handle.read()


class Docs(Check):
    PLAN = "1"
    GROUP = "task-3"

    def row(self, text, first_cell_regex, where):
        hits = [r for r in rows(text) if re.search(first_cell_regex, cells(r)[0])]
        self.note("%s rows matching %r: %r" % (where, first_cell_regex, hits))
        self.assertTrue(hits, "%s has no row for %s" % (where, first_cell_regex))
        return cells(hits[0])

    def test_readme_overview_table_has_a_cross_research_row(self):
        text = self.require("README.md")
        c = self.row(section(text, r"^Overview$", level=2) or "", r"^/cross-research$", "README Overview table")
        self.assertIn("skills/cross-research/SKILL.md", [m for m in re.findall(r"\]\(([^)]+)\)", self.raw_row(
            text, "/cross-research", r"^Overview$"))], "the row does not link skills/cross-research/SKILL.md")
        self.assertEqual(c[1:], ["Answer a few questions; read the findings",
                                 "Findings as one or more Output Types, in chat; saved to research/ on request"])

    def raw_row(self, text, first, heading):
        part = section(text, heading, level=2) or ""
        return next((r for r in rows(part) if cells(r)[0] == first), "")

    def test_readme_who_does_what_has_a_research_agent_row(self):
        text = self.require("README.md")
        part = section(text, r"^Who does what$", level=3) or ""
        c = self.row(part, r"^Research Agent$", "README Who does what table")
        raw = next(r for r in rows(part) if cells(r)[0] == "Research Agent")
        self.assertIn("agents/cross-research-chef/AGENT.md", raw, "the row does not link the agent definition")
        self.assertEqual(c[1:], ["cross-research-chef", "never", "never", "never"])

    def test_readme_repo_layout_lists_the_agent_and_the_skill_with_playbooks(self):
        text = self.require("README.md")
        tree = section(text, r"^Repo Layout$", level=2) or ""
        lines = tree.splitlines()
        def idx(regex):
            return next((i for i, l in enumerate(lines) if re.search(regex, l)), None)
        agents, skills = idx(r"[├└]── agents/"), idx(r"[├└]── skills/")
        chef, research = idx(r"[├└]── cross-research-chef/"), idx(r"[├└]── cross-research/")
        self.note("agents/ %s, skills/ %s, cross-research-chef/ %s, cross-research/ %s" % (agents, skills, chef, research))
        self.assertTrue(chef is not None and agents is not None and agents < chef < skills,
                        "cross-research-chef/ is not listed under agents/")
        self.assertTrue(research is not None and research > skills, "cross-research/ is not listed under skills/")
        nxt = lines[research + 1] if research + 1 < len(lines) else ""
        self.note("line after cross-research/: %r" % nxt)
        indent = lambda l: len(re.match(r"^[│ ]*", l).group(0))
        self.assertTrue(re.search(r"[├└]── playbooks/", nxt) and indent(nxt) > indent(lines[research]),
                        "playbooks/ is not listed under cross-research/")

    def test_readme_agents_install_loop_lists_cross_research_chef(self):
        text = self.require("README.md")
        loop = [l for l in text.splitlines() if re.match(r"^for a in ", l)]
        self.note("install loop: %r" % loop)
        self.assertTrue(loop and "cross-research-chef" in loop[0].split(";")[0].split(), "the agents install loop "
                        "does not list cross-research-chef")
        self.assertGreaterEqual(text.count("cross-research-chef"), 3, "cross-research-chef appears fewer than 3 times")

    def test_readme_adr_table_has_row_0008(self):
        text = self.require("README.md")
        hits = [r for r in rows(text) if re.search(r"\[0008\]\(docs/adr/0008-research-runs-in-a-background-agent-with"
                                                     r"-a-fixed-brief\.md\)", r)]
        self.note("ADR rows: %r" % hits)
        self.assertTrue(hits, "README's ADR table has no linked 0008 row")
        adr7 = [i for i, r in enumerate(rows(text)) if "[0007]" in r]
        adr8 = [i for i, r in enumerate(rows(text)) if "[0008]" in r]
        self.assertTrue(adr7 and adr8 and adr8[0] > adr7[-1], "the 0008 row is not below the last ADR row")

    def test_skill_catalogue_cross_skills_table_has_cross_research(self):
        text = self.require("docs/skill-catalogue.md")
        part = text[text.find("**The cross skills**"):text.find("**Interview skills**")]
        c = self.row(part, r"^cross-research$", "The cross skills table")
        self.assertIn("../skills/cross-research/SKILL.md", part, "the row does not link the skill")
        self.assertEqual(c[1], "Answers a Research Request with sourced findings: standards, best practices, options, "
                               "examples. Runs in a background Research Agent.")

    def test_architecture_agents_table_has_a_research_agent_row_and_adr_0008_sentence(self):
        text = self.require("docs/architecture.md")
        table_rows = rows(text)
        header = next((r for r in table_rows if cells(r)[0] == "Agent"), None)
        self.note("header: %r" % header)
        c = self.row(text, r"^Research Agent$", "architecture agents table")
        self.assertRegex(c[1], r"(?i)carries out one Research Request from a fixed brief")
        self.assertEqual([x.lower() for x in c[2:]], ["never writes it", "never", "never"])
        lines = text.splitlines()
        last = max(i for i, l in enumerate(lines) if l.startswith("|") and "Research Agent" in l)
        end = last
        while end + 1 < len(lines) and lines[end + 1].startswith("|"):
            end += 1
        stop = next((k for k in range(end + 1, len(lines)) if lines[k].startswith("#") or lines[k].startswith("|")),
                    len(lines))
        after = "\n".join(lines[end + 1:stop]).strip()
        self.note("after the table: %r" % after)
        sentences = [s for s in re.split(r"(?<=[.!?])\s+", after) if re.search(r"(?i)reads only.*brief", s)]
        self.note("sentences: %r" % sentences)
        self.assertTrue(sentences, "no sentence after the table says the Research Agent reads only its brief")
        self.assertTrue(any("0008" in s for s in sentences), "the sentence does not cite ADR 0008")

    def test_picking_a_skill_has_a_cross_research_row_and_the_only_you_sentence_stays_true(self):
        text = self.require("docs/picking-a-skill.md")
        part = section(text, r"^The skills you call yourself$", level=2) or ""
        c = self.row(part, r"^/cross-research$", "The skills you call yourself")
        self.assertEqual(c[1:], ["You want a question answered or options compared with sources, not from memory",
                                 "Findings as Output Types, in chat"])
        only = [l for l in text.splitlines() if re.search(r"can only be started by you", l)]
        self.note("only-you sentence: %r" % only)
        self.assertTrue(only, "the sentence about skills only you can start is gone")
        self.assertFalse(any("cross-research" in l for l in only), "the only-you sentence now names /cross-research")

    def test_adr_0008_is_accepted(self):
        head = "\n".join(self.require(ADR8).splitlines()[:3])
        self.note(head)
        self.assertEqual(len(re.findall(r"^status: accepted$", head, re.M)), 1, "ADR 0008 is not status: accepted")

    def test_glossary_intro_mentions_research(self):
        text = self.require("GLOSSARY.md")
        intro = text.split("## Language", 1)[0]
        self.note("intro: %r" % intro)
        self.assertRegex(intro, r"(?i)research", "the glossary intro does not mention research")
        self.assertRegex(intro, r"(?i)planning", "the glossary intro no longer mentions planning")
        self.assertRegex(intro, r"(?i)grilling", "the glossary intro no longer mentions grilling")

    def test_glossary_four_entries_match_the_final_skill_and_agent(self):
        lines = self.require("GLOSSARY.md").splitlines()
        defs = {}
        for term in TERMS:
            head = "**%s**:" % term
            self.assertIn(head, lines, "%s is not defined" % term)
            i = lines.index(head)
            defs[term] = lines[i + 1]
            self.note("%s:\n  %s\n  %s" % (term, lines[i + 1], lines[i + 2]))
            self.assertTrue(lines[i + 1].strip() and lines[i + 2].startswith("_Avoid_:"), "%s not in the glossary's "
                            "**Term**: / definition / _Avoid_: style" % term)
        skill, agent = self.require(SKILL), self.require(AGENT)
        # Altered for plan 4 (plan/plan-4.md rule and Task 4.5: the Output Type entry says seven forms without
        # `prototypes`, and /cross-research lists those 7).
        listed = re.findall(r"`([a-z-]+)`", defs["Output Type"])
        self.note("Output Type entry lists: %r" % listed)
        self.assertEqual(sorted(listed), sorted(SEVEN_TYPES), "the glossary's Output Type entry is not the 7 types")
        in_skill = [t for t in SEVEN_TYPES if re.search(r"`%s`" % re.escape(t), skill)]
        self.assertEqual(in_skill, SEVEN_TYPES, "SKILL.md does not use the glossary's 7 Output Types")
        self.assertNotIn("`prototypes`", skill, "SKILL.md still uses the `prototypes` Output Type")
        self.assertTrue(re.search(r"`narrow`", defs["Research Scope"]) and re.search(r"`broad`", defs["Research Scope"]))
        self.assertTrue(re.search(r"`narrow`", skill) and re.search(r"`broad`", skill), "SKILL.md does not use "
                        "the glossary's two Research Scopes")
        self.assertRegex(defs["Research Agent"], r"never asks the user")
        self.assertRegex(agent, r"(?i)never ask", "AGENT.md does not say the Research Agent never asks the user")
        self.assertRegex(agent, r"(?i)background")
        self.assertRegex(skill, r"Research Request", "SKILL.md does not call its input a Research Request")

    @run_scoped
    def test_guard_readme_glossary_docs_readme_and_adrs_only_gain_lines(self):
        """Guard (Task 1.3 Permissions): in README.md, GLOSSARY.md, docs/README.md and docs/adr/ lines are only
        added. Lines this plan wrote during planning (ADR 0008, the glossary's four research entries) may change."""
        rels = ["README.md", "GLOSSARY.md", "docs/README.md"] + sorted(
            "docs/adr/" + f for f in os.listdir(os.path.join(FIXTURES, "plan-1", "baseline", "docs", "adr")))
        bad = {}
        for rel in rels:
            old = base(rel).splitlines()
            if rel == ADR8:
                old = []                                  # written by this plan during planning
            if rel == "GLOSSARY.md":                      # the four research entries were written by this plan
                written = set()
                for term in TERMS:
                    i = old.index("**%s**:" % term)
                    written.update(old[i:i + 3])
                old = [l for l in old if l not in written]
            missing = missing_in_order(old, (read(rel) or "").splitlines())
            self.note("%s: missing or reworded %r" % (rel, missing))
            if missing:
                bad[rel] = missing
        self.assertEqual(bad, {}, "lines lost or reworded: %r" % bad)

    @run_scoped
    def test_guard_docs_readme_and_out_of_scope_docs_unchanged(self):
        """docs/README.md links the ADR folder, so it does not change; the run-describing pages stay untouched."""
        readme = read("docs/README.md") or ""
        lists_each = re.search(r"adr/0\d{3}-", readme)
        self.note("docs/README.md lists ADRs individually: %s" % bool(lists_each))
        if not lists_each:
            # another session may add lines here at the same time (plan Permissions); this plan adds none
            added = [l for l in readme.splitlines() if l not in base("docs/README.md").splitlines()]
            self.note("lines not in the baseline: %r" % added)
            self.assertEqual([l for l in added if re.search(r"(?i)research", l)], [],
                             "docs/README.md gained research lines although it links the ADR folder")
        changed = {rel: sha(rel) for rel, digest in snapshot()["out_of_scope_docs_sha256"].items()
                   if sha(rel) != digest}
        self.note("out-of-scope docs changed: %r" % sorted(changed))
        self.assertEqual(changed, {}, "out-of-scope docs changed: %r" % sorted(changed))


if __name__ == "__main__":
    unittest.main()
