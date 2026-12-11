#!/usr/bin/env python3
"""Draws every diagram used in README.md and docs/ as a small SVG file next to this script.

Run:  python3 docs/images/build.py

Each diagram is a grid of nodes joined by arrows. A node's kind sets its shape and color:
  you    amber pill          something you do or decide
  step   blue box            something the stack does
  judge  purple hexagon      a Judge, or a question with several outcomes
  file   green page          a file, or the Checks
  stop   red box             the run stops and asks you
  end    green pill          a finished state
  cmd    dark box            a command you type
  muted  grey dashed box     a side note or an inactive state
"""
import os
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK = "#1f2937"
LINE = "#6b7280"
KINDS = {
    "you": ("#fef3c7", "#d97706"),
    "step": ("#dbeafe", "#2563eb"),
    "judge": ("#ede9fe", "#7c3aed"),
    "file": ("#dcfce7", "#16a34a"),
    "stop": ("#fee2e2", "#dc2626"),
    "end": ("#bbf7d0", "#15803d"),
    "cmd": ("#1f2937", "#111827"),
    "muted": ("#f3f4f6", "#9ca3af"),
}
LEGEND = [("you", "you"), ("step", "the stack"), ("judge", "a Judge or a question"),
          ("file", "a file or the Checks"), ("stop", "stops and asks you")]


def wrap(text, limit):
    lines = []
    for part in text.split("\n"):
        line = ""
        for word in part.split(" "):
            if line and len(line) + 1 + len(word) > limit:
                lines.append(line)
                line = word
            else:
                line = (line + " " + word).strip()
        lines.append(line)
    return lines


class Node:
    def __init__(self, x, y, w, h, kind, text):
        self.x, self.y, self.w, self.h, self.kind, self.text = x, y, w, h, kind, text
        self.cx, self.cy = x + w / 2, y + h / 2
        self.top, self.bottom, self.left, self.right = y, y + h, x, x + w


