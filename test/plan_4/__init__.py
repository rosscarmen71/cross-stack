"""Checks of plan/plan-4.md (write /cross-prototype). See test/plan-4-coverage.md.

Shared pieces: the paths and the exact texts the plan and its specs fix, the baseline taken before execution
(test/fixtures/plan-4/baseline/, main at bfce77c), and small Markdown readers."""
import hashlib
import json
import os
import re

from test.helpers.base import FIXTURES, path

# Task 4.1 files (Road Map file scope).
SKILL = "skills/cross-prototype/SKILL.md"
TEMPLATE = "skills/cross-prototype/templates/prototype-readme.md"
SHAPE_LOGIC = "skills/cross-prototype/playbooks/shape-logic.md"
SHAPE_VISUAL = "skills/cross-prototype/playbooks/shape-visual.md"
AGENT = "agents/cross-prototype-chef/AGENT.md"
TASK_1_FILES = [SKILL, TEMPLATE, SHAPE_LOGIC, SHAPE_VISUAL, AGENT]

GRILL_HOW = "skills/grill-how/SKILL.md"
GRILL_HOW_WITH_DOCS = "skills/grill-how-with-docs/SKILL.md"
RESEARCH_SKILL = "skills/cross-research/SKILL.md"
CONJURE_PROTOTYPES = "skills/cross-research/playbooks/conjure-prototypes.md"
EXECUTE_PROTOTYPE = "skills/cross-execute/playbooks/prototype.md"
DOCS = ["README.md", "docs/skill-catalogue.md", "docs/picking-a-skill.md", "docs/images/build.py",
        "docs/images/pick-a-skill.svg", "docs/architecture.md", "GLOSSARY.md"]
SAMPLE = "plan/plan-4/prototypes/01-plan-view-refresh"
PLAN_FILE = "plan/plan-4.md"

# Task 4.2: the exact bullet (task-2-demos/01-grill-how-bullet.spec.md, Rules).
GRILL_HOW_BULLET = ('- **Offer a prototype**: when a how question has 2 or more real approaches and the codebase sets no '
                    'pattern for it, or the user says "not sure", "options" or "try it", offer **`/cross-prototype`** '
                    'with a yes/no, and never run it without a yes. On yes, call it with `Caller: grill-how`, the '
                    'question as `Request:`, any demo paths the input names as `Demo:`, and the decisions so far as '
                    '`Context:`.')

# Task 4.3: the five line edits (task-3-demos/01-research-edits.spec.md, Rules). 1-based line: (before, after or None).
RESEARCH_EDITS = {
    3: None,   # computed: ", prototypes" removed from the description's type list
    93: ("3. **Give each part at least one Output Type.** These are the only 8:",
         "3. **Give each part at least one Output Type.** These are the only 7:"),
    101: ("   * `prototypes`: throwaway builds that try an idea.", None),
    108: ('   * "try it", "build a quick version" → `prototypes`.',
          '   * "try it", "build a quick version" → not research: end the report with "This needs /cross-prototype: '
          '<the question>", and the main agent asks the user (yes/no).'),
    110: None,  # computed: " → `prototypes`" removed from the run order
}
SEVEN_TYPES = ["answer", "options", "best-practices", "standards", "principles", "explanation", "examples"]

# Task 4.4: the three additions (task-4-demos/01-execute-playbook-edits.spec.md, Rules).
EXECUTE_1B = ("1b. Check `plan/plan-<id>/prototypes/*/README.md`. If one already answers this decision, use its "
              "verdict and skip to Report.")
EXECUTE_STEP_3 = ("Mark every part REAL or DUMMY, and write the verdict in the format of "
                  "`skills/cross-prototype/templates/prototype-readme.md`.")
EXECUTE_STEP_6 = "Or call `/cross-prototype` instead, which pauses the run to ask the user."

# Road Map file scopes: every file outside test/ and the verify skill that plan 4 may add, change or delete.
FILE_SCOPE = TASK_1_FILES + [GRILL_HOW, RESEARCH_SKILL, CONJURE_PROTOTYPES, EXECUTE_PROTOTYPE] + DOCS + [PLAN_FILE]
FILE_SCOPE_PREFIXES = (SAMPLE + "/",)
ONLY_DELETION = CONJURE_PROTOTYPES


def baseline_text(rel):
    """The text of a file at bfce77c (before plan 4 ran)."""
    with open(os.path.join(FIXTURES, "plan-4", "baseline", rel), encoding="utf-8") as handle:
        return handle.read()


def snapshot():
    with open(os.path.join(FIXTURES, "plan-4", "baseline", "snapshot.json")) as handle:
        return json.load(handle)


def sha(rel):
    full = path(rel)
    if not os.path.isfile(full):
        return None
    with open(full, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def flat(text):
    """Text with Markdown emphasis removed, typographic quotes made plain and whitespace collapsed."""
    t = re.sub(r"[*_`]", "", text or "")
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t)


def frontmatter(text):
    """{key: value} of a leading --- block ({} when absent)."""
    m = re.match(r"^---\n(.*?)\n---\n", text or "", re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            kv = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
            if kv:
                out[kv.group(1)] = kv.group(2).strip()
    return out


def headings(text, level=None):
    """[(level, title)] of every Markdown heading outside fenced code blocks."""
    out, fenced = [], False
    for line in (text or "").splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m and not fenced and (level is None or len(m.group(1)) == level):
            out.append((len(m.group(1)), m.group(2)))
    return out


def body_under(text, title_regex, level):
    """The body under the first heading of `level` whose title matches, up to the next heading of that level or
    higher (None when absent). Fenced code is kept."""
    lines, body, inside, depth, fenced = (text or "").splitlines(), [], False, level, False
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
        m = None if fenced else re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            if inside and len(m.group(1)) <= depth:
                break
            if not inside and len(m.group(1)) == level and re.search(title_regex, m.group(2), re.I):
                inside = True
                continue
        if inside:
            body.append(line)
    return "\n".join(body) if inside else None


def numbered_steps(text):
    """[(n, title, body)] of every `## <n>. <title>` section, in file order."""
    out = []
    for level, title in headings(text, 2):
        m = re.match(r"^(\d+)\.\s+(.*)$", title)
        if m:
            out.append((int(m.group(1)), m.group(2), body_under(text, r"^%s$" % re.escape(title), 2) or ""))
    return out


def table_rows(text):
    """Cells of every Markdown table row (separator rows dropped)."""
    rows = []
    for line in (text or "").splitlines():
        s = line.strip()
        if s.startswith("|") and not re.match(r"^\|[\s:|-]+\|?$", s):
            rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows
