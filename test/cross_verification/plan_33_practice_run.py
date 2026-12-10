"""The scriptable half of plan 33's three practice runs of `move.md` (plan/plan-33.md, How, Proof of the method).

    python3 -m test.cross_verification.plan_33_practice_run home                  build the test home: README install, from a copy of HEAD
    python3 -m test.cross_verification.plan_33_practice_run fingerprint <run>     record the user's real setup before a run
    python3 -m test.cross_verification.plan_33_practice_run prepare <run>         build a run's throwaway project (1, 2 or 3)
    python3 -m test.cross_verification.plan_33_practice_run collect <run>         copy what the run left into plan/plan-33/evidence/run-<run>/
    python3 -m test.cross_verification.plan_33_practice_run verify <run>          Must-have 5: the real setup is unchanged after the run

The runs:
  1. A small project filed by plan, with one Check on each leaf of demo 01, and plan 9 asking for the move.
  2. A project that has moved (main), with plan 4's branch still filed by plan: /cross-verification for plan 4 must
     move plan 4's Checks first, in a commit of its own, and carry on in the one set.
  3. Run 1 again, where the scripted user asks for a removed Check back in the PR, and then closes the PR without
     merging.

The model's part of each run (an agent in the test home following the installed `/cross-verification` and `move.md`
on the prepared project, the scripted user's answers, and two judges on different models scoring the run against
demos 01 and 02) is started by whoever drives the runs, because only the user can sign the test home in to Claude Code.
It saves, in plan/plan-33/evidence/run-<run>/: `transcript.md` (the run, with the scripted user's turns) and
`verdicts.json` ({"<judge model>": {"overall": "pass" or "fail", "reasons": [...]}, ...}, one entry per judge).

Environment: PLAN33_SCRATCH (default: the system temp folder), PLAN33_HOME (default <scratch>/plan33-home),
PLAN33_RUNS (default <scratch>/plan33-runs). Writes only under those two folders and plan/plan-33/evidence/.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import FIXTURES, ROOT

SCRATCH = os.environ.get("PLAN33_SCRATCH") or tempfile.gettempdir()
HOME = os.environ.get("PLAN33_HOME") or os.path.join(SCRATCH, "plan33-home")
RUNS = os.environ.get("PLAN33_RUNS") or os.path.join(SCRATCH, "plan33-runs")
STACK = os.path.join(HOME, "cross-skills")
INSTALLED = os.path.join(HOME, ".claude", "skills")
TOOLS = os.path.join(INSTALLED, "cross-verification", "tools")
MOVES = os.path.join(FIXTURES, "plan-33", "moves")
PRACTICE = os.path.join(FIXTURES, "plan-33", "practice")
EVIDENCE = os.path.join(ROOT, "plan", "plan-33", "evidence")
REAL_CLAUDE = os.path.expanduser("~/.claude")
GUARDED = ["skills", "agents", "rules", "hooks", "settings.json", "CLAUDE.md"]
PROJECTS = {"this project": os.path.dirname(os.path.dirname(os.path.dirname(ROOT))) if ".claude/worktrees" in ROOT
            else ROOT,
            "cross-skills-trial": os.path.expanduser("~/Desktop/cross-skills-trial"),
            "Evonics_Gym": os.path.expanduser("~/Evonics_Gym")}
GIT = ["git", "-c", "user.name=practice", "-c", "user.email=practice@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false"]


def git(cwd, *args):
    return subprocess.run(GIT + list(args), cwd=cwd, check=True, capture_output=True, text=True).stdout


def env_for_home():
    keep = ("PATH", "LANG", "TERM", "USER", "LOGNAME", "SHELL")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    env.update(HOME=HOME, PYTHONDONTWRITEBYTECODE="1")
    return env


def make_home():
    shutil.rmtree(HOME, ignore_errors=True)
    os.makedirs(STACK)
    archive = subprocess.run(["git", "archive", "HEAD"], cwd=ROOT, check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", STACK], input=archive, check=True)
    readme = open(os.path.join(STACK, "README.md"), encoding="utf-8").read()
    install = readme.split("## Install", 1)[1].split("\n## ", 1)[0]
    for block in re.findall(r"```sh\n(.*?)```", install, re.S):
        subprocess.run(["sh", "-e", "-c", block], cwd=STACK, env=env_for_home(), check=True)
    for tool in ("check-move", "check-coverage-maps"):
        full = os.path.join(TOOLS, tool)
        print("installed %s: %s (%s)" % (tool, full, "ok" if os.path.isfile(full) else "MISSING"))
    print("installed move.md: %s" % ("ok" if os.path.isfile(os.path.join(
        INSTALLED, "cross-verification", "playbooks", "move.md")) else "MISSING"))
    print("test home: %s" % HOME)


def sha(full):
    return os.readlink(full) if os.path.islink(full) else hashlib.sha256(open(full, "rb").read()).hexdigest()


def real_setup():
    out = {"claude": {}, "projects": {}}
    for name in GUARDED:
        top = os.path.join(REAL_CLAUDE, name)
        paths = [top] if os.path.isfile(top) or os.path.islink(top) else [
            os.path.join(d, f) for d, _, fs in os.walk(top, followlinks=False) for f in fs]
        for full in sorted(paths):
            out["claude"][os.path.relpath(full, REAL_CLAUDE)] = sha(full)
    for name, folder in PROJECTS.items():
        status = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=folder,
                                capture_output=True, text=True).stdout if os.path.isdir(folder) else "(missing)"
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=folder, capture_output=True,
                              text=True).stdout.strip() if os.path.isdir(folder) else "(missing)"
        out["projects"][name] = {"folder": folder, "head": head, "status": status}
    return out


def fingerprint_path(run):
    return os.path.join(SCRATCH, "plan33-fingerprint-%s.json" % run)


def marker_path(run):
    return os.path.join(SCRATCH, "plan33-marker-%s" % run)


def fingerprint(run):
    with open(marker_path(run), "w") as handle:
        handle.write("plan 33 practice run %s starts\n" % run)
    with open(fingerprint_path(run), "w") as handle:
        json.dump(real_setup(), handle, indent=1)
    print(fingerprint_path(run))


def newer_than_marker(run):
    found = []
    roots = [os.path.join(REAL_CLAUDE, n) for n in GUARDED] + list(PROJECTS.values())
    for top in roots:
        if not os.path.exists(top):
            continue
        cmd = ["find", top, "-newer", marker_path(run), "-not", "-path", "*/.git/*", "-not", "-path",
               "*/.claude/worktrees/*", "-not", "-path", "*/.cross-worktrees/*", "-not", "-path", "*/__pycache__/*",
               "-type", "f"]
        found += subprocess.run(cmd, capture_output=True, text=True).stdout.split()
    return sorted(found)


def verify(run):
    before = json.load(open(fingerprint_path(run)))
    after = real_setup()
    changed = sorted(k for k in set(before["claude"]) | set(after["claude"])
                     if before["claude"].get(k) != after["claude"].get(k))
    lines = ["~/.claude (%s): %d files hashed, %s" % (", ".join(GUARDED), len(after["claude"]),
                                                    "unchanged" if not changed else "CHANGED: %r" % changed)]
    same = True
    for name, now in after["projects"].items():
        was = before["projects"][name]
        ok = (was["head"], was["status"]) == (now["head"], now["status"])
        same = same and ok
        lines.append("%s (%s): HEAD %s, git status %s" % (name, now["folder"], now["head"][:7],
                                                          "unchanged" if ok else "CHANGED"))
    newer = newer_than_marker(run)
    lines.append("files written since the run started, in those places: %s" % (newer or "none"))
    passed = not changed and not newer and same
    lines.append("Must-have 5: %s" % ("PASS" if passed else "FAIL"))
    out = os.path.join(EVIDENCE, "run-%s" % run)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "must-have-5.txt"), "w") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if passed else 1


def lay(src, dest, subst=None):
    for folder, _, files in os.walk(src):
        for name in files:
            full = os.path.join(folder, name)
            target = os.path.join(dest, os.path.relpath(full, src))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            text = open(full, encoding="utf-8").read()
            for key, value in (subst or {}).items():
                text = text.replace(key, value)
            open(target, "w", encoding="utf-8").write(text)


def commit(project, message):
    git(project, "add", "-A")
    git(project, "commit", "-qm", message)


def project_of(run):
    return os.path.join(RUNS, run, "project")


def prepare(run):
    project = project_of(run)
    shutil.rmtree(os.path.join(RUNS, run), ignore_errors=True)
    os.makedirs(project)
    earlier = {"@THIS_BEFORE@": "e5f6a7b", "@BEFORE@": "e5f6a7b",
               "@CHECKER@": os.path.join(TOOLS, "check-coverage-maps")}
    if run in ("1", "3"):
        booking = os.path.join(PRACTICE, "booking")
        lay(os.path.join(MOVES, "before"), project)
        lay(booking, project)
        shutil.rmtree(os.path.join(project, "history"))
        os.remove(os.path.join(project, "plan", "plan-9.md"))
        lay(os.path.join(booking, "history"), project)
        git(project, "init", "-q", "-b", "main")
        commit(project, "Booking, plans 1 and 2 built, filed by plan")
        for rel in ("plan/plan-2/demos/rooms.html", "plan/plan-2/sample-bookings.txt", "docs/rates.txt"):
            os.remove(os.path.join(project, rel))
        commit(project, "Tidy up: delete plan 2's demos and samples, and the old rates page")
        shutil.copy(os.path.join(booking, "plan", "plan-9.md"), os.path.join(project, "plan", "plan-9.md"))
        commit(project, "Plan 9, approved: move this project's tests")
        git(project, "checkout", "-qb", "cross/plan-9")
    elif run == "2":
        lay(os.path.join(MOVES, "after"), project, earlier)
        shutil.copy(os.path.join(MOVES, "before", "booking.py"), os.path.join(project, "booking.py"))
        for rel in ("plan/plan-1.md", "plan/plan-2.md"):
            shutil.copy(os.path.join(MOVES, "before", rel), os.path.join(project, rel))
        lay(os.path.join(PRACTICE, "late-plan"), project)
        os.remove(os.path.join(project, "plan", "plan-4.md"))
        shutil.rmtree(os.path.join(project, "plan", "plan-4"))
        text = open(os.path.join(project, "plan", "plan-9.md")).read().replace("in progress", "done")
        open(os.path.join(project, "plan", "plan-9.md"), "w").write(text)
        git(project, "init", "-q", "-b", "main")
        commit(project, "Booking in main: moved into one set by plan 9")
        git(project, "checkout", "-qb", "cross/plan-4")
        lay(os.path.join(MOVES, "late-plan", "before"), project, earlier)
        lay(os.path.join(PRACTICE, "late-plan", "plan"), os.path.join(project, "plan"))
        commit(project, "Plan 4, Task 4.1 built on its Plan Branch, filed the old way")
    else:
        raise SystemExit("no run %s" % run)
    print(project)


def run_tool(project, *args):
    proc = subprocess.run(["python3"] + list(args), cwd=project, capture_output=True, text=True,
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return "$ %s\n%s%s(exit %d)\n" % (" ".join(args), proc.stdout, proc.stderr, proc.returncode)


def collect(run):
    project = project_of(run)
    out = os.path.join(EVIDENCE, "run-%s" % run)
    os.makedirs(out, exist_ok=True)
    branches = git(project, "branch", "--format=%(refname:short)").split()
    current = git(project, "rev-parse", "--abbrev-ref", "HEAD").strip()
    log = git(project, "log", "--all", "--graph", "--stat", "--format=%h %s (%D)")
    status = git(project, "status", "--porcelain", "--untracked-files=all")
    open(os.path.join(out, "git-log.txt"), "w").write(log + "\n== git status ==\n" + status)
    open(os.path.join(out, "main-test-files.txt"), "w").write(git(project, "ls-tree", "-r", "--name-only", "main",
                                                                  "--", "test"))
    work = "cross/plan-9" if run in ("1", "3") else "cross/plan-4"
    tools = []
    if work in branches:
        git(project, "checkout", "-q", work)
        base = git(project, "merge-base", "main", work).strip()
        if run == "2":
            # The commit before the late move: plan 4's own first commit on its branch, where it filed the old way.
            first = git(project, "log", "--reverse", "--format=%H", "%s..%s" % (base, work)).split()
            base = first[0] if first else base
            open(os.path.join(out, "late-commits.txt"), "w").write(git(
                project, "log", "--reverse", "--name-status", "-M", "--format=== %h %s", "%s..%s" % (base, work)))
            tools.append(run_tool(project, os.path.join(TOOLS, "check-move"), "test", "--before", base, "--table",
                                  "plan/plan-4/sorting.md", "--plan", "4"))
        else:
            tools.append(run_tool(project, os.path.join(TOOLS, "check-move"), "test", "--before", base, "--table",
                                  "plan/plan-9/sorting.md"))
        tools.append(run_tool(project, os.path.join(TOOLS, "check-coverage-maps"), "test"))
        for rel in ("plan/plan-9/sorting.md", "plan/plan-4/sorting.md"):
            if os.path.isfile(os.path.join(project, rel)):
                shutil.copy(os.path.join(project, rel), os.path.join(out, os.path.basename(os.path.dirname(rel)) +
                                                                     "-sorting.md"))
        coverage = os.path.join(project, "test", "coverage")
        if os.path.isdir(coverage):
            dest = os.path.join(out, "coverage")
            shutil.rmtree(dest, ignore_errors=True)
            shutil.copytree(coverage, dest)
        open(os.path.join(out, "test-files.txt"), "w").write(git(project, "ls-tree", "-r", "--name-only", work,
                                                                 "--", "test"))
        open(os.path.join(out, "changed-files.txt"), "w").write(
            git(project, "diff", "--name-status", "-M", "main...%s" % work))
        git(project, "checkout", "-q", current)
    else:
        tools.append("no branch %s\n" % work)
    open(os.path.join(out, "tools.txt"), "w").write("\n".join(tools))
    print(out)


def main(argv):
    stage = argv[0] if argv else ""
    if stage == "home":
        make_home()
    elif stage == "fingerprint":
        fingerprint(argv[1])
    elif stage == "verify":
        return verify(argv[1])
    elif stage == "prepare":
        prepare(argv[1])
    elif stage == "collect":
        collect(argv[1])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