class Diagram:
    def __init__(self, name, cw=150, ch=78, nw=132, nh=50, size=12, legend=False):
        self.name, self.cw, self.ch, self.nw, self.nh, self.size = name, cw, ch, nw, nh, size
        self.nodes, self.edges, self.groups, self.extra, self.legend = {}, [], [], [], legend
        self.pts = []

    def n(self, key, col, row, kind, text, w=None, h=None):
        w, h = w or self.nw, h or self.nh
        x = col * self.cw + (self.cw - self.nw) / 2
        y = row * self.ch + (self.ch - self.nh) / 2
        self.nodes[key] = Node(x, y, w, h, kind, text)
        return self

    def g(self, keys, label, fill="none"):
        self.groups.append((keys, label, fill))
        return self

    def e(self, a, b, label="", route="auto", dash=False, both=False, off=16,
          dxa=0, dxb=0, dya=0, dyb=0, lpos=0.5, color=LINE):
        A, B = self.nodes[a], self.nodes[b]
        if route == "auto":
            route = "h" if abs(A.cy - B.cy) < 2 else "v" if abs(A.cx - B.cx) < 2 else "hv"
        right, down = B.cx > A.cx, B.cy > A.cy
        a_side = (A.right if right else A.left)
        b_side = (B.left if right else B.right)
        a_edge = (A.bottom if down else A.top)
        b_edge = (B.top if down else B.bottom)
        if route == "h":
            p = [(a_side, A.cy + dya), (b_side, B.cy + dyb)]
        elif route == "v":
            p = [(A.cx + dxa, a_edge), (B.cx + dxb, b_edge)]
        elif route == "hv":
            p = [(a_side, A.cy + dya), (B.cx + dxb, A.cy + dya), (B.cx + dxb, b_edge)]
        elif route == "vh":
            p = [(A.cx + dxa, a_edge), (A.cx + dxa, B.cy + dyb), (b_side, B.cy + dyb)]
        elif route == "vhv":
            mid = (a_edge + b_edge) / 2
            p = [(A.cx + dxa, a_edge), (A.cx + dxa, mid), (B.cx + dxb, mid), (B.cx + dxb, b_edge)]
        elif route == "hvh":
            mid = (a_side + b_side) / 2
            p = [(a_side, A.cy + dya), (mid, A.cy + dya), (mid, B.cy + dyb), (b_side, B.cy + dyb)]
        elif route == "under":
            y = max(A.bottom, B.bottom) + off
            p = [(A.cx + dxa, A.bottom), (A.cx + dxa, y), (B.cx + dxb, y), (B.cx + dxb, B.bottom)]
        elif route == "over":
            y = min(A.top, B.top) - off
            p = [(A.cx + dxa, A.top), (A.cx + dxa, y), (B.cx + dxb, y), (B.cx + dxb, B.top)]
        elif route == "vxa":
            p = [(A.cx + dxa, a_edge), (A.cx + dxa, b_edge)]
        elif route == "vxb":
            p = [(B.cx + dxb, a_edge), (B.cx + dxb, b_edge)]
        elif route == "direct":
            p = [self.clip(A, B), self.clip(B, A)]
        self.edges.append((p, label, dash, both, lpos, color))
        self.pts += p
        return self

    @staticmethod
    def clip(A, B):
        dx, dy = B.cx - A.cx, B.cy - A.cy
        scale = min((A.w / 2) / abs(dx) if dx else 9e9, (A.h / 2) / abs(dy) if dy else 9e9)
        return (A.cx + dx * scale, A.cy + dy * scale)

    def raw(self, svg, pts=()):
        self.extra.append(svg)
        self.pts += list(pts)
        return self

    # ---- drawing ----
    def shape(self, nd):
        fill, stroke = KINDS[nd.kind]
        x, y, w, h = nd.x, nd.y, nd.w, nd.h
        common = f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"'
        if nd.kind in ("you", "end"):
            return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h / 2, 22)}" {common}/>'
        if nd.kind == "judge":
            c = 11
            pts = [(x + c, y), (x + w - c, y), (x + w, y + h / 2), (x + w - c, y + h), (x + c, y + h), (x, y + h / 2)]
            return f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" {common}/>'
        if nd.kind == "file":
            c = 11
            return (f'<path d="M{x},{y} H{x + w - c} L{x + w},{y + c} V{y + h} H{x} Z" {common} stroke-linejoin="round"/>'
                    f'<path d="M{x + w - c},{y} V{y + c} H{x + w}" fill="none" stroke="{stroke}" stroke-width="1.2"/>')
        if nd.kind == "muted":
            return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" {common} stroke-dasharray="4 3"/>'
        if nd.kind == "stop":
            return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" {common}/>'

    def label(self, nd):
        mono = nd.kind == "cmd"
        size = self.size - (0.5 if mono else 0)
        per = 7.0 if mono else 0.52 * self.size
        pad = 22 if nd.kind == "judge" else 14
        lines = wrap(nd.text, max(6, int((nd.w - pad) / per)))
        lh = size + 3
        if len(lines) * lh > nd.h - 4:
            print('  OVERFLOW', self.name, repr(nd.text), len(lines), 'lines in', nd.h)
        y0 = nd.cy - (len(lines) - 1) * lh / 2 + size * 0.35
        color = "#f9fafb" if mono else INK
        out = []
        for i, line in enumerate(lines):
            bold = ' font-weight="600"' if (i == 0 and "\n" in nd.text and not mono) else ""
            out.append(f'<text x="{nd.cx}" y="{y0 + i * lh:.1f}" text-anchor="middle" font-size="{size}" '
                       f'font-family="{MONO if mono else FONT}" fill="{color}"{bold}>{escape(line)}</text>')
        return "".join(out)

    def edge(self, p, label, dash, both, lpos, color):
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p)
        style = ' stroke-dasharray="5 4"' if dash else ""
        start = ' marker-start="url(#head)"' if both else ""
        out = (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round"'
               f'{style}{start} marker-end="url(#head)"/>')
        if label:
            segs = sorted(zip(p, p[1:]), key=lambda s: -(abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1])))
            (x1, y1), (x2, y2) = segs[0]
            lx, ly = x1 + (x2 - x1) * lpos, y1 + (y2 - y1) * lpos
            size = self.size - 1.5
            lines = label.split("\n")
            if abs(y1 - y2) < 2:
                anchor, lx, ly = "middle", lx, ly - 5 - (len(lines) - 1) * (size + 2)
            else:
                anchor, lx, ly = "start", lx + 6, ly + 3 - (len(lines) - 1) * (size + 2) / 2
            for i, line in enumerate(lines):
                out += (f'<text x="{lx:.1f}" y="{ly + i * (size + 2):.1f}" text-anchor="{anchor}" font-size="{size}" '
                        f'font-family="{FONT}" fill="#374151" stroke="#ffffff" stroke-width="3.5" '
                        f'paint-order="stroke" stroke-linejoin="round">{escape(line)}</text>')
                w = len(line) * size * 0.55
                self.pts += [(lx - w, ly - size), (lx + w, ly + 4 + i * (size + 2))]
        return out

    def render(self):
        body = []
        for keys, label, fill in self.groups:
            ns = [self.nodes[k] for k in keys]
            x1, y1 = min(n.left for n in ns) - 10, min(n.top for n in ns) - 22
            x2, y2 = max(n.right for n in ns) + 10, max(n.bottom for n in ns) + 10
            body.append(f'<rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" rx="10" fill="{fill}" '
                        f'stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="5 4"/>'
                        f'<text x="{x1 + 10}" y="{y1 + 14}" font-size="{self.size - 1.5}" font-family="{FONT}" '
                        f'fill="#64748b" font-weight="600">{escape(label)}</text>')
            self.pts += [(x1, y1), (x2, y2)]
        edges = [self.edge(*e) for e in self.edges]
        body += self.extra + edges
        for nd in self.nodes.values():
            body.append(self.shape(nd) + self.label(nd))
            self.pts += [(nd.left, nd.top), (nd.right, nd.bottom)]
        x1, y1 = min(p[0] for p in self.pts) - 14, min(p[1] for p in self.pts) - 14
        x2, y2 = max(p[0] for p in self.pts) + 14, max(p[1] for p in self.pts) + 14
        if self.legend:
            used = {n.kind for n in self.nodes.values()}
            lx, ly = x1 + 14, y2 + 6
            for kind, text in LEGEND:
                if kind not in used:
                    continue
                fill, stroke = KINDS[kind]
                body.append(f'<rect x="{lx}" y="{ly}" width="14" height="10" rx="3" fill="{fill}" stroke="{stroke}"/>'
                            f'<text x="{lx + 19}" y="{ly + 9}" font-size="{self.size - 2}" font-family="{FONT}" '
                            f'fill="#4b5563">{text}</text>')
                lx += 30 + len(text) * (self.size - 2) * 0.55
            y2 += 26
            x2 = max(x2, lx)
        w, h = x2 - x1, y2 - y1
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
               f'viewBox="{x1:.0f} {y1:.0f} {w:.0f} {h:.0f}" role="img">'
               f'<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
               f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker>'
               f'<marker id="tail" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" '
               f'orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="{LINE}"/></marker></defs>'
               f'<rect x="{x1:.0f}" y="{y1:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#ffffff" stroke="#e5e7eb"/>'
               + "".join(body) + "</svg>\n")
        with open(os.path.join(HERE, self.name + ".svg"), "w") as handle:
            handle.write(svg)
        return self.name, round(w), round(h)


def overview():
    d = Diagram("overview", cw=156, ch=112, nw=128, nh=52, legend=True)
    d.n("req", 0, 0, "you", "Your request")
    d.n("plan", 1, 0, "step", "/cross-plan\ninterview, demos, Tasks")
    d.n("file", 2, 0, "file", "plan/plan-7.md\na Sub-plan and demos per Task")
    d.n("exec", 3, 0, "step", "/cross-execute")
    d.n("pr", 4, 0, "you", "One Plan PR that only you merge")
    d.n("b", 0, 1, "step", "Create the Plan Branch")
    d.n("q", 1, 1, "step", "Create the Execution Queue")
    d.n("v", 2, 1, "file", "Write the Task's Checks, which fail at first")
    d.n("t", 3, 1, "step", "Build it on its own branch")
    d.n("j", 4, 1, "judge", "A Judge verifies the Task, then the plan")
    d.g(["b", "q", "v", "t", "j"], "One run, Task by Task")
    d.e("req", "plan").e("plan", "file").e("file", "exec")
    d.e("exec", "b", route="vhv", dxa=-20, dxb=20).e("b", "q").e("q", "v").e("v", "t").e("t", "j", both=True)
    d.e("j", "v", "next Task", route="under", dash=True, off=18)
    d.e("j", "pr", "Task PRs go into\nthe Plan Branch", route="v")
    return d


