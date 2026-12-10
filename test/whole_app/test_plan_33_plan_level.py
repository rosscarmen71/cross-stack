"""Plan-level items of plan/plan-33.md: the move's PR (task-3-demos/01-the-pr-text.spec.md, demo 02 slide 4), what it
holds (Must-have 4), main keeping the old Checks until it is merged (Must-have 3), and the move catching up with main.

These are `run-only · plan 33`: they read this plan's own PR and branches, so each is run-scoped. The PR is read with
`gh`: PLAN33_MOVE_PR (a number or URL), else the PR of the current branch."""
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, read, run_scoped
from test.helpers.plan_33 import SORTING, Plan33Check, find_pr, git, module_path, sorting_rows

PARTS = ("Real bugs", "Removed", "Kept, but unclear", "Moved, not run", "Numbers", "Fresh check",
         "Plans to correct before they are built")
NUMBERS = re.compile(r"(\d+) before = (\d+) moved \+ (\d+) sorted in \+ (\d+) moved, not run \+ (\d+) repaired and "
                     r"moved \+ (\d+) last result \+ (\d+) removed \+ (\d+) real bugs? \+ (\d+) unclear")
NUMBER_LEAVES = ("moved", "sorted in", "moved, not run", "repaired", "last result", "removed", "real bug", "unclear")
OLD_PATH = re.compile(r"test/plan_\d+/|test\.plan_\d+\.|plan-\d+-coverage\.md")


def stale_plans():
    """Plans not yet built (approved, in progress or paused, other than 33, with no `test/plan_<n>/` of their own here)
    whose files name a real `test/plan_<n>/` path or `plan-<n>-coverage.md` (with a number, not a placeholder)."""
    folder = os.path.join(ROOT, "plan")
    stale = []
    for name in sorted(os.listdir(folder)):
        hit = re.fullmatch(r"plan-(\d+)\.md", name)
        if not hit or hit.group(1) == "33" or not re.search(r"\*\*Status:\*\*\s*(approved|in progress|paused)",
                                                           read("plan/" + name) or ""):
            continue
        if os.path.isdir(os.path.join(ROOT, "test", "plan_%s" % hit.group(1))):
            continue  # built here: its Checks are moved by this move, so the plan is not "unbuilt"
        texts = [read("plan/" + name) or ""]
        for top, _, files in os.walk(os.path.join(folder, "plan-%s" % hit.group(1))):
            texts += [open(os.path.join(top, f), encoding="utf-8", errors="replace").read()
                      for f in files if f.endswith(".md")]
        if any(re.search(r"test/plan_\d+/|plan-\d+-coverage\.md", t) for t in texts):
            stale.append(hit.group(1))
    return stale


def main_ref():
    for ref in ("main", "origin/main"):
        if subprocess.run(["git", "rev-parse", "--verify", "--quiet", ref], cwd=ROOT, capture_output=True).returncode == 0:
            return ref
    return None


