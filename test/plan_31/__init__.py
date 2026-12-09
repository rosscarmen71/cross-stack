"""Checks of plan/plan-31.md (plans that wait for each other).

A fixture project is a folder of test/fixtures/plan-31/cases/: its `plan/` is the project folder, its `main/plan/`
holds the plan files on origin's main, and `open-prs.txt` lists the heads of open PRs that a fake `gh` reports."""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import FIXTURES, PROJECT, Check

TOOL = os.path.join(PROJECT, "tools", "plan-waits")
CASES = os.path.join(FIXTURES, "plan-31", "cases")
SKILLS = {"cross-plan": "skills/cross-plan/SKILL.md", "cross-execute": "skills/cross-execute/SKILL.md"}
TEMPLATE = "skills/cross-plan/templates/plan.md"
RULES = "skills/cross-plan/plans-that-wait.md"
WORKFLOW = "docs/workflow.md"

FAKE_GH = """#!/bin/sh
[ -n "$FAKE_GH_FAIL" ] && { echo "not logged in" >&2; exit 1; }
head=""; while [ $# -gt 0 ]; do [ "$1" = "--head" ] && head="$2"; shift; done
if [ -n "$FAKE_GH_PRS" ] && grep -qx "$head" "$FAKE_GH_PRS"; then echo '[{"number": 7}]'; else echo '[]'; fi
"""


def git(cwd, *args):
    return subprocess.run(["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
                          cwd=cwd, check=True, capture_output=True, text=True).stdout


class Project:
    """A fixture case made into a git project with a bare `origin`, in a temp folder."""

    def __init__(self, case, origin=True):
        self.box = tempfile.mkdtemp(prefix="plan31-")
        self.root = os.path.join(self.box, "project")
        source = os.path.join(CASES, case)
        os.makedirs(self.root)
        git(self.root, "init", "-q", "-b", "main")
        main_plans = os.path.join(source, "main", "plan")
        if os.path.isdir(main_plans):
            shutil.copytree(main_plans, os.path.join(self.root, "plan"))
        with open(os.path.join(self.root, "README.md"), "w") as handle:
            handle.write("fixture\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "main")
        if origin:
            git(self.box, "init", "-q", "--bare", "-b", "main", "origin.git")
            git(self.root, "remote", "add", "origin", os.path.join(self.box, "origin.git"))
            git(self.root, "push", "-q", "origin", "main")
        git(self.root, "checkout", "-q", "-b", "work")
        shutil.rmtree(os.path.join(self.root, "plan"), ignore_errors=True)
        shutil.copytree(os.path.join(source, "plan"), os.path.join(self.root, "plan"))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "work")
        self.bin = os.path.join(self.box, "bin")
        os.makedirs(self.bin)
        with open(os.path.join(self.bin, "gh"), "w") as handle:
            handle.write(FAKE_GH)
        os.chmod(os.path.join(self.bin, "gh"), 0o755)
        prs = os.path.join(source, "open-prs.txt")
        self.env = dict(os.environ, PATH=self.bin + os.pathsep + os.environ["PATH"],
                        FAKE_GH_PRS=prs if os.path.isfile(prs) else "")

    def run(self, *args, gh_fails=False):
        env = dict(self.env, FAKE_GH_FAIL="1" if gh_fails else "")
        return subprocess.run([sys.executable, TOOL, *args], cwd=self.root, env=env, capture_output=True, text=True,
                              timeout=60)

    def state(self):
        """Every file's hash outside .git, and every git ref other than origin's remote-tracking refs."""
        files = {}
        for folder, dirs, names in os.walk(self.root):
            dirs[:] = [d for d in dirs if d != ".git"]
            for name in names:
                full = os.path.join(folder, name)
                files[os.path.relpath(full, self.root)] = hashlib.sha256(open(full, "rb").read()).hexdigest()
        refs = [r for r in git(self.root, "for-each-ref", "--format=%(refname) %(objectname)").splitlines()
                if not r.startswith("refs/remotes/origin/")]
        return files, refs, git(self.root, "symbolic-ref", "HEAD").strip()

    def close(self):
        shutil.rmtree(self.box, ignore_errors=True)


class Plan31Check(Check):
    PLAN = "31"

    def checker(self, case, *args, origin=True, gh_fails=False):
        """Run plan-waits in a fixture project; returns (stdout, exit code) and records both as Evidence."""
        project = Project(case, origin)
        try:
            proc = project.run(*args, gh_fails=gh_fails)
        finally:
            project.close()
        self.note("$ plan-waits %s   (case %s)\n%s%s-> exit %d" % (" ".join(args), case, proc.stdout, proc.stderr,
                                                                  proc.returncode))
        return proc.stdout + proc.stderr, proc.returncode