def agents():
    d = Diagram("agents", cw=156, ch=80, nw=146, nh=48)
    d.n("you", 0.4, 0, "you", "You")
    d.n("chat", 1.6, 0, "step", "Claude in your session")
    d.n("ea", 2.8, 0, "step", "Execution Agent\ncoordinates the run")
    d.n("ra", 4, 0, "step", "Research Agent\nanswers a Research Request", w=180)
    d.n("vh", 0, 1, "file", "Verification Handler\nbuilds the Checks")
    d.n("s1", 1.25, 1, "step", "Execution Sub-agent\nbuilds Task 7.1")
    d.n("s2", 2.8, 1, "step", "Execution Sub-agent\nbuilds Task 7.2")
    d.n("fj", 4, 1, "judge", "Judge\nfinal verification")
    d.n("j1", 0.75, 2, "judge", "Judge\nverifies Task 7.1")
    d.n("hp", 1.75, 2, "muted", "Helpers\nparts, lookups, arena")
    d.n("j2", 2.8, 2, "judge", "Judge\nverifies Task 7.2")
    d.e("you", "chat", both=True).e("chat", "ea", both=True).e("chat", "ra", route="over", both=True)
    for k in ("vh", "s1", "fj"):
        d.e("ea", k, route="vhv")
    d.e("ea", "s2", route="v")
    d.e("s1", "j1", route="vhv").e("s1", "hp", route="vhv").e("s2", "j2", route="v")
    return d


def journey():
    d = Diagram("journey", cw=128, ch=92, nw=116, nh=62, size=11.5)
    d.n("y0", 0, 0, "you", "Type /cross-plan, describe the change")
    d.n("y1", 1, 0, "you", "Answer: what do you want, and how?")
    d.n("y2", 2, 0, "you", "Approve the demos, the Tasks, the plan")
    d.n("y3", 3, 0, "you", "Type /cross-execute, choose settings")
    d.n("y4", 4, 0, "you", "Answer, only if it gets stuck")
    d.n("y5", 5, 0, "you", "Compare with the demos, merge the Plan PR")
    d.n("s1", 1, 1, "step", "Builds demos of the finished result")
    d.n("s2", 2, 1, "file", "plan/plan-7.md approved")
    d.n("s3", 3, 1, "step", "Works in the background: Plan Branch, Checks, Tasks, final verification", w=244)
    d.n("s5", 5, 1, "file", "One pull request")
    d.g(["y0", "y5"], "You").g(["s1", "s5"], "The stack")
    d.e("y0", "y1").e("y1", "s1", both=True).e("y1", "y2").e("y2", "s2").e("y2", "y3").e("s2", "s3")
    d.e("y3", "s3", route="vxa").e("s3", "y4", route="vxb", dash=True, both=True)
    d.e("s3", "s5").e("s5", "y5")
    return d


def plan_steps():
    d = Diagram("plan-steps", cw=96, ch=70, nw=84, nh=46, size=11.5, legend=True)
    steps = [("s0", "step", "0\nSetup"), ("s1", "you", "1\nWhat"), ("s2", "step", "2\nDelta"), ("s3", "you", "3\nHow"),
             ("s4", "you", "4\nTasks"), ("s5", "you", "5\nPermissions"), ("s6", "you", "6\nFinalize"), ("ok", "end", "approved")]
    for i, (k, kind, text) in enumerate(steps):
        d.n(k, i, 0, kind, text)
    for a, b in zip(steps, steps[1:]):
        d.e(a[0], b[0])
    d.n("dz", 3, -1, "muted", "may offer /cross-design", w=108, h=40)
    d.e("dz", "s3", dash=True)
    d.e("s1", "s1", "revise the demos", route="over", dxa=-14, dxb=14, off=14)
    d.e("s4", "s4", "revise the breakdown", route="over", dxa=-14, dxb=14, off=14)
    d.e("s3", "s1", "an answer changed what you want", route="under", off=16, dxb=12)
    d.e("s6", "s1", "any change you ask for goes back to the step that owns it", route="under", off=40, dxb=-12)
    return d


def plan_status():
    d = Diagram("plan-status", cw=156, ch=78, nw=104, nh=40)
    d.n("w", 0, 0, "muted", "writing in progress").n("d", 1, 0, "muted", "draft").n("a", 2, 0, "you", "approved")
    d.n("i", 3, 0, "step", "in progress").n("done", 4, 0, "end", "done")
    d.n("p", 3, 1, "stop", "paused").n("x", 1, 1, "muted", "discarded")
    d.n("qd", 2, 1, "muted", "queued")
    d.e("w", "d").e("d", "a", "approve").e("a", "i", "execute").e("i", "done", "you merge")
    d.e("a", "qd", "it must wait", dash=True)
    d.e("i", "p", "you stop it / you run it again", both=True)
    d.e("d", "x", "no longer wanted", dash=True)
    return d


def run():
    d = Diagram("run", cw=134, ch=84, nw=104, nh=48, size=11.5, legend=True)
    d.n("pb", 0, 0, "step", "Plan Branch created").n("ck", 1, 0, "file", "Checks written, new ones fail")
    d.n("q", 2, 0, "step", "Execution Queue written")
    d.n("t1", 0, 1, "step", "Task 7.1\nbuilt on its own branch").n("j1", 1, 1, "judge", "Judge").n("m1", 2, 1, "end", "merged")
    d.n("t2", 3, 1, "step", "Task 7.2\nbuilt on its own branch").n("j2", 4, 1, "judge", "Judge").n("m2", 5, 1, "end", "merged")
    d.n("t3", 2, 2, "step", "Task 7.3\nwaited for both").n("j3", 3, 2, "judge", "Judge").n("m3", 4, 2, "end", "merged")
    d.n("fj", 5, 2, "judge", "Final Judge\nevery Check").n("pr", 5, 3, "you", "One pull request")
    d.n("ask", 3, 3, "stop", "At a dead end: asks you")
    d.e("pb", "ck").e("ck", "q")
    d.e("q", "t1", route="vhv", dxa=-16).e("q", "t2", route="vhv", dxa=16)
    for t, j, m in (("t1", "j1", "m1"), ("t2", "j2", "m2"), ("t3", "j3", "m3")):
        d.e(t, j, both=True).e(j, m, "pass")
    d.e("m1", "t3", route="v").e("m2", "t3", route="vhv", dxb=24)
    d.e("m3", "fj").e("fj", "pr", "pass")
    d.e("j3", "ask", dash=True)
    return d


