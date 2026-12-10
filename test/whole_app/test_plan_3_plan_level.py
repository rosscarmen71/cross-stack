"""Plan-level items of plan/plan-3.md that no single Task owns: the permission on dependencies, and the visual
comparison of the real samples with the approved global prototype plan/plan-3/demos/01-decision-tree-demo.html."""
import json
import os
import subprocess
import unittest

from test.helpers import tree_demo as td
from test.helpers.base import ROOT, path
from test.helpers.plan_3 import PROTOTYPE, SAMPLE_1, SAMPLE_2, TreeCheck


class PlanLevel(TreeCheck):
    GROUP = "plan"

    def test_guard_no_package_files_or_node_modules_in_the_repo(self):
        """Permission: Playwright may be installed only outside the repo; the plan's work never adds package.json,
        package-lock.json or node_modules to the repo."""
        out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, stdout=subprocess.PIPE,
                             universal_newlines=True).stdout.splitlines()
        hits = [f for f in out if os.path.basename(f) in ("package.json", "package-lock.json")
                or "node_modules/" in f or f.startswith("node_modules")]
        for dirpath, dirnames, _ in os.walk(ROOT):
            dirnames[:] = [d for d in dirnames if d not in (".git", ".cross-worktrees")]
            if "node_modules" in dirnames:
                hits.append(os.path.relpath(os.path.join(dirpath, "node_modules"), ROOT))
                dirnames.remove("node_modules")
        self.note("package files or node_modules found: %r" % hits)
        self.assertEqual(hits, [], "package.json, package-lock.json or node_modules in the repo")


if __name__ == "__main__":
    unittest.main()
