"""Read a docs diagram (an SVG drawn by docs/images/build.py) back into what a reader sees: its nodes
(kind, text, box) and its arrows (from node, to node, label, two-way or not).

Only the drawn SVG is read, never build.py itself, so a Check built on this proves the picture, not the code
that drew it. The node kind is read from the fill colour, which is the visual cue the legend explains.
"""
import re
import xml.etree.ElementTree as ET

NS = "{http://www.w3.org/2000/svg}"
FILLS = {
    "#fef3c7": "you", "#dbeafe": "step", "#ede9fe": "judge", "#dcfce7": "file", "#fee2e2": "stop",
    "#bbf7d0": "end", "#1f2937": "cmd", "#f3f4f6": "muted",
}


class Node:
    def __init__(self, kind, box):
        self.kind, self.box, self.lines = kind, box, []

    @property
    def text(self):
        return " ".join(self.lines)

    def __repr__(self):
        return "Node(%s, %r)" % (self.kind, self.text)


class Edge:
    def __init__(self, points, both):
        self.points, self.both, self.labels = points, both, []
        self.source = self.target = None

    @property
    def label(self):
        return " ".join(self.labels)

    def __repr__(self):
        return "Edge(%r -> %r, label=%r, both=%s)" % (
            self.source.text if self.source else None, self.target.text if self.target else None, self.label, self.both)


def _box(el):
    tag = el.tag.replace(NS, "")
    if tag == "rect":
        x, y = float(el.get("x")), float(el.get("y"))
        return (x, y, x + float(el.get("width")), y + float(el.get("height")))
    if tag == "polygon":
        pts = [tuple(map(float, p.split(","))) for p in el.get("points").split()]
    else:
        pts = [tuple(map(float, p)) for p in re.findall(r"(-?[\d.]+),(-?[\d.]+)", el.get("d"))]
        pts += [(float(a), float(b)) for a, b in re.findall(r"[ML]\s*(-?[\d.]+)[ ,](-?[\d.]+)", el.get("d"))]
        xs = [float(v) for v in re.findall(r"[H]\s*(-?[\d.]+)", el.get("d"))]
        ys = [float(v) for v in re.findall(r"[V]\s*(-?[\d.]+)", el.get("d"))]
        if xs:
            pts += [(x, pts[0][1]) for x in xs]
        if ys:
            pts += [(pts[0][0], y) for y in ys]
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


def _points(d):
    return [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+),(-?[\d.]+)", d)]


def _touches(point, box, tol=2.0):
    x, y = point
    x1, y1, x2, y2 = box
    inside_x = x1 - tol <= x <= x2 + tol
    inside_y = y1 - tol <= y <= y2 + tol
    on_edge = (abs(x - x1) <= tol or abs(x - x2) <= tol or abs(y - y1) <= tol or abs(y - y2) <= tol)
    return inside_x and inside_y and on_edge


def parse(svg_text):
    """(nodes, edges) of a build.py diagram."""
    root = ET.fromstring(svg_text)
    nodes, edges = [], []
    current = None
    for el in root:
        tag = el.tag.replace(NS, "")
        fill = (el.get("fill") or "").lower()
        if tag in ("rect", "polygon", "path") and fill in FILLS:
            current = Node(FILLS[fill], _box(el))
            nodes.append(current)
        elif tag == "path" and fill == "none" and el.get("marker-end"):
            current = Edge(_points(el.get("d")), bool(el.get("marker-start")))
            edges.append(current)
        elif tag == "text" and current is not None:
            text = "".join(el.itertext())
            if isinstance(current, Edge) and el.get("stroke") == "#ffffff":
                current.labels.append(text)
            elif isinstance(current, Node) and not el.get("stroke"):
                current.lines.append(text)
        elif tag == "path" and fill == "none":
            continue                       # the folded corner of a file node
        else:
            current = None
    for edge in edges:
        first, last = edge.points[0], edge.points[-1]
        edge.source = next((n for n in nodes if _touches(first, n.box)), None)
        edge.target = next((n for n in nodes if _touches(last, n.box)), None)
    return nodes, edges


def norm(text):
    return re.sub(r"\s+", " ", text.replace("\n", " ")).strip()


def find(nodes, text):
    """The nodes whose shown text equals text (line breaks count as spaces)."""
    return [n for n in nodes if norm(n.text) == norm(text)]


def edge_set(edges):
    """{(from text, to text, label, two-way)} for every arrow, for comparing two versions of a diagram."""
    return {(norm(e.source.text) if e.source else None, norm(e.target.text) if e.target else None,
             norm(e.label), e.both) for e in edges}


def node_set(nodes):
    return {(n.kind, norm(n.text)) for n in nodes}