def asks_when():
    d = Diagram("asks-when", cw=250, ch=120, nw=228, nh=104, size=11.5)
    d.n("b", 0, 0, "you", "Before the run\nHow many Tasks at once? Change other settings? Right plan and Tasks?")
    d.n("d", 1, 0, "step", "During the run\nNothing, unless it is stuck. Then one message lists every open question, while the other Tasks keep running.")
    d.n("a", 2, 0, "you", "After the run\nNothing. Merge the Plan PR when you are happy with it: merging it is your yes.")
    for nd in d.nodes.values():
        nd.kind = "step" if nd.kind == "step" else "you"
    d.e("b", "d").e("d", "a")
    return d


def answers():
    d = Diagram("answers", cw=250, ch=54, nw=232, nh=40, size=11.5)
    rows = [("Here is how to do it", "A fresh Sub-agent continues, with what was tried", None),
            ("I fixed it myself", None, "A fresh Judge verifies the entry"),
            ("That Check is wrong", "A Verification Handler changes that one Check", "A fresh Judge verifies the entry"),
            ("Drop this entry", "Skipped, with every entry that waits for it", None),
            ("Stop the run", "Running entries finish, the rest is skipped, the plan is paused", None)]
    for i, (say, does, judge) in enumerate(rows):
        d.n(f"y{i}", 0, i, "you", f"“{say}”", w=180)
        if does:
            d.n(f"s{i}", 0.86, i, "stop" if i == 4 else "muted" if i == 3 else "step", does)
            d.e(f"y{i}", f"s{i}")
    d.n("j", 1.92, 2, "judge", "A fresh Judge verifies the entry", w=150)
    d.e("y1", "j", route="hv").e("s2", "j")
    return d


def task_pr():
    d = Diagram("task-pr", cw=190, ch=58, nw=174, nh=42, size=11.5)
    d.n("pr", 0, 1, "you", "A Task's pull request waits for you")
    d.n("m", 1, 0, "you", "You merge it").n("c", 1, 1, "you", "You leave comments").n("a", 1, 2, "you", "You ask the run to merge it")
    d.n("m2", 2, 0, "end", "Noticed within a minute, PRs on top catch up")
    d.n("c2", 2, 1, "step", "Noticed, a Sub-agent works through them")
    d.n("c3", 3, 1, "judge", "Verified, a reply below each comment")
    d.n("a2", 2, 2, "judge", "Verified again if the Plan Branch moved")
    d.n("a3", 3, 2, "end", "Merged by the run")
    d.n("b", 0, 2, "step", "Tasks that need it are built on top")
    d.e("pr", "m", route="hvh").e("pr", "c").e("pr", "a", route="hvh")
    d.e("m", "m2").e("c", "c2").e("c2", "c3").e("a", "a2").e("a2", "a3")
    d.e("pr", "b")
    d.e("c3", "pr", "waits for you again", route="over", off=74, lpos=0.5)
    return d


def requirement():
    d = Diagram("requirement", cw=158, ch=86, nw=126, nh=52, size=11.5)
    d.n("a", 0, 0, "you", "You say it in the interview").n("b", 1, 0, "you", "It is in a demo you approve")
    d.n("c", 2, 0, "file", "Listed under Final Verification").n("e", 3, 0, "file", "Its Task starts: the Check is written, and fails")
    d.n("f", 4, 0, "file", "Recorded in the Coverage Map")
    d.n("g", 0, 1, "step", "A Sub-agent builds it, never seeing the Check").n("h", 1, 1, "judge", "A Judge runs the Check")
    d.n("i", 2, 1, "end", "The Task merges").n("j", 3, 1, "judge", "The final Judge runs it again")
    d.n("k", 4, 1, "you", "The Plan PR shows it; only you merge")
    d.e("a", "b").e("b", "c").e("c", "e").e("e", "f").e("f", "g", route="vhv")
    d.e("g", "h", both=True).e("h", "i", "pass").e("i", "j").e("j", "k")
    return d


def entry_status():
    d = Diagram("entry-status", cw=236, ch=84, nw=120, nh=40)
    d.n("p", 0, 0, "muted", "pending").n("r", 1, 0, "step", "running").n("d", 2, 0, "end", "done")
    d.n("s", 0, 1, "muted", "skipped").n("n", 1, 1, "stop", "needs-human").n("f", 2, 1, "muted", "failed")
    d.e("p", "r", "ready to start").e("r", "d", "verified, merged")
    d.e("r", "n", "needs you / answered", both=True)
    d.e("n", "s", "you drop it").e("p", "s", "blocked, or run stopped", dash=True, lpos=0.5)
    d.e("r", "f", "agent failed twice", route="direct", dash=True, lpos=0.78)
    return d


def pick():
    d = Diagram("pick-a-skill", cw=214, ch=70, nw=196, nh=44, size=11.5)
    d.n("q1", 0, 0, "judge", "Too much undecided for one chat?", h=52, w=190)
    d.n("q2", 1, 0, "judge", "Already have an approved plan?", h=52, w=190)
    d.n("q3", 2, 0, "judge", "Want it planned and approved before anything is built?", h=64, w=190)
    d.n("q4", 3, 0, "judge", "What do you want?", h=52, w=150)
    d.n("o1", 0, 1.5, "cmd", "/cross-map", w=150)
    d.n("o2", 1, 1.5, "cmd", "/cross-execute", w=150)
    d.n("o3", 2, 1.5, "cmd", "/cross-plan", w=150)
    outs = [("o4", "/find-best-practice\nhow it is usually done"), ("o5", "/research-options\nchoose between ways"),
            ("o6", "/cross-research\nfind out something else"), ("o7", "/cross-prototype\ntry it to choose"),
            ("o8", "/cross-design\nhow a system is organized"), ("o9", "/cross-critique\nlist everything wrong"),
            ("o10", "/cross-verification\nfirst or better tests"),
            ("o11", "grilling, grill-what,\ngrill-how, grill-non-negotiables\nbe interviewed"),
            ("o12", "/cross-mode\nany other job")]
    for i, (k, t) in enumerate(outs):
        d.n(k, 4, i, "cmd", t, w=214, h=60 if k == "o11" else 48)
        d.e("q4", k, route="hvh")
    d.e("q1", "q2", "no").e("q2", "q3", "no").e("q3", "q4", "no")
    d.e("q1", "o1", "yes", route="v").e("q2", "o2", "yes", route="v").e("q3", "o3", "yes", route="v")
    return d


