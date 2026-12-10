"""Task 39.1: the `Not tested` and `Areas` tables, check-coverage-maps on them, this project's runner, maps and Layer
File, and what /cross-verification says (plan/plan-39/task-1.md Final Verification; plan/plan-39/run/contract.md,
"The two new tables" and "Run Record runner")."""
import json
import os
import re
import shutil
import subprocess
import tempfile

from test.helpers.base import FIXTURES, ROOT, path, read, section
from test.helpers.plan_39 import (CHECKER, FROM_EXISTING, FROM_SCRATCH, GIT, LAYER_TEMPLATE, MAP_TEMPLATE, ONE_SET,
                                  PROJECT_RUNNER, RECORD_TEMPLATE, REFERENCE, RUN_ALL, SKILL, TOP_FIELDS, ENTRY_FIELDS,
                                  RESULTS, Plan39Check, layer_value, table)

BEFORE_MOVE = "62857b6"     # the commit before plan 33's move (450d44a^), where the old per-plan maps still are
OLD_MAPS = ("1", "2", "3", "5")
SORTING = "plan/plan-33/sorting.md"
DEMO_01 = "plan/plan-39/demos/01-the-layer-view.html"
BOOKING = os.path.join(FIXTURES, "plan-32", "layers", "booking")

NOT_TESTED = """
## Not tested

| Requires today | Why not | Labels |
|---|---|---|
| Works in current Safari on macOS | needs a person to switch on Safari automation | plan 1 · 1.2 |

"""
AREAS = """
## Areas

| Area | What it is | Uses |
|---|---|---|
| booking | making, changing and cancelling a booking | login: knows who you are |
| login | logging in and out | — |
| whole-app | rules across every part | booking: books, login: logs in |
"""


def norm(text):
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text or "")).strip().lower()


def uses_pairs(cell):
    """[(area, words)] of a Uses cell, or [] for `—`."""
    if cell.strip() in ("—", "-", ""):
        return []
    return [(a.strip(), w.strip()) for a, w in re.findall(r"([a-z0-9][a-z0-9-]*)\s*:\s*([^,]+)", cell)]


class Templates(Plan39Check):

    def test_coverage_map_template_has_the_not_tested_table(self):
        """Catches: a Coverage Map template without the `## Not tested` table, with other columns, or with it
        outside the place between Checks and History.
        Misses: whether /cross-verification fills it (the skill text Checks)."""
        text = self.require(MAP_TEMPLATE)
        heads = re.findall(r"^## (.+)$", text, re.M)
        self.note("headings: %r" % heads)
        self.assertEqual(heads, ["Checks", "Not tested", "History"], "expected the sections Checks, Not tested, History")
        header, rows = table(text, "Not tested")
        self.assertEqual(header, ["Requires today", "Why not", "Labels"])
        self.assertEqual(len(rows), 1, "expected one placeholder row")

    def test_layer_template_has_the_areas_table_after_the_bold_lines(self):
        """Catches: a Layer File template without the `## Areas` table, with other columns, or with it above the
        bold lines.
        Misses: whether a project's Uses words are good ones."""
        lines = [l for l in self.require(LAYER_TEMPLATE).splitlines() if l.strip()]
        self.note("\n".join(lines))
        start = next((i for i, l in enumerate(lines) if l == "## Areas"), None)
        self.assertIsNotNone(start, "expected a `## Areas` heading")
        self.assertTrue(all(l.startswith("**") for l in lines[1:start]), "expected only the bold lines above it")
        self.assertFalse(any(l.startswith("**") for l in lines[start:]), "expected no bold line after the table")
        header, rows = table("\n".join(lines), "Areas")
        self.assertEqual(header, ["Area", "What it is", "Uses"])
        self.assertEqual(len(rows), 1, "expected one placeholder row")

    def test_run_record_template_names_every_field_and_result(self):
        """Catches: a format file that leaves out a field or a result, so a runner in another framework could not
        meet it.
        Misses: whether its prose is clear to a person."""
        text = self.require(RECORD_TEMPLATE)
        needles = [r"`%s`" % f for f in sorted((TOP_FIELDS | ENTRY_FIELDS | RESULTS) - {"files"})]
        needles += [r"`files(\.changed)?`", r"`(files\.)?changed`", r"`(files\.)?fingerprint`"]
        needles += [r"run-record\.json", r"runs/", r"[Oo]nly `pass` counts"]
        self.assertContainsAll(text, needles, RECORD_TEMPLATE, flags=0)


