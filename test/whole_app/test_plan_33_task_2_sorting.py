"""Task 33.2: the sorting table and the repairs (plan/plan-33/task-2.md, task-2-demos/01-sorting-table.spec.md, demo 01's
spec, and the Rules and Examples of demo 02's spec that say where each Check goes).

The old Checks are listed, not run, in a throwaway copy of the commit before Task 33.2 (PLAN33_BEFORE, else the first
parent of the earliest commit whose subject names `(33.2)`): every test the old whole-layer run collects, plus every
`test.plan_5.research_run_checks` test, plus the proof-run modules the plan names. Running them twice is
`check-move`'s job (test_task_3_move.py)."""
import os
import re
import subprocess
import sys
import unittest

from test.helpers.base import ROOT, read, run_scoped
from test.helpers.plan_33 import (BEFORE_WORDS, COLUMNS, FRESH, LEAVES, PROOF_RUN_CHECKS, PROOF_RUN_MODULES, SORTING,
                          Plan33Check, before_33_2, expected_label, module_path, old_checks_at, sorting_rows)

NEEDS_A_NEW_FILE = ("sorted in", "moved, not run", "moved", "real bug", "repaired", "unclear")
NEEDS_A_REASON = tuple(l for l in LEAVES if l != "moved")
_OLD = {}


def old_checks():
    """The old Checks at the commit before 33.2, listed once per run of the layer."""
    commit = before_33_2()
    if commit is None:
        raise AssertionError("Task 33.2 has no commit yet (no commit subject names `(33.2)`), so there is no count to "
                             "compare plan/plan-33/sorting.md with")
    if commit not in _OLD:
        _OLD[commit] = old_checks_at(commit)
    return commit, _OLD[commit]


def plain(old):
    """An Old Check as the table may write it: a unittest id stays as it is; a proof-run module, as a path or dotted,
    becomes its path."""
    if old.endswith(".py"):
        return old
    parts = old.split(".")
    if len(parts) >= 3 and parts[-2][:1].isupper():
        return old
    return "/".join(parts) + ".py"


class SortingCheck(Plan33Check):
    GROUP = "task-2"

    def setUp(self):
        super().setUp()
        self.columns, self.rows = sorting_rows(self.require(SORTING))
        self.save("sorting.md", self.require(SORTING))

    def by_old(self):
        return {plain(r["Old Check"]): r for r in self.rows}