class PlanLevel(Plan33Check):
    GROUP = "plan"

    def pr(self):
        try:
            pr = find_pr()
        except AssertionError as error:
            self.note(str(error))
            raise
        self.save("pr.json", repr(pr))
        return pr

    def parts(self, body):
        """{part title: its text}, found in PARTS order; fails naming the first part that is missing or out of
        order."""
        at, starts = 0, []
        for title in PARTS:
            hit = re.compile(r"(?im)^\W*%s\b" % re.escape(title)).search(body, at)
            self.assertIsNotNone(hit, "the PR text has no %r part after the parts before it" % title)
            starts.append((title, hit.start(), hit.end()))
            at = hit.end()
        out = {}
        for i, (title, _, end) in enumerate(starts):
            stop = starts[i + 1][1] if i + 1 < len(starts) else len(body)
            out[title] = body[end:stop]
        return out

    @run_scoped
    def test_pr_text_has_its_parts_in_order_and_empty_ones_say_none(self):
        """PR text spec Behaviors 1 and 2, demo 02 slide 4: Real bugs, Removed, Kept but unclear, Moved not run,
        Numbers, Fresh check, Plans to correct; a part with nothing in it says "none"."""
        body = self.pr()["body"] or ""
        self.save("pr-body.md", body)
        parts = self.parts(body)
        rows = sorting_rows(self.require(SORTING))[1]
        for title, leaves in (("Real bugs", ("real bug",)), ("Removed", ("removed", "last result")),
                              ("Kept, but unclear", ("unclear",)), ("Moved, not run", ("moved, not run",))):
            if not [r for r in rows if r["Leaf"] in leaves]:
                self.assertRegex(parts[title], r"(?i)\bnone\b", "%s is empty and must say none" % title)
        if not [r for r in rows if r["Leaf"] == "repaired"]:
            self.assertRegex(parts["Fresh check"], r"(?i)\bnone\b", "Fresh check is empty and must say none")
        if not stale_plans():
            self.assertRegex(parts["Plans to correct before they are built"], r"(?i)\bnone\b",
                             "Plans to correct is empty and must say none")
        self.assertIn("ask for any one back in this PR", body)

    @run_scoped
    def test_pr_numbers_add_up_with_0_missing(self):
        """PR text spec Rules: `<old count> before = <n> moved + ... + <n> unclear`, then `0 missing · every Check that
        passed before passes after`, and the numbers are the sorting table's."""
        body = self.pr()["body"] or ""
        hit = NUMBERS.search(body)
        self.assertIsNotNone(hit, "no Numbers line in the PR text")
        values = [int(v) for v in hit.groups()]
        self.assertEqual(values[0], sum(values[1:]), hit.group(0))
        self.assertIn("0 missing · every Check that passed before passes after", body)
        rows = sorting_rows(self.require(SORTING))[1]
        self.assertEqual(values[0], len(rows))
        self.assertEqual(values[1:], [len([r for r in rows if r["Leaf"] == leaf]) for leaf in NUMBER_LEAVES])

    @run_scoped
    def test_pr_names_every_check_the_user_must_read_by_its_old_id(self):
        """PR text spec Rules, demo 01 leaves 3, 5, 7 and 8: real bugs, removed, last result and unclear Checks by old
        id with their reason; moved-not-run ones by old id or module, never as passed."""
        body = self.pr()["body"] or ""
        rows = sorting_rows(self.require(SORTING))[1]
        unnamed = [r["Old Check"] for r in rows if r["Leaf"] in ("real bug", "removed", "last result", "unclear")
                   and r["Old Check"] not in body]
        unnamed += [r["Old Check"] for r in rows if r["Leaf"] == "moved, not run" and r["Old Check"] not in body
                    and module_path(r["Old Check"]) not in body
                    and module_path(r["Old Check"])[:-3].replace("/", ".") not in body]
        self.note("not named: %r" % unnamed)
        self.assertEqual(unnamed, [])

    @run_scoped
    def test_pr_lists_approved_unbuilt_plans_that_name_old_paths(self):
        """The plan's Final Verification, What Changes From Before and demo 02's Behavior 9: every plan not yet built
        (approved, or being built and not in main) whose files name a `test/plan_<n>/` path or a `plan-<n>-coverage.md`
        is listed under Plans to correct."""
        listing = self.parts(self.pr()["body"] or "")["Plans to correct before they are built"]
        stale = stale_plans()
        self.note("unbuilt plans naming old paths: %r" % stale)
        missing = [n for n in stale if not re.search(r"\bplan[- ]%s\b" % n, listing)]
        self.assertEqual(missing, [], "approved plans naming old paths that the PR does not list")

    @run_scoped
    def test_pr_holds_only_the_move(self):
        """The plan's Final Verification and Must-have 4: Checks, their fixtures, helpers and maps under test/,
        plan/plan-33/sorting.md (and the fresh agent's Evidence in plan/plan-33/evidence/), and in skills and guides
        only lines that name moved paths. A real bug is never fixed in the move."""
        pr = self.pr()
        diff = subprocess.run(["gh", "pr", "diff", str(pr["number"])], cwd=ROOT, capture_output=True, text=True,
                              timeout=300)
        self.assertEqual(diff.returncode, 0, diff.stderr)
        self.save("pr.diff", diff.stdout)
        rows = sorting_rows(self.require(SORTING))[1]
        new_paths = {r["New file"] for r in rows if r["New file"]}
        new_paths |= {p.rsplit("/", 1)[0] + "/" for p in new_paths}
        names = re.compile("|".join([OLD_PATH.pattern, r"test/coverage/", r"test\.helpers\.plan_\d+",
                                     r"test/helpers/plan_\d+"] + [re.escape(p) for p in sorted(new_paths)] +
                                    [re.escape(p[:-3].replace("/", ".")) for p in sorted(new_paths) if p.endswith(".py")]))
        problems, current = [], None
        for line in diff.stdout.splitlines():
            head = re.match(r"diff --git a/(\S+) b/(\S+)", line)
            if head:
                current = head.group(2)
                continue
            if current is None or current.startswith("test/") or current == SORTING or \
                    current.startswith("plan/plan-33/evidence/"):
                continue
            if current.startswith("plan/"):
                problems.append("%s: a plan file other than the sorting table" % current)
                current = None
                continue
            if re.match(r"[+-](?![+-]{2} )", line) and line[1:].strip() and not names.search(line):
                problems.append("%s: %s" % (current, line[:160]))
        self.note("\n".join(problems))
        self.assertEqual(problems, [])


