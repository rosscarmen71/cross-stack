"""The guard hook lets a Verification Handler build a new layer in the Plan Branch's worktree."""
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


class GuardHandlerPlanWorktree(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        earlier = os.path.join(self.project, "plan", "plan-8")
        os.makedirs(earlier)
        with open(os.path.join(earlier, "verification-layer-paths.txt"), "w") as handle:
            handle.write("test\n")
        for worktree in ("cross-plan-9", "cross-plan-9-task-1"):
            folder = os.path.join(self.project, ".cross-worktrees", worktree)
            os.makedirs(folder)
            with open(os.path.join(folder, ".git"), "w") as handle:
                handle.write("gitdir: elsewhere\n")

    def run_hook(self, worktree, rel):
        folder = os.path.join(self.project, ".cross-worktrees", worktree)
        payload = {
            "tool_name": "Write",
            "tool_input": {"file_path": os.path.join(folder, rel), "content": "x"},
            "cwd": folder,
        }
        return subprocess.run(
            [sys.executable, HOOK, "cross-verification-chef"],
            input=json.dumps(payload), capture_output=True, text=True,
        )

    def test_new_layer_path_in_the_plan_worktree_is_allowed(self):
        for rel in ("tests_e2e/check.spec.ts", "test/plan_9/test_a.py"):
            result = self.run_hook("cross-plan-9", rel)
            self.assertEqual(result.returncode, 0, rel + ": " + result.stderr)

    def test_product_code_in_a_task_worktree_is_still_refused(self):
        result = self.run_hook("cross-plan-9-task-1", "src/foo.py")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("never product code", result.stderr)
        self.assertEqual(self.run_hook("cross-plan-9-task-1", "test/plan_9/test_a.py").returncode, 0)


if __name__ == "__main__":
    unittest.main()
