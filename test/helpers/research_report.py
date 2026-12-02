"""Reads a /cross-research report (the Markdown the Research Agent returns) back into parts, type sections,
Findings and sources, so Checks can assert the report rules of plan/plan-5/demos/01-sample-reports.spec.md.

The shapes it expects come from that spec's Rules and from the report in
plan/plan-5/task-1-demos/01-narrow-vs-broad.html:

    ## Part 1 (broad): <title>            <- a part ("## " heading); no part heading means one part
    **TL;DR** <2-3 sentences>
    ### principles                         <- a type section ("### <type>" or "### <type> (closest fit)")
    **F1** · high: <claim>
      _Why high: <reason>_
      - [<title>](<url>) · primary · 2026-04
      - from brief: <the pasted fact>
    **Map of the field**  /  **What this means for your decision**   <- the part ending
    Link Checker dropped 1 finding(s): <reasons>
    ## Assumptions                         <- last, for an agent caller
"""
import re
from urllib.parse import urlparse

TYPES = ["principles", "best-practices", "standards", "examples", "options", "explanation", "answer", "prototypes"]
CONFIDENCE = ("high", "medium", "low")
KINDS = ("primary", "practitioner", "forum")
NOTICES = {
    "no-source": ("No reliable source found", r"no\s+reliable\s+sources?\s+(was\s+)?found"),
    "conflict": ("⚖ Sources disagree", r"sources\s+disagree"),
    "missing-facts": ("⚠ The brief lacked the facts needed", r"brief\s+lacked\s+the\s+facts"),
}
ENDINGS = {"narrow": r"what this means for your decision", "broad": r"map of the field"}

FINDING = re.compile(r"^\*\*F(\d+)\*\* · (high|medium|low): (\S.*)$")
LOOSE_FINDING = re.compile(r"^\s*(?:[-*]\s*)?[*_]*F\d+\b[*_]*\s*[·:\-–(|]")
WHY = re.compile(r"^\s+_Why (high|medium|low): (\S.*)_\s*$")
SOURCE = re.compile(r"^\s+- \[(?P<title>[^\]]+)\]\((?P<url>https?://[^)\s]+)\) · (?P<kind>primary|practitioner|forum)"
                    r" · (?P<date>\d{4}(?:-\d{2})?)(?P<stale> ⚠ stale)?(?: ·? ?✓ opened)?\s*$")
BRIEF_SOURCE = re.compile(r"^\s+- `?from brief`?\s*[:·]\s*(?P<fact>\S.*)$")
ANY_SOURCE_LINE = re.compile(r"^\s+- ")
LINK_CHECKER = re.compile(r"^[_*]*Link Checker dropped (\d+) (?:finding\(s\)|findings?): (\S.*?)[_*]*\s*$")
HANDOFF = re.compile(r"Part (\d+)·F(\d+)")
LOCAL_ID = re.compile(r"(?<![\w·])F(\d+)\b(?![ -]?(?:score|measure))")


def words(text):
    """Words of Markdown text as a reader counts them: link targets and table rows are not counted."""
    kept = [l for l in text.splitlines() if not re.match(r"^\s*\|", l)]
    plain = re.sub(r"\]\([^)]*\)", "]", "\n".join(kept))
    plain = re.sub(r"[#*_`>|\[\]]", " ", plain)
    return [w for w in plain.split() if re.search(r"\w", w)]


