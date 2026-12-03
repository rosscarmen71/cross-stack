"""Plan-level items of plan/plan-4.md that no single Task owns: only the Road Map's file scopes change (N3, N10, the
one-deletion permission), the demos stay unchanged (N6), no other plan is edited (N4), and no dependency is added
(N12). All compare the project with the baseline at bfce77c, so they are run-scoped."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, run_scoped
from test.plan_4 import FILE_SCOPE, FILE_SCOPE_PREFIXES, ONLY_DELETION, sha, snapshot

LAYER = ("test/", ".claude/skills/verify-cross-skills/", ".cross-worktrees/")
DEPENDENCY_FILES = r"(^|/)(package(-lock)?\.json|yarn\.lock|pnpm-lock\.yaml|requirements[^/]*\.txt|pyproject\.toml|" \
                   r"setup\.(py|cfg)|Pipfile(\.lock)?|poetry\.lock|Gemfile(\.lock)?|go\.(mod|sum)|Cargo\.(toml|lock)|" \
                   r"\.mcp\.json|\.tool-versions|\.python-version)$|(^|/)node_modules/|(^|/)\.venv/|(^|/)venv/"
# plan/ files the Execution Agent keeps up to date during a run (Status lines, road map evolution); their content is
# not part of plan 4's product. plan/plan-4.md itself is held by test_task_6_sample_run.
# /cross-execute also keeps its run records under plan/plan-4/ (verdicts, queue, file scopes, the layer's path list).
RUN_BOOKKEEPING = re.compile(r"^plan/plan-4/(task-\d+\.md|verdicts/.*|execution-queue\.md|file-scopes/.*|"
                             r"verification-layer-paths\.txt)$")


def ignored(rel):
    return "__pycache__" in rel or rel.endswith(".pyc") or os.path.basename(rel) == ".DS_Store"


def project_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, universal_newlines=True)
    return sorted(f for f in out.stdout.splitlines() if f and not ignored(f) and os.path.isfile(path(f)))


def in_scope(rel):
    return rel in FILE_SCOPE or rel.startswith(FILE_SCOPE_PREFIXES)


class PlanLevel(Check):
    PLAN = "4"
    GROUP = "plan"

    def delta(self):
        tracked = snapshot()["tracked_sha256"]
        changed = sorted(f for f, d in tracked.items() if os.path.isfile(path(f)) and sha(f) != d)
        removed = sorted(f for f in tracked if not os.path.isfile(path(f)))
        added = sorted(f for f in project_files() if f not in tracked)
        return changed, removed, added

    @run_scoped
    def test_guard_only_the_road_map_file_scopes_change(self):
        """Road Map file scopes / N3 (prototype code never in the real source) / N10 (existing skills change only on the
        listed lines; the exact lines are held per Task) / plan rule Never: outside the Verification Layer, every file
        added, changed or removed since bfce77c is in a Task's file scope. Sub-plan Status lines and /cross-execute's run records
        under plan/plan-4/ are run bookkeeping."""
        changed, removed, added = self.delta()
        outside = [f for f in changed + removed + added if not f.startswith(LAYER) and not in_scope(f)
                   and not RUN_BOOKKEEPING.match(f)]
        self.note("changed %r\nremoved %r\nadded %r\noutside the file scopes %r" % (changed, removed, added, outside))
        self.assertEqual(outside, [], "files outside plan 4's file scopes changed: %r" % outside)

    @run_scoped
    def test_guard_the_only_deletion_is_conjure_prototypes_md(self):
        """Plan Permissions: the only file any Task may delete is skills/cross-research/playbooks/conjure-prototypes.md."""
        _, removed, _ = self.delta()
        others = [f for f in removed if f != ONLY_DELETION and not f.startswith(LAYER)]
        self.note("removed: %r" % removed)
        self.assertEqual(others, [], "files deleted other than conjure-prototypes.md: %r" % others)

    @run_scoped
    def test_guard_n6_plan_4_demos_unchanged(self):
        """N6 / demo 01 rule: a given demo's what is never changed: every file under plan/plan-4/demos/ and
        plan/plan-4/task-<n>-demos/ is byte-for-byte as at bfce77c, and none is added or removed."""
        tracked = snapshot()["tracked_sha256"]
        demo = re.compile(r"^plan/plan-4/(demos|task-\d+-demos)/")
        before = {f: d for f, d in tracked.items() if demo.match(f)}
        changed = sorted(f for f, d in before.items() if sha(f) != d)
        added = sorted(f for f in project_files() if demo.match(f) and f not in before)
        self.note("demo files %d, changed or removed %r, added %r" % (len(before), changed, added))
        self.assertTrue(before, "the baseline holds no plan-4 demos")
        self.assertEqual((changed, added), ([], []), "plan-4 demos changed")

    @run_scoped
    def test_guard_n4_no_other_plan_is_edited(self):
        """N4 / plan rule Never: no plan except plan 4 (the plan picked in the sample run) is edited: every
        plan/plan-<n>.md and plan/plan-<n>/ file of another plan is as at bfce77c, and no other plan gains files."""
        tracked = snapshot()["tracked_sha256"]
        other = re.compile(r"^plan/plan-(?!4(\.md$|/))\d+")
        changed = sorted(f for f, d in tracked.items() if other.match(f) and sha(f) != d)
        added = sorted(f for f in project_files() if other.match(f) and f not in tracked)
        self.note("other plans: changed or removed %r, added %r" % (changed, added))
        self.assertEqual((changed, added), ([], []), "another plan was edited: %r" % (changed + added))

    @run_scoped
    def test_guard_n12_no_dependency_or_package_files_added(self):
        """N12: only already-installed tools and CDN scripts; nothing is installed into the project (no package manifest,
        lock file, node_modules or virtualenv appears; installs go only into the scratch folder)."""
        _, _, added = self.delta()
        deps = [f for f in added if re.search(DEPENDENCY_FILES, f)]
        venvs = [d for d in ("node_modules", ".venv", "venv") if os.path.exists(path(d))]
        self.note("added dependency files %r, folders %r" % (deps, venvs))
        self.assertEqual((deps, venvs), ([], []), "dependency files added to the project")


if __name__ == "__main__":
    unittest.main()
