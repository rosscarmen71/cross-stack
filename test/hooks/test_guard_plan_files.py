"""The guard hook lets an Execution Sub-agent write a plan file only when its entry's file list names it."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "agents", "hooks", "guard-verification-layer.py",
)
WORKTREE = "cross-plan-9-task-1"


class GuardPlanFiles(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        scopes = os.path.join(self.project, "plan", "plan-9", "file-scopes")
        os.makedirs(scopes)
        with open(os.path.join(scopes, WORKTREE + ".txt"), "w") as handle:
            handle.write("plan/plan-9.md\nplan/plan-9/prototypes/01-demo/**\nskills/demo/SKILL.md\n")
        self.worktree = os.path.join(self.project, ".cross-worktrees", WORKTREE)
        os.makedirs(self.worktree)
        with open(os.path.join(self.worktree, ".git"), "w") as handle:
            handle.write("gitdir: elsewhere\n")

    def run_hook(self, rel, worktree=WORKTREE):
        folder = os.path.join(self.project, ".cross-worktrees", worktree)
        payload = {
            "tool_name": "Write",
            "tool_input": {"file_path": os.path.join(folder, rel), "content": "x"},
            "cwd": folder,
        }
        return subprocess.run(
            [sys.executable, HOOK, "cross-execute-sub-chef"],
            input=json.dumps(payload), capture_output=True, text=True,
        )

    def test_plan_file_on_the_file_list_is_allowed(self):
        for rel in ("plan/plan-9.md", "plan/plan-9/prototypes/01-demo/a.md"):
            result = self.run_hook(rel)
            self.assertEqual(result.returncode, 0, rel + ": " + result.stderr)

    def test_plan_file_off_the_file_list_is_refused(self):
        for rel in ("plan/plan-9/task-1.md", "plan/plan-4.md", "plan/plan-9/prototypes/02-other/a.md"):
            result = self.run_hook(rel)
            self.assertEqual(result.returncode, 2, rel)
            self.assertIn("plan files", result.stderr)

    def test_plan_file_with_no_file_list_is_refused(self):
        other = os.path.join(self.project, ".cross-worktrees", "scratch")
        os.makedirs(other)
        with open(os.path.join(other, ".git"), "w") as handle:
            handle.write("gitdir: elsewhere\n")
        result = self.run_hook("plan/plan-9.md", worktree="scratch")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("plan files", result.stderr)

    def test_non_plan_file_off_the_file_list_is_still_refused(self):
        result = self.run_hook("skills/other/SKILL.md")
        self.assertEqual(result.returncode, 2)
        self.assertIn("file list", result.stderr)
        self.assertEqual(self.run_hook("skills/demo/SKILL.md").returncode, 0)


if __name__ == "__main__":
    unittest.main()