class Checker(Plan39Check):
    """check-coverage-maps on plan 32's `booking` sample with the two tables added, broken one way at a time."""

    def sample(self, map_tables=NOT_TESTED, areas=AREAS):
        root = tempfile.mkdtemp(prefix="cross-check-plan-39-maps-")
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(BOOKING, root, dirs_exist_ok=True)
        for cmd in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-qm", "booking"], ["checkout", "-qb", "plan"]):
            subprocess.run(GIT + cmd, cwd=root, check=True, capture_output=True)
        coverage = os.path.join(root, "test", "coverage")
        if map_tables:
            full = os.path.join(coverage, "booking.md")
            text = open(full, encoding="utf-8").read()
            with open(full, "w", encoding="utf-8") as handle:
                handle.write(text.replace("\n## History", map_tables + "## History", 1))
        if areas:
            with open(os.path.join(coverage, "layer.md"), "a", encoding="utf-8") as handle:
                handle.write(areas)
        return root

    def checker(self, root, label="output"):
        proc = subprocess.run([path(CHECKER), "test"], cwd=root, capture_output=True, text=True, timeout=120)
        out = proc.stdout + proc.stderr
        for name in ("layer.md", "booking.md"):
            self.save("%s-%s" % (label, name), open(os.path.join(root, "test", "coverage", name), encoding="utf-8").read())
        self.note("$ check-coverage-maps test   (%s)\n%s\nexit %d" % (label, out, proc.returncode))
        self.save("%s.txt" % label, out)
        return proc.returncode, [l for l in out.splitlines() if l.startswith("✗")]

    def expect_problem(self, root, *words, label="output"):
        code, problems = self.checker(root, label)
        self.assertEqual(code, 1, "expected exit 1, found %d with %r" % (code, problems))
        hits = [p for p in problems if all(w in p for w in words)]
        self.assertTrue(hits, "expected a ✗ line naming %r, found %r" % (words, problems))
        return problems

    def test_well_formed_tables_and_no_tables_both_pass(self):
        """Catches: a checker that rejects either table when it is well formed, or now demands them.
        Misses: tables in a map with no Checks row."""
        code, problems = self.checker(self.sample(), "with-tables")
        self.assertEqual((code, problems), (0, []), "expected exit 0 and no ✗ line with both tables well formed")
        code, problems = self.checker(self.sample(map_tables="", areas=""), "without-tables")
        self.assertEqual((code, problems), (0, []), "expected exit 0 and no ✗ line with neither table")

    def test_malformed_not_tested_table_fails_naming_file_and_table(self):
        """Catches: a Not tested table with a wrong column passed in silence.
        Misses: a row whose words are wrong but whose shape is right."""
        self.expect_problem(self.sample(map_tables=NOT_TESTED.replace("| Why not |", "| Reason |")),
                            "booking.md", "Not tested")

    def test_malformed_areas_table_fails_naming_file_and_table(self):
        """Catches: an Areas table without its Uses column passed in silence.
        Misses: a What it is cell longer than one line of sense."""
        broken = AREAS.replace(" | Uses |", " |").replace("|---|---|---|", "|---|---|")
        broken = re.sub(r"^(\| [a-z-]+ \| [^|]+ \|) [^|\n]+ \|$", r"\1", broken, flags=re.M)
        self.expect_problem(self.sample(areas=broken), "layer.md", "Areas")

    def test_uses_naming_an_area_that_does_not_exist_fails(self):
        """Catches: a Uses cell that points at an Area with no Coverage Map.
        Misses: an Area that uses itself."""
        self.expect_problem(self.sample(areas=AREAS.replace("login: knows who you are", "payments: takes your money")),
                            "layer.md", "Areas", "payments")

    def test_areas_table_lists_every_area_exactly_once(self):
        """Catches: an Areas table that leaves out an Area with a map, or lists one twice.
        Misses: the order of its rows."""
        missing = "\n".join(l for l in AREAS.splitlines() if not l.startswith("| login "))
        self.expect_problem(self.sample(areas=missing), "Areas", "login", label="missing-login")
        doubled = AREAS + "| booking | again | — |\n"
        self.expect_problem(self.sample(areas=doubled), "Areas", "booking", label="booking-twice")

    def test_every_table_problem_is_listed_in_one_run(self):
        """Catches: a checker that stops at the first table problem.
        Misses: how the ✗ lines are ordered."""
        root = self.sample(map_tables=NOT_TESTED.replace("| Why not |", "| Reason |"),
                           areas=AREAS.replace("login: knows who you are", "payments: takes your money"))
        problems = self.expect_problem(root, "Not tested")
        self.assertTrue(any("payments" in p for p in problems), "expected the Uses problem too, found %r" % problems)

    def test_checker_passes_this_project(self):
        """Catches: this project's maps or Layer File left in a shape the checker rejects.
        Misses: whether its rows are true; the Checks below hold that."""
        proc = subprocess.run([path(CHECKER), "test"], cwd=ROOT, capture_output=True, text=True, timeout=600)
        self.save("output.txt", proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, "expected check-coverage-maps test to exit 0 here, found %d:\n%s"
                         % (proc.returncode, (proc.stdout + proc.stderr)[-3000:]))


