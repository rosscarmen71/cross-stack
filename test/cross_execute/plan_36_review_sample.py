"""Builds one of the six prepared PRs of Task 36.1 (test/fixtures/plan-36/review/) as a throwaway git repo, so a fresh
judge can review it by "Reviewing A PR" exactly as it would a real PR: a description, a diff against the PR's base,
the Sub-plan and its demos.

    python3 -m test.cross_execute.plan_36_review_sample <name> <empty folder>

makes <folder>/repo (base `cross/plan-7`, PR branch `cross/plan-7-task-2` checked out) and <folder>/pr/title.txt and
body.md, and prints the brief for the judge. It never names what the PR should get back."""
import os
import shutil
import subprocess
import sys

from test.helpers.base import FIXTURES, path

REVIEW = os.path.join(FIXTURES, "plan-36", "review")
NAMES = ["unclear-in-a-minute", "not-asked-for", "no-proof", "no-before-after", "jargon", "good"]
BASE, BRANCH = "cross/plan-7", "cross/plan-7-task-2"


def _git(repo, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="Sample", GIT_AUTHOR_EMAIL="sample@example.com",
               GIT_COMMITTER_NAME="Sample", GIT_COMMITTER_EMAIL="sample@example.com",
               GIT_AUTHOR_DATE="2026-12-01T10:00:00", GIT_COMMITTER_DATE="2026-12-01T10:00:00")
    return subprocess.run(["git", "-C", repo] + list(args), check=True, capture_output=True, text=True, env=env).stdout


def build(name, dest):
    """Build the prepared PR `name` in the empty folder `dest`; returns its paths and branches."""
    if name not in NAMES:
        raise SystemExit("unknown prepared PR %r; expected one of %s" % (name, ", ".join(NAMES)))
    repo, pr = os.path.join(dest, "repo"), os.path.join(dest, "pr")
    shutil.copytree(os.path.join(REVIEW, "project"), repo)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "start the calendar")
    _git(repo, "branch", BASE)
    _git(repo, "checkout", "-q", "-b", BRANCH, BASE)
    for layer in ["good", name]:
        after = os.path.join(REVIEW, layer, "after")
        if os.path.isdir(after):
            shutil.copytree(after, repo, dirs_exist_ok=True)
    for folder, _, files in os.walk(repo):          # stored as .sample so the layer's runner never collects them
        for f in files:
            if f.endswith(".sample"):
                os.rename(os.path.join(folder, f), os.path.join(folder, f[:-len(".sample")]))
    _git(repo, "add", "-A")
    with open(os.path.join(REVIEW, name, "title.txt"), encoding="utf-8") as handle:
        title = handle.read().strip()
    _git(repo, "commit", "-q", "-m", title)
    os.makedirs(pr)
    for part in ["title.txt", "body.md"]:
        shutil.copy(os.path.join(REVIEW, name, part), pr)
    return {"repo": repo, "pr": pr, "base": BASE, "branch": BRANCH, "title": title,
            "body": os.path.join(pr, "body.md"), "sub_plan": os.path.join(repo, "plan", "plan-7", "task-2.md")}


def brief(built):
    return "\n".join([
        "Review a PR, following \"Reviewing A PR\" in your definition.",
        "- Project: %s (run in it; change nothing)" % built["repo"],
        "- PR: %s into %s" % (built["branch"], built["base"]),
        "- Title: %s" % built["title"],
        "- Description: %s" % built["body"],
        "- Sub-plan: %s (plan: plan/plan-7.md, demos: plan/plan-7/task-2-demos/)" % built["sub_plan"],
        "- PR template, with the five never-OK rules: %s" % path("skills/cross-execute/templates/pr.md"),
    ])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    print(brief(build(sys.argv[1], os.path.abspath(sys.argv[2]))))