class SortingTable(SortingCheck):

    def test_columns_are_the_seven_in_order(self):
        """Spec Rules: `Old Check`, `Before`, `Leaf`, `Area`, `New file`, `Label`, `Reason`."""
        self.assertEqual(self.columns, COLUMNS)

    def test_one_row_per_old_check_and_nothing_else(self):
        """Spec Behavior 1, the Sub-plan's Final Verification and demo 01's Rules: the table's rows are exactly the old
        whole-layer count plus the proof-run Checks of the day (Must-have 1)."""
        commit, (ids, files) = old_checks()
        olds = [plain(r["Old Check"]) for r in self.rows]
        dupes = sorted({o for o in olds if olds.count(o) > 1})
        expected = set(ids)
        proof_modules = {f for f in files if re.match(r"(test/plan_\d+/|plan/plan-\d+/run/)(?!test_)\w+\.py$", f)
                         and not f.endswith("__init__.py")}
        self.note("commit before 33.2: %s; %d old Checks listed; proof-run candidates: %r"
                  % (commit, len(expected), sorted(proof_modules)))
        missing = sorted(expected - set(olds))
        for module in PROOF_RUN_MODULES:
            name = os.path.basename(module)[:-3]
            in_table = module in olds or any(o.startswith(module_path_prefix(module)) or "%s." % name in o
                                             for o in olds)
            if module in files and not in_table:
                missing.append(module)
        extra = sorted(o for o in set(olds) - expected
                       if not (o in proof_modules or any(o.startswith(module_path_prefix(m)) for m in proof_modules)))
        self.note("rows: %d\nmissing: %r\nextra: %r\nduplicates: %r" % (len(self.rows), missing, extra, dupes))
        self.assertEqual((missing, extra, dupes), ([], [], []), "missing, extra and duplicated rows")

    def test_every_row_has_a_leaf_a_before_word_and_a_reason(self):
        """Spec Rules and the Sub-plan's Final Verification: a leaf of demo 01, a Before word, a reason for every leaf
        but `moved`, an empty New file for a removed Check and a New file for every Check that stays."""
        bad = []
        for row in self.rows:
            old, leaf, before = row["Old Check"], row["Leaf"], row["Before"]
            if leaf not in LEAVES:
                bad.append("%s: leaf %r" % (old, leaf))
            if before not in BEFORE_WORDS:
                bad.append("%s: Before %r" % (old, before))
            if leaf in NEEDS_A_REASON and not row["Reason"]:
                bad.append("%s: %s with no reason" % (old, leaf))
            if leaf == "removed" and row["New file"]:
                bad.append("%s: removed, but has a New file" % old)
            if leaf in NEEDS_A_NEW_FILE and not row["New file"]:
                bad.append("%s: %s, but has no New file" % (old, leaf))
        self.note("\n".join(bad))
        self.assertEqual(bad, [])

    def test_a_broken_check_is_never_simply_moved(self):
        """Demo 01 and the plan's Final Verification: a Check that failed, or passed one run and failed the other, is
        repaired, removed, kept as a real bug or kept as unclear, never just `moved`. The one exception is a Check red
        at the count only because its own plan was still being built (its plan file at that commit is not `done`):
        it moves as it is, and its Reason says so."""
        commit, _ = old_checks()
        bad = []
        for r in self.rows:
            if r["Before"] not in ("fail", "flaky") or r["Leaf"] != "moved":
                continue
            plan = re.match(r"test/plan_(\d+)/", module_path(r["Old Check"]))
            status = subprocess.run(["git", "show", "%s:plan/plan-%s.md" % (commit, plan.group(1))], cwd=ROOT,
                                    capture_output=True, text=True).stdout if plan else ""
            building = plan and status and not re.search(r"\*\*Status:\*\*\s*done", status)
            if r["Before"] == "flaky" or not building or not re.search(r"(?i)plan \d+.{0,80}(not done|being built|"
                                                                      r"in progress|still)", r["Reason"]):
                bad.append(r["Old Check"])
        self.assertEqual(bad, [])

    def test_gone_and_unclear_rows_say_what_the_check_was_about(self):
        """Spec Behavior 2 and demo 01's Rules: a `removed`, `last result` or `unclear` row says in plain words what the
        Check was about and why it is gone or unclear."""
        thin = [r["Old Check"] for r in self.rows
                if r["Leaf"] in ("removed", "last result", "unclear") and len(r["Reason"].split()) < 6]
        self.assertEqual(thin, [], "reasons too short to say what the Check was about and why")

    def test_a_flaky_check_is_always_repaired(self):
        """Spec Rules and demo 01's Rules: `flaky` (passed one run, failed the other) is sorted `repaired`."""
        self.assertEqual([r["Old Check"] for r in self.rows if r["Before"] == "flaky" and r["Leaf"] != "repaired"], [])

    def test_labels_follow_the_rule(self):
        """Spec Rules and demo 02's Rules: a Check filed by plan gets `plan <n> · <n>.<task>` from its old file (or
        `plan <n>`); an ordinary test gets its label from its class's PLAN and GROUP when PLAN is a plan number, else
        from the plan its first commit names, else `by hand`."""
        commit, (ids, _) = old_checks()
        wrong = []
        for row in self.rows:
            if row["Leaf"] in ("removed", "last result"):
                continue
            want = expected_label(row["Old Check"], ids.get(row["Old Check"]), commit)
            plan = re.match(r"plan (\d+)", want)
            # A run-scoped guard of a plan still being built is labelled run-only (SKILL.md, Red first).
            run_only = plan and row["Label"] == "run-only · plan %s" % plan.group(1)
            if row["Label"] != want and not run_only:
                wrong.append("%s: %r, the rule gives %r" % (row["Old Check"], row["Label"], want))
        self.note("\n".join(wrong))
        self.assertEqual(wrong, [])

    def test_files_move_whole_into_their_area_folder_with_their_new_names(self):
        """Demo 02's Rules: a file moves whole (never split) into `test/<area with - as _>/`, renamed
        `test_plan_<n>_<old name without test_>.py`; a module discover does not collect becomes `plan_<n>_<old name>`;
        an ordinary test stays where it is."""
        wrong = []
        new_of = {}
        for row in self.rows:
            if not row["New file"]:
                continue
            old = module_path(row["Old Check"])
            new_of.setdefault(old, set()).add(row["New file"])
            folder = re.match(r"test/plan_(\d+)/(.+)$", old)
            if row["Leaf"] == "sorted in" or not folder:
                if row["New file"] != old and not folder:
                    wrong.append("%s: an ordinary test, but its New file is %s" % (old, row["New file"]))
                continue
            n, name = folder.groups()
            area = "test/%s/" % row["Area"].replace("-", "_")
            new_name = ("test_plan_%s_%s" % (n, name[len("test_"):])) if name.startswith("test_") else \
                "plan_%s_%s" % (n, name)
            if row["New file"] != area + new_name:
                wrong.append("%s: New file %s, the rule gives %s" % (old, row["New file"], area + new_name))
        split = {old: sorted(news) for old, news in new_of.items() if len(news) > 1}
        self.note("wrong: %r\nsplit: %r" % (wrong, split))
        self.assertEqual((wrong, split), ([], {}))