def calls():
    d = Diagram("calls", cw=152, ch=52, nw=138, nh=38, size=11.5)
    d.n("cp", 0, 2, "cmd", "/cross-plan")
    for i, t in enumerate(["grill-what\nstep 1", "/cross-design\nstep 3, offered", "grill-how\nstep 3", "domain-modeling\nstep 3",
                           "grill-non-negotiables\nstep 3", "grill-how\nsteps 4 and 5"]):
        d.n(f"a{i}", 1, i * 0.8, "you", t)
        d.e("cp", f"a{i}", route="hvh")
    d.n("ce", 2.15, 2, "cmd", "/cross-execute")
    d.n("cv", 3.15, 0.5, "file", "cross-verification\nwrites the Checks")
    d.n("pb", 3.15, 3.5, "step", "a playbook per\npiece of work")
    d.e("ce", "cv", route="hvh").e("ce", "pb", route="hvh")
    for i, t in enumerate(["arena\nseveral attempts", "interrogate\ntry to break it", "/cross-design\na shared choice"]):
        d.n(f"b{i}", 4.15, 2.6 + i * 0.9, "step", t)
        d.e("pb", f"b{i}", route="hvh")
    return d


def idea():
    d = Diagram("idea", cw=158, ch=80, nw=126, nh=56, size=11.5, legend=True)
    d.n("a", 0, 0, "you", "You approve demos of the result")
    d.n("b", 1, 0, "file", "A Verification Handler writes the Checks")
    d.n("c", 2, 0, "step", "A Sub-agent writes the code, never seeing the Checks")
    d.n("j", 3, 0, "judge", "A Judge runs the Checks")
    d.n("e", 4, 0, "you", "You compare the result with the demos")
    d.e("a", "b").e("b", "c").e("c", "j").e("j", "e", "pass")
    d.e("j", "c", "problem: the cause in the code", route="under", off=18)
    return d


def task_life():
    d = Diagram("task-life-cycle", cw=158, ch=84, nw=124, nh=52, size=11.5, legend=True)
    d.n("a", 0, 0, "step", "Read the Sub-plan and its demos").n("b", 1, 0, "step", "Create a branch and a private copy")
    d.n("c", 2, 0, "step", "Break the Task into Actionable Items").n("d", 3, 0, "step", "Build one item, commit")
    d.n("q", 3, 1, "judge", "Completes a requirement?").n("j", 2, 1, "judge", "Judge runs every Check")
    d.n("m", 1, 1, "judge", "More items?")
    d.n("t", 1, 2, "step", "Take in the latest Plan Branch").n("fj", 2, 2, "judge", "Judge runs every Check, nothing excused")
    d.n("s", 3, 2, "judge", "Mode")
    d.n("off", 4, 2, "end", "Hands-off: fast-forward the Plan Branch").n("on", 4, 1, "you", "Hands-on: a pull request for you")
    d.e("a", "b").e("b", "c").e("c", "d").e("d", "q")
    d.e("q", "j", "yes").e("j", "m").e("q", "m", "no", route="under", off=12, dxa=-20, dxb=-24)
    d.e("m", "d", "yes", route="vhv", dxa=0, dxb=-24, lpos=0.3).e("m", "t", "no", dxa=24, dxb=24)
    d.e("t", "fj").e("fj", "s", "pass").e("s", "off").e("s", "on", route="hvh")
    return d


