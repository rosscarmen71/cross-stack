"""Task 33.1: check-move (plan/plan-33/task-1.md, task-1-demos/01-check-move.spec.md; Must-haves 1 and 2).

check-move runs as its own process from the root of each sample move in test/fixtures/plan-33/moves/, built as a
scratch git repo (see that folder's README.md). Each failing sample breaks exactly one thing, so it must give
exactly one `✗` line."""
import ast
import importlib.util
import os
import re
import subprocess
import sys
import sysconfig
import unittest

from test.helpers.base import path, read
from test.helpers.plan_33 import CHECK_MOVE, MOVES, Plan33Check, git, snapshot

CLEAN = ("✓ 12 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 1 removed, "
         "0 real bugs, 0 unclear, 0 missing · every Check that passed still passes")
DROPPED = '✗ "test.plan_1.test_task_1.T.test_a" has no new place and no removed row.'
RENAMED = "✗ test/booking/test_plan_1_task_2.py: line 8 changed, and it is not a repair."
EDITED = "✗ test/booking/test_plan_1_task_1.py: line 14 changed, and it is not a repair."
WEAKENED = r'✗ "[^"]*test_b" passed before the move and does not pass now\.'
NOW_FAILING = r'✗ "[^"]*test_c" passed before the move and does not pass now\.'
FLAKY = r'✗ "[^"]*test_e" passed once and failed once before the move, and was not repaired\.'
PROOF_RUN = r'✗ "[^"]*words_run[^"]*" has no new place and no removed row\.'


def standard(name):
    """True when `name` is a module of Python's standard library."""
    if hasattr(sys, "stdlib_module_names"):
        return name in sys.stdlib_module_names
    if name in sys.builtin_module_names:
        return True
    spec = importlib.util.find_spec(name)
    if spec is None or not spec.origin:
        return False
    stdlib = os.path.realpath(sysconfig.get_paths()["stdlib"])
    origin = os.path.realpath(spec.origin)
    return origin.startswith(stdlib + os.sep) and "site-packages" not in origin