def module_path_prefix(module):
    """`test/plan_5/research_run_checks.py` -> `test.plan_5.research_run_checks.`, for rows that name its tests."""
    return module[:-3].replace("/", ".") + "."


class Examples(SortingCheck):
    """The Examples of the sorting table's spec, demo 01's spec and demo 02's spec, as they apply to the real count."""

    def row(self, old):
        rows = [r for r in self.rows if r["Old Check"] == old]
        self.assertEqual(len(rows), 1, "one row for %s" % old)
        return rows[0]

    def test_plan_2_guard_is_last_result_in_guides(self):
        row = self.row("test.plan_2.test_task_5_docs.Docs.test_guard_build_py_leaves_existing_svgs_byte_identical")
        self.assertEqual((row["Before"], row["Leaf"], row["Area"], row["New file"], row["Label"]),
                         ("skipped", "last result", "guides", "", "run-only · plan 2"))

    def test_decision_tree_template_checks_repaired_into_cross_plan(self):
        """Sorting spec Example 1: a broken plan 3 template Check that opens a demo deleted in 4e91c8f is repaired,
        in `cross-plan`, as `test/cross_plan/test_plan_3_task_1_template.py`, `plan 3 · 3.1`, and its reason names the
        deleted file and the commit."""
        rows = [r for r in self.rows if r["Old Check"].startswith("test.plan_3.test_task_1_template.")
                and r["Leaf"] == "repaired"]
        self.assertTrue(rows, "no plan 3 template Check is repaired")
        for row in rows:
            self.assertEqual((row["Area"], row["New file"], row["Label"]),
                             ("cross-plan", "test/cross_plan/test_plan_3_task_1_template.py", "plan 3 · 3.1"))
            self.assertRegex(row["Reason"], r"plan/plan-3/.*4e91c8f|4e91c8f.*plan/plan-3/")

    def test_run_scoped_guards_of_finished_plans_get_last_result(self):
        """Demo 01 Example: the run-scoped guards of plans 1, 2, 3 and 5, skipped because their plan is done, are
        removed with a `last result` row."""
        rows = [r for r in self.rows if re.match(r"test\.plan_[1235]\.", r["Old Check"]) and r["Before"] == "skipped"]
        self.assertTrue(rows)
        self.assertEqual([r["Old Check"] for r in rows if r["Leaf"] != "last result"], [])

    def test_research_run_checks_and_words_run_are_moved_not_run(self):
        """Demo 01 Example and Rules: each `test.plan_5.research_run_checks` test and `test/plan_20/words_run.py`."""
        rows = [r for r in self.rows if r["Old Check"].startswith(PROOF_RUN_CHECKS + ".")
                or plain(r["Old Check"]) == "test/plan_20/words_run.py"]
        self.assertGreater(len(rows), 1)
        self.assertEqual([r["Old Check"] for r in rows if r["Leaf"] != "moved, not run"], [])

    def test_ordinary_tests_are_sorted_in(self):
        """Demo 01 Example and Rules: `test/test_*.py`, `test/hooks/*` and `plan/plan-22/run/install_test.py` stay
        where they are, `sorted in`."""
        rows = [r for r in self.rows if re.match(r"test\.(test_\w+|hooks\.test_\w+)\.", r["Old Check"])
                or module_path(r["Old Check"]).startswith("plan/plan-22/run/install_test")
                or plain(r["Old Check"]) == "plan/plan-22/run/install_test.py"]
        self.assertTrue(rows)
        self.assertEqual([r["Old Check"] for r in rows if r["Leaf"] != "sorted in"], [])

    def test_switcher_is_sorted_in_cross_prototype_as_plan_19_task_2(self):
        """Demo 02 Example: `test/test_switcher.py` stays, in `coverage/cross-prototype.md`, label `plan 19 · 19.2`."""
        rows = [r for r in self.rows if r["Old Check"].startswith("test.test_switcher.")]
        self.assertTrue(rows)
        self.assertEqual({(r["Leaf"], r["Area"], r["New file"], r["Label"]) for r in rows},
                         {("sorted in", "cross-prototype", "test/test_switcher.py", "plan 19 · 19.2")})

    def test_plan_1_skill_check_moves_to_cross_research(self):
        """Demo 02 Example: `test/plan_1/test_task_2_skill.py::SkillFile.test_input_lists_exactly_the_five_labels_with_
        their_rules` moves to `test/cross_research/test_plan_1_task_2_skill.py`, label `plan 1 · 1.2`."""
        row = self.row("test.plan_1.test_task_2_skill.SkillFile.test_input_lists_exactly_the_five_labels_with_their_rules")
        self.assertEqual((row["Leaf"], row["Area"], row["New file"], row["Label"]),
                         ("moved", "cross-research", "test/cross_research/test_plan_1_task_2_skill.py", "plan 1 · 1.2"))

    def test_plan_view_keyerror_check_is_a_real_bug_or_repaired(self):
        """Demo 01 Example: the Plan View Check that fails with KeyError 'h1' stays red if the Plan View is wrong, and is
        repaired if the Check is."""
        rows = [r for r in self.rows if r["Old Check"].startswith("test.plan_2.test_task_2_plan_view.") and
                r["Before"] in ("fail", "flaky")]
        self.assertTrue(rows)
        self.assertEqual([r["Old Check"] for r in rows if r["Leaf"] not in ("real bug", "repaired", "unclear")], [])


