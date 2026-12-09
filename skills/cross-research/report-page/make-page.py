#!/usr/bin/env python3
"""Turn a finished research report into its Report Page.

    make-page.py REPORT.md [PAGE.html] [--saved]

REPORT.md is the report's text: the Research Agent's final message, with the frontmatter /cross-research writes
when it saves. PAGE.html defaults to REPORT.md with .html in place of .md. --saved marks the page as saved in
research/. It prints the page's file:// address. The page is page.html beside this script with only its data block
filled in, so it says what the text says and loads nothing from elsewhere. Python 3 standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "page.html"
DATA_BLOCK = re.compile(r'(<script type="application/json" id="report-data">)(.*?)(</script>)', re.S)

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
PART = re.compile(r"^## Part (\d+) \((\w+)\): (.+)$")
STOPPED = re.compile(r"^\*\*⚠ Stopped partway\*\*")
MISSING = re.compile(r'Part (\d+), "([^"]+)"')
FENCE = re.compile(r"^```(\S*)\s*(.*)$")
FINDING = re.compile(r"^\*\*(F\d+)\*\* · (high|medium|low): (.+)$")
WHY = re.compile(r"^_(Why (?:high|medium|low): .+)_$")
SOURCE = re.compile(r"^- \[(?P<title>[^\]]+)\]\((?P<url>[^)\s]+)\) · (?P<kind>primary|practitioner|forum) · "
                    r"(?P<date>\d{4}(?:-\d{2})?)(?P<stale> ⚠ stale)?$")
BRIEF = re.compile(r"^- `?from brief`?: (.+)$")
NOTE = re.compile(r"^Your idea: (.+)$")
NOTICE = re.compile(r"^\*\*(⚠ [^*]+|No reliable source found|⚖ Sources disagree)\*\*")
CAMP = re.compile(r"^\*\*([^*]+)\*\*$")
PART_LINE = re.compile(r"^- ([A-Z][^:*\[\]]{0,40}): (.+)$")
FIELD = re.compile(r"^([A-Z][^:*\[\]]{0,50}): (.+)$")
ENDING = re.compile(r"^\*\*(What this means for your decision|Map of the field)\*\*:?\s*(.*)$")
SPECIAL = [
    ("overall", re.compile(r"^Overall: ")),
    ("similar", re.compile(r"^Closest thing \(similar, not the same\): ")),
    ("guess", re.compile(r"^What it would try \(a guess\): ")),
    ("small", re.compile(r"^Smaller disagreement, one line: ")),
    ("answer", re.compile(r"^\*\*Answer:\*\* ")),
    ("checker", re.compile(r"^_Link Checker dropped ")),
]
ROLES = [
    ("pick", re.compile(r"^(What it would follow|Why [A-Z]\b|Nearly everyone agrees)")),
    ("rules", re.compile(r"^Official rules")),
    ("disagree", re.compile(r"^Where people disagree")),
    ("directions", re.compile(r"^Directions people take")),
    ("way", re.compile(r"^[A-Z] · ")),
]


def frontmatter(text):
    m = FRONTMATTER.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip()
    return meta, text[m.end():]


def drawing(kind, lines):
    """A drawing block as the page draws it, or as plain text (ok False) when it breaks the rules of its kind."""
    rows = [l for l in lines if l.strip()]
    items = None
    if kind == "steps" and len(rows) == 1 and len(rows[0].split("->")) >= 2:
        items = [s.strip() for s in rows[0].split("->")]
        items = items if all(items) else None
    elif kind == "tree" and rows and all((len(r) - len(r.lstrip(" "))) % 2 == 0 for r in rows):
        items = [{"level": (len(r) - len(r.lstrip(" "))) // 2, "text": r.strip()} for r in rows]
    elif kind == "before-after" and len(rows) == 2 and rows[0].startswith("before:") and rows[1].startswith("after:"):
        items = [{"label": r.split(":", 1)[0], "text": r.split(":", 1)[1].strip()} for r in rows]
    elif kind == "screen" and rows and all(re.fullmatch(r"\s*(\[ [^\[\]]*\S \]\s*)+", r) for r in rows):
        items = [re.findall(r"\[ ([^\[\]]*\S) \]", r) for r in rows]
    if items is None:
        return {"k": "drawing", "kind": kind, "ok": False, "text": "\n".join(lines)}
    return {"k": "drawing", "kind": kind, "ok": True, "items": items}


def blocks(lines):
    """The page blocks of a run of report lines, in order."""
    out = []
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        i += 1
        if not line:
            out.append({"k": "gap"})
            continue
        fence = FENCE.match(line)
        if fence:
            body = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            out.append(drawing(fence.group(2), body) if fence.group(1) == "drawing"
                       else {"k": "pre", "text": "\n".join(body)})
            continue
        m = FINDING.match(line)
        if m:
            item = {"k": "finding", "id": m.group(1), "conf": m.group(2), "md": m.group(3), "why": None,
                    "sources": []}
            while i < len(lines) and lines[i].startswith(" ") and lines[i].strip():
                sub = lines[i].strip()
                why, src, brief, note = WHY.match(sub), SOURCE.match(sub), BRIEF.match(sub), NOTE.match(sub)
                if why:
                    item["why"] = why.group(1)
                elif src:
                    item["sources"].append(dict(src.groupdict(), stale=bool(src.group("stale"))))
                elif brief:
                    item["sources"].append({"brief": brief.group(1)})
                elif note:
                    break
                else:
                    item["sources"].append({"text": sub})
                i += 1
            out.append(item)
            continue
        m = NOTE.match(line)
        if m:
            out.append({"k": "note", "md": m.group(1)})
            continue
        m = NOTICE.match(line)
        if m:
            sub = []
            while i < len(lines) and lines[i].startswith(" ") and lines[i].strip():
                sub.append(lines[i].strip().lstrip("- "))
                i += 1
            out.append({"k": "notice", "kind": m.group(1), "md": line, "lines": sub})
            continue
        m = ENDING.match(line)
        if m:
            sub = []
            while i < len(lines) and lines[i].startswith("- "):
                sub.append(lines[i][2:].strip())
                i += 1
            out.append({"k": "ending", "label": m.group(1), "md": m.group(2), "lines": sub})
            continue
        special = next((name for name, rx in SPECIAL if rx.match(line)), None)
        if special:
            out.append({"k": special, "md": line})
            continue
        m = CAMP.match(line)
        if m and i < len(lines) and (lines[i].startswith("```drawing") or PART_LINE.match(lines[i].strip())):
            camp = {"k": "camp", "name": m.group(1), "drawing": None, "parts": []}
            if lines[i].startswith("```drawing"):
                kind = lines[i].strip()[len("```drawing"):].strip()
                body = []
                i += 1
                while i < len(lines) and not lines[i].startswith("```"):
                    body.append(lines[i])
                    i += 1
                i += 1
                camp["drawing"] = drawing(kind, body)
            while i < len(lines) and PART_LINE.match(lines[i].strip()):
                p = PART_LINE.match(lines[i].strip())
                camp["parts"].append({"label": p.group(1), "md": p.group(2)})
                i += 1
            out.append(camp)
            continue
        if line.startswith("- "):
            items = [line[2:]]
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            out.append({"k": "list", "items": items})
            continue
        m = FIELD.match(line)
        if m:
            out.append({"k": "field", "label": m.group(1), "md": m.group(2)})
            continue
        out.append({"k": "p", "md": line})
    return [b for b in out if b["k"] != "gap"]


def card(heading, lines):
    role = next((name for name, rx in ROLES if heading and rx.match(heading)), "plain")
    if role == "way" and "✔" in heading:
        role = "way pick"
    return {"heading": heading, "role": role, "blocks": blocks(lines)}


def section(heading, lines):
    cards, current, body = [], None, []
    for line in lines:
        if line.startswith("#### "):
            if current is not None or any(l.strip() for l in body):
                cards.append(card(current, body))
            current, body = line[5:].strip(), []
        else:
            body.append(line)
    if current is not None or any(l.strip() for l in body):
        cards.append(card(current, body))
    last = cards[-1]["blocks"] if cards else []
    at = next((i for i, b in enumerate(last) if b["k"] == "ending"), None)
    if at:
        cards.append({"heading": None, "role": "plain", "blocks": last[at:]})
        del last[at:]
    return {"heading": heading, "cards": cards}


def part(heading, lines):
    m = PART.match(heading)
    intro, sections, current, body = [], [], None, []
    for line in lines:
        if line.startswith("### "):
            if current is None:
                intro = body
            else:
                sections.append(section(current, body))
            current, body = line[4:].strip(), []
        else:
            body.append(line)
    if current is None:
        intro, body = body, []
    else:
        sections.append(section(current, body))
    return {"heading": heading, "n": int(m.group(1)) if m else None, "scope": m.group(2) if m else None,
            "title": m.group(3) if m else heading[3:], "intro": blocks(intro), "sections": sections}


def parse(text):
    meta, body = frontmatter(text)
    lines = body.splitlines()
    head, parts, current, chunk = [], [], None, []
    for line in lines:
        if line.startswith("## "):
            if current is None:
                head = chunk
            else:
                parts.append(part(current, chunk))
            current, chunk = line, []
        else:
            chunk.append(line)
    if current is None:
        head = chunk
    else:
        parts.append(part(current, chunk))
    stopped = None
    for line in head:
        if STOPPED.match(line.strip()):
            stopped = {"md": line.strip(),
                       "missing": [{"n": int(n), "title": t} for n, t in MISSING.findall(line)]}
    rest = [l for l in head if not STOPPED.match(l.strip())]
    return {"meta": meta, "stopped": stopped, "head": blocks(rest), "parts": parts}


def make_page(report, page, saved=False):
    data = parse(Path(report).read_text(encoding="utf-8"))
    data["saved"] = saved
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    template = TEMPLATE.read_text(encoding="utf-8")
    html = DATA_BLOCK.sub(lambda m: m.group(1) + payload + m.group(3), template, count=1)
    Path(page).write_text(html, encoding="utf-8")
    return Path(page).resolve().as_uri()


def main(argv=None):
    ap = argparse.ArgumentParser(description="Turn a finished research report into its Report Page.")
    ap.add_argument("report", help="the report's text, as a .md file")
    ap.add_argument("page", nargs="?", help="where to write the page (default: the report's path, ending .html)")
    ap.add_argument("--saved", action="store_true", help="the report is saved in research/")
    args = ap.parse_args(argv)
    page = args.page or str(Path(args.report).with_suffix(".html"))
    print(make_page(args.report, page, args.saved))


if __name__ == "__main__":
    sys.exit(main())
