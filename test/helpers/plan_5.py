"""Checks of plan/plan-5.md (write the research playbooks). See test/plan-5-coverage.md.

Shared pieces: the file names the plan names, the baseline taken before execution, and the 4-section reader used
by the scope (Task 5.1) and conjure (Task 5.2) Checks."""
import hashlib
import json
import os
import re

from test.helpers.base import FIXTURES, path

FOLDER = "skills/cross-research/playbooks"
SKILL = "skills/cross-research/SKILL.md"
AGENT = "agents/cross-research-chef/AGENT.md"
SCOPES = ["narrow", "broad"]
# The Output Types that keep a conjure playbook (Task 27.4 replaced best-practices, standards and options).
TYPES = ["principles", "examples", "explanation", "answer"]
SCOPE_FILES = ["%s/scope-%s.md" % (FOLDER, s) for s in SCOPES]
CONJURE_FILES = ["%s/conjure-%s.md" % (FOLDER, t) for t in TYPES]
NINE = SCOPE_FILES + CONJURE_FILES
PROTOTYPES = FOLDER + "/conjure-prototypes.md"
SECTIONS = ["When To Use", "Steps", "Output Shape", "Checks"]
# The 9 playbooks plan 5 writes. Used by plan 1's playbook guard (altered for plan 5).
NEW_CONTENT = [os.path.basename(f) for f in NINE]


def snapshot():
    with open(os.path.join(FIXTURES, "plan-5", "baseline", "snapshot.json")) as handle:
        return json.load(handle)


def sha(rel):
    full = path(rel)
    if not os.path.isfile(full):
        return None
    with open(full, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def h2_headings(text):
    """Every level-2 heading of a Markdown file, in order (fenced code blocks skipped)."""
    out, fenced = [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        m = re.match(r"^## +(.*?)\s*#*\s*$", line)
        if m and not fenced:
            out.append(m.group(1))
    return out


def h2_body(text, title):
    """The body of the level-2 heading `title` up to the next level-2 heading ('' when absent)."""
    lines, body, inside, fenced = text.splitlines(), [], False, False
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
        m = None if fenced else re.match(r"^## +(.*?)\s*#*\s*$", line)
        if m:
            if inside:
                break
            inside = m.group(1).strip().lower() == title.lower()
            continue
        if inside:
            body.append(line)
    return "\n".join(body)


def flat(text):
    """Text with Markdown emphasis removed and whitespace collapsed, for phrase matching."""
    t = re.sub(r"[*_`]", "", text)
    t = t.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t)