class Repairs(SortingCheck):

    def now_id(self, row):
        """The repaired Check's id today: its old id until the move, then its new file with the same class and test."""
        old = row["Old Check"]
        if os.path.isfile(os.path.join(ROOT, module_path(old))):
            return old
        return row["New file"][:-3].replace("/", ".") + "." + ".".join(old.split(".")[-2:])

    def test_every_repaired_check_passes_twice(self):
        """The Sub-plan's Final Verification: every Check sorted `repaired` passes twice in a row, and none is
        skipped."""
        ids = [self.now_id(r) for r in self.rows if r["Leaf"] == "repaired"]
        self.assertTrue(ids, "no Check is sorted repaired")
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for attempt in (1, 2):
            proc = subprocess.run([sys.executable, "-m", "unittest"] + ids, cwd=ROOT, capture_output=True, text=True,
                                  env=env, timeout=1800)
            tail = proc.stderr[-3000:]
            self.note("run %d of %d repaired Checks: exit %d\n%s" % (attempt, len(ids), proc.returncode, tail))
            self.assertEqual(proc.returncode, 0, "run %d: a repaired Check does not pass\n%s" % (attempt, tail))
            self.assertNotRegex(tail, r"skipped=\d+", "run %d: a repaired Check was skipped" % attempt)

    def test_fresh_agent_broke_what_each_repaired_check_protects(self):
        """The Sub-plan's Final Verification and the How: for every repaired Check, the fresh agent's Evidence in
        plan/plan-33/evidence/fresh-check/ shows the break (a diff) and the Check failing on it, in a folder that names
        the Check as `<Class>.<test>`."""
        folder = os.path.join(ROOT, FRESH)
        texts = {}
        for top, _, files in os.walk(folder):
            for name in files:
                with open(os.path.join(top, name), encoding="utf-8", errors="replace") as handle:
                    texts.setdefault(top, []).append(handle.read())
        proven = {top: "\n".join(parts) for top, parts in texts.items()
                  if re.search(r"(?m)^(diff --git|--- )", "\n".join(parts))
                  and re.search(r"(?m)^(FAIL|ERROR): |FAILED \(", "\n".join(parts))}
        unproven = [r["Old Check"] for r in self.rows if r["Leaf"] == "repaired"
                    and not any(re.search(r"\b%s\b" % re.escape(".".join(r["Old Check"].split(".")[-2:])), text)
                                for text in proven.values())]
        self.note("folders with a break and a failure: %r\nrepaired Checks with no such Evidence: %r"
                  % (sorted(proven), unproven))
        self.assertTrue(os.path.isdir(folder), "%s does not exist" % FRESH)
        self.assertEqual(unproven, [])


class Scope(Plan33Check):
    """Must-have 4 for Task 33.2: no file outside its File scope changes. Guard: true while 33.2 has changed nothing."""
    GROUP = "task-2"

    @run_scoped
    def test_no_file_outside_task_2_file_scope_changes(self):
        log = subprocess.run(["git", "log", "--name-only", "--format=", "--fixed-strings", "--grep=(33.2)", "HEAD"],
                             cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(log.returncode, 0, log.stderr)
        changed = sorted({f for f in log.stdout.split() if "__pycache__" not in f})
        _, rows = sorting_rows(read(SORTING) or "")
        broken = {module_path(r["Old Check"]) for r in rows if r["Before"] in ("fail", "flaky")}
        plans = {re.match(r"test/plan_(\d+)/", f).group(1) for f in broken if re.match(r"test/plan_(\d+)/", f)}
        allowed = {SORTING, "test/plan_33/test_task_2_sorting.py", "test/plan-33-coverage.md"} | broken
        outside = [f for f in changed if f not in allowed and not f.startswith(FRESH + "/")
                   and not any(f.startswith("test/fixtures/plan-%s/" % n) for n in plans)]
        self.note("changed by 33.2 commits:\n%s\noutside its File scope: %r" % ("\n".join(changed), outside))
        self.assertEqual(outside, [])


if __name__ == "__main__":
    unittest.main()