class ThisProject(Plan39Check):
    """This project's runner, Layer File and maps (task-1.md Final Verification, items 3, 4 and 6)."""

    def test_project_runner_is_the_reference_runner_byte_for_byte(self):
        """Catches: a copy of the runner that drifted from the reference runner, or was never made.
        Misses: whether the reference runner itself is right (the runner Checks)."""
        ours, reference = path(PROJECT_RUNNER), path(REFERENCE)
        self.assertTrue(os.path.isfile(ours), "expected %s, found no such file" % PROJECT_RUNNER)
        self.assertTrue(os.path.isfile(reference), "expected %s, found no such file" % REFERENCE)
        with open(ours, "rb") as a, open(reference, "rb") as b:
            self.assertTrue(a.read() == b.read(), "expected %s to be %s byte for byte" % (PROJECT_RUNNER, REFERENCE))

    def test_layer_file_run_all_writes_a_run_record(self):
        """Catches: a Layer File whose Run all still runs unittest without the runner, or drops the checker.
        Misses: what the runner does when it runs (the whole-run proof)."""
        found = layer_value(self.require("test/coverage/layer.md"), "Run all")
        self.assertEqual(found, RUN_ALL, "expected Run all `%s`, found `%s`" % (RUN_ALL, found))

    def test_run_record_and_its_copies_are_ignored_by_git(self):
        """Catches: an Evidence folder git does not ignore, so a Run Record would reach a commit or a PR.
        Misses: files a Check writes outside the Evidence folder."""
        self.assertRegex(self.require("test/coverage/layer.md"), r"(?m)^\*\*Evidence:\*\* test/evidence/\s*$")
        for rel in ("test/evidence/run-record.json", "test/evidence/runs/20261210-120000-b1d5dae.json"):
            proc = subprocess.run(["git", "check-ignore", "-q", rel], cwd=ROOT)
            self.note("git check-ignore %s -> %d" % (rel, proc.returncode))
            self.assertEqual(proc.returncode, 0, "expected git to ignore %s" % rel)

    def old_uncovered_rows(self):
        rows = []
        for plan in OLD_MAPS:
            proc = subprocess.run(["git", "show", "%s:test/plan-%s-coverage.md" % (BEFORE_MOVE, plan)], cwd=ROOT,
                                  capture_output=True, text=True)
            if proc.returncode != 0:
                self.fail("expected to read test/plan-%s-coverage.md at %s, found: %s" % (plan, BEFORE_MOVE, proc.stderr))
            task = None
            for line in proc.stdout.splitlines():
                head = re.match(r"^## (?:Task (\d+\.\d+)|Plan)\b", line)
                if head:
                    task = head.group(1)
                    continue
                if not line.startswith("|"):
                    continue
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if re.match(r"^uncovered\b", norm(cells[-1])):
                    rows.append({"plan": plan, "task": task, "item": cells[0], "text": norm(" ".join(cells))})
        return rows

    def sorting_rows(self):
        rows = []
        header = None
        for line in self.require(SORTING).splitlines():
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None and "Leaf" in cells:
                header = cells
            elif header and not set("".join(cells)) <= set("-: "):
                rows.append(dict(zip(header, cells)))
        return rows

    def test_maps_hold_the_19_old_uncovered_rows_under_not_tested(self):
        """Catches: an old uncovered item left behind, put in the wrong Area or under the wrong label, given a
        reason other than the old one, or listed twice.
        Misses: whether each old reason is still true today."""
        old = self.old_uncovered_rows()
        self.save("old-uncovered.json", json.dumps(old, indent=1, ensure_ascii=False))
        self.assertEqual(len(old), 19, "expected the 19 uncovered rows of the old maps at %s, found %d"
                         % (BEFORE_MOVE, len(old)))
        by_label = {}
        for row in self.sorting_rows():
            for label in row.get("Label", "").split("; "):
                by_label.setdefault(label.strip(), set()).add(row.get("Area"))
        new = []
        for name in sorted(os.listdir(path("test/coverage"))):
            if name.endswith(".md") and name != "layer.md":
                header, rows = table(read("test/coverage/" + name), "Not tested")
                for row in rows:
                    new.append(dict(row, Area=name[:-3]))
        self.save("not-tested-rows.json", json.dumps(new, indent=1, ensure_ascii=False))
        ours = [r for r in new if re.search(r"\bplan (1|2|3|5)\b", r.get("Labels", ""))]
        self.assertEqual(len(ours), 19, "expected 19 Not tested rows labelled plan 1, 2, 3 or 5, found %d" % len(ours))

        def fits(o, n):
            label = "plan %s · %s" % (o["plan"], o["task"]) if o["task"] else "plan %s" % o["plan"]
            if o["task"]:
                areas = by_label.get(label, set())
            else:
                areas = by_label.get(label) or set().union(*[a for l, a in by_label.items()
                                                             if l.startswith("plan %s · " % o["plan"])])
            why = norm(n.get("Why not"))
            return (label in [l.strip() for l in n.get("Labels", "").split(";")] and n["Area"] in areas
                    and len(why) >= 20 and why in o["text"] and n.get("Requires today", "").strip() != "")

        match = {}

        def assign(i, seen):
            for j, n in enumerate(ours):
                if j not in seen and fits(old[i], n):
                    seen.add(j)
                    if j not in match or assign(match[j], seen):
                        match[j] = i
                        return True
            return False

        unmatched = [old[i] for i in range(len(old)) if not assign(i, set())]
        self.assertEqual(unmatched, [], "expected a Not tested row, in the Area plan 33 gave its Task, with its label "
                         "and its old reason as Why not, for: %s" % "; ".join(
                             "plan %s%s: %s" % (o["plan"], " · " + o["task"] if o["task"] else "", o["item"][:80])
                             for o in unmatched))

    def test_layer_file_lists_every_area_with_demo_01_uses(self):
        """Catches: a Layer File without the Areas table, an Area left out or invented, or a Uses edge of demo 01's
        map missing or worded differently.
        Misses: whether the edges between the newer Areas are right; demo 01 does not draw them."""
        text = self.require("test/coverage/layer.md")
        header, rows = table(text, "Areas")
        self.note(json.dumps(rows, indent=1, ensure_ascii=False))
        self.assertEqual(header, ["Area", "What it is", "Uses"], "expected an `## Areas` table with its three columns")
        maps = sorted(n[:-3] for n in os.listdir(path("test/coverage")) if n.endswith(".md") and n != "layer.md")
        listed = [r["Area"] for r in rows]
        self.assertEqual(sorted(listed), maps, "expected every Area with a Coverage Map listed once")
        demo = re.search(r'<script type="application/json" id="layer-data">(.*?)</script>', self.require(DEMO_01), re.S)
        edges = json.loads(demo.group(1))["map"]["edges"]
        by_area = {r["Area"]: r for r in rows}
        problems = []
        for area, row in by_area.items():
            if not row.get("What it is", "").strip():
                problems.append("%s has no What it is" % area)
            for used, _ in uses_pairs(row.get("Uses", "")):
                if used not in by_area:
                    problems.append("%s uses %s, which is not an Area" % (area, used))
        for source, target, words in edges:
            if (target, words) not in uses_pairs(by_area.get(source, {}).get("Uses", "")):
                problems.append("expected %s's Uses to hold `%s: %s`, found %r"
                                % (source, target, words, by_area.get(source, {}).get("Uses")))
        for area in ("guides", "whole-app"):
            if by_area.get(area, {}).get("Uses") != "—":
                problems.append("expected %s's Uses to be —, found %r" % (area, by_area.get(area, {}).get("Uses")))
        self.assertEqual(problems, [], "; ".join(problems))


