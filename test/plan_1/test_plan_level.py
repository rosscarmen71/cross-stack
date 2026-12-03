"""Plan-level items of plan/plan-1.md that no single Task owns: what must stay untouched, and the
no-new-files rule."""
import os
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, read, run_scoped
from test.plan_1 import AGENT, PLAYBOOKS, sha, snapshot
from test.plan_3 import CROSS_PLAN_DELTA, NEW_FILES as PLAN_3_NEW_FILES
from test.plan_4 import CONJURE_PROTOTYPES as PLAN_4_DELETION, GRILL_HOW as PLAN_4_GRILL_HOW, GRILL_HOW_BULLET, \
    baseline_text as plan_4_baseline
from test.plan_5 import NEW_CONTENT as PLAN_5_PLAYBOOKS


def plan_4_grill_how_with_the_bullet():
    """skills/grill-how/SKILL.md as plan 4 allows it: its text at plan 4's start (bfce77c) with exactly the one
    "Offer a prototype" bullet inserted after the last Non-Negotiable (task-2-demos/01-grill-how-bullet.spec.md)."""
    lines = plan_4_baseline(PLAN_4_GRILL_HOW).split("\n")
    last = max(i for i, l in enumerate(lines) if l.startswith("- **Always ask why**"))
    return "\n".join(lines[:last + 1] + [GRILL_HOW_BULLET] + lines[last + 1:])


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
        """`git diff --stat -- skills/cross-research/playbooks/` shows only plan 5's 9 playbooks and, since plan 4, the
        deletion of `conjure-prototypes.md`: the other 9 files exist, no file is added there, and
        `conjure-prototypes.md` either stays byte-for-byte unchanged and empty or is deleted (plan/plan-4.md
        Permissions: the only file any Task may delete). The content of the 9 is held by test/plan_5, the deletion
        by test/plan_4. Altered for plan 5 (plan/plan-5.md Permissions); narrowed for plan 4 (plan 4 how N11)."""
        before = snapshot()["playbooks_sha256"]
        self.assertEqual(sorted(os.path.basename(k) for k in before), sorted(PLAYBOOKS))
        folder = path("skills/cross-research/playbooks")
        now = sorted(f for f in os.listdir(folder) if not ignored(f)) if os.path.isdir(folder) else []
        guarded = {k: d for k, d in before.items() if os.path.basename(k) not in PLAN_5_PLAYBOOKS}
        self.assertEqual(sorted(os.path.basename(k) for k in guarded), ["conjure-prototypes.md"])
        deleted = sorted(k for k in guarded if k == PLAN_4_DELETION and not os.path.exists(path(k)))
        changed = sorted(k for k, d in guarded.items() if sha(k) != d and k not in deleted)
        self.note("files now: %r\nguarded: %r\nchanged or missing: %r\ndeleted as plan 4 allows: %r" % (
            now, sorted(guarded), changed, deleted))
        self.assertEqual(changed, [], "playbooks outside plan 5 changed, or deleted other than plan 4's one deletion")
        self.assertEqual(now, sorted(p for p in PLAYBOOKS if p not in [os.path.basename(k) for k in deleted]),
                         "playbooks/ gained or lost files")
        sizes = {os.path.basename(k): os.path.getsize(path(k)) for k in guarded if k not in deleted}
        self.note("sizes: %r" % sizes)
        self.assertTrue(set(sizes.values()) <= {0}, "conjure-prototypes.md is no longer empty")

    @run_scoped
    def test_guard_cross_plan_and_the_grill_skills_unchanged(self):
        """`git diff --stat -- skills/cross-plan skills/grill-what skills/grill-how skills/grill-non-negotiables`
        shows only plan 3's delta: the three pointer playbooks it changes and the two files it adds (plan/plan-3.md
        Current Delta and Road Map). Their exact content is held by test/plan_3. Altered for plan 3.
        Narrowed for plan 4 (plan 4 how N11): skills/grill-how/SKILL.md may also differ, but only as its text at
        plan 4's start with exactly the one "Offer a prototype" bullet after the last Non-Negotiable."""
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
        if PLAN_4_GRILL_HOW in changed:
            want = plan_4_grill_how_with_the_bullet()
            exact = read(PLAN_4_GRILL_HOW) == want
            self.note("%s differs; it is exactly plan 4's start plus the one bullet: %s" % (PLAN_4_GRILL_HOW, exact))
            self.assertTrue(exact, "%s changed other than by plan 4's one 'Offer a prototype' bullet" % PLAN_4_GRILL_HOW)
            changed.remove(PLAN_4_GRILL_HOW)
        self.assertEqual(changed, CROSS_PLAN_DELTA,
                         "protected skills changed other than plan 3's delta %r: %r" % (CROSS_PLAN_DELTA, changed))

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
