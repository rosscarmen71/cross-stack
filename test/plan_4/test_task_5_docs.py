"""Task 4.5: the docs know /cross-prototype (plan/plan-4/task-5.md, task-5-demos/01-doc-edits.spec.md, plan how Q19
and the plan's Docs rule).

The pick-a-skill diagram is read back from the drawn SVG (test/helpers/svg.py) and also rendered in headless Chrome
(the docs-diagrams recipe of the verify skill). That build.py redraws every committed SVG unchanged is held by the
existing Check test.plan_1.test_task_4_diagrams.Diagrams.test_guard_build_py_regenerates_every_committed_svg_unchanged
(cited in the Coverage Map)."""
import re
import unittest

from test.helpers.base import Check, section
from test.helpers.svg import find, norm, parse
from test.plan_1 import test_task_4_diagrams as plan_1_diagrams
from test.plan_4 import SEVEN_TYPES, baseline_text, flat, table_rows

PICK = "docs/images/pick-a-skill.svg"
QUESTION, COMMAND = "Need to see how it could be built?", "/cross-prototype"
GLOSSARY_OUTPUT_TYPE = ("One of the seven forms a `Research Request`'s findings can take: `answer`, `options`, "
                        "`best-practices`, `standards`, `principles`, `explanation` or `examples`.")


def link_text(cell):
    """A table cell with Markdown links replaced by their text, flattened."""
    return flat(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell))


def row_index(rows, regex):
    return next((i for i, r in enumerate(rows) if r and re.search(regex, link_text(r[0]))), None)


