"""Task 33.3: the move itself (plan/plan-33/task-3.md, demo 02's spec and the plan's Final Verification).

These Checks are `run-only · plan 33`: they read this project's own move while plan 33 runs, so each is run-scoped and
goes quiet once plan 33 is done. They run check-move and check-coverage-maps on the real project, read the Layer File,
the Area maps and plan/plan-33/sorting.md, and compare moved files with the commit before Task 33.2."""
import os
import re
import subprocess
import sys
import time
import unittest

from test.helpers.base import EVIDENCE, ROOT, read, run_scoped
from test.plan_33 import (CHECK_MOVE, CHECKER, FRESH, SORTING, Plan33Check, before_33_2, git, module_path,
                          sorting_rows)

LEAF_COUNTS = (("moved", "moved"), ("sorted in", "sorted in"), ("moved not run", "moved, not run"),
               ("repaired", "repaired"), ("last result", "last result"), ("removed", "removed"),
               ("real bugs?", "real bug"), ("unclear", "unclear"))
OLD_PATH = re.compile(r"test/plan_\d+/|test\.plan_\d+\.|plan-\d+-coverage\.md")


def maps():
    """{map file: (Checks rows, History rows)} of every Area map in test/coverage/."""
    folder = os.path.join(ROOT, "test", "coverage")
    out = {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not name.endswith(".md") or name == "layer.md":
            continue
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        parts = text.split("\n## History", 1)
        out[name] = (sorting_rows(parts[0])[1], sorting_rows(parts[1] if len(parts) > 1 else "")[1])
    return out


def layer_value(key):
    hit = re.search(r"^\*\*%s:\*\* *`([^`]+)`" % re.escape(key), read("test/coverage/layer.md") or "", re.M)
    return hit.group(1) if hit else None


class MoveCheck(Plan33Check):
    GROUP = "task-3"

    def rows(self):
        return sorting_rows(self.require(SORTING))[1]

    def before(self):
        commit = before_33_2()
        if commit is None:
            self.fail("Task 33.2 has no commit yet, so there is no commit before the move to compare with")
        return commit


class TheMove(MoveCheck):

    @run_scoped
    def test_check_move_passes_with_0_missing_and_numbers_that_add_up(self):
        """Task 33.3 Final Verification; the plan's check-move item; Must-haves 1 and 2: `check-move test --before
        <commit before 33.2> --table plan/plan-33/sorting.md` exits 0, prints 0 missing, and its numbers, one per leaf
        of demo 01, add up to the old count, which is the sorting table's row count."""
        self.assertTrue(os.path.isfile(os.path.join(ROOT, CHECK_MOVE)), "%s does not exist" % CHECK_MOVE)
        rows = self.rows()
        proc = subprocess.run([os.path.join(ROOT, CHECK_MOVE), "test", "--before", self.before(), "--table", SORTING],
                              cwd=ROOT, capture_output=True, text=True, timeout=7200)
        out = proc.stdout + proc.stderr
        self.save("check-move.txt", out)
        self.note("exit %d\n%s" % (proc.returncode, out[-4000:]))
        self.assertEqual(proc.returncode, 0, out[-4000:])
        line = next((l.strip() for l in out.splitlines() if l.strip().startswith("✓")), "")
        total = re.match(r"✓ (\d+) old Checks: ", line)
        self.assertTrue(total, "no ✓ line with the old count:\n%s" % out[-2000:])
        self.assertIn("0 missing", line)
        terms = {}
        for word, leaf in LEAF_COUNTS:
            hit = re.search(r"(\d+) %s(,| ·|$)" % word, line)
            self.assertTrue(hit, "no number for %r in %r" % (word, line))
            terms[leaf] = int(hit.group(1))
        self.assertEqual(sum(terms.values()), int(total.group(1)), line)
        self.assertEqual(int(total.group(1)), len(rows), "the old count is the sorting table's row count")
        for leaf, n in terms.items():
            self.assertEqual(n, len([r for r in rows if r["Leaf"] == leaf]), "%s: check-move and the table" % leaf)

    @run_scoped
    def test_check_coverage_maps_passes(self):
        """The plan's Final Verification and Task 33.3's: `check-coverage-maps test` exits 0."""
        proc = subprocess.run([sys.executable, os.path.join(ROOT, CHECKER), "test"], cwd=ROOT, capture_output=True,
                              text=True, timeout=1800)
        self.note(proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    @run_scoped
    def test_test_has_the_one_set_and_nothing_filed_by_plan(self):
        """The plan's Final Verification and demo 02's Behavior 1: no `plan_<n>/` folder and no `plan-<n>-coverage.md`
        in test/; `coverage/layer.md` and one `coverage/<area>.md` per Area folder, each Area folder with an
        `__init__.py` (so discover still collects its Checks)."""
        home = os.path.join(ROOT, "test")
        names = sorted(os.listdir(home))
        left = [n for n in names if re.fullmatch(r"plan_\d+|plan-\d+-coverage\.md", n)]
        self.note("test/: %r\nleft filed by plan: %r" % (names, left))
        self.assertEqual(left, [])
        self.assertTrue(os.path.isfile(os.path.join(home, "coverage", "layer.md")), "test/coverage/layer.md")
        areas = {n[:-3] for n in os.listdir(os.path.join(home, "coverage")) if n.endswith(".md") and n != "layer.md"}
        folders = {r["Area"] for r in self.rows() if r["Leaf"] not in ("removed", "last result", "sorted in")}
        self.assertTrue(folders <= areas, "Areas with no map: %r" % sorted(folders - areas))
        for area in sorted(folders):
            init = os.path.join(home, area.replace("-", "_"), "__init__.py")
            self.assertTrue(os.path.isfile(init), "%s has no __init__.py" % os.path.relpath(init, ROOT))

    @run_scoped
    def test_layer_file_shape_and_run_all(self):
        """Task 33.3 How: `Run all` is `python3 -m unittest discover -s test -t . && skills/cross-verification/tools/
        check-coverage-maps test`."""
        self.assertEqual(layer_value("Run all"),
                         "python3 -m unittest discover -s test -t . && skills/cross-verification/tools/"
                         "check-coverage-maps test")

    @run_scoped
    def test_list_all_prints_every_check_the_table_keeps_and_no_other(self):
        """Task 33.3 Final Verification: the Layer File's `List all` prints every Check that sorting.md does not remove
        (the unittest ids and the proof-run Checks), and no other, apart from plan 33's own Checks, which the maps label
        `plan 33`."""
        command = layer_value("List all")
        self.assertTrue(command, "the Layer File has no List all command")
        proc = subprocess.run(command, shell=True, cwd=ROOT, capture_output=True, text=True, timeout=1800,
                              env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        listed = [l.strip() for l in proc.stdout.splitlines() if l.strip()]
        self.save("list-all.txt", proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, proc.stderr[-2000:])

        def key(entry):
            file, _, name = entry.partition("::")
            return file, name.split(".")[-1] if name else ""

        kept = set()
        for row in self.rows():
            if row["Leaf"] in ("removed", "last result"):
                continue
            old = row["Old Check"]
            kept.add((row["New file"], "" if old.endswith(".py") or "/" in old else old.split(".")[-1]))
        # This plan's own Checks of 33.2 and 33.3 were written after the commit the table counts, so the table cannot
        # hold them; they are the only other Checks allowed, in files named test_plan_33_*.
        own = {key(r["Check"]) for checks, _ in maps().values() for r in checks
               if re.search(r"plan 33\b", r["Labels"]) and os.path.basename(r["Check"].split("::")[0]).startswith(
                   "test_plan_33_")}
        got = {key(e) for e in listed}
        missing = sorted(kept - got)
        other = sorted(got - kept - own)
        self.note("listed %d, kept by the table %d\nmissing: %r\nother: %r" % (len(got), len(kept), missing, other))
        self.assertEqual((missing, other), ([], []))

    @run_scoped
    def test_verify_skill_names_no_old_path(self):
        """Task 33.3 Final Verification: no line of `.claude/skills/verify-cross-skills/SKILL.md` names an old path."""
        lines = [l for l in self.require(".claude/skills/verify-cross-skills/SKILL.md").splitlines()
                 if OLD_PATH.search(l)]
        self.note(lines)
        self.assertEqual(lines, [])

    @run_scoped
    def test_no_guide_or_skill_line_names_a_moved_path(self):
        """Demo 02's Rules: every guide or skill line that names a moved path is updated in the move (the verify skill's
        features too). Plan files and bug-report.md are records and keep their old paths; move.md's own examples are
        the method, not this project."""
        proc = subprocess.run(["git", "grep", "-n", "-E", r"test/plan_[0-9]+/|test\.plan_[0-9]+\.|plan-[0-9]+-coverage\.md",
                               "--", ".", ":!plan/", ":!test/", ":!bug-report.md", ":!.claude/worktrees/",
                               ":!skills/cross-verification/playbooks/move.md"],
                              cwd=ROOT, capture_output=True, text=True)
        hits = proc.stdout.splitlines()
        self.note("\n".join(hits))
        self.assertEqual(hits, [])

    @run_scoped
    def test_shared_helpers_moved_to_helpers_unchanged_but_imports(self):
        """Demo 02's Rules and Example: a per-plan `__init__.py` with shared helpers becomes `test/helpers/plan_<n>.py`,
        unchanged except its own imports, and `from test.plan_1 import ...` becomes `from test.helpers.plan_1 import
        ...`."""
        before = self.before()
        inits = [f for f in git(ROOT, "ls-tree", "-r", "--name-only", before, "--", "test").split()
                 if re.fullmatch(r"test/plan_\d+/__init__\.py", f)]
        problems = []
        for rel in inits:
            old = git(ROOT, "show", "%s:%s" % (before, rel))
            if not old.strip():
                continue
            new_rel = "test/helpers/plan_%s.py" % re.search(r"plan_(\d+)", rel).group(1)
            new = read(new_rel)
            if new is None:
                problems.append("%s: no %s" % (rel, new_rel))
                continue
            changed = [l for l in set(old.splitlines()) ^ set(new.splitlines()) if not re.match(r"\s*(import|from)\s", l)]
            if changed:
                problems.append("%s -> %s: lines other than imports changed: %r" % (rel, new_rel, changed[:5]))
        self.note("\n".join(problems))
        self.assertTrue(inits)
        self.assertEqual(problems, [])
        users = subprocess.run(["git", "grep", "-l", "-E", r"from test\.plan_[0-9]+ import|import test\.plan_[0-9]+",
                                "--", "test"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        self.assertEqual([u for u in users if not u.startswith("test/fixtures/")], [], "imports of old plan packages")

    @run_scoped
    def test_modules_that_are_not_checks_go_with_their_checks(self):
        """Demo 02's Rules: `plan_5_research_run.py`, `plan_5_research_run_checks.py`, `plan_20_words_run.py` and
        `plan_20_fake_gh.py` sit in Area folders, and `words_run` names the moved `fake_gh` path."""
        found = {}
        for top, _, files in os.walk(os.path.join(ROOT, "test")):
            for name in files:
                if name in ("plan_5_research_run.py", "plan_5_research_run_checks.py", "plan_20_words_run.py",
                            "plan_20_fake_gh.py"):
                    found[name] = os.path.relpath(os.path.join(top, name), ROOT)
        self.note(found)
        self.assertEqual(sorted(found), sorted(["plan_5_research_run.py", "plan_5_research_run_checks.py",
                                                "plan_20_words_run.py", "plan_20_fake_gh.py"]))
        for rel in found.values():
            self.assertRegex(rel, r"^test/[a-z_]+/plan_\d+_\w+\.py$")
        words = self.require(found["plan_20_words_run.py"])
        self.assertIn(found["plan_20_fake_gh.py"], words)
        self.assertNotIn("test/plan_20/", words)

    @run_scoped
    def test_moved_evidence_lands_in_its_area_and_ordinary_evidence_stays(self):
        """Demo 02's Rules and Task 33.3's How: a moved Check writes Evidence to `test/evidence/<area>/<check>/`, the
        Area read from its folder; an ordinary test that stays where it is keeps
        `test/evidence/plan-<PLAN>/<GROUP>/<check>/`. Runs one of each and looks for the log it just wrote."""
        moved = next((r for r in self.rows() if r["Leaf"] == "moved" and
                      r["Old Check"].startswith("test.plan_1.test_task_2_skill.")), None)
        self.assertIsNotNone(moved, "no moved plan 1 skill Check in the table")
        cls_test = ".".join(moved["Old Check"].split(".")[-2:])
        folder = moved["New file"].split("/")[1]
        ordinary = "test.test_work_like_a_professional.TestWorkLikeAProfessional.test_no_principle_reads_it"
        cases = [(moved["New file"][:-3].replace("/", ".") + "." + cls_test,
                  [os.path.join(EVIDENCE, a, cls_test.split(".")[-1]) for a in (folder, folder.replace("_", "-"))]),
                 (ordinary, [os.path.join(EVIDENCE, "plan-23", "task-4", "test_no_principle_reads_it")])]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for test_id, places in cases:
            start = time.time() - 1
            proc = subprocess.run([sys.executable, "-m", "unittest", test_id], cwd=ROOT, capture_output=True,
                                  text=True, env=env, timeout=600)
            self.note("$ python3 -m unittest %s\n%s" % (test_id, proc.stderr[-1500:]))
            fresh = [p for p in places if os.path.isfile(os.path.join(p, "log.txt"))
                     and os.path.getmtime(os.path.join(p, "log.txt")) >= start]
            self.note("Evidence written: %r of %r" % (fresh, places))
            self.assertTrue(fresh, "%s wrote no Evidence in %r" % (test_id, places))


class Leaves(MoveCheck):
    """Demo 01's eight leaves as the maps record them after the move (history rows in plan 32's shape, By `plan 33`)."""

    def history(self):
        return [(name, row) for name, (_, rows) in maps().items() for row in rows]

    def checks(self):
        return [(name, row) for name, (rows, _) in maps().items() for row in rows]

    def rows_of(self, *leaves):
        return [r for r in self.rows() if r["Leaf"] in leaves]

    def name_of(self, row):
        old = row["Old Check"]
        return old if old.endswith(".py") or "/" in old else ".".join(old.split(".")[-2:])

    def names(self, row, check):
        """True when a map's Check cell is this old Check: its module path (a proof-run module), or a path ending in
        `::<Class>.<test>` or `::<test>`."""
        name = self.name_of(row)
        if name.endswith(".py"):
            return check in (name, row["New file"])
        method = name.split(".")[-1]
        return re.search(r"::(%s|%s)$" % (re.escape(name), re.escape(method)), check) is not None

    def find(self, what, row, where=None):
        return [(m, h) for m, h in self.history() if h.get("What happened") == what and h.get("By") == "plan 33"
                and self.names(row, h.get("Check", "")) and (where is None or re.search(where, h.get("Why", "")))]

    @run_scoped
    def test_moved_checks_have_a_moved_in_row_linking_the_old_map(self):
        """Demo 01 leaf 4 and demo 02's Rules: a `moved in` row, By `plan 33`, Why `from <old path>::<test name>, map
        <old map>@<commit>` (the map part when the plan had one), and the plan label on its Checks row."""
        before = self.before()
        old_maps = set(git(ROOT, "ls-tree", "--name-only", before, "--", "test/").split())
        bad = []
        for row in self.rows_of("moved", "repaired", "moved, not run", "real bug", "unclear"):
            old_path = module_path(row["Old Check"])
            plan = re.search(r"plan[_-](\d+)", old_path)
            had_map = plan and "test/plan-%s-coverage.md" % plan.group(1) in old_maps
            pattern = r"^from %s(::\S+)?(, map test/plan-\d+-coverage\.md@[0-9a-f]{7,40})%s" % (
                re.escape(old_path), "" if had_map else "?")
            if not self.find("moved in", row, pattern):
                bad.append("%s: no moved in row from %s" % (row["Old Check"], old_path))
            labels = [c.get("Labels", "") for _, c in self.checks() if c.get("Check", "").startswith(row["New file"])
                      and self.names(row, c.get("Check", ""))]
            if not any(row["Label"] in l for l in labels):
                bad.append("%s: its Checks row does not carry %r" % (row["Old Check"], row["Label"]))
        self.note("\n".join(bad))
        self.assertEqual(bad, [])

    @run_scoped
    def test_ordinary_tests_stay_unchanged_with_a_sorted_in_row(self):
        """Demo 01 leaf 1: the file stays where it is, unchanged, and gets a `sorted in` row."""
        before = self.before()
        bad = []
        for row in self.rows_of("sorted in"):
            rel = module_path(row["Old Check"])
            diff = subprocess.run(["git", "diff", "--quiet", before, "--", rel], cwd=ROOT)
            if diff.returncode != 0 or not os.path.isfile(os.path.join(ROOT, rel)):
                bad.append("%s changed or moved" % rel)
            if not self.find("sorted in", row):
                bad.append("%s: no sorted in row" % row["Old Check"])
        self.note("\n".join(bad))
        self.assertEqual(sorted(set(bad)), [])

    @run_scoped
    def test_gone_checks_are_deleted_with_their_row_and_reason(self):
        """Demo 01 leaves 2 and 7: a run-only Check of a finished plan and a Check whose subject is gone are deleted,
        and their Area gets a `last result` or `removed` row whose Why gives the reason."""
        bad = []
        for row in self.rows_of("removed", "last result"):
            what = row["Leaf"]
            hits = self.find(what, row)
            if not hits or not all(len(h["Why"].split()) >= 4 for _, h in hits):
                bad.append("%s: no %s row with a reason" % (row["Old Check"], what))
            siblings = {r["New file"] for r in self.rows() if r["New file"]
                        and module_path(r["Old Check"]) == module_path(row["Old Check"])} | {module_path(row["Old Check"])}
            if any(any(c.get("Check", "").startswith(s) for s in siblings) and self.names(row, c.get("Check", ""))
                   for _, c in self.checks()):
                bad.append("%s: still in a Checks table" % row["Old Check"])
        self.note("\n".join(bad))
        self.assertEqual(bad, [])

    @run_scoped
    def test_repaired_checks_have_a_repaired_and_a_moved_in_row(self):
        """Demo 01 leaf 6."""
        bad = [r["Old Check"] for r in self.rows_of("repaired") if not self.find("repaired", r)]
        self.assertEqual(bad, [], "repaired Checks with no repaired row")

    @run_scoped
    def test_unclear_checks_say_unclear_and_why_in_their_moved_in_row(self):
        """Demo 01 leaf 8."""
        bad = [r["Old Check"] for r in self.rows_of("unclear") if not self.find("moved in", r, r"(?i)unclear")]
        self.assertEqual(bad, [])

    @run_scoped
    def test_real_bugs_move_unchanged_and_stay_red(self):
        """Demo 01 leaf 5: a real bug moves unchanged (only allowed lines differ, which check-move proves) and still
        fails, since the bug is not fixed in the move. (An unclear one moves unchanged too; check-move proves that.)"""
        ids = []
        for row in self.rows_of("real bug"):
            ids.append(row["New file"][:-3].replace("/", ".") + "." + ".".join(row["Old Check"].split(".")[-2:]))
        for test_id in ids:
            proc = subprocess.run([sys.executable, "-m", "unittest", test_id], cwd=ROOT, capture_output=True,
                                  text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), timeout=600)
            self.note("%s: exit %d" % (test_id, proc.returncode))
            self.assertNotEqual(proc.returncode, 0, "%s passes, so the bug was fixed in the move" % test_id)


class FreshCheck(MoveCheck):

    @run_scoped
    def test_fresh_agent_report_has_no_open_point_and_broke_every_file_changed_beyond_imports(self):
        """Task 33.3 Final Verification and the plan's How: the fresh agent's report has no open point, and every moved
        file whose diff goes beyond `import` lines (each such file has a `repaired` row, which check-move enforces) is
        named in the fresh agent's Evidence in plan/plan-33/evidence/fresh-check/ next to a break and a failure."""
        report = self.require(FRESH + "/report.md")
        self.assertRegex(report, r"(?im)^\W*open points?:\s*(none|0)\b")
        before = self.before()
        texts = {}
        for top, _, files in os.walk(os.path.join(ROOT, FRESH)):
            for f in files:
                texts.setdefault(top, []).append(open(os.path.join(top, f), encoding="utf-8", errors="replace").read())
        proven = ["\n".join(v) for v in texts.values() if re.search(r"(?m)^(diff --git|--- )", "\n".join(v))
                  and re.search(r"(?m)^(FAIL|ERROR): |FAILED \(", "\n".join(v))]
        unproven = []
        for row in self.rows():
            if not row["New file"] or row["Leaf"] == "sorted in":
                continue
            old = module_path(row["Old Check"])
            old_text = subprocess.run(["git", "show", "%s:%s" % (before, old)], cwd=ROOT, capture_output=True,
                                      text=True).stdout.splitlines()
            new_text = (read(row["New file"]) or "").splitlines()
            beyond = [l for l in set(old_text) ^ set(new_text) if l.strip() and not re.match(r"\s*(import|from)\s", l)]
            if beyond and not any(row["New file"] in text or os.path.basename(old) in text for text in proven):
                unproven.append(row["New file"])
        unproven = sorted(set(unproven))
        self.note("moved files changed beyond imports with no break Evidence: %r" % unproven)
        self.assertEqual(unproven, [])


if __name__ == "__main__":
    unittest.main()