def verdict():
    d = Diagram("judge-decision")
    out = []

    def path(p, dash=False, both=False):
        out.append(f'<path d="{p}" fill="none" stroke="{LINE}" stroke-width="1.5" stroke-linejoin="round"'
                   + (' stroke-dasharray="5 4"' if dash else '')
                   + (' marker-start="url(#head)"' if both else '') + ' marker-end="url(#head)"/>')

    def label(x, y, t):
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="10.0" font-family="{FONT}" fill="#374151" '
                   f'stroke="#ffffff" stroke-width="3.5" paint-order="stroke" stroke-linejoin="round">{t}</text>')

    def text(x, y, t, bold=False):
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="11.5" font-family="{FONT}" fill="{INK}"'
                   + (' font-weight="600"' if bold else '') + f'>{t}</text>')

    def lines(cx, cy, ls):
        if len(ls) == 1:
            return text(cx, cy + 4, ls[0])
        y0 = cy - 14.5 * (len(ls) - 1) / 2 + 3.8
        for i, t in enumerate(ls):
            text(cx, round(y0 + 14.5 * i, 1), t.lstrip("*"), t.startswith("*"))

    shapes = {"end": 'rx="21.0" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"',
              "kind": 'rx="8" fill="#f3f4f6" stroke="#9ca3af" stroke-width="1.5" stroke-dasharray="4 3"',
              "stop": 'rx="5" fill="#fee2e2" stroke="#dc2626" stroke-width="2"',
              "stack": 'rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="1.5"',
              "ask": 'rx="8" fill="#ede9fe" stroke="#7c3aed" stroke-width="1.5"'}

    def box(x, cy, ls, kind):
        out.append(f'<rect x="{x}" y="{cy - 21}" width="138" height="42" {shapes[kind]}/>')
        lines(x + 69, cy, ls)

    def hexa(x, cy, t):
        pts = f"{x + 11},{cy - 21} {x + 127},{cy - 21} {x + 138},{cy} {x + 127},{cy + 21} {x + 11},{cy + 21} {x},{cy}"
        out.append(f'<polygon points="{pts}" fill="#ede9fe" stroke="#7c3aed" stroke-width="1.5"/>')
        text(x + 138 / 2, cy + 4, t)

    rows = {"pass": 29, "moved": 87, "flaky": 145, "fooled": 203, "nh": 261, "contra": 319, "problem": 377,
            "cheat": 435, "fails": 493, "old": 551}
    for y in rows.values():
        path(f"M149.0,261 L160.0,261 L160.0,{y} L171.0,{y}")
    path("M309.0,29.0 L331.0,29.0")
    for k in ("moved", "flaky", "fooled"):
        path(f"M309.0,{rows[k]} L320.0,{rows[k]} L320.0,145.0 L331.0,145.0")
    for k in ("nh", "contra", "problem"):
        path(f"M309.0,{rows[k]} L331.0,{rows[k]}")
    for k in ("cheat", "fails"):
        path(f"M309.0,{rows[k]} L320.0,{rows[k]} L320.0,377.0 L331.0,377.0")
    path("M469.0,145.0 L520.0,145.0")
    path("M589.0,124.0 L589.0,82.0 L400.0,82.0 L400.0,119.0")
    label(494.5, 61, "rejected: undone, a fresh")
    label(494.5, 74, "Handler redoes it, one attempt")
    path("M658.0,145.0 L745.0,145.0 L745.0,238.0")
    label(701.5, 139, "approved")
    path("M469.0,377.0 L745.0,377.0 L745.0,284.0", both=True)
    label(607.0, 355, "same failures: undo the fix,")
    label(607.0, 368, "try something different")
    path("M800.0,261.0 L840.0,261.0 L840.0,29.0 L469.0,29.0")
    label(654.5, 24, "pass")
    path("M690.0,261.0 L560.0,261.0 L560.0,319.0 L469.0,319.0", dash=True)
    label(514.5, 313, "out of attempts")
    path("M309.0,551.0 L520.0,551.0")
    label(414.5, 545, "needed")
    path("M309.0,551.0 L400.0,551.0 L400.0,609.0 L520.0,609.0")
    label(460.0, 603, "not needed")

    hexa(11, 261, "A Judge&#x27;s verdict")
    box(171, 29, ["pass"], "end")
    box(171, 87, ["*moved code", "file was renamed"], "kind")
    box(171, 145, ["*flaky Check", "fails, then passes"], "kind")
    box(171, 203, ["*fooled Check", "passes a break"], "kind")
    box(171, 261, ["*needs-human", "only you can judge"], "kind")
    box(171, 319, ["a Check contradicts", "the plan"], "kind")
    box(171, 377, ["*problem", "in the code"], "kind")
    box(171, 435, ["*cheat", "proven by a run"], "kind")
    box(171, 493, ["*fails at its job", "shown by a run"], "kind")
    box(171, 551, ["*old problem", "proven on the", "start commit"], "kind")
    box(331, 29, ["Carry on"], "end")
    out.append('<path d="M331,119 H458 L469,130 V171 H331 Z" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5" '
               'stroke-linejoin="round"/><path d="M458,119 V130 H469" fill="none" stroke="#16a34a" stroke-width="1.2"/>')
    lines(400.0, 145.0, ["A Verification", "Handler repairs that", "one Check"])
    box(331, 261, ["Your yes to its picture", "before the plan is done"], "ask")
    box(331, 319, ["Stops and asks you"], "stop")
    box(331, 377, ["Fix from the", "verdict, commit"], "stack")
    hexa(520, 145, "A fresh reviewer")
    out.append('<polygon points="701.0,238.0 789.0,238.0 800.0,261.0 789.0,284.0 701.0,284.0 690.0,261.0" '
               'fill="#ede9fe" stroke="#7c3aed" stroke-width="1.5"/>')
    text(745.0, 265.0, "A new Judge")
    box(520, 551, ["The plan waits"], "stack")
    box(520, 609, ["Not checked"], "end")

    for x, fill, stroke, name in ((11.0, "#dbeafe", "#2563eb", "the stack"),
                                  (88.0, "#ede9fe", "#7c3aed", "a Judge or a question"),
                                  (228.0, "#dcfce7", "#16a34a", "a file or the Checks"),
                                  (362.0, "#fee2e2", "#dc2626", "stops and asks you")):
        out.append(f'<rect x="{x}" y="650" width="14" height="10" rx="3" fill="{fill}" stroke="{stroke}"/>'
                   f'<text x="{x + 19}" y="659" font-size="9.5" font-family="{FONT}" fill="#4b5563">{name}</text>')
    d.raw("".join(out), [(11, 8), (849, 658)])
    return d


def branches():
    d = Diagram("branches", size=11.5)
    lanes = [("your branch", 30, "#6b7280"), ("cross/plan-7", 80, "#2563eb"),
             ("…-task-1", 130, "#d97706"), ("…-task-2", 180, "#7c3aed")]
    out, x0, x1 = [], 110, 700
    for name, y, color in lanes:
        out.append(f'<text x="0" y="{y + 4}" font-size="11.5" font-family="{MONO}" fill="{color}" font-weight="600">{name}</text>')

    def line(xa, ya, xb, yb, color):
        if ya == yb:
            return f'<path d="M{xa},{ya} H{xb}" stroke="{color}" stroke-width="2.5" fill="none"/>'
        mid = (xa + xb) / 2
        return f'<path d="M{xa},{ya} C{mid},{ya} {mid},{yb} {xb},{yb}" stroke="{color}" stroke-width="2.5" fill="none"/>'

    def dot(x, y, color, label="", above=True):
        s = f'<circle cx="{x}" cy="{y}" r="6" fill="#ffffff" stroke="{color}" stroke-width="2.5"/>'
        if label:
            s += (f'<text x="{x}" y="{y - 12 if above else y + 21}" text-anchor="middle" font-size="10.5" '
                  f'font-family="{FONT}" fill="#374151">{label}</text>')
        return s

    def gate(x, y, label):
        return (f'<polygon points="{x},{y - 9} {x + 9},{y} {x},{y + 9} {x - 9},{y}" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'
                f'<text x="{x}" y="{y - 14}" text-anchor="middle" font-size="10.5" font-family="{FONT}" fill="#15803d" '
                f'font-weight="600">{label}</text>')

    g, b, a, p = "#6b7280", "#2563eb", "#d97706", "#7c3aed"
    out += [line(x0, 30, x1, 30, g), line(x0 + 10, 30, x0 + 60, 80, b), line(x0 + 60, 80, 640, 80, b),
            line(640, 80, x1 - 10, 30, b),
            line(230, 80, 280, 130, a), line(280, 130, 370, 130, a), line(370, 130, 420, 80, a),
            line(250, 80, 300, 180, p), line(300, 180, 560, 180, p), line(560, 180, 610, 80, p),
            line(430, 80, 480, 180, b)]
    out += [dot(x0, 30, g), dot(x0 + 60, 80, b), dot(200, 80, b, "Checks committed"),
            dot(280, 130, a, "item", False), dot(325, 130, a, "item", False), dot(370, 130, a, "item", False),
            dot(300, 180, p, "item", False), dot(480, 180, p, "takes in 7.1", False), dot(560, 180, p, "item", False),
            gate(420, 80, "Judge passed"), gate(610, 80, "Judge passed"),
            dot(x1, 30, g, "one pull request")]
    out.append(f'<text x="0" y="222" font-size="10.5" font-family="{FONT}" fill="#4b5563">'
               f'A green diamond is a Task Branch merged by fast-forward after a Judge passed it. '
               f'The blue curve down to task-2 is that Task taking in the Plan Branch.</text>')
    d.raw("".join(out), [(0, 6), (x1 + 60, 228)])
    return d


