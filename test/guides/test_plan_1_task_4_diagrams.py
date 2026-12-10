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


def base(rel):
    with open(os.path.join(FIXTURES, "plan-1", "baseline", rel), encoding="utf-8") as handle:
        return handle.read()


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


def functions(source):
    """{name: source text} of every top-level def in a Python file, plus '<module>' for everything else."""
    out, name, buf, rest = {}, None, [], []
    for line in source.splitlines():
        top = bool(line) and not line[0].isspace() and not line.startswith("#")
        m = re.match(r"^def (\w+)\(", line)
        if m or (name and top):
            if name:
                out[name] = "\n".join(buf).rstrip()
            name, buf = (m.group(1), [line]) if m else (None, [])
            if not m:
                rest.append(line)
        elif name:
            buf.append(line)
        else:
            rest.append(line)
    if name:
        out[name] = "\n".join(buf).rstrip()
    out["<module>"] = "\n".join(l for l in rest if l.strip())
    return out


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

    @run_scoped
    def test_pick_a_skill_keeps_every_earlier_node_and_arrow(self):
        old_nodes, old_edges = parse(base(PICK))
        nodes, edges = self.diagram(PICK)
        lost_nodes = sorted(node_set(old_nodes) - node_set(nodes))
        lost_edges = sorted(edge_set(old_edges) - edge_set(edges), key=str)
        self.note("lost nodes %r\nlost edges %r" % (lost_nodes, lost_edges))
        self.assertEqual(lost_nodes, [], "earlier nodes changed or missing")
        self.assertEqual(lost_edges, [], "earlier arrows changed or missing")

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

    @run_scoped
    def test_agents_keeps_every_earlier_node_and_arrow(self):
        old_nodes, old_edges = parse(base(AGENTS))
        nodes, edges = self.diagram(AGENTS)
        lost_nodes = sorted(node_set(old_nodes) - node_set(nodes))
        lost_edges = sorted(edge_set(old_edges) - edge_set(edges), key=str)
        self.note("lost nodes %r\nlost edges %r" % (lost_nodes, lost_edges))
        self.assertEqual(lost_nodes, [], "earlier nodes changed or missing")
        self.assertEqual(lost_edges, [], "earlier arrows changed or missing")

    @run_scoped
    def test_guard_keeps_the_font_sizes(self):
        """How: keep the 11.5 / 12 font sizes: both diagrams use the same set of font sizes as before."""
        bad = {}
        for rel in (PICK, AGENTS):
            before = sorted(set(re.findall(r'font-size="([\d.]+)"', base(rel))))
            now = sorted(set(re.findall(r'font-size="([\d.]+)"', self.require(rel))))
            self.note("%s font sizes before %r now %r" % (rel, before, now))
            if before != now:
                bad[rel] = now
        self.assertEqual(bad, {}, "font sizes changed: %r" % bad)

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

    @run_scoped
    def test_only_build_py_pick_a_skill_and_agents_change_in_docs_images(self):
        """`git diff --stat docs/images/` lists exactly build.py, pick-a-skill.svg and agents.svg."""
        before = snapshot()["svg_sha256"]
        now = {f: digest(path("docs/images/" + f)) for f in os.listdir(path("docs/images")) if f.endswith(".svg")}
        changed = sorted(f for f in set(before) | set(now) if before.get(f) != now.get(f))
        if (read("docs/images/build.py") or "") != base("docs/images/build.py"):
            changed.append("build.py")
        others = sorted(f for f in os.listdir(path("docs/images"))
                        if not f.endswith(".svg") and f not in ("build.py", "__pycache__", ".DS_Store"))
        self.note("changed: %r\nother files in docs/images: %r" % (sorted(changed), others))
        self.assertEqual(others, [], "new files in docs/images")
        self.assertEqual(sorted(changed), ["agents.svg", "build.py", "pick-a-skill.svg"])

    @run_scoped
    def test_guard_build_py_changes_only_pick_and_agents_and_adds_no_import(self):
        old, new = functions(base("docs/images/build.py")), functions(read("docs/images/build.py") or "")
        changed = sorted(k for k in set(old) | set(new) if old.get(k) != new.get(k))
        imports = lambda s: sorted(l for l in s.splitlines() if re.match(r"^\s*(import|from)\s", l))
        classes = lambda s: sorted(re.findall(r"^class (\w+)", s, re.M))
        self.note("functions changed: %r\nimports before %r now %r" % (changed, imports(base("docs/images/build.py")),
                                                                     imports(read("docs/images/build.py") or "")))
        self.assertEqual([k for k in changed if k not in ("pick", "agents")], [],
                         "build.py changed outside pick() and agents()")
        self.assertEqual(imports(read("docs/images/build.py") or ""), imports(base("docs/images/build.py")),
                         "build.py imports changed")
        self.assertEqual(classes(read("docs/images/build.py") or ""), classes(base("docs/images/build.py")))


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