class MainKeepsTheOldChecks(Plan33Check):
    """Must-have 3: until the move's PR is merged, every old Check file is still in place on main. Guard: true now."""
    GROUP = "plan"

    @run_scoped
    def test_every_old_check_file_is_still_on_main(self):
        ref = main_ref()
        self.assertIsNotNone(ref, "no main branch")
        base = git(ROOT, "merge-base", "HEAD", ref).strip()
        old = [f for f in git(ROOT, "ls-tree", "-r", "--name-only", base, "--", "test").split()
               if re.match(r"test/(plan_\d+/.+\.py|plan-\d+-coverage\.md)$", f) and "__pycache__" not in f]
        on_main = set(git(ROOT, "ls-tree", "-r", "--name-only", ref, "--", "test").split())
        gone = sorted(set(old) - on_main)
        self.note("old Check files at %s: %d; gone from %s: %r" % (base[:7], len(old), ref, gone))
        if not old:
            self.skipTest("the merge-base with %s holds no old Check file: the move is merged" % ref)
        self.assertEqual(gone, [])


class CatchUp(Plan33Check):
    """While the PR waits: before the merge, the move has taken in main and moved any `test/plan_<n>/` main has."""
    GROUP = "plan"

    @run_scoped
    def test_the_move_has_caught_up_with_main(self):
        ref = main_ref()
        self.assertIsNotNone(ref, "no main branch")
        ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", ref, "HEAD"], cwd=ROOT).returncode == 0
        on_main = {m.group(0) for f in git(ROOT, "ls-tree", "-r", "--name-only", ref, "--", "test").split()
                   for m in [re.match(r"test/plan_\d+/", f)] if m}
        here = {m.group(0) for f in git(ROOT, "ls-tree", "-r", "--name-only", "HEAD", "--", "test").split()
                for m in [re.match(r"test/plan_\d+/", f)] if m}
        self.note("%s is in HEAD: %s; plan folders on %s: %r; still here: %r" % (ref, ancestor, ref, sorted(on_main),
                                                                              sorted(here)))
        self.assertTrue(ancestor, "the move has not taken in %s" % ref)
        self.assertEqual(sorted(here), [], "plan folders not moved: %r" % sorted(here))


if __name__ == "__main__":
    unittest.main()
