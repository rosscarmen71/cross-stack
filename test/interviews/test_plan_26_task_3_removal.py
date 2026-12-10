"""Task 26.3: remove the old interviews (plan/plan-26/task-3.md, task-3-demos/01-what-goes.spec.md)."""
import hashlib
import os
import re
import subprocess
import unittest

from test.helpers.base import ROOT, Check, path, read, run_scoped
from test.helpers.plan_26 import (CP_STEP31_NEW, REMOVED_FOLDERS, REMOVED_SKILLS, USER_GRILL_ME_COPY,
                          USER_GRILL_ME_SHA256, expected_text)

SKIP = ("plan/", "test/fixtures/", "test/evidence/", ".git/")


def project_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, universal_newlines=True)
    if out.returncode == 0 and out.stdout.strip():
        return [f for f in out.stdout.splitlines() if f]
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        found += [os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/") for f in filenames]
    return found


class Removal(Check):
    PLAN = "26"
    GROUP = "task-3"

    def test_the_four_skills_are_gone_from_the_project(self):
        left = [f for f in REMOVED_FOLDERS if os.path.exists(path(f))]
        self.note("still present: %r" % left)
        self.assertEqual(left, [])

    def test_no_file_outside_plan_and_fixtures_names_them(self):
        pattern = re.compile("|".join(re.escape(n) for n in REMOVED_SKILLS))
        hits = []
        for rel in project_files():
            if rel.startswith(SKIP) or "__pycache__" in rel or not os.path.isfile(path(rel)):
                continue
            with open(path(rel), "rb") as handle:
                text = handle.read().decode("utf-8", "replace")
            if pattern.search(text):
                hits.append(rel)
        self.note("files naming a removed skill: %r" % hits)
        self.assertEqual(hits, [])

    def test_the_users_own_copy_is_kept_byte_for_byte(self):
        """Must-have 3: the copy matches the hash of the user's original, taken before anything was deleted."""
        full = path(USER_GRILL_ME_COPY)
        self.assertTrue(os.path.isfile(full), "%s is missing" % USER_GRILL_ME_COPY)
        with open(full, "rb") as handle:
            digest = hashlib.sha256(handle.read()).hexdigest()
        self.note("sha256 %s, expected %s" % (digest, USER_GRILL_ME_SHA256))
        self.assertEqual(digest, USER_GRILL_ME_SHA256)

    def test_cross_plan_step_3_1_runs_grill_how_with_domain_modeling(self):
        text = self.require("skills/cross-plan/SKILL.md")
        self.assertIn("1. **Determine `how` to close the delta.** " + CP_STEP31_NEW, text)

    @run_scoped
    def test_cross_plan_changes_only_the_named_lines(self):
        text = self.require("skills/cross-plan/SKILL.md")
        self.assertEqual(text, expected_text("skills/cross-plan/SKILL.md"), "lines of /cross-plan outside the named ones changed")

    def test_guides_keep_the_kept_skills_in_their_rows(self):
        catalogue = self.require("docs/skill-catalogue.md")
        self.assertIn("| `domain-modeling` | A general interview with docs, and glossary and ADR upkeep. | adapted from Matt Pocock |", catalogue)
        self.assertRegex(catalogue, r"(?m)^\| `grilling` \| The base interview skill\. \| Matt Pocock, edited in place, in ")
        picking = self.require("docs/picking-a-skill.md")
        self.assertIn("| `/grill-how` |", picking)

    def test_rebuilt_pictures_show_none_of_them(self):
        from test.helpers.svg import norm, parse
        shown = {}
        for name in ("calls.svg", "pick-a-skill.svg"):
            nodes = parse(self.require("docs/images/" + name))[0]
            shown[name] = [norm(n.text) for n in nodes]
        self.note("node texts: %r" % shown)
        self.assertIn("grill-how step 3", shown["calls.svg"])
        self.assertFalse(any("docs" in t for texts in shown.values() for t in texts if "grill" in t))

    def test_build_py_draws_the_committed_pictures(self):
        import shutil
        import sys
        import tempfile
        folder = tempfile.mkdtemp(prefix="cross-check-plan26-build-")
        try:
            shutil.copytree(path("docs/images"), os.path.join(folder, "images"), ignore=shutil.ignore_patterns("*.svg"))
            run = subprocess.run([sys.executable, os.path.join(folder, "images", "build.py")], stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, timeout=120)
            self.assertEqual(run.returncode, 0, run.stdout)
            for name in ("calls.svg", "pick-a-skill.svg", "principle-clarify-first.svg", "principle-ask-only-real-choices.svg"):
                with open(os.path.join(folder, "images", name), "rb") as a, open(path("docs/images/" + name), "rb") as b:
                    self.assertEqual(a.read(), b.read(), "%s is not what build.py draws" % name)
        finally:
            shutil.rmtree(folder, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