class Docs(Check):
    PLAN = "4"
    GROUP = "task-5"

    def test_readme_skill_table_row_next_to_cross_research(self):
        """Spec behavior 1 / Rules README: a skill-table row /cross-prototype (what you do: answer the ask-first and save
        questions, try the options; what you get: working options, saved to prototypes/ on request), next to
        /cross-research."""
        rows = table_rows(self.require("README.md"))
        r, p = row_index(rows, r"^/cross-research$"), row_index(rows, r"^/cross-prototype$")
        self.note("cross-research row %s, cross-prototype row %s" % (r, p))
        self.assertIsNotNone(p, "README's skill table has no /cross-prototype row")
        self.assertEqual(abs(p - r), 1, "the /cross-prototype row is not next to /cross-research")
        cells = [flat(c) for c in rows[p]]
        self.note("row: %r" % cells)
        self.assertIn("skills/cross-prototype/SKILL.md", "|".join(rows[p]), "the row does not link the skill")
        self.assertContainsAll(cells[1], [r"ask-first", r"save", r"try the options|try (them|options)"], "what you do")
        self.assertContainsAll(cells[2], [r"working options", r"prototypes/", r"on request"], "what you get")

    def test_readme_file_tree_agents_tree_install_loop_and_count(self):
        """Spec Rules README / example: file-tree line `cross-prototype/  build working options that show how`;
        cross-prototype-chef in the agents tree and in the `for a in cross-research-chef` install loop;
        `grep -c cross-prototype README.md` is 4 or more."""
        text = self.require("README.md")
        tree = [l for l in text.splitlines() if re.search(r"[├└]── cross-prototype/\s+build working options that show how\s*$", l)]
        chef = [l for l in text.splitlines() if re.search(r"[├└]── cross-prototype-chef/", l)]
        loop = [l for l in text.splitlines() if re.match(r"^for a in .*cross-research-chef", l)]
        count = sum(1 for l in text.splitlines() if "cross-prototype" in l)
        self.note("tree line %r\nagents tree %r\ninstall loop %r\ngrep -c %d" % (tree, chef, loop, count))
        self.assertTrue(tree, "README's file tree has no 'cross-prototype/  build working options that show how' line")
        self.assertTrue(chef, "README's agents tree does not list cross-prototype-chef/")
        self.assertTrue(loop and "cross-prototype-chef" in loop[0].split(";")[0].split(),
                        "the cross-research-chef install loop does not list cross-prototype-chef")
        self.assertGreaterEqual(count, 4, "grep -c cross-prototype README.md is below 4")
        lines = text.splitlines()
        research = next(i for i, l in enumerate(lines) if re.search(r"[├└]── cross-research/\s", l))
        proto = lines.index(tree[0])
        self.assertTrue(0 < proto - research <= 3, "the cross-prototype/ tree line is not next to cross-research/")

    def test_skill_catalogue_row_and_background_builder(self):
        """Spec Rules: docs/skill-catalogue.md has one row describing /cross-prototype, and that it runs in a background
        builder."""
        text = self.require("docs/skill-catalogue.md")
        part = text[text.find("**The cross skills**"):text.find("**Interview skills**")]
        rows = [r for r in table_rows(part) if r and re.search(r"cross-prototype", r[0])]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "The cross skills table has no single cross-prototype row")
        self.assertIn("../skills/cross-prototype/SKILL.md", rows[0][0], "the row does not link the skill")
        self.assertRegex(flat(rows[0][1]), r"(?i)background", "the row does not say it runs in a background builder")
        self.assertRegex(flat(rows[0][1]), r"(?i)how|option|prototype|working", "the row does not describe the skill")

    def test_picking_a_skill_row_and_caller_sentence(self):
        """Spec Rules: docs/picking-a-skill.md gets one row, plus "`/cross-prototype` can also be started by another skill,
        with a `Caller:` line."; the only-you sentence does not name it."""
        text = self.require("docs/picking-a-skill.md")
        part = section(text, r"^The skills you call yourself$", level=2) or ""
        rows = [r for r in table_rows(part) if r and link_text(r[0]) == "/cross-prototype"]
        self.note("rows: %r" % rows)
        self.assertEqual(len(rows), 1, "no single /cross-prototype row in 'The skills you call yourself'")
        self.assertTrue(all(c.strip() for c in rows[0]), "the row has an empty cell")
        sentence = "`/cross-prototype` can also be started by another skill, with a `Caller:` line."
        self.assertIn(sentence, text, "the 'can also be started by another skill' sentence is missing")
        only = [l for l in text.splitlines() if "can only be started by you" in l]
        self.assertFalse(any("cross-prototype" in l for l in only), "the only-you sentence names /cross-prototype")

    def test_architecture_prototype_agent_row_under_research_agent(self):
        """Spec Rules / how Q19: docs/architecture.md has a "Prototype Agent" row under the Research Agent row: writes only
        its scratch folder; never the Verification Layer."""
        rows = table_rows(self.require("docs/architecture.md"))
        r, p = row_index(rows, r"^Research Agent$"), row_index(rows, r"^Prototype Agent$")
        self.note("Research Agent row %s, Prototype Agent row %s: %r" % (r, p, rows[p] if p is not None else None))
        self.assertIsNotNone(p, "no Prototype Agent row")
        self.assertEqual(p, r + 1, "the Prototype Agent row is not right under the Research Agent row")
        cells = [flat(c) for c in rows[p]]
        self.assertRegex(" ".join(cells), r"(?i)cross-prototype", "the row does not name /cross-prototype")
        self.assertRegex(cells[2], r"(?i)only .*scratch|scratch.*only", "the code column does not say it writes only its scratch folder")
        self.assertRegex(cells[3], r"(?i)^never", "the Verification Layer column does not say never")

    def test_glossary_output_type_says_seven_without_prototypes(self):
        """Spec Rules and example / plan Docs rule: the GLOSSARY.md `Output Type` entry says "seven forms" and lists
        `answer`, `options`, `best-practices`, `standards`, `principles`, `explanation` or `examples`; only that line
        changes in the entry."""
        lines = self.require("GLOSSARY.md").splitlines()
        i = lines.index("**Output Type**:") if "**Output Type**:" in lines else None
        self.assertIsNotNone(i, "GLOSSARY.md has no Output Type entry")
        line = lines[i + 1]
        self.note("Output Type: %r" % line)
        self.assertTrue(line.startswith(GLOSSARY_OUTPUT_TYPE), "the Output Type entry is not the seven-forms sentence")
        self.assertEqual(sorted(re.findall(r"`([a-z-]+)`", line)), sorted(SEVEN_TYPES))
        old = baseline_text("GLOSSARY.md").splitlines()
        tail = old[old.index("**Output Type**:") + 1].split(". ", 1)[1]
        self.assertEqual(line, GLOSSARY_OUTPUT_TYPE + " " + tail, "the rest of the Output Type entry changed")

    def test_guard_glossary_prototype_term_and_adr_0010_stay(self):
        """Task out of scope / plan how (already done in step 3.1): GLOSSARY.md keeps the "Prototype" term (working code
        that shows how, unlike a demo, which shows only what), and ADR 0010 exists."""
        text = self.require("GLOSSARY.md")
        lines = text.splitlines()
        self.assertIn("**Prototype**:", lines, "the Prototype term is gone")
        entry = flat(lines[lines.index("**Prototype**:") + 1])
        self.note("Prototype: %r" % entry)
        self.assertContainsAll(entry, [r"Working code", r"how", r"Demo", r"what"], "the Prototype entry")
        self.require("docs/adr/0010-building-to-learn-lives-in-cross-prototype-not-research.md")

    def test_pick_a_skill_svg_has_the_question_leading_to_cross_prototype(self):
        """Task FV / spec behavior 2 / Rules build.py: pick-a-skill.svg shows a node "Need to see how it could be built?"
        with an arrow to a /cross-prototype command node; build.py holds the node (the SVG is drawn by it, never
        hand-edited; the redraw is held by the cited plan-1 Check)."""
        src = self.require("docs/images/build.py")
        self.assertIn(QUESTION, src, "build.py has no 'Need to see how it could be built?' node")
        self.assertIn(COMMAND, src, "build.py has no /cross-prototype node")
        nodes, edges = parse(self.require(PICK))
        self.note("nodes: %r" % nodes)
        q, c = find(nodes, QUESTION), [n for n in nodes if n.lines and norm(n.lines[0]) == COMMAND]
        self.assertEqual(len(q), 1, "the diagram does not show exactly one 'Need to see how it could be built?' node")
        self.assertEqual(q[0].kind, "judge", "the question is not drawn as a question node")
        self.assertEqual(len(c), 1, "the diagram does not show exactly one /cross-prototype node")
        self.assertEqual(c[0].kind, "cmd", "/cross-prototype is not drawn as a command node")
        arrows = {(e.source, e.target): e for e in edges}
        e = arrows.get((q[0], c[0]))
        self.note("arrow: %r" % e)
        self.assertIsNotNone(e, "no arrow from the question to /cross-prototype")
        self.assertEqual(norm(e.label), "yes")
        into = [s for (s, t) in arrows if t is q[0]]
        self.assertTrue(into, "no arrow leads into the new question")

    def test_visual_pick_a_skill_rendered_with_the_prototype_nodes_and_no_overlaps(self):
        """Visual (verify skill, docs-diagrams recipe): the rebuilt pick-a-skill.svg, opened in headless Chrome, shows the
        question and /cross-prototype with no overlapping nodes or labels. Screenshot pick-a-skill.png beside the
        baseline's pick-a-skill-before.png."""
        self.save("pick-a-skill-before.svg", baseline_text(PICK))
        from test.helpers.cdp import Browser
        import os
        with Browser() as browser:
            browser.goto("file://" + os.path.join(self.evidence_dir, "pick-a-skill-before.svg"), settle=0.8)
            browser.screenshot(os.path.join(self.evidence_dir, "pick-a-skill-before.png"), full_page=True)
        plan_1_diagrams.DiagramsVisual.render(self, PICK, [QUESTION, COMMAND])

    PROBE = plan_1_diagrams.DiagramsVisual.PROBE
    overlap = plan_1_diagrams.DiagramsVisual.overlap
    inside = plan_1_diagrams.DiagramsVisual.inside


if __name__ == "__main__":
    unittest.main()