# ---- principles (docs/principles.md) ----

def p_get_specific():
    d = Diagram("principle-get-specific", cw=170, ch=86, nw=146, nh=52, size=11.5)
    d.n("w", 0, 0, "you", "The user states a want: “the page should load faster”")
    d.n("q", 1, 0, "judge", "A vague word in it?")
    d.n("a", 2, 0, "step", "Name the word, ask with a guess: “faster than what? under 2 s?”")
    d.n("r", 3, 0, "judge", "The user’s answer")
    d.n("ok", 1, 1, "end", "Concrete: “under 2 s on a 4G phone”")
    d.n("g", 3, 1, "you", "“It’s fine”: kept as given, marked 🟡")
    d.e("w", "q").e("q", "a", "yes").e("a", "r")
    d.e("r", "q", "still vague: push again on the same statement", route="over", off=18)
    d.e("q", "ok", "no").e("r", "g", "“it’s fine”")
    return d


def p_get_sharp():
    d = Diagram("principle-get-sharp", cw=164, ch=90, nw=142, nh=66, size=11.5)
    d.n("w", 0, 0, "you", "Long, jumbled wording, maybe two wants in one")
    d.n("c", 1, 0, "step", "Cut what changes nothing, split two wants, name a contradiction")
    d.n("o", 2, 0, "step", "Offer 2–3 one-line rewordings, each a different reading")
    d.n("p", 3, 0, "you", "The user picks the one they meant")
    d.n("s", 4, 0, "end", "One sharp statement")
    d.n("n", 2, 1, "muted", "Never asks for more content: that is get-specific and get-measurable", w=200)
    d.e("w", "c").e("c", "o").e("o", "p").e("p", "s")
    d.e("o", "n", dash=True)
    return d


def p_get_measurable():
    d = Diagram("principle-get-measurable", cw=170, ch=86, nw=146, nh=52, size=11.5)
    d.n("w", 0, 0, "you", "The user states a want: “the docs should be clear”")
    d.n("q", 1, 0, "judge", "A way to check it?")
    d.n("a", 2, 0, "step", "Ask, offering a check: “a newcomer sets up in 10 min?”")
    d.n("r", 3, 0, "judge", "The user’s answer")
    d.n("ok", 1, 1, "file", "A check: a threshold, a count, a test, a yes or no")
    d.n("g", 3, 1, "you", "“No measurable way”: marked 🟡, judged by eye")
    d.e("w", "q").e("q", "a", "no").e("a", "r")
    d.e("r", "q", "a check offered or accepted", route="over", off=18)
    d.e("q", "ok", "yes").e("r", "g", "“none exists”")
    return d


def p_clarify_first():
    d = Diagram("principle-clarify-first", cw=176, ch=84, nw=154, nh=60, size=11.5)
    d.n("t", 0, 0.5, "you", "not sharp · too broad · lacks background · doesn’t understand · a guess", w=150, h=104)
    d.n("f", 1, 0, "step", "Ask the follow-up; split a broad question in the next round")
    d.n("e", 1, 1, "step", "Explain with a picture, then ask the same question again")
    d.n("s", 2, 1, "step", "Lost again: explain another way, offer an outside explanation")
    d.n("q", 2, 0, "judge", "Outside facts needed, or the pick a guess?")
    d.n("y", 3, 0, "step", "Say so; read 1–2 trusted pages; a bigger search only on yes")
    d.n("n", 3, 1, "end", "No research offer: answer from what you know")
    d.e("t", "f", route="hvh").e("t", "e", route="hvh").e("f", "q").e("e", "s")
    d.e("q", "y", "yes").e("q", "n", "no", route="hvh")
    return d


def p_prefer_visual_explanation():
    d = Diagram("principle-prefer-visual-explanation", cw=176, ch=62, nw=156, nh=46, size=11.5)
    d.n("s", 0, 1.5, "step", "About to explain, compare or propose")
    d.n("q", 1, 1.5, "judge", "Can it be drawn? Yes: pick the lightest form")
    for i, t in enumerate(["Options → a table", "A flow or structure → ASCII or a diagram",
                           "A change → a before and after", "Layout, color, motion → an HTML mockup"]):
        d.n(f"k{i}", 2, i, "step", t)
        d.e("q", f"k{i}", route="hvh")
    d.n("e", 3, 1.5, "end", "The visual, plus text on what to notice")
    for i in range(4):
        d.e(f"k{i}", "e", route="hvh")
    d.n("x", 1, 3.2, "muted", "Text only: a yes or no, a single fact")
    d.e("s", "q").e("q", "x", "no")
    return d


def p_demonstrate_understanding():
    d = Diagram("principle-demonstrate-understanding", cw=164, ch=100, nw=124, nh=64, size=11.5)
    d.n("r", 0, 0, "you", "The request is defined")
    d.n("m", 1, 0, "step", "Demo menu: only good ideas")
    d.n("b", 2, 0, "step", "Build it: a mockup, a transcript, a sample")
    d.n("f", 3, 0, "judge", "The user looks at it")
    d.n("a", 4, 0, "judge", "Another, or enough?")
    d.n("e", 5, 0, "end", "Building starts from a result the user has seen")
    d.e("r", "m").e("m", "b").e("b", "f").e("f", "a", "“yes, that”")
    d.e("f", "b", "“no, not that”: fix the definition and the demo", route="under", off=18)
    d.e("a", "m", "another", route="over", off=18).e("a", "e", "enough")
    return d


def p_exhaust_the_design_space():
    d = Diagram("principle-exhaust-the-design-space", cw=170, ch=66, nw=146, nh=50, size=11.5)
    d.n("d", 0, 1, "you", "A new decision with no precedent")
    for i, t in enumerate(["Candidate A, built as a prototype", "Candidate B, built as a prototype",
                           "Candidate C, built as a prototype"]):
        d.n(f"c{i}", 1, i, "step", t)
        d.e("d", f"c{i}", route="hvh")
    d.n("j", 2, 1, "judge", "Compare side by side")
    for i in range(3):
        d.e(f"c{i}", "j", route="hvh")
    d.n("e", 3, 1, "end", "Commit to one, keep the best parts of the others")
    d.e("j", "e")
    return d


