"""Checks of plan/plan-28.md (/cross-plan: good distinct choices, every gap decided, What Changes From Before,
usable Tasks, the /cross-design offer).

The exact text each Task adds is read from the `Other Specs` of its Sub-plan (plan/plan-28/task-<n>.md), so the
Checks compare the skill with the approved words, not with a copy typed here. Prose edits that `Other Specs`
describes in a sentence rather than quotes are listed in PROSE."""
import collections
import os
import re
import shutil
import tempfile

from test.helpers.base import Check, path, read
from test.helpers.cdp import Browser
from test.helpers.plan_view import Server

SKILL = "skills/cross-plan/SKILL.md"
PLAN_TEMPLATE = "skills/cross-plan/templates/plan.md"
SUB_TEMPLATE = "skills/cross-plan/templates/sub-plan.md"
WORKFLOW = "docs/workflow.md"
PLAN_FILES = "docs/plan-files.md"
PRINCIPLES_DOC = "docs/principles.md"
BUILD = "docs/images/build.py"
SVG = "docs/images/principle-demonstrate-understanding.svg"

CHANGED = [SKILL, PLAN_TEMPLATE, SUB_TEMPLATE, WORKFLOW, PLAN_FILES, PRINCIPLES_DOC, BUILD]

# Every file plan 28 may change outside test/ (Road Map file scopes and the plan's Must-have 4).
FILE_SCOPE = sorted(CHANGED + [SVG])
# Old tests the plan's What Changes From Before lists.
OLD_TESTS = ["test/plan_1/test_plan_level.py", "test/plan_2/test_plan_level.py",
             "test/plan_2/test_task_4_cross_plan.py", "test/plan_3/test_task_3_samples.py"]
# Files under skills/cross-plan/ that plan 28 changes. Used by plan 1's guard.
CROSS_PLAN_DELTA = [SKILL, PLAN_TEMPLATE, SUB_TEMPLATE]

Passage = collections.namedtuple("Passage", "task file text inline")

# The `## Principles` entries must name every step that names the principle (plan 24, and
# test_principles_end_section_lists_every_named_principle_with_its_steps). Other Specs names
# `principle-ask-only-real-choices` on step 3.0 and `principle-shaping-or-settled-work` on steps 2 and 3.0 without
# widening their entries, so the build widens them. Each pair is (Other Specs text, built text).
DEVIATIONS = [
    ("* **`principle-ask-only-real-choices`**: steps 1.2, 1.3, 3.1 and 4.3,",
     "* **`principle-ask-only-real-choices`**: steps 1.2, 1.3, 3.0, 3.1 and 4.3,"),
]
PRINCIPLE_ENTRIES = {
    "principle-shaping-or-settled-work":
        "* **`principle-shaping-or-settled-work`**: steps 2, 3, 3.0, 3.1, 4, 4.1 and 4.4. Working out how to build "
        "it is Shaping Work: the better-organized way first and recommended, and the user chooses. Making the Tasks "
        "is Settled Work: tidying the user agreed to is a Task of its own, and goes first.",
}

# Lines of the files before the build that the plan replaces, by file and the start of the old line.
REPLACED = {
    SKILL: [
        "Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-prefer-visual-explanation`.",
        "0. **Show the demo menu first.**",
        "Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-get-specific`, `principle-clarify-first`.",
        "5. **Offer new demos.**",
        "* **`principle-exhaust-the-design-space`**:",
        "Principles: `principle-get-specific`, `principle-prefer-visual-explanation`.",
        "3. Record your findings in the `current delta` field",
        "Principles: `principle-clarify-first`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-prefer-visual-explanation`, `principle-shaping-or-settled-work`.",
        "1. Show the user the plan created in step 0.",
        "* **`principle-shaping-or-settled-work`**:",
        "Principles: `principle-prefer-visual-explanation`.",
        "1. Show the user the `Task` list:",
        "For each `Task`, in id order:",
        "2. In the `road map` field of the plan created in step 0, add one row",
    ],
    PLAN_TEMPLATE: [
        "| id | Title | Sub-plan | File scope | depends-on | Parallel |",
        "|----|-------|----------|------------|------------|----------|",
        "| <plan-id>.<n> | <title> | `plan/plan-<id>/task-<n>.md` |",
        "> Note: the `road map` field has one row per `Task`.",
    ],
    SUB_TEMPLATE: [],
    WORKFLOW: ["| 3. How |", "| 4. Tasks |", "| Step 4 | The list of Tasks with their file scopes"],
    PLAN_FILES: ["| Road Map |"],
    PRINCIPLES_DOC: ["Once a request is defined, the agent shows a demo", "When a decision has no precedent"],
    BUILD: ['    d.n("m", 1, 0, "step", "Demo menu: at least 3 ideas")'],
}


def without_replaced(lines, rel):
    """lines with the first line that starts with each REPLACED prefix of rel removed. Only the first goes, because
    4.4's "For each `Task`, in id order:" is replaced and 6.3's identical line is kept."""
    lines = list(lines)
    for prefix in REPLACED[rel]:
        hit = next((i for i, l in enumerate(lines) if l.startswith(prefix)), None)
        if hit is not None:
            del lines[hit]
    return lines


# The `Principles:` lines the How extends, as (the line before the build, the rule added at its end).
PRINCIPLES_ADDED = [
    ("Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-prefer-visual-explanation`.",
     "principle-ask-only-real-choices"),
    ("Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-get-specific`, `principle-clarify-first`.",
     "principle-ask-only-real-choices"),
    ("Principles: `principle-get-specific`, `principle-prefer-visual-explanation`.", "principle-shaping-or-settled-work"),
    ("Principles: `principle-clarify-first`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-prefer-visual-explanation`, `principle-shaping-or-settled-work`.",
     "principle-ask-only-real-choices"),
    ("Principles: `principle-prefer-visual-explanation`.", "principle-ask-only-real-choices"),
]
PRINCIPLES_LINES = [old[:-1] + ", `%s`." % rule for old, rule in PRINCIPLES_ADDED]

