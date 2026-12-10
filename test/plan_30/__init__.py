"""Checks of plan/plan-30.md (the research report page).

Shared pieces: the files the plan names, the plan 27 baseline of the layout files, and the four kinds of drawing
block with one sample each (Task 30.1), which Task 30.2 reuses."""
import os
import re

from test.helpers.base import FIXTURES

RULES = "skills/cross-research/source-rules.md"
BEST_TEMPLATE = "skills/find-best-practice/template.md"
OPTIONS_TEMPLATE = "skills/research-options/template.md"
KEPT_TEMPLATES = ["skills/cross-research/playbooks/templates/%s.md" % k
                  for k in ("answer", "principles", "explanation", "examples")]
METHODS = ["skills/find-best-practice/method.md", "skills/research-options/method.md"]
LAYOUTS = [RULES, BEST_TEMPLATE, OPTIONS_TEMPLATE] + KEPT_TEMPLATES + METHODS
SKILL = "skills/cross-research/SKILL.md"
AGENT = "agents/cross-research-chef/AGENT.md"
BEST_SKILL = "skills/find-best-practice/SKILL.md"
OPTIONS_SKILL = "skills/research-options/SKILL.md"
PAGE_DIR = "skills/cross-research/report-page"
TEMPLATE = PAGE_DIR + "/page.html"
SCRIPT = PAGE_DIR + "/make-page.py"
SAMPLES_DIR = os.path.join(FIXTURES, "plan-30", "samples")
SAMPLES = ["login", "tiny", "brainstorm", "options", "agreed", "unknown", "login-stopped"]
KINDS = ["steps", "tree", "before-after", "screen"]
RESEARCH_SKILLS = ["/cross-research", "find-best-practice", "research-options", "cross-research-chef"]

# One sample of each kind, written as the spec of task-1-demos/01-camp-with-drawing says.
DRAWINGS = {
    "steps": 'Tap "Sign in" -> Fingerprint -> Signed in',
    "tree": "recipes/\n  mains/\n  desserts/",
    "before-after": 'before: 240 g stored as "1 cup"\nafter: 240 g stored, shown as "1 cup" in the US',
    "screen": "[ Sign in with fingerprint ]\n[ Email me a link ]",
}

FENCE = re.compile(r"(?ms)^```drawing ([\w-]+)\n(.*?)^```$")


def drawing_problems(kind, body):
    """Why a drawing block breaks the rules of its kind (an empty list when it follows them)."""
    lines = [l for l in body.splitlines() if l.strip()]
    if kind not in KINDS:
        return ["unknown kind %r" % kind]
    if not lines:
        return ["empty"]
    if kind == "steps":
        items = lines[0].split("->") if len(lines) == 1 else []
        return [] if len(items) >= 2 and all(i.strip() for i in items) else ["steps is not one line joined by ->"]
    if kind == "tree":
        bad = [l for l in lines if (len(l) - len(l.lstrip(" "))) % 2]
        jumps = [b for a, b in zip(lines, lines[1:])
                 if len(b) - len(b.lstrip(" ")) > len(a) - len(a.lstrip(" ")) + 2]
        return (["odd indent: %r" % bad] if bad else []) + (["indent jumps: %r" % jumps] if jumps else [])
    if kind == "before-after":
        ok = len(lines) == 2 and lines[0].startswith("before:") and lines[1].startswith("after:")
        return [] if ok else ["before-after is not exactly a before: line and an after: line"]
    bad = [l for l in lines if not re.fullmatch(r"\s*(\[ [^\[\]]*\S \]\s*)+", l)]
    return ["screen rows not made of [ text ] boxes: %r" % bad] if bad else []


def drawings_in(text):
    """(kind, body) of every drawing block in a Markdown text."""
    return [(m.group(1), m.group(2)) for m in FENCE.finditer(text)]


def sample(name):
    with open(os.path.join(SAMPLES_DIR, name + ".md"), encoding="utf-8") as handle:
        return handle.read()
