"""Read, fill and drive a Decision Tree demo page (plan 3).

A tree demo is one HTML file whose only agent-editable part is
`<script type="application/json" id="tree-data">`. This module:

* splits a page into its data block and everything else (`data_block`, `without_data_block`);
* fills a page with another page's data (`fill`), the way the playbook tells an agent to;
* computes, independently of the page's own JavaScript, every path of a tree, the nodes a walk passes or ticks,
  what each ticked node returns and the outcome in words (`Tree`);
* drives the page in headless Chrome only through what a user sees (`TreePage`): node labels in the SVG,
  the answer buttons and "Start over" in the "Walk a case" card, the "Outcome:" line, the counter line
  ("... root-to-leaf paths ..."), and the behaviors listed under "Behaviors in the attached spec".
"""
import json
import os
import re

from test.helpers.cdp import Browser

DATA_BLOCK = re.compile(
    r'(?P<comment>(?:<!--(?:(?!-->).)*-->\s*)?)'
    r'(?P<open><script\b[^>]*\bid=["\']tree-data["\'][^>]*>)(?P<body>.*?)(?P<close></script>)', re.S)
PLACEHOLDER = "<!-- tree-data block -->"
DOCS_PALETTE = "docs/images/build.py"


def data_block(html):
    """(the comment directly above the block or '', the JSON text inside the block), or None without a block."""
    m = DATA_BLOCK.search(html or "")
    if not m:
        return None
    return m.group("comment"), m.group("body")


def data(html):
    found = data_block(html)
    return json.loads(found[1]) if found else None


def without_data_block(html):
    """The page with its data block, and the comment directly above it, replaced by one placeholder line."""
    return DATA_BLOCK.sub(lambda m: PLACEHOLDER, html, count=1)


def fill(template_html, data_html):
    """The template with its data block body replaced by the body of data_html's block (the comment stays)."""
    body = data_block(data_html)[1]
    m = DATA_BLOCK.search(template_html)
    return template_html[:m.start("body")] + body + template_html[m.end("body"):]


def plain(text):
    """Behavior text with markup normalised, so a data-block behavior (`<b>Given</b>`) and a spec line
    (`**Given**`) compare word for word."""
    text = re.sub(r"</?(b|strong)>", "**", text)
    text = re.sub(r"</?code>", "`", text)
    text = text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
    text = re.sub(r"^\s*[-*]\s+", "", text.strip())
    return re.sub(r"\s+", " ", text).strip()


def spec_behaviors(spec_text):
    """The bullet lines of a spec's `## Behaviors` section, normalised with plain()."""
    m = re.search(r"^## Behaviors\s*$(.*?)(?=^## |\Z)", spec_text, re.M | re.S)
    if not m:
        return None
    return [plain(l) for l in m.group(1).splitlines() if re.match(r"^\s*[-*]\s+", l)]


def label(node):
    return node["label"].replace("|", " ")


class Tree:
    """An independent model of a tree's semantics, from the spec, not from the page's code:
    a question follows the chosen answer; an action passes to its only child; a sequence stops at its first
    failing child; a fallback stops at its first succeeding child; a parallel ticks all of its children and
    succeeds only if all succeed; a repeat ticks its child (one tick per walk); a condition returns what the
    user picked; an action succeeds."""

    def __init__(self, d):
        self.d = d
        self.style = d["style"]
        self.root = d["tree"]
        self.by_id = {}
        stack = [self.root]
        while stack:
            n = stack.pop()
            self.by_id[n["id"]] = n
            stack.extend(n.get("children", []))

    def nodes(self):
        return list(self.by_id.values())

    def walk(self, answers):
        """dict(nodes=[ids passed or ticked], status={id: 'S'|'F'}, pending=node or None, outcome=text or None)."""
        if self.style == "decision":
            n, nodes = self.root, [self.root["id"]]
            while True:
                if n["type"] == "outcome":
                    return dict(nodes=nodes, status={}, pending=None, outcome=label(n))
                if n["type"] == "question":
                    if n["id"] not in answers:
                        return dict(nodes=nodes, status={}, pending=n, outcome=None)
                    n = [c for c in n["children"] if c.get("answer") == answers[n["id"]]][0]
                else:
                    n = n["children"][0]
                nodes.append(n["id"])
        nodes, status, last = [], {}, [None]

        class Pending(Exception):
            pass

        def tick(n):
            nodes.append(n["id"])
            t = n["type"]
            if t == "condition":
                if n["id"] not in answers:
                    raise Pending(n)
                r = "S" if answers[n["id"]] == "yes" else "F"
            elif t == "action":
                last[0], r = n, "S"
            elif t == "sequence":
                r = "S"
                for c in n["children"]:
                    if tick(c) == "F":
                        r = "F"
                        break
            elif t == "fallback":
                r = "F"
                for c in n["children"]:
                    if tick(c) == "S":
                        r = "S"
                        break
            elif t == "parallel":
                results = [tick(c) for c in n["children"]]
                r = "S" if all(x == "S" for x in results) else "F"
            elif t == "repeat":
                r = tick(n["children"][0])
            else:
                raise ValueError("unknown node type %r" % t)
            status[n["id"]] = r
            return r

        try:
            r = tick(self.root)
        except Pending as p:
            return dict(nodes=nodes, status=status, pending=p.args[0], outcome=None)
        if r == "F":
            outcome = self.d.get("onFailure") or "The tree returns failure."
        else:
            outcome = (label(last[0]) if last[0] else "Success") + (
                ", then ↺ repeat with the next tick." if self.root["type"] == "repeat" else ".")
        return dict(nodes=nodes, status=status, pending=None, outcome=outcome)

    def options(self, node):
        return [c["answer"] for c in node["children"]] if node["type"] == "question" else ["yes", "no"]

    def paths(self):
        """Every real path: each answer set the walk can complete with."""
        done, stack = [], [{}]
        while stack:
            a = stack.pop()
            w = self.walk(a)
            if w["pending"] is None:
                done.append(a)
                continue
            for o in reversed(self.options(w["pending"])):
                stack.append(dict(a, **{w["pending"]["id"]: o}))
        return done


def docs_palette(text):
    """{role: (fill, stroke)} from docs/images/build.py's colour table."""
    return {k: (f.lower(), s.lower()) for k, f, s in
            re.findall(r'"(\w+)":\s*\("(#[0-9a-fA-F]{6})",\s*"(#[0-9a-fA-F]{6})"\)', text)}


def rgb(hex_colour):
    h = hex_colour.lstrip("#")
    return "rgb(%d, %d, %d)" % tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


PROBE = r"""
(() => {
  const svg = document.querySelector('svg');
  if (!svg) return { error: 'no svg on the page' };
  const scale = svg.getScreenCTM() ? svg.getScreenCTM().a : 1;
  const groups = [...svg.querySelectorAll('g')].filter(g => g.querySelector('rect'));
  const nodes = groups.map(g => {
    const r = g.querySelector('rect'), cs = getComputedStyle(r);
    const texts = [...g.querySelectorAll('text')];
    const badge = texts.filter(t => /^[✓✗]$/.test(t.textContent.trim())).map(t => t.textContent.trim());
    const lines = texts.filter(t => !/^[✓✗]$/.test(t.textContent.trim())).map(t => t.textContent);
    return { label: lines.join('|'), stroke: cs.stroke, fill: cs.fill,
             strokeWidth: parseFloat(cs.strokeWidth), dash: cs.strokeDasharray,
             rx: parseFloat(r.getAttribute('rx') || 0), height: parseFloat(r.getAttribute('height') || 0),
             badge: badge[0] || null };
  });
  const fonts = [...svg.querySelectorAll('text')].map(t => parseFloat(getComputedStyle(t).fontSize) * scale);
  const card = h => { const e = [...document.querySelectorAll('h1,h2,h3')].find(x => x.textContent.trim().startsWith(h)); return e ? e.parentElement : null; };
  const walk = card('Walk a case'), beh = card('Behaviors');
  let counter = null, counterColour = null;
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (tw.nextNode()) { if (/root-to-leaf paths/.test(tw.currentNode.textContent)) {
    const e = tw.currentNode.parentElement; counter = e.textContent.trim(); counterColour = getComputedStyle(e).color; break; } }
  const items = beh ? [...beh.querySelectorAll('li')] : [];
  const wrap = svg.parentElement, doc = document.documentElement;
  return {
    nodes, minFont: fonts.length ? Math.min(...fonts) : null,
    walkText: walk ? walk.innerText : null,
    answerButtons: walk ? [...walk.querySelectorAll('button')].map(b => b.textContent.trim()).filter(t => t !== 'Start over') : [],
    counter, counterColour,
    behaviors: items.map(li => ({ text: li.innerText, background: getComputedStyle(li).backgroundColor, border: getComputedStyle(li).borderColor })),
    treeScrolls: wrap.scrollWidth > wrap.clientWidth + 1, pageScrolls: doc.scrollWidth > doc.clientWidth + 1,
    svgCount: document.querySelectorAll('svg').length,
    dataBlocks: document.querySelectorAll('script[type="application/json"]').length,
    errors: window.__pageErrors || [],
    external: performance.getEntriesByType('resource').map(e => e.name).filter(n => /^(https?|wss?):/i.test(n)),
  };
})()
"""