# Edits `Other Specs` states in a sentence, as (task, file, the full line after the build).
PROSE = [
    (1, PRINCIPLES_DOC, 'In cross-plan this is the demo menu: only good, clearly different ideas, then after each '
                        'approved demo any new ones and "another, or enough?".'),
    (1, PRINCIPLES_DOC, "In cross-plan it is the demo menu and new demo ideas, holding only good, clearly different "
                        "ones, and the options offered for `how`."),
    (1, BUILD, '    d.n("m", 1, 0, "step", "Demo menu: only good ideas")'),
    (2, PLAN_FILES, "| What Changes From Before | Every way the project will work differently from today, surprises "
                    "first | Step 2 |"),
    (3, WORKFLOW, "| 3. How | An interview about how it should be built, then about what must hold no matter what. "
                  "If a big design choice is open, you're offered a `/cross-design` session first. |"),
    (4, WORKFLOW, "| 4. Tasks | The work is split into Tasks, each ending with something you can use or see, with the "
                  "Tasks it waits for, a Sub-plan and its own demos |"),
    (4, WORKFLOW, "| Step 4 | The list of Tasks: what you can do after each, and what it waits for |"),
    (4, PLAN_FILES, "| Road Map | One row per Task: what you can do after it, its Sub-plan, the files it may touch, "
                    "what it waits for | Step 4 |"),
    (4, PLAN_TEMPLATE, "| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |"),
    (4, PLAN_TEMPLATE, "`After this you can` is one line on what the user can use or see once the `Task` is done."),
]


# Lines the build adds that no passage quotes: the road map's separator and placeholder row must widen with the
# new column for the table to stay a table.
TABLE_ROWS = [
    "|----|-------|--------------------|----------|------------|------------|----------|",
    "| <plan-id>.<n> | <title> | <one line on what the user can use or see once the `Task` is done> | "
    "`plan/plan-<id>/task-<n>.md` | <paths, folders or globs, separated by `<br>`> | <task ids, or empty> | <yes or no> |",
]


def other_specs(task):
    """The passages of `Other Specs` in plan/plan-28/task-<task>.md: each `> ` quote (one line, the quote mark
    removed) and each fenced block, with the file named by the last **`path`** before it."""
    text = read("plan/plan-28/task-%d.md" % task) or ""
    body = text.split("## Other Specs", 1)[1] if "## Other Specs" in text else ""
    passages, current, fence = [], None, None
    for line in body.splitlines():
        if fence is not None:
            if line.startswith("```"):
                passages.append(Passage(task, current, "\n".join(fence), False))
                fence = None
            else:
                fence.append(line)
            continue
        named = re.match(r"^\*\*`([^`]+)`\*\*", line)
        if named:
            current = named.group(1)
        if line.startswith("```"):
            fence = []
        elif line.startswith("> "):
            passages.append(Passage(task, current, line[2:], False))
    return [p._replace(text=built(p.text)) for p in passages]


def built(text):
    for spec, now in DEVIATIONS:
        text = text.replace(spec, now)
    return text


def prose(task):
    return [Passage(t, f, line, True) for t, f, line in PROSE if t == task]


class Plan28Check(Check):
    PLAN = "28"

    def assertPassagesWordForWord(self, passages):
        self.assertTrue(passages, "no passages to check")
        absent = []
        for p in passages:
            text = self.require(p.file)
            found = p.text in text if p.inline else ("\n" + p.text + "\n") in ("\n" + text + "\n")
            self.note("%s %s: %s" % ("ok     " if found else "MISSING", p.file, p.text[:110]))
            if not found:
                absent.append((p.file, p.text[:80]))
        self.assertEqual(absent, [], "passages not word for word in their file: %r" % absent)

    def principles_line(self, step_heading):
        text = self.require(SKILL)
        lines = text.splitlines()
        start = lines.index(step_heading)
        for line in lines[start + 1:]:
            if line.startswith("Principles:"):
                return line
            if line.startswith("#"):
                break
        self.fail("%s has no Principles: line" % step_heading)


class PlanViewCheck(Plan28Check):
    """Serves a scratch project with the plan template as plan/plan-77.md (and the Sub-plan template as
    plan/plan-77/task-1.md) through the real Plan View, and reads the page in headless Chrome."""

    def rendered(self, rel, shot):
        project = tempfile.mkdtemp(prefix="cross-check-plan-28-")
        server = None
        try:
            os.makedirs(os.path.join(project, "plan", "plan-77"))
            shutil.copy(path(PLAN_TEMPLATE), os.path.join(project, "plan", "plan-77.md"))
            shutil.copy(path(SUB_TEMPLATE),
                        os.path.join(project, "plan", "plan-77", "task-1.md"))
            server = Server(project)
            out = server.start()
            self.note("server: %r" % out)
            self.assertIn("http://", out, "the Plan View server did not start")
            with Browser() as browser:
                browser.goto("%s/plan-view.html?plan=%s" % (server.base, rel), settle=2.5)
                browser.screenshot(os.path.join(self.evidence_dir, shot), full_page=True)
                found = browser.eval("Array.prototype.map.call(document.querySelectorAll('h2,th'),"
                                     "function(e){return e.textContent.trim();})")
                text = browser.text()
            self.note("h2 and th: %r" % found)
            return found, text
        finally:
            if server:
                server.stop()
            shutil.rmtree(project, ignore_errors=True)