class SkillText(Plan39Check):
    """What /cross-verification tells a Verification Handler (task-1.md Final Verification item 7; demo 05's
    Behaviors on a one-set project with no runner and on a project filed by plan)."""

    def paragraphs(self, rel):
        return [p for p in re.split(r"\n\s*\n|\n(?=\s*(?:\d+\.|\*) )", self.require(rel)) if p.strip()]

    def has(self, rel, *needles):
        hits = [p for p in self.paragraphs(rel) if all(re.search(n, p, re.I | re.S) for n in needles)]
        self.note("%s, a paragraph with %r: %s" % (rel, needles, ("found: %r" % hits[0][:400]) if hits else "NONE"))
        return bool(hits)

    def test_skill_adds_a_runner_to_a_one_set_project_and_points_run_all_to_it(self):
        """Catches: a skill that never adds the runner, adds it without changing Run all, gives it to a project filed
        by plan, or leaves it out of the commit.
        Misses: whether an agent following it really does so; that needs a live run."""
        problems = []
        if not self.has(SKILL, r"templates/runners/unittest-record-run\.py", r"record_run\.py", r"Run all",
                        r"templates/run-record\.md", r"\bcommit", r"one-set|one set", r"no runner|none"):
            problems.append("SKILL.md: no step that adds the unittest runner, or one meeting templates/run-record.md, "
                            "to a one-set project with none, points Run all at it and commits both")
        if not self.has(SKILL, r"filed by plan", r"no runner|never gets? a runner|without a runner"):
            problems.append("SKILL.md: nothing says a project filed by plan gets no runner")
        if not self.has(ONE_SET, r"runner", r"Run all"):
            problems.append("one-set.md: no step that adds the runner and points Run all at it")
        if not self.has(FROM_SCRATCH, r"runner", r"Run all"):
            problems.append("from-scratch.md: no step that adds the runner and points Run all at it")
        self.assertEqual(problems, [], "; ".join(problems))

    def test_skill_fills_not_tested_and_areas(self):
        """Catches: a skill that names neither table, so a Handler leaves an uncovered item off the page and the
        map of the parts empty.
        Misses: the words a Handler writes in them."""
        problems = []
        for rel in (SKILL, ONE_SET, FROM_SCRATCH):
            for name in ("Not tested", "Areas"):
                if not re.search(r"`## %s`" % name, self.require(rel)):
                    problems.append("%s does not name the `## %s` table" % (rel, name))
        if not self.has(SKILL, r"`## Not tested`", r"final verification|uncovered", r"no Check"):
            problems.append("SKILL.md: nothing says an item given no Check goes under `## Not tested`")
        self.assertEqual(problems, [], "; ".join(problems))

    def test_skill_writes_catches_and_misses_for_every_check_it_adds_or_changes(self):
        """Catches: a skill that never asks for Catches and Misses, or asks only for new Checks.
        Misses: whether each sentence a Handler writes is true."""
        step = section(self.require(SKILL), r"^5\. Update The Verification Layer$", level=2) or ""
        self.assertContainsAll(step, [r"`Catches: …`|`Catches:`", r"`Misses: …`|`Misses:`",
                                      r"every Check (you|it) adds? or changes?"], "SKILL.md step 5")

    def test_projects_filed_by_plan_get_no_runner(self):
        """Catches: the playbook for projects filed by plan telling a Handler to add a runner or a Run Record.
        Misses: a Handler that adds one anyway."""
        text = self.require(FROM_EXISTING)
        found = re.findall(r"[^.\n]*(?:record_run|record-run|run-record|Run Record)[^.\n]*", text, re.I)
        self.assertEqual(found, [], "expected from-existing.md to say nothing of a runner, found %r" % found)