def sentences(text):
    """Sentences of a short paragraph (split after . ! ? followed by space and a capital, digit or quote)."""
    t = re.sub(r"\s+", " ", re.sub(r"[*_`]", "", text)).strip()
    for abbr in ("e.g.", "i.e.", "vs.", "etc.", "approx."):
        t = t.replace(abbr, abbr.replace(".", ""))
    parts = [p for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“'(\[])", t) if p.strip()]
    return parts


def domain(url):
    """The site a URL belongs to (two pages from the same site count as one source)."""
    host = (urlparse(url).hostname or "").lower()
    host = re.sub(r"^www\.", "", host)
    labels = host.split(".")
    if len(labels) >= 3 and labels[-2] in ("co", "com", "ac", "org", "gov", "net") and len(labels[-1]) == 2:
        return ".".join(labels[-3:])
    # github.io / readthedocs.io style hosts: one owner per subdomain.
    if len(labels) >= 3 and ".".join(labels[-2:]) in ("github.io", "readthedocs.io", "gitlab.io", "substack.com",
                                                     "medium.com", "blogspot.com", "netlify.app", "vercel.app"):
        return ".".join(labels[-3:])
    if host in ("github.com", "gitlab.com"):
        path = [p for p in urlparse(url).path.split("/") if p]
        return host + "/" + (path[0].lower() if path else "")
    return ".".join(labels[-2:])


class Source(object):
    def __init__(self, line, url=None, kind=None, date=None, stale=False, fact=None):
        self.line, self.url, self.kind, self.date, self.stale, self.fact = line, url, kind, date, stale, fact

    @property
    def from_brief(self):
        return self.fact is not None

    def key(self):
        """What makes a source distinct: its site (two pages from the same site count as one source), or the
        pasted fact for a `from brief` citation."""
        return ("brief", self.fact.strip().lower()) if self.from_brief else ("site", domain(self.url))

    def months_before(self, run_year, run_month):
        """(least, most) months between the source date and the run date; YYYY dates give a range."""
        y = int(self.date[:4])
        if len(self.date) == 7:
            m = int(self.date[5:7])
            d = run_year * 12 + run_month - (y * 12 + m)
            return d, d
        return run_year * 12 + run_month - (y * 12 + 12), run_year * 12 + run_month - (y * 12 + 1)


class Finding(object):
    def __init__(self, number, confidence, claim, line_no):
        self.number, self.confidence, self.claim, self.line_no = number, confidence, claim, line_no
        self.why = None
        self.why_confidence = None
        self.sources = []
        self.bad_lines = []

    def domains(self):
        return set(("brief:" + s.fact.lower()) if s.from_brief else domain(s.url) for s in self.sources)


class Section(object):
    def __init__(self, heading):
        self.heading = heading.strip()
        m = re.match(r"^(.*?)\s*(\(closest fit\))?\s*$", self.heading)
        self.type = m.group(1).strip().lower()
        self.closest_fit = bool(m.group(2))
        self.lines = []
        self.findings = []

    @property
    def text(self):
        return "\n".join(self.lines)

    def body_lines(self):
        return [l for l in self.lines if l.strip()]

    def table_rows(self):
        """Body rows of the first Markdown table in the section (header and separator removed)."""
        rows, seen_table = [], False
        for l in self.lines:
            if re.match(r"^\s*\|", l):
                seen_table = True
                rows.append(l)
            elif seen_table:
                break
        body = [r for r in rows[1:] if not re.match(r"^\s*\|[\s:|-]+\|\s*$", r)]
        return body


class Part(object):
    def __init__(self, heading):
        self.heading = heading
        self.lines = []
        self.tldr = None
        self.sections = []
        self.ending_title = None
        self.ending_lines = []
        self.link_checker_line = None
        self.trailing = []
        self.after_ending = []

    @property
    def text(self):
        return "\n".join(self.lines)

    def findings(self):
        return [f for s in self.sections for f in s.findings]

    def finding(self, number):
        return next((f for f in self.findings() if f.number == number), None)


class Report(object):
    def __init__(self, text):
        self.text = text
        self.preamble = []
        self.parts = []
        self.assumptions = None
        self.after_assumptions = []
        self._parse()

    def _parse(self):
        lines = self.text.splitlines()
        has_part_headings = any(re.match(r"^## (?!#)", l) and not re.match(r"^## +Assumptions\b", l, re.I)
                                for l in lines)
        current = None if has_part_headings else Part("(single part)")
        if current:
            self.parts.append(current)
        for l in lines:
            if re.match(r"^(#{2,3} +|\*\*)Assumptions\b", l, re.I):
                self.assumptions = []
                current = None
                continue
            if self.assumptions is not None:
                if re.match(r"^#{1,2} ", l):
                    self.after_assumptions.append(l)
                self.assumptions.append(l)
                continue
            if re.match(r"^## (?!#)", l):
                current = Part(l[3:].strip())
                self.parts.append(current)
                continue
            if current is None:
                self.preamble.append(l)
            else:
                current.lines.append(l)
        for part in self.parts:
            self._parse_part(part)

    def _parse_part(self, part):
        content = [l for l in part.lines if l.strip() and not re.match(r"^(#\s|\*\*Request:?\*\*|Request:)", l.strip())]
        if content and re.match(r"^[*_]*TL;DR[*_]*\s*[:\-–]?", content[0].strip()):
            first = part.lines.index(content[0])
            para = []
            for l in part.lines[first:]:
                if not l.strip() or (para and re.match(r"^\s*(#|\*\*F\d|\||[-*] |⚠|⚖)", l)):
                    break
                para.append(l)
            part.tldr = re.sub(r"^[*_]*TL;DR[*_]*\s*[:\-–]?\s*", "", " ".join(x.strip() for x in para))
        section, finding, in_ending = None, None, False
        for i, l in enumerate(part.lines):
            lc = LINK_CHECKER.match(l.strip())
            if lc:
                part.link_checker_line = l.strip()
                continue
            if part.link_checker_line is not None and l.strip():
                part.trailing.append(l)
            ending = re.match(r"^(?:#{3,4} +|\*\*)(%s)" % "|".join(ENDINGS.values()), l.strip(), re.I)
            if ending:
                part.ending_title = l.strip()
                in_ending, section, finding = True, None, None
                continue
            h = re.match(r"^### +(.*)$", l)
            if h:
                if part.ending_title:
                    part.after_ending.append(l)
                in_ending, finding = False, None
                section = Section(h.group(1))
                part.sections.append(section)
                continue
            if in_ending:
                part.ending_lines.append(l)
                continue
            if section is None:
                continue
            section.lines.append(l)
            m = FINDING.match(l)
            if m:
                finding = Finding(int(m.group(1)), m.group(2), m.group(3), i)
                section.findings.append(finding)
                continue
            if finding is not None:
                w = WHY.match(l)
                s = SOURCE.match(l)
                b = BRIEF_SOURCE.match(l)
                if w and finding.why is None and not finding.sources:
                    finding.why, finding.why_confidence = w.group(2), w.group(1)
                elif s:
                    finding.sources.append(Source(l, s.group("url"), s.group("kind"), s.group("date"),
                                                  bool(s.group("stale"))))
                elif b:
                    finding.sources.append(Source(l, fact=b.group("fact")))
                elif ANY_SOURCE_LINE.match(l):
                    finding.bad_lines.append(l)
                elif l.strip():
                    finding = None

    # ---- whole-report views ----

    def findings(self):
        return [(p, f) for p in self.parts for f in p.findings()]

    def malformed_finding_lines(self):
        """Lines that look like a Finding (start with an F-id) but are not in the exact Finding shape."""
        bad = []
        for l in self.text.splitlines():
            if LOOSE_FINDING.match(l) and not FINDING.match(l):
                bad.append(l)
        return bad

    def part_sources(self, index):
        """Distinct sources (sites) a part cites: its own Findings' sources plus those of broad Findings it hands on."""
        part = self.parts[index]
        keys = set()
        for f in part.findings():
            keys.update(s.key() for s in f.sources)
        for n, k in set(HANDOFF.findall(part.text)):
            n = int(n)
            if 1 <= n <= len(self.parts) and n - 1 != index:
                f = self.parts[n - 1].finding(int(k))
                if f:
                    keys.update(s.key() for s in f.sources)
        return keys

    def resolve(self, index, ref):
        """The Finding a reference names: `F3` in part `index`, or `Part 1·F2`."""
        h = re.match(r"Part (\d+)·F(\d+)", ref)
        if h:
            n = int(h.group(1))
            return self.parts[n - 1].finding(int(h.group(2))) if 1 <= n <= len(self.parts) else None
        return self.parts[index].finding(int(ref[1:]))


def refs_in(text):
    """Finding references in a line: local `F3` and handed-on `Part 1·F2`."""
    handed = ["Part %s·F%s" % m for m in HANDOFF.findall(text)]
    local = ["F" + n for n in LOCAL_ID.findall(HANDOFF.sub("", text))]
    return handed + local


def without_context_clauses(line):
    """A recommendation or decision line without the clauses that name Findings only as context (for example
    "F2 and F4 are single-source context only"), which need not meet the two-source bar."""
    clauses = re.split(r"(?<=[.;])\s+|\s+—\s+", line)
    return " ".join(c for c in clauses if not re.search(r"\bcontext\b", c, re.I))


def recommendation_lines(part):
    """Lines of a part that recommend: a `Recommendation` line anywhere in the part."""
    return [l for l in part.lines if re.search(r"\brecommend(ation|ed)?\b", l, re.I) and
            re.search(r"\*\*Recommendation|^Recommendation|Recommendation:", l)]


def ngrams(text, n=8):
    ws = re.findall(r"[a-z0-9]+(?:['’][a-z]+)?", text.lower())
    return set(tuple(ws[i:i + n]) for i in range(len(ws) - n + 1))


def to_html(md, title):
    """A plain HTML page of a Markdown report (headings, emphasis, code, links, lists, tables, paragraphs), so a
    real report can be screenshotted next to its demo. Not a full Markdown renderer: it shows what the chat shows."""
    import html as _html

    def inline(t):
        t = _html.escape(t, quote=False)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"(?<![\w*])_(.+?)_(?!\w)", r"<i>\1</i>", t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
        return t

    out, table, in_list = [], None, 0
    def flush():
        nonlocal table, in_list
        if table:
            rows = [r for r in table if not re.match(r"^\s*\|[\s:|-]+\|\s*$", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            out.append("<table>" + "".join("<tr>" + "".join(("<th>%s</th>" if i == 0 else "<td>%s</td>") % inline(c)
                       for c in row) + "</tr>" for i, row in enumerate(cells)) + "</table>")
            table = None
        while in_list:
            out.append("</ul>")
            in_list -= 1
    for line in md.splitlines():
        if re.match(r"^\s*\|", line):
            if table is None:
                flush()
                table = []
            table.append(line)
            continue
        if table is not None:
            flush()
        h = re.match(r"^(#{1,6}) +(.*)$", line)
        li = re.match(r"^(\s*)[-*] +(.*)$", line)
        if h:
            flush()
            out.append("<h%d>%s</h%d>" % (len(h.group(1)), inline(h.group(2)), len(h.group(1))))
        elif li:
            depth = len(li.group(1)) // 2 + 1
            while in_list < depth:
                out.append("<ul>")
                in_list += 1
            while in_list > depth:
                out.append("</ul>")
                in_list -= 1
            out.append("<li>%s</li>" % inline(li.group(2)))
        elif line.strip():
            if in_list and line.startswith(" "):
                out.append('<div class="ind">%s</div>' % inline(line.strip()))
            else:
                flush()
                out.append("<p>%s</p>" % inline(line.strip()))
        else:
            flush()
    flush()
    style = ("body{font:15px/1.5 -apple-system,Helvetica,Arial,sans-serif;max-width:980px;margin:24px auto;"
             "padding:0 16px;color:#1f2937;background:#fff}table{border-collapse:collapse}td,th{border:1px solid "
             "#d1d5db;padding:4px 8px}code{background:#f3f4f6;padding:0 3px}.ind{margin-left:16px;color:#4b5563}"
             "p{margin:6px 0}h2{border-top:2px solid #e5e7eb;padding-top:12px}")
    return ("<!doctype html><html><head><meta charset='utf-8'><title>%s</title><style>%s</style></head><body>%s"
            "</body></html>" % (_html.escape(title), style, "\n".join(out)))