def p_experience_first():
    d = Diagram("principle-experience-first", cw=184, ch=70, nw=160, nh=52, size=11.5)
    d.n("q", 0, 0.5, "judge", "The user’s experience against what is easier to build")
    d.n("x", 1, 0, "muted", "Not this: easier to build, rougher to use, ten rough features")
    d.n("e", 1, 1, "end", "Choose this: better to use, three polished features")
    d.n("u", 2, 1, "you", "Explain the impact from the user’s side")
    d.n("w", 3, 1, "muted", "The user: whoever consumes the work, also a colleague or the next maintainer", w=210, h=60)
    d.e("q", "x", route="hvh", dash=True).e("q", "e", route="hvh")
    d.e("e", "u").e("u", "w", dash=True)
    return d


def p_prefer_visual_verification():
    d = Diagram("principle-prefer-visual-verification", cw=164, ch=84, nw=142, nh=52, size=11.5)
    d.n("s", 0, 0, "step", "User-facing behavior to verify")
    d.n("q", 1, 0, "judge", "Can the real surface be driven?")
    d.n("d", 2, 0, "step", "Drive it like a user: click, type, run")
    d.n("c", 3, 0, "file", "Capture what the user sees: screenshot, recording, transcript")
    d.n("e", 4, 0, "end", "Evidence anyone can review without re-running")
    d.n("n", 1, 1, "muted", "An internal Check, the weaker proof")
    d.n("r", 2, 1, "file", "The reason written in the Coverage Map")
    d.e("s", "q").e("q", "d", "yes").e("d", "c").e("c", "e")
    d.e("q", "n", "no").e("n", "r")
    return d


def p_test_behavior_not_implementation():
    d = Diagram("principle-test-behavior-not-implementation", cw=176, ch=88, nw=152, nh=56, size=11.5)
    d.n("t", 0, 0, "file", "A test")
    d.n("q1", 1, 0, "judge", "Imagine the behavior breaks: does the test fail?")
    d.n("q2", 2, 0, "judge", "Imagine only the internals change: does it still pass?")
    d.n("k", 3, 0, "end", "Keep the test")
    d.n("s1", 1, 1, "stop", "It proves nothing: rewrite or delete it")
    d.n("s2", 2, 1, "stop", "It is pinned to the code: rewrite or delete it")
    d.e("t", "q1").e("q1", "q2", "yes").e("q2", "k", "yes")
    d.e("q1", "s1", "no").e("q2", "s2", "no")
    return d


def p_decompose_tasks():
    d = Diagram("principle-decompose-tasks", cw=184, ch=68, nw=160, nh=50, size=11.5)
    d.n("w", 0, 1, "you", "Work too large to verify in one pass")
    d.n("a", 1, 0, "step", "Piece A: its own done, files and Check")
    d.n("b", 1, 1, "step", "Piece B: its own done, files and Check")
    d.n("c", 1, 2, "step", "Piece C: uses what B makes")
    for k in "abc":
        d.e("w", k, route="hvh")
    d.n("p", 2, 0.5, "end", "A and B share nothing: parallel-safe")
    d.n("s", 2, 2, "step", "C waits for B: sequential")
    d.e("a", "p", route="hvh").e("b", "p", route="hvh").e("c", "s")
    d.e("b", "c", "needs B’s output", dash=True)
    return d

def p_work_like_a_professional():
    d = Diagram("principle-work-like-a-professional", cw=184, ch=78, nw=160, nh=58, size=11.5)
    d.n("r", 0, 0.5, "you", "“A command that deletes old sketch files”")
    d.n("x1", 1, 0, "stop", "Without it: deletes old sketches in any folder it is pointed at")
    d.n("x2", 2, 0, "stop", "Or: also builds a 30-day undo bin nobody asked for")
    d.n("g1", 1, 1, "step", "With it: refuses any folder outside plan/, and says why")
    d.n("g2", 2, 1, "end", "Report: “Ideas, not built: a 30-day undo bin”")
    d.e("r", "x1", route="hvh", dash=True).e("x1", "x2", dash=True)
    d.e("r", "g1", route="hvh").e("g1", "g2")
    return d


def p_shaping_or_settled_work():
    d = Diagram("principle-shaping-or-settled-work", cw=230, ch=96, nw=172, nh=72, size=11.5)
    d.n("q", 0, 0.5, "judge", "More than one sensible way to arrange it, and other parts will depend on it?")
    d.n("s", 1, 0, "step", "Shaping Work: making something new, designing or organizing")
    d.n("t", 1, 1, "step", "Settled Work: a bug fix, or building a design already worked out")
    d.n("g", 2, 0, "end", "Good organization leads: the tidiest way first, recommended; you choose")
    d.n("l", 2, 1, "end", "Less is more: the smallest change that solves it; other mess reported")
    d.e("q", "s", "yes", route="hvh").e("q", "t", "no", route="hvh")
    d.e("s", "g").e("t", "l")
    return d


def p_ask_only_real_choices():
    d = Diagram("principle-ask-only-real-choices", cw=184, ch=78, nw=160, nh=58, size=11.5)
    d.n("c", 0, 0.5, "judge", "A choice comes up: would the user notice it?")
    d.n("u", 1, 0, "you", "Yes: ask, with 2 to 4 good options, one recommended")
    d.n("a", 1, 1, "step", "No: the agent decides it")
    d.n("r", 2, 0.5, "end", "Read-back: “I decided these”, ⚠ hard to undo first")
    d.n("x", 1, 2, "stop", "Never: 7 near-copy options, or asking about a field name")
    d.e("c", "u", route="hvh").e("c", "a", route="hvh")
    d.e("u", "r", route="hvh").e("a", "r", route="hvh")
    d.e("c", "x", route="hvh", dash=True)
    return d


PRINCIPLES = (p_get_specific, p_get_sharp, p_get_measurable, p_clarify_first, p_prefer_visual_explanation,
              p_demonstrate_understanding, p_exhaust_the_design_space, p_experience_first,
              p_prefer_visual_verification, p_test_behavior_not_implementation, p_decompose_tasks,
              p_shaping_or_settled_work, p_ask_only_real_choices,
              p_work_like_a_professional)


if __name__ == "__main__":
    for make in (overview, agents, journey, plan_steps, plan_status, run, asks_when, answers, task_pr,
                 requirement, entry_status, pick, calls, idea, task_life, verdict, branches) + PRINCIPLES:
        print(*make().render())