ERRORS = r"""
window.__pageErrors = [];
addEventListener('error', e => window.__pageErrors.push('error: ' + (e.message || (e.target && (e.target.src || e.target.href)) || e)), true);
addEventListener('unhandledrejection', e => window.__pageErrors.push('unhandled rejection: ' + e.reason));
(function () { const ce = console.error; console.error = function () { window.__pageErrors.push('console.error: ' + [].join.call(arguments, ' ')); return ce.apply(console, arguments); }; })();
"""


class TreePage:
    """A tree demo opened from disk in headless Chrome at 1280px wide."""

    def __init__(self, file_path, width=1280, height=900):
        self.file_path = os.path.abspath(file_path)
        self.width, self.height = width, height
        self.browser = None

    def __enter__(self):
        self.browser = Browser(self.width, self.height).__enter__()
        self.browser.call("Page.addScriptToEvaluateOnNewDocument", source=ERRORS)
        self.browser.goto("file://" + self.file_path, settle=0.6)
        return self

    def __exit__(self, *exc):
        self.browser.__exit__(*exc)

    def probe(self):
        return self.browser.eval(PROBE)

    def _click(self, js_find, what):
        ok = self.browser.eval("(() => { const e = (%s); if (!e) return false; e.click(); return true; })()" % js_find)
        if not ok:
            raise AssertionError("cannot click %s: not on the page" % what)
        self.browser.eval("new Promise(r => setTimeout(r, 60))")

    def answer(self, text):
        """Click the answer button in the "Walk a case" card whose visible text is `text` (or `text (…)`)."""
        js = ("[...[...document.querySelectorAll('h1,h2,h3')].find(x => x.textContent.trim().startsWith('Walk a case'))"
              ".parentElement.querySelectorAll('button')].find(b => { const t = b.textContent.trim(); "
              "return t === %s || t.startsWith(%s + ' ('); })") % (json.dumps(text), json.dumps(text))
        self._click(js, "answer %r" % text)

    def start_over(self):
        self._click("[...document.querySelectorAll('button')].find(b => b.textContent.trim() === 'Start over')",
                    "Start over")

    def click_behavior(self, i):
        js = ("[...document.querySelectorAll('h1,h2,h3')].find(x => x.textContent.trim().startsWith('Behaviors'))"
              ".parentElement.querySelectorAll('li')[%d]" % i)
        self._click(js, "behavior %d" % (i + 1))

    def screenshot(self, filename):
        return self.browser.screenshot(filename, full_page=True)


def outcome_of(probe):
    m = re.search(r"Outcome:\s*(.+)", (probe or {}).get("walkText") or "")
    return m.group(1).strip() if m else None


def highlighted(probe):
    """Labels of nodes drawn highlighted: a thicker outline than the plainest node, not the red dashed
    'waiting for an answer' outline."""
    nodes = probe["nodes"]
    if not nodes:
        return []
    thin = min(n["strokeWidth"] for n in nodes)
    return [n["label"] for n in nodes if n["strokeWidth"] > thin + 0.5 and (n["dash"] in ("none", "", None))]


def selected_behaviors(probe, fresh):
    """Indexes of the behaviors drawn differently from how the same item looked in `fresh`, a probe taken on the
    freshly loaded page before any walk or click (the item the user picked or walked to); [] when none is."""
    look = lambda b: (b["background"], b["border"])
    before = [look(b) for b in fresh["behaviors"]]
    return [i for i, b in enumerate(probe["behaviors"]) if i >= len(before) or look(b) != before[i]]


def badges(probe):
    """Sorted (label, badge) pairs of every node that shows a ✓ or ✗."""
    return sorted((n["label"], n["badge"]) for n in probe["nodes"] if n["badge"])


def static_external_refs(html):
    """src=/href= values and CSS url()/@import that point outside the file."""
    refs = re.findall(r"""\b(?:src|href)\s*=\s*["']?\s*((?:https?:)?//[^"'\s>]+)""", html, re.I)
    refs += re.findall(r"""url\(\s*["']?((?:https?:)?//[^"')]+)""", html, re.I)
    refs += re.findall(r"""@import\s+["']?((?:https?:)?//[^"';]+)""", html, re.I)
    refs += re.findall(r"""\bimport\s*(?:[\w{}*\s,]+from\s*)?["']((?:https?:)?//[^"']+)""", html)
    return refs
