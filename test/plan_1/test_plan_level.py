"""Plan-level items of plan/plan-1.md that no single Task owns: what must stay untouched, and the
no-new-files rule."""
import os
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, run_scoped
from test.plan_1 import AGENT, PLAYBOOKS, sha, snapshot
from test.plan_3 import CROSS_PLAN_DELTA, NEW_FILES as PLAN_3_NEW_FILES
from test.plan_5 import NEW_CONTENT as PLAN_5_PLAYBOOKS
from test.plan_28 import CROSS_PLAN_DELTA as PLAN_28_DELTA

PLAN_24_DELTA = ["skills/cross-plan/SKILL.md", "skills/grill-how/SKILL.md"]
PLAN_26_DELTA = ["skills/cross-plan/SKILL.md", "skills/grill-what/SKILL.md", "skills/grill-how/SKILL.md",
                 "skills/grill-non-negotiables/SKILL.md", "skills/cross-plan/templates/plan.md"]


def ignored(rel):
    return "__pycache__" in rel or rel.endswith(".pyc") or os.path.basename(rel) == ".DS_Store"


def project_files():
    """Every file a `git status` would show or track (ignored files excluded), relative to the project root."""
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, universal_newlines=True)
    if out.returncode == 0:
        return sorted(f for f in out.stdout.splitlines() if f and not ignored(f))
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for f in filenames:
            rel = os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/")
            if not ignored(rel):
                found.append(rel)
    return sorted(found)


class PlanLevel(Check):
    PLAN = "1"
    GROUP = "plan"

    @run_scoped
    def test_guard_the_ten_playbooks_stay_byte_for_byte_unchanged(self):
        """`git diff --stat -- skills/cross-research/playbooks/` shows only plan 5's 9 playbooks: the 10 files
        exist, no other file is added there, and every playbook other than plan 5's 9 (that is,
        `conjure-prototypes.md`, owned by plan 4) stays byte-for-byte unchanged and empty. The content of the 9 is
        held by test/plan_5. Altered for plan 5 (plan/plan-5.md Permissions)."""
        before = snapshot()["playbooks_sha256"]
        self.assertEqual(sorted(os.path.basename(k) for k in before), sorted(PLAYBOOKS))
        folder = path("skills/cross-research/playbooks")
        now = sorted(f for f in os.listdir(folder) if not ignored(f)) if os.path.isdir(folder) else []
        guarded = {k: d for k, d in before.items() if os.path.basename(k) not in PLAN_5_PLAYBOOKS}
        self.assertEqual(sorted(os.path.basename(k) for k in guarded), ["conjure-prototypes.md"])
        changed = sorted(k for k, d in guarded.items() if sha(k) != d)
        self.note("files now: %r\nguarded: %r\nchanged or missing: %r" % (now, sorted(guarded), changed))
        self.assertEqual(changed, [], "playbooks outside plan 5 changed or deleted")
        self.assertEqual(now, sorted(PLAYBOOKS), "playbooks/ gained or lost files")
        sizes = {os.path.basename(k): os.path.getsize(path(k)) for k in guarded}
        self.note("sizes: %r" % sizes)
        self.assertEqual(set(sizes.values()), {0}, "conjure-prototypes.md is no longer empty")

    @run_scoped
    def test_guard_cross_plan_and_the_grill_skills_unchanged(self):
        """`git diff --stat -- skills/cross-plan skills/grill-what skills/grill-how skills/grill-non-negotiables`
        shows only plan 3's delta: the three pointer playbooks it changes and the two files it adds (plan/plan-3.md
        Current Delta and Road Map). Their exact content is held by test/plan_3. Altered for plan 3. Altered for
        plan 24 (plan/plan-24.md How): it also allows plan 24's lines in skills/cross-plan/SKILL.md and
        skills/grill-how/SKILL.md. That those files only gain lines is checked by
        plan/plan-24/evidence/check_additions_only.py. Altered for plan 28 (plan/plan-28.md What Changes From
        Before): it also allows plan 28's lines in skills/cross-plan/SKILL.md and both plan templates. Which lines
        is checked by test/plan_28. Altered for plan 26 (plan/plan-26.md Current Delta): it also allows plan 26's
        lines in the five files of PLAN_26_DELTA, whose exact text is held by test/plan_26."""
        before = snapshot()["protected_skills_sha256"]
        now = {}
        for top in ("skills/cross-plan", "skills/grill-what", "skills/grill-how", "skills/grill-non-negotiables"):
            for dirpath, dirnames, filenames in os.walk(path(top)):
                for f in filenames:
                    rel = os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/")
                    if not ignored(rel):
                        now[rel] = sha(rel)
        changed = sorted(k for k in set(before) | set(now) if before.get(k) != now.get(k))
        self.note("files checked: %d\nchanged, added or removed: %r" % (len(now), changed))
        allowed = sorted(set(CROSS_PLAN_DELTA) | set(PLAN_24_DELTA) | set(PLAN_26_DELTA) | set(PLAN_28_DELTA))
        self.assertEqual(changed, allowed,
                         "protected skills changed other than plans 3, 24, 26 and 28's delta %r: %r" % (allowed, changed))

    @run_scoped
    def test_guard_no_new_file_outside_the_research_agent_definition(self):
        """How non-negotiable: no new dependency, package or script; no new file outside SKILL.md, AGENT.md and the
        two redrawn SVGs (of which only AGENT.md is new). The run's own plan/ files and the Verification Layer
        (test/, the verify skill) are not product files. Plan 3 adds exactly two files (its Road Map file scopes),
        so those must be the only other new files. Altered for plan 3."""
        before = set(snapshot()["files"])
        layer = ("plan/", "test/", ".claude/skills/verify-cross-skills/", ".cross-worktrees/")
        now = [f for f in project_files() if not f.startswith(layer)]
        added = sorted(set(now) - before)
        self.note("files now: %d, added: %r" % (len(now), added))
        self.assertEqual([f for f in added if f != AGENT], sorted(PLAN_3_NEW_FILES),
                         "new files other than %s and plan 3's %r: %r" % (AGENT, PLAN_3_NEW_FILES, added))


if __name__ == "__main__":
    unittest.main()
