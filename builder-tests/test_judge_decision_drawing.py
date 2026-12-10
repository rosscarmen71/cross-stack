"""The drawing of a Judge's verdict shows `cheat` and `fails at its job`, each leading to the fix."""
import os
import re

SVG = os.path.join(os.path.dirname(__file__), "..", "docs", "images", "judge-decision.svg")


def read():
    with open(SVG) as handle:
        return handle.read()


def texts(svg, centred=False):
    found = re.findall(r'<text x="([\d.]+)" y="([\d.]+)"([^>]*)>([^<]*)</text>', svg)
    return [(float(x), float(y), t) for x, y, attrs, t in found if not centred or 'text-anchor="middle"' in attrs]


def shapes(svg):
    """Bounding boxes of every box, hexagon and file shape."""
    boxes = []
    for x, y, w, h in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg):
        x, y, w, h = map(float, (x, y, w, h))
        if w > 20:  # not a legend swatch
            boxes.append((x, y, x + w, y + h))
    for pts in re.findall(r'<polygon points="([^"]+)"', svg):
        xy = [tuple(map(float, p.split(","))) for p in pts.split()]
        boxes.append((min(p[0] for p in xy), min(p[1] for p in xy), max(p[0] for p in xy), max(p[1] for p in xy)))
    for d in re.findall(r'<path d="(M[^"]+Z)"', svg):
        x = y = 0.0
        xs, ys = [], []
        for op, a, b in re.findall(r"([MLHV])([\d.]+)(?:,([\d.]+))?", d):
            if op in "ML":
                x, y = float(a), float(b)
            elif op == "H":
                x = float(a)
            else:
                y = float(a)
            xs.append(x)
            ys.append(y)
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return boxes


def arrows(svg):
    out = []
    for d, rest in re.findall(r'<path d="([^"]+)"([^>]*marker-end[^>]*)/>', svg):
        pts = [tuple(map(float, p.split(","))) for p in re.findall(r"[\d.]+,[\d.]+", d)]
        out.append((pts[-1], pts[-2]))
        if "marker-start" in rest:
            out.append((pts[0], pts[1]))
    return out


def on_edge(pt, box, tol=1.5):
    x, y = pt
    x1, y1, x2, y2 = box
    inside = x1 - tol <= x <= x2 + tol and y1 - tol <= y <= y2 + tol
    near = min(abs(x - x1), abs(x - x2), abs(y - y1), abs(y - y2)) <= tol
    return inside and near


def box_of(svg, word):
    """The box whose label holds `word`."""
    for x, y, t in texts(svg):
        if t == word:
            for b in shapes(svg):
                if b[0] <= x <= b[2] and b[1] <= y <= b[3]:
                    return b
    raise AssertionError(f"no box labelled {word!r}")


def test_both_new_kinds_are_drawn_and_lead_to_the_fix():
    svg = read()
    fix = box_of(svg, "Fix from the")
    for word in ("cheat", "fails at its job"):
        kind = box_of(svg, word)
        paths = [[tuple(map(float, p.split(","))) for p in re.findall(r"[\d.]+,[\d.]+", d)]
                 for d in re.findall(r'<path d="(M[^"]+)"[^>]*marker-end', svg)]
        assert any(on_edge(p[0], kind) and on_edge(p[-1], fix) for p in paths), \
            f"no arrow from {word!r} to the fix"


def test_guard_every_arrow_ends_on_a_box():
    svg = read()
    boxes = shapes(svg)
    for end, _ in arrows(svg):
        assert any(on_edge(end, b) for b in boxes), f"arrow ends at {end}, on no box"


def test_guard_no_two_labels_overlap():
    svg = read()
    spans = []
    for x, y, t in texts(svg, centred=True):
        if not t:
            continue
        w = len(t) * 5.6
        spans.append((x - w / 2, y - 10, x + w / 2, y + 2, t))
    for i, a in enumerate(spans):
        for b in spans[i + 1:]:
            overlap = a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
            assert not overlap, f"{a[4]!r} overlaps {b[4]!r}"
