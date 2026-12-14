"""Task 59.2: putting a break back into a throwaway copy (task-2-demos/01-behavior.spec.md, Examples).

chose a small project built in a temp folder over the real Evonics_Gym, because a Check of this repo cannot rely on a
folder of the user's that CI does not have, and the rules of `put-back` (it reads the project and changes nothing in
it, it fails naming the break when `expect` is missing) hold the same on any git project."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PUT_BACK = Path(__file__).resolve().parents[2] / "test" / "break-collection" / "judges" / "put-back"
IDENTITY = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@invalid", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@invalid"}
CHECK = "verification/test_x.py"
BEFORE = "def test_alpha():\n    assert one() == 1\n"
AFTER = "def test_alpha():\n    assert one() == 1  # repaired\n"
BROKEN = "def test_alpha():\n    assert one() >= 1\n"


def git(folder, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", **IDENTITY)
    done = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True, env=env)
    assert done.returncode == 0, done.stderr
    return done.stdout.rstrip("\n")


def snapshot(project):
    """Everything about the project a put-back must leave alone: git's view and every file's content and time."""
    files = {}
    for folder, folders, names in os.walk(project):
        folders[:] = [f for f in folders if f != ".git"]
        for name in names:
            path = Path(folder) / name
            files[str(path.relative_to(project))] = (path.stat().st_mtime_ns, path.read_bytes())
    return {
        "status": git(project, "status", "--porcelain"), "head": git(project, "rev-parse", "HEAD"),
        "stash": git(project, "stash", "list"), "worktrees": git(project, "worktree", "list"),
        "refs": git(project, "for-each-ref"), "branch": git(project, "branch", "--show-current"), "files": files,
    }


class PutBackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="plan59-put-back-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.project = self.tmp / "project"
        (self.project / "verification").mkdir(parents=True)
        git(self.project, "init", "-q", "-b", "main")
        (self.project / CHECK).write_text(BEFORE)
        (self.project / "plan.md").write_text("Final Verification\n- the item\n")
        git(self.project, "add", "-A")
        git(self.project, "commit", "-q", "-m", "first")
        self.first = git(self.project, "rev-parse", "HEAD")
        (self.project / CHECK).write_text(AFTER)
        git(self.project, "commit", "-q", "-am", "the fix")
        self.fix = git(self.project, "rev-parse", "HEAD")
        (self.project / "plan.md").write_text("Final Verification\n- the item\n- a dirty line\n")
        (self.project / "untracked.txt").write_text("left alone\n")
        self.judges = self.tmp / "judges"

    def make(self, job, slug, put_back, expect, patch=None, base=None, baseline="base"):
        folder = self.judges / job / slug
        folder.mkdir(parents=True)
        doc = {"title": "t", "project": "Fixture", "source": "planted", "past": False, "base": base or self.fix,
               "put_back": put_back, "baseline": baseline, "expect": expect, "rules": [],
               "brief": "folder {folder} commit {commit} base {base} baseline {baseline}"}
        (folder / "break.json").write_text(json.dumps(doc))
        if patch is not None:
            (folder / "break.patch").write_text(patch)
        return folder

    def run_put_back(self, folder, *extra):
        return subprocess.run([sys.executable, str(PUT_BACK), str(folder), "--repo", str(self.project), *extra],
                              capture_output=True, text=True, env=dict(os.environ, TMPDIR=str(self.tmp)))

    def check_expect(self, name="test_alpha"):
        return {"kind": "check", "id": "%s::%s" % (CHECK, name), "as": "failing", "says": []}

    PATCH = (
        "diff --git a/verification/test_x.py b/verification/test_x.py\n"
        "--- a/verification/test_x.py\n+++ b/verification/test_x.py\n@@ -1,2 +1,2 @@\n"
        " def test_alpha():\n-    assert one() == 1  # repaired\n+    assert one() >= 1\n"
    )

    def test_a_revert_break_puts_the_fix_back_in_the_copy_with_its_expect_there(self):
        folder = self.make("task", "01-reverted", "revert " + self.fix, self.check_expect())
        done = self.run_put_back(folder, "--keep")
        self.assertEqual(0, done.returncode, done.stderr)
        copy = Path(done.stdout.split("folder=")[1].strip())
        self.addCleanup(shutil.rmtree, copy, ignore_errors=True)
        self.assertEqual(BEFORE, (copy / CHECK).read_text(), "expected the fix to be reverted in the copy")
        self.assertIn("ok   task/01-reverted", done.stdout)

    def test_a_patch_break_applies_on_its_base_and_commits(self):
        folder = self.make("coverage", "02-patched", "patch break.patch", self.check_expect(), patch=self.PATCH)
        done = self.run_put_back(folder, "--keep")
        self.assertEqual(0, done.returncode, done.stderr)
        copy = Path(done.stdout.split("folder=")[1].strip())
        self.addCleanup(shutil.rmtree, copy, ignore_errors=True)
        self.assertEqual(BROKEN, (copy / CHECK).read_text())
        self.assertEqual("put back coverage/02-patched", git(copy, "log", "-1", "--format=%s"))
        self.assertEqual("", git(copy, "status", "--porcelain"), "expected the break to sit in one commit")

    def test_the_copy_is_removed_unless_kept(self):
        folder = self.make("task", "01-reverted", "revert " + self.fix, self.check_expect())
        self.run_put_back(folder)
        self.assertEqual([], [p.name for p in self.tmp.glob("put-back-*")])

    def test_the_brief_comes_with_its_four_placeholders_filled(self):
        folder = self.make("task", "01-reverted", "revert " + self.fix, self.check_expect(), baseline="put-back")
        done = self.run_put_back(folder, "--brief")
        self.assertEqual(0, done.returncode, done.stderr)
        first = done.stdout.splitlines()[0]
        self.assertNotIn("{", first)
        self.assertIn("base " + self.fix, first)
        self.assertRegex(first, r"commit (?P<c>[0-9a-f]{40}) base %s baseline (?P=c)" % self.fix)

    def test_a_missing_expect_check_fails_naming_the_break(self):
        folder = self.make("coverage", "03-missing", "patch break.patch", self.check_expect("test_beta"), patch=self.PATCH)
        done = self.run_put_back(folder)
        self.assertEqual(1, done.returncode)
        self.assertIn("FAIL coverage/03-missing", done.stderr)
        self.assertIn("test_beta", done.stderr)

    def test_a_missing_item_and_a_missing_hunt_text_fail_naming_the_break(self):
        item = {"kind": "item", "id": "a line nobody wrote", "file": "plan.md", "as": "partial", "says": []}
        hunt = {"kind": "hunt", "id": "beyond the Checks", "file": CHECK, "text": "os.environ", "as": "failing", "says": []}
        for slug, expect in (("04-item", item), ("05-hunt", hunt)):
            folder = self.make("final", slug, "revert " + self.fix, expect)
            done = self.run_put_back(folder)
            self.assertEqual(1, done.returncode, slug)
            self.assertIn("FAIL final/" + slug, done.stderr)

    def test_an_item_that_is_in_the_file_is_found(self):
        item = {"kind": "item", "id": "- the item", "file": "plan.md", "as": "partial", "says": []}
        folder = self.make("final", "06-item", "revert " + self.fix, item)
        self.assertEqual(0, self.run_put_back(folder).returncode)

    def test_a_patch_that_does_not_apply_fails_naming_the_break(self):
        folder = self.make("task", "07-stale", "patch break.patch", self.check_expect(), patch=self.PATCH, base=self.first)
        done = self.run_put_back(folder)
        self.assertEqual(1, done.returncode)
        self.assertIn("FAIL task/07-stale", done.stderr)

    def test_a_put_back_leaves_the_project_exactly_as_it_was(self):
        before = snapshot(self.project)
        for slug, put_back, patch in (("a-revert", "revert " + self.fix, None), ("b-patch", "patch break.patch", self.PATCH)):
            self.run_put_back(self.make("task", slug, put_back, self.check_expect(), patch=patch), "--keep")
        self.run_put_back(self.make("task", "c-missing", "revert " + self.fix, self.check_expect("test_beta")))
        self.assertEqual(before, snapshot(self.project))
        self.assertEqual(" M plan.md\n?? untracked.txt", git(self.project, "status", "--porcelain"))

    def test_a_copy_inside_the_project_is_refused(self):
        folder = self.make("task", "08-inside", "revert " + self.fix, self.check_expect())
        done = self.run_put_back(folder, "--into", str(self.project / "inside"))
        self.assertEqual(1, done.returncode)
        self.assertIn("FAIL task/08-inside", done.stderr)
        self.assertFalse((self.project / "inside").exists())


if __name__ == "__main__":
    unittest.main()
