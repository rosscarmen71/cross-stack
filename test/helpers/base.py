"""Shared base for the Checks of the Verification Layer.

Every Check reads the project through ROOT (the project root, or CROSS_CHECK_ROOT when set, which is
how a guard Check is proven against a broken scratch copy) and writes its Evidence before asserting, so a
reviewer can read what the Check saw without re-running it: a Check in an Area folder (test/<area>/, the
Area's name with `-` written `_`, which has a Coverage Map test/coverage/<area>.md) to
test/evidence/<area>/<check>/, and any other Check to test/evidence/plan-<id>/<task-n or plan>/<check>/.
"""
import functools
import os
import re
import shutil
import sys
import unittest

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # test/
PROJECT = os.path.dirname(HOME)
ROOT = os.path.abspath(os.environ.get("CROSS_CHECK_ROOT") or PROJECT)
EVIDENCE = os.path.join(HOME, "evidence")
FIXTURES = os.path.join(HOME, "fixtures")


def ensure_evidence_folder():
    os.makedirs(EVIDENCE, exist_ok=True)
    ignore = os.path.join(EVIDENCE, ".gitignore")
    if not os.path.exists(ignore):
        with open(ignore, "w") as handle:
            handle.write("*\n!.gitignore\n")


def area_of(cls):
    """The Area of a Check class whose module sits in an Area folder (test/<area>/ with a Coverage Map
    test/coverage/<area>.md), else None."""
    module = sys.modules.get(cls.__module__)
    folder = os.path.dirname(os.path.abspath(getattr(module, "__file__", "") or ""))
    if os.path.dirname(folder) != HOME:
        return None
    area = os.path.basename(folder).replace("_", "-")
    return area if os.path.isfile(os.path.join(HOME, "coverage", area + ".md")) else None


def path(rel):
    return os.path.join(ROOT, rel)


def read(rel):
    """The text of a project file, or None when it does not exist."""
    full = path(rel)
    if not os.path.isfile(full):
        return None
    with open(full, encoding="utf-8") as handle:
        return handle.read()


def baseline(plan_id, rel):
    """The committed text of a file when the Verification Layer was built (test/fixtures/...)."""
    with open(os.path.join(FIXTURES, "plan-%s" % plan_id, "baseline", rel), encoding="utf-8") as handle:
        return handle.read()


def section(text, heading_regex, level=None):
    """The body of the first Markdown heading matching heading_regex, up to the next heading of the same
    or a higher level. Returns None when the heading is missing."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m and re.search(heading_regex, m.group(2)) and (level is None or len(m.group(1)) == level):
            start, depth = i, len(m.group(1))
            break
    if start is None:
        return None
    body = []
    for line in lines[start + 1:]:
        m = re.match(r"^(#{1,6})\s+", line)
        if m and len(m.group(1)) <= depth:
            break
        body.append(line)
    return "\n".join(body)


def missing_in_order(old_lines, new_lines):
    """Lines of old_lines that are not kept, in order, in new_lines (empty when only lines were added)."""
    j = 0
    missing = []
    for line in old_lines:
        k = j
        while k < len(new_lines) and new_lines[k] != line:
            k += 1
        if k == len(new_lines):
            missing.append(line)
        else:
            j = k + 1
    return missing


def added_lines(old_lines, new_lines):
    """Lines of new_lines that are not part of the in-order match of old_lines (the additions)."""
    j = 0
    used = set()
    for line in old_lines:
        k = j
        while k < len(new_lines) and new_lines[k] != line:
            k += 1
        if k < len(new_lines):
            used.add(k)
            j = k + 1
    return [line for i, line in enumerate(new_lines) if i not in used]


def plan_status(plan_id):
    """The Status of plan/plan-<plan_id>.md ("done", "in progress", ...), or None when the plan file or its Status is missing."""
    text = read("plan/plan-%s.md" % plan_id) or ""
    hit = re.search(r"\*\*Status:\*\*\s*([^\n·]+)", text)
    return hit.group(1).strip().lower() if hit else None


def run_scoped(test):
    """Mark a guard Check that holds only while its plan runs, because it compares the project with a snapshot
    taken before that plan. It is skipped once the Status of plan/plan-<PLAN>.md reads `done`, or once
    that file is deleted, so later plans are not blocked by it. It still runs, unchanged, while the plan is not done."""
    @functools.wraps(test)
    def wrapper(self, *args, **kwargs):
        if read("plan/plan-%s.md" % self.PLAN) is None or plan_status(self.PLAN) == "done":
            self.skipTest("run-scoped guard: plan %s is done or deleted, so it no longer pins the project to its baseline" % self.PLAN)
        return test(self, *args, **kwargs)
    return wrapper


class Check(unittest.TestCase):
    """A Check. Set PLAN and GROUP ('task-1' ... or 'plan') on the subclass."""

    PLAN = "2"
    GROUP = "plan"

    def setUp(self):
        ensure_evidence_folder()
        name = self._testMethodName
        area = area_of(type(self))
        if area:
            self.evidence_dir = os.path.join(EVIDENCE, area, name)
        else:
            self.evidence_dir = os.path.join(EVIDENCE, "plan-" + self.PLAN, self.GROUP, name)
        if os.path.isdir(self.evidence_dir):
            shutil.rmtree(self.evidence_dir)
        os.makedirs(self.evidence_dir)
        self._log = open(os.path.join(self.evidence_dir, "log.txt"), "w", encoding="utf-8")
        self.note("check: %s.%s" % (type(self).__name__, name))
        self.note("project root read: %s" % ROOT)

    def tearDown(self):
        self._log.close()

    def note(self, text):
        self._log.write(str(text).rstrip("\n") + "\n")
        self._log.flush()

    def save(self, filename, data):
        mode = "wb" if isinstance(data, bytes) else "w"
        with open(os.path.join(self.evidence_dir, filename), mode) as handle:
            handle.write(data)
        return os.path.join(self.evidence_dir, filename)

    def require(self, rel):
        """The text of a project file; the Check fails (red, naming the file) when it is missing."""
        text = read(rel)
        if text is None:
            self.note("MISSING: %s" % rel)
            self.fail("%s does not exist" % rel)
        if not text.strip():
            self.note("EMPTY: %s" % rel)
            self.fail("%s is empty" % rel)
        return text

    def assertContainsAll(self, text, needles, where, flags=re.I):
        """Every regex in needles is found in text. Records each result as Evidence."""
        absent = []
        for needle in needles:
            hit = re.search(needle, text, flags)
            self.note("%-60s %s" % (needle, ("found: %r" % hit.group(0)) if hit else "NOT FOUND"))
            if not hit:
                absent.append(needle)
        self.assertEqual(absent, [], "%s lacks: %s" % (where, ", ".join(absent)))
