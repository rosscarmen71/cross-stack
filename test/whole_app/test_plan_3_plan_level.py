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

    def test_visual_samples_side_by_side_with_the_global_prototype(self):
        """Global demo 01: the real samples, walked the way the prototype shows them, next to the prototype's tabs at
        the same points (start, Sample 1 walk "no", Sample 2 walk yes / no / yes)."""
        shots = []
        for tab, rel, answers, outcome in (
                ("Sample 1", SAMPLE_1, ["no"], "↺ Repeat from step 1"),
                ("Sample 2", SAMPLE_2, ["yes", "no", "yes"], "Retry the Task, then ↺ repeat with the next tick.")):
            n = tab[-1]
            with td.TreePage(path(PROTOTYPE)) as page:
                page._click("[...document.querySelectorAll('button')].find(b => b.textContent.trim().startsWith(%s))"
                            % json.dumps(tab), "tab %s" % tab)
                shots.append(page.screenshot(os.path.join(self.evidence_dir, "demo-%s-0-start.png" % n)))
                for a in answers:
                    page.answer(a)
                shots.append(page.screenshot(os.path.join(self.evidence_dir, "demo-%s-1-walk.png" % n)))
                self.note("prototype %s after %r: %r" % (tab, answers, td.outcome_of(page.probe())))
            real = self.sample(rel)
            with td.TreePage(real) as page:
                probe = page.probe()
                shots.append(page.screenshot(os.path.join(self.evidence_dir, "real-%s-0-start.png" % n)))
                self.assert_no_errors(probe, "%s start" % rel)
                for a in answers:
                    page.answer(a)
                probe = page.probe()
                shots.append(page.screenshot(os.path.join(self.evidence_dir, "real-%s-1-walk.png" % n)))
            self.note("real %s after %r: %r" % (rel, answers, td.outcome_of(probe)))
            self.assertEqual(td.outcome_of(probe), outcome, "%s: outcome after %r" % (rel, answers))
            self.assertTrue(td.highlighted(probe), "%s: nothing highlighted after the walk" % rel)
            self.assert_no_errors(probe, "%s walk" % rel)
        self.note("compare real-*.png with demo-*.png in this folder:\n" + "\n".join(shots))


if __name__ == "__main__":
    unittest.main()
