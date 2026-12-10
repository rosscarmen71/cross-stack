"""Plan-level items of plan/plan-5.md that no single Task owns: the 9 playbooks are written and reachable from the
brief, and nothing else outside the Verification Layer changes. The Evidence-run Checks (the 6 live
/cross-research runs) are in research_run_checks.py."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, run_scoped
from test.helpers.plan_5 import AGENT, NINE, PROTOTYPES, SKILL, sha, snapshot

LAYER = ("plan/", "test/", ".claude/skills/verify-cross-skills/", ".cross-worktrees/")
DEPENDENCY_FILES = r"(^|/)(package(-lock)?\.json|yarn\.lock|pnpm-lock\.yaml|requirements[^/]*\.txt|pyproject\.toml|" \
                   r"setup\.(py|cfg)|Pipfile(\.lock)?|poetry\.lock|Gemfile(\.lock)?|go\.(mod|sum)|Cargo\.(toml|lock)|" \
                   r"\.mcp\.json|settings(\.local)?\.json|\.tool-versions|\.python-version)$"


def ignored(rel):
    return "__pycache__" in rel or rel.endswith(".pyc") or os.path.basename(rel) == ".DS_Store"


def project_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, universal_newlines=True)
    return sorted(f for f in out.stdout.splitlines() if f and not ignored(f))


def changed_outside_layer():
    """Files outside the Verification Layer and plan/ that differ from the baseline: changed, removed (tracked
    files only) or added (not in the baseline's tracked or untracked lists)."""
    snap = snapshot()
    tracked, untracked = snap["tracked_sha256"], set(snap["untracked"])
    changed = sorted(f for f, d in tracked.items() if sha(f) != d)
    now = [f for f in project_files() if not f.startswith(LAYER)]
    added = sorted(f for f in now if f not in tracked and f not in untracked)
    return changed, added


class PlanLevel(Check):
    PLAN = "5"
    GROUP = "plan"

    def test_nine_playbooks_non_empty_and_reachable_from_the_brief(self):
        """FV Files: the 9 playbooks are non-empty and each is reachable from the brief the skill builds (its name
        matches `scope-<scope>.md` or `conjure-<type>.md` for a scope and an Output Type SKILL.md names)."""
        skill = self.require(SKILL)
        types = re.findall(r"^\s+\* `([a-z-]+)`: ", skill.split("## 3. Split Into Parts")[1].split("## 4.")[0], re.M)
        self.note("Output Types in SKILL.md step 3.3: %r" % types)
        self.assertIn("playbooks/scope-<scope>.md", skill, "SKILL.md step 5 no longer names scope-<scope>.md")
        self.assertIn("playbooks/conjure-<type>.md", skill, "SKILL.md step 5 no longer names conjure-<type>.md")
        problems = []
        for rel in NINE:
            name = os.path.basename(rel)
            m = re.match(r"^(scope|conjure)-([a-z-]+)\.md$", name)
            reachable = bool(m) and ((m.group(1) == "scope" and m.group(2) in ("narrow", "broad")) or
                                     (m.group(1) == "conjure" and m.group(2) in types))
            size = os.path.getsize(path(rel)) if os.path.isfile(path(rel)) else None
            self.note("%-50s size %s, reachable %s" % (rel, size, reachable))
            if not size:
                problems.append("%s is %s" % (name, "missing" if size is None else "empty (0 bytes)"))
            if not reachable:
                problems.append("%s is not reachable from the brief" % name)
        self.assertEqual(problems, [], "the playbooks hold no research method yet: %s" % "; ".join(problems))

    @run_scoped
    def test_guard_prototypes_skill_and_agent_byte_identical(self):
        """FV Files / How non-negotiable: conjure-prototypes.md, skills/cross-research/SKILL.md and
        agents/cross-research-chef/AGENT.md are byte-identical to before the plan (hash Check). Altered for Task
        27.4 (plan/plan-27/task-4.md): SKILL.md and AGENT.md are pinned to their hashes after that Task."""
        snap = snapshot()
        want = {PROTOTYPES: snap["playbooks_sha256"][PROTOTYPES],
                SKILL: "77ea8407cceb41b7767a38974043af152f5158ccf3d4951051266197853573db",
                AGENT: "b64af81ad2e12dc3e8db31bee63d4c5b852cad1036aeba9d5df0201d4b54b640"}
        diff = {}
        for rel, digest in want.items():
            now = sha(rel)
            self.note("%-55s baseline %s now %s" % (rel, digest, now))
            if now != digest:
                diff[rel] = now
        self.assertEqual(diff, {}, "changed since before plan 5 (baseline %s): %r" % (snap["commit"][:7], diff))

    @run_scoped
    def test_guard_only_the_nine_playbooks_change_outside_the_layer(self):
        """How: files changed are only the 9 playbooks, plus the Verification Layer (and the plan's own plan/
        files). Every other file outside test/, plan/ and the verify skill matches the baseline."""
        changed, added = changed_outside_layer()
        self.note("changed or removed: %r\nadded: %r" % (changed, added))
        others = [f for f in changed + added if f not in NINE]
        self.assertEqual(others, [], "files other than the 9 playbooks changed or were added: %r" % others)

    @run_scoped
    def test_guard_no_new_tool_mcp_server_or_package(self):
        """How non-negotiable: no new tool, MCP server or package is installed; no new dependency file or settings
        entry in the diff (package manifests, lock files, requirements, .mcp.json, settings*.json)."""
        changed, added = changed_outside_layer()
        layer_settings = [f for f in project_files() if re.search(DEPENDENCY_FILES, f)]
        snap = snapshot()
        new_or_changed = sorted(set(f for f in changed + added if re.search(DEPENDENCY_FILES, f)) |
                                set(f for f in layer_settings if f not in snap["tracked_sha256"] and
                                    f not in snap["untracked"]))
        self.note("dependency or settings files now: %r\nnew or changed since baseline: %r" %
                  (layer_settings, new_or_changed))
        self.assertEqual(new_or_changed, [], "new or changed dependency/settings files: %r" % new_or_changed)

    @run_scoped
    def test_guard_no_plan_1_2_or_3_check_loosened(self):
        """Permissions: no other plan-1, plan-2 or plan-3 Check may be loosened. Every Check file of plans 1-3 and
        every shared helper stays byte-identical to the layer as committed with the one allowed alteration (the
        plan-1 playbook guard)."""
        want = snapshot()["earlier_checks_sha256"]
        diff = sorted(f for f, d in want.items() if sha(f) != d)
        self.note("files checked: %d\nchanged or missing: %r" % (len(want), diff))
        self.assertEqual(diff, [], "Checks of plans 1-3 or their helpers changed: %r" % diff)


if __name__ == "__main__":
    unittest.main()
