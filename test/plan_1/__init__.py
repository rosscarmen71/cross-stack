"""Checks of plan/plan-1.md (write /cross-research). See test/plan-1-coverage.md."""
import hashlib
import json
import os
import re

from test.helpers.base import FIXTURES, path

AGENT = "agents/cross-research-chef/AGENT.md"
SKILL = "skills/cross-research/SKILL.md"
OUTPUT_TYPES = ["answer", "options", "best-practice", "principles", "explanation", "examples"]
# best-practice and options run the small skills' method.md instead of a conjure playbook (Task 27.4).
PLAYBOOKS = ["scope-broad.md", "scope-narrow.md"] + ["conjure-%s.md" % t for t in OUTPUT_TYPES
                                                     if t not in ("best-practice", "options")]
# _Avoid_ words of the glossary's four research terms that can only be a synonym of them.
AVOID = [r"research prompt", r"research task", r"\bresearchers?\b", r"orchestrator", r"result type", r"deliverable",
         r"research chef"]


def snapshot():
    with open(os.path.join(FIXTURES, "plan-1", "baseline", "snapshot.json")) as handle:
        return json.load(handle)


def sha(rel):
    full = path(rel)
    if not os.path.isfile(full):
        return None
    with open(full, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def frontmatter(text):
    """(ordered list of (key, value), body) of a file that starts with a --- block; ([], text) otherwise.
    Nested lines (indented) are kept under their top-level key."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return [], text
    pairs = []
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if top:
            pairs.append((top.group(1), top.group(2).strip()))
    return pairs, m.group(2)


def list_items(text):
    """Every Markdown list item (bullet or numbered, any depth) of text, as its line."""
    return [l for l in text.splitlines() if re.match(r"^\s*(\d+\.|[*-])\s+\S", l)]


def in_order(items, patterns):
    """Indexes of the first in-order run of distinct items matching each pattern in turn, or None."""
    found, start = [], 0
    for pattern in patterns:
        k = next((i for i in range(start, len(items)) if re.search(pattern, items[i], re.I)), None)
        if k is None:
            return None
        found.append(k)
        start = k + 1
    return found


def names_brief_in_order(text, note):
    """True when text names the five brief items in order: as five consecutive list items, or within one
    paragraph, each item's words after the previous item's."""
    items = list_items(text)
    for i in range(len(items) - 4):
        if all(re.search(BRIEF[k], items[i + k], re.I) for k in range(5)):
            note("five consecutive list items:\n" + "\n".join(items[i:i + 5]))
            return True
    for para in re.split(r"\n\s*\n", text):
        pos, ok = 0, True
        for pattern in BRIEF:
            m = re.compile(pattern, re.I | re.S).search(para, pos)
            if not m:
                ok = False
                break
            pos = m.end()
        if ok and re.search(r"\b(five|5)\b", para, re.I):
            note("one paragraph names the five items in order:\n" + para)
            return True
    note("no list or paragraph names the five brief items in order")
    return False


# The five items of the Research Agent's brief, in their fixed order (plan Final Verification).
BRIEF = [
    r"Research Request",
    r"context",
    r"\bparts?\b.*(Research Scope|scope).*(Output Type|type)|\bparts?\b.*(Output Type|type).*(Research Scope|scope)",
    r"\bsave",
    r"absolute path",
]
