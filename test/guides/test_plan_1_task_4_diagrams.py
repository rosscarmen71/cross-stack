"""Task 1.4: diagrams (plan/plan-1/task-4.md, task-4-demos/01-diagrams.spec.md and .slides.html).

The diagrams are read back from the drawn SVGs (test/helpers/svg.py): nodes by their kind colour and shown
text, arrows by the nodes they start and end on, their label and whether they are two-way.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from test.helpers.base import FIXTURES, Check, path, read, run_scoped
from test.helpers.svg import edge_set, find, node_set, norm, parse
from test.helpers.plan_1 import snapshot

PICK, AGENTS = "docs/images/pick-a-skill.svg", "docs/images/agents.svg"
QUESTION, COMMAND = "Need findings with sources?", "/cross-research"
RESEARCH = "Research Agent answers a Research Request"


def digest(file):
    with open(file, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def build_scratch():
    """Copy docs/images without its SVGs to a scratch folder and run build.py there: every SVG in the folder
    afterwards is what build.py draws."""
    folder = tempfile.mkdtemp(prefix="cross-check-build-")
    shutil.copytree(path("docs/images"), os.path.join(folder, "images"), ignore=shutil.ignore_patterns("*.svg"))
    run = subprocess.run([sys.executable, os.path.join(folder, "images", "build.py")],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    return folder, run


class Diagrams(Check):
    PLAN = "1"
    GROUP = "task-4"

    def diagram(self, rel):
        text = self.require(rel)
        nodes, edges = parse(text)
        self.note("%s nodes:\n  %s" % (rel, "\n  ".join(map(repr, nodes))))
        self.note("%s edges:\n  %s" % (rel, "\n  ".join(map(repr, edges))))
        return nodes, edges

    def one(self, nodes, text, kind, where):
        hits = find(nodes, text)
        self.assertEqual(len(hits), 1, "%s does not show exactly one node %r" % (where, text))
        self.assertEqual(hits[0].kind, kind, "%r in %s is a %s node, not %s" % (text, where, hits[0].kind, kind))
        return hits[0]

    def test_pick_a_skill_has_the_research_question_and_command(self):
        nodes, edges = self.diagram(PICK)
        q3 = self.one(nodes, "Just thinking: what is unclear?", "judge", PICK)
        q = self.one(nodes, QUESTION, "judge", PICK)
        cmds = [n for n in nodes if n.lines and norm(n.lines[0]) == COMMAND]
        self.assertEqual(len(cmds), 1, "no single command node whose first line is /cross-research")
        cmd = cmds[0]
        self.assertEqual(cmd.kind, "cmd")
        mid = lambda n: ((n.box[0] + n.box[2]) / 2, (n.box[1] + n.box[3]) / 2)
        self.note("q3 %r, question %r, command %r" % (mid(q3), mid(q), mid(cmd)))
        self.assertAlmostEqual(mid(q)[1], mid(q3)[1], delta=2, msg="the question is not in the question row")
        self.assertGreater(mid(q)[0], mid(q3)[0], "the question is not placed after 'Just thinking'")
        self.assertGreater(mid(cmd)[1], mid(q)[1], "/cross-research is not below the question")
        self.assertTrue(cmd.box[0] < q.box[2] and q.box[0] < cmd.box[2], "/cross-research is not under the question")
        arrows = {(e.source, e.target): e for e in edges}
        e1, e2 = arrows.get((q3, q)), arrows.get((q, cmd))
        self.assertIsNotNone(e1, "no arrow from 'Just thinking: what is unclear?' to the question")
        self.assertEqual(norm(e1.label), "no")
        self.assertIsNotNone(e2, "no arrow from the question to /cross-research")
        self.assertEqual(norm(e2.label), "yes")

    def test_agents_has_the_research_agent_beside_the_execution_agent(self):
        nodes, edges = self.diagram(AGENTS)
        chat = self.one(nodes, "Claude in your session", "step", AGENTS)
        ea = self.one(nodes, "Execution Agent coordinates the run", "step", AGENTS)
        ra = self.one(nodes, RESEARCH, "step", AGENTS)
        self.assertAlmostEqual((ra.box[1] + ra.box[3]) / 2, (ea.box[1] + ea.box[3]) / 2, delta=2,
                               msg="the Research Agent is not in the Execution Agent's row")
        self.assertGreater(ra.box[0], ea.box[0], "the Research Agent is not to the right of the Execution Agent")
        two_way = [e for e in edges if {e.source, e.target} == {chat, ra}]
        self.note("chat <-> Research Agent arrows: %r" % two_way)
        self.assertTrue(two_way and all(e.both for e in two_way), "no two-way arrow between 'Claude in your session' "
                        "and the Research Agent")
        others = [e for e in edges if ra in (e.source, e.target) and chat not in (e.source, e.target)]
        self.assertEqual(others, [], "the Research Agent has arrows to other nodes: %r" % others)

    def test_guard_build_py_regenerates_every_committed_svg_unchanged(self):
        """`python3 docs/images/build.py` exits 0 and the working tree is unchanged afterwards."""
        folder, run = build_scratch()
        try:
            out = run.stdout.decode("utf-8", "replace")
            self.save("build-output.txt", out)
            self.assertEqual(run.returncode, 0, "build.py failed")
            self.assertNotIn("OVERFLOW", out, "build.py reports a label overflowing its node")
            committed = sorted(f for f in os.listdir(path("docs/images")) if f.endswith(".svg"))
            built = sorted(f for f in os.listdir(os.path.join(folder, "images")) if f.endswith(".svg"))
            differ = [f for f in committed if f not in built or
                      digest(path("docs/images/" + f)) != digest(os.path.join(folder, "images", f))]
            self.note("committed %d, built %d, differ %r, not committed %r" % (
                len(committed), len(built), differ, sorted(set(built) - set(committed))))
            self.assertEqual(differ, [], "committed SVGs differ from what build.py draws")
            self.assertEqual(sorted(set(built) - set(committed)), [], "build.py draws SVGs that are not committed")
        finally:
            shutil.rmtree(folder, ignore_errors=True)


class DiagramsVisual(Check):
    """Visual Check: both diagrams opened in Chrome as a reader sees them, with screenshots at the two points of
    the demo slides, the new nodes shown, and no node or label overlapping another."""
    PLAN = "1"
    GROUP = "task-4"

    PROBE = r"""(function(){
      var fills = %s;
      var out = {nodes: [], nodeText: [], edgeText: []};
      var cur = null;
      Array.from(document.querySelector('svg').children).forEach(function(el){
        var tag = el.tagName.toLowerCase(), fill = (el.getAttribute('fill')||'').toLowerCase();
        var r = el.getBoundingClientRect(), box = [r.left, r.top, r.right, r.bottom];
        if ((tag==='rect'||tag==='polygon'||tag==='path') && fills.indexOf(fill) >= 0) {
          cur = {box: box, text: []}; out.nodes.push(cur);
        } else if (tag==='path' && fill==='none' && el.getAttribute('marker-end')) { cur = 'edge';
        } else if (tag==='text') {
          if (el.getAttribute('stroke')==='#ffffff') out.edgeText.push({box: box, text: el.textContent});
          else if (cur && cur !== 'edge') { out.nodeText.push({box: box, text: el.textContent, node: out.nodes.length-1});
                                            cur.text.push(el.textContent); }
        } else if (!(tag==='path' && fill==='none')) { cur = null; }
      });
      return out;
    })()"""

    def overlap(self, a, b, slack=0.5):
        return min(a[2], b[2]) - max(a[0], b[0]) > slack and min(a[3], b[3]) - max(a[1], b[1]) > slack

    def inside(self, inner, outer, slack=1.0):
        return (inner[0] >= outer[0] - slack and inner[1] >= outer[1] - slack and
                inner[2] <= outer[2] + slack and inner[3] <= outer[3] + slack)

    def render(self, rel, must_show):
        from test.helpers.cdp import Browser
        from test.helpers.svg import FILLS
        import json
        self.require(rel)
        with Browser() as browser:
            browser.goto("file://" + path(rel), settle=0.8)
            shot = self.save(os.path.basename(rel).replace(".svg", ".png"), b"")
            browser.screenshot(shot, full_page=True)
            probe = browser.eval(self.PROBE % json.dumps(sorted(FILLS)))
        self.save(os.path.basename(rel).replace(".svg", "-probe.json"), json.dumps(probe, indent=1))
        problems = []
        nodes = probe["nodes"]
        shown = [norm(" ".join(n["text"])) for n in nodes]
        for text in must_show:
            ok = any(s == norm(text) or s.startswith(norm(text) + " ") for s in shown)
            self.note("%r shown: %s" % (text, ok))
            if not ok:
                problems.append("not shown: %r" % text)
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                if self.overlap(nodes[i]["box"], nodes[j]["box"]):
                    problems.append("nodes overlap: %r / %r" % (shown[i], shown[j]))
        for t in probe["nodeText"]:
            if not self.inside(t["box"], nodes[t["node"]]["box"]):
                problems.append("label leaves its node: %r" % t["text"])
        for t in probe["edgeText"]:
            for k, n in enumerate(nodes):
                if self.overlap(t["box"], n["box"]):
                    problems.append("arrow label %r overlaps node %r" % (t["text"], shown[k]))
        texts = probe["nodeText"] + probe["edgeText"]
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                if self.overlap(texts[i]["box"], texts[j]["box"]):
                    problems.append("labels overlap: %r / %r" % (texts[i]["text"], texts[j]["text"]))
        self.note("problems: %r" % problems)
        self.assertEqual(problems, [], "%s: %r" % (rel, problems))

    def test_pick_a_skill_rendered_with_research_nodes_and_no_overlaps(self):
        self.render(PICK, [QUESTION, COMMAND])

    def test_agents_rendered_with_research_agent_and_no_overlaps(self):
        self.render(AGENTS, [RESEARCH])


if __name__ == "__main__":
    unittest.main()