class CheckMove(Plan33Check):
    GROUP = "task-1"

    def setUp(self):
        super().setUp()
        self.require_tool()

    def one_problem(self, out, code):
        self.assertEqual(code, 1, "exit code\n%s" % out)
        problems = self.problems(out)
        self.assertEqual(len(problems), 1, "exactly one ✗ line, for the one thing this sample breaks:\n%s" % out)
        return problems[0]

    def test_clean_prints_the_numbers_and_exits_0(self):
        """Spec Behavior 1 and Example `clean`: every leaf counted, 0 missing, every Check that passed still passes."""
        code, out = self.move_sample("clean")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.problems(out), [], out)
        self.assertIn(CLEAN, [l.strip() for l in out.splitlines()], out)

    def test_dropped_check_has_no_new_place(self):
        """Spec Behavior 2, Example `dropped`; Must-have 1 (one Check dropped)."""
        code, out = self.move_sample("dropped")
        self.assertEqual(self.one_problem(out, code), DROPPED)

    def test_renamed_check_is_caught(self):
        """Must-have 1 (one renamed): a moved Check keeps its test name. Renaming `test_d` changes line 8 of its new file
        (Behavior 5); any other line check-move gives (Rule 2: one per problem) is about `test_d` too."""
        code, out = self.move_sample("renamed")
        self.assertEqual(code, 1, out)
        problems = self.problems(out)
        self.assertIn(RENAMED, problems, out)
        self.assertEqual([p for p in problems if p != RENAMED and "test_d" not in p], [], "problems not about test_d")

    def test_removed_row_with_no_reason_names_the_check(self):
        """Spec Behavior 6; Must-have 1 (one removed with no reason)."""
        code, out = self.move_sample("no-reason")
        self.assertIn("test_h", self.one_problem(out, code))

    def test_passing_check_now_skipped_is_caught(self):
        """Spec Behavior 3, Example `weakened`; Must-have 2 (now skipped)."""
        code, out = self.move_sample("weakened")
        self.assertRegex(self.one_problem(out, code), "^%s$" % WEAKENED)

    def test_passing_check_now_failing_is_caught(self):
        """Spec Behavior 3; Must-have 2 (now fails)."""
        code, out = self.move_sample("now-failing")
        self.assertRegex(self.one_problem(out, code), "^%s$" % NOW_FAILING)

    def test_body_edit_without_a_repaired_row_is_caught(self):
        """Spec Behavior 5, Example `edited-body`."""
        code, out = self.move_sample("edited-body")
        self.assertEqual(self.one_problem(out, code), EDITED)

    def test_flaky_check_not_repaired_is_caught_and_never_counts_as_passing_before(self):
        """Spec Behavior 4 and Rule 3: it passed one run and failed the other, with no `repaired` row. It fails now,
        and since it did not pass both runs it is not reported as "passed before"."""
        code, out = self.move_sample("flaky")
        self.assertRegex(self.one_problem(out, code), "^%s$" % FLAKY)
        self.assertNotIn("passed before the move and does not pass now", out)

    def test_missing_proof_run_check_is_caught(self):
        """Sub-plan Other Specs `proof-run`: a proof-run Check the old map names is missing."""
        code, out = self.move_sample("proof-run")
        self.assertRegex(self.one_problem(out, code), "^%s$" % PROOF_RUN)

    def test_late_plan_checks_only_that_plans_checks(self):
        """Spec Behavior 7: `--plan 4` on a moved project counts only plan 4's two old Checks, and passes."""
        code, out = self.move_sample("late-plan", plan="4")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.problems(out), [], out)
        lines = [l.strip() for l in out.splitlines() if l.strip().startswith("✓")]
        self.assertEqual(len(lines), 1, out)
        self.assertRegex(lines[0], r"^✓ 2 old Checks: 2 moved, 0 sorted in, .*0 missing")

    def test_every_problem_is_listed_in_one_run(self):
        """Spec Rule 2: a move that drops one Check and weakens another gives both `✗` lines in one run."""
        code, out = self.move_sample("dropped", overlays=("weakened",))
        self.assertEqual(code, 1, out)
        problems = self.problems(out)
        self.assertEqual(len(problems), 2, out)
        self.assertIn(DROPPED, problems)
        self.assertTrue(any(re.fullmatch(WEAKENED, p) for p in problems), problems)

    def test_it_writes_nothing_in_the_project_and_removes_its_worktree(self):
        """Spec Rule 1 and the Sub-plan's Final Verification: no file written in the project, on a pass and on a
        failure, and its throwaway worktree is gone afterwards. Python's bytecode cache is not switched off for it."""
        env = {k: v for k, v in os.environ.items() if k != "PYTHONDONTWRITEBYTECODE"}
        for name in ("clean", "weakened"):
            with self.subTest(sample=name):
                root, before = self.sample(name)
                files = snapshot(root)
                head = git(root, "rev-parse", "HEAD")
                self.check_move(root, "test", "--before", before, "--table", "plan/plan-9/sorting.md", env=env)
                self.assertEqual(snapshot(root), files, "files written or changed in the project")
                self.assertEqual(git(root, "status", "--porcelain", "--untracked-files=all"), "")
                self.assertEqual(git(root, "rev-parse", "HEAD"), head)
                worktrees = [l for l in git(root, "worktree", "list", "--porcelain").splitlines()
                             if l.startswith("worktree ")]
                self.note("worktrees after: %r" % worktrees)
                self.assertEqual(len(worktrees), 1, "the throwaway worktree was not removed: %r" % worktrees)

    def test_standard_library_only_and_runs_as_a_script(self):
        """Spec Rule 1 and the Sub-plan's How: `#!/usr/bin/env python3`, executable, next to check-coverage-maps."""
        text = read(CHECK_MOVE)
        tree = ast.parse(text)
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        self.note(sorted(names))
        self.assertEqual(sorted(n for n in names if not standard(n)), [], "imports outside the standard library")
        self.assertTrue(text.startswith("#!/usr/bin/env python3\n"))
        self.assertTrue(os.access(path(CHECK_MOVE), os.X_OK), "check-move is executable")


class Samples(Plan33Check):
    """The sample moves themselves: every one the Sub-plan names exists, and the clean one is a sound one-set layer."""
    GROUP = "task-1"

    def test_every_sample_the_sub_plan_names_exists(self):
        named = re.findall(r"`([a-z-]+)`(?: \(|,)", (read("plan/plan-33/task-1.md") or "").split("## Other Specs", 1)[-1])
        self.note(named)
        self.assertEqual(len(named), 10, named)
        for name in named:
            self.assertTrue(os.path.isfile(os.path.join(MOVES, name, "README.md")), name)

    def test_every_sample_imports_cleanly_before_and_after(self):
        """Guard on the fixtures: at `--before` and after the move, every sample's Checks load (no import error), so
        each sample breaks only what its README says."""
        for name in sorted(os.listdir(MOVES)):
            if not os.path.isdir(os.path.join(MOVES, name)) or name in ("before", "after"):
                continue
            with self.subTest(sample=name):
                root, before = self.sample(name)
                for ref in (before, "move"):
                    git(root, "checkout", "-q", ref)
                    proc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "test", "-t", ".", "-v"],
                                          cwd=root, capture_output=True, text=True,
                                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
                    self.note("%s at %s:\n%s" % (name, ref, proc.stderr[-1500:]))
                    self.assertNotIn("_FailedTest", proc.stderr, "%s at %s" % (name, ref))
                    self.assertNotIn("ImportError", proc.stderr, "%s at %s" % (name, ref))

    def test_clean_sample_passes_check_coverage_maps(self):
        """Guard on the fixture: the clean move is a one set that plan 32's checker accepts."""
        root, _ = self.sample("clean")
        proc = subprocess.run([sys.executable, path("skills/cross-verification/tools/check-coverage-maps"), "test"],
                              cwd=root, capture_output=True, text=True)
        self.note(proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
