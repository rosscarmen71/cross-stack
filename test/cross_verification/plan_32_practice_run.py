"""The scriptable half of plan 32's three practice runs (plan/plan-32.md, How, Proof).

    python3 -m test.cross_verification.plan_32_practice_run home                  build the test home: README install, from a copy of HEAD
    python3 -m test.cross_verification.plan_32_practice_run fingerprint           record the user's real setup before the runs
    python3 -m test.cross_verification.plan_32_practice_run prepare <run>         build a run's throwaway project (1, 2, 2b or 3)
    python3 -m test.cross_verification.plan_32_practice_run step 1-built          run 1: build plan 1, add a test by hand, add plan 2
    python3 -m test.cross_verification.plan_32_practice_run collect <run>         copy what the run left into plan/plan-32/evidence/
    python3 -m test.cross_verification.plan_32_practice_run transcript <run> <agent .jsonl> <name>   a run agent's trimmed transcript
    python3 -m test.cross_verification.plan_32_practice_run verify                Must-have 6: the real setup is unchanged

The model's part of each run (the agent following the installed skills, the scripted user's answers and the two
judges) is started by whoever drives the runs, and saved beside what `collect` copies. The test home cannot sign in
to Claude Code by itself (only the user can run `/login` there), so this script never starts `claude`.

Environment: PLAN32_HOME (default <scratchpad>/plan32-home), PLAN32_RUNS (default <scratchpad>/plan32-runs).
Writes only under those two folders and plan/plan-32/evidence/.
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

SCRATCH = os.environ.get("PLAN32_SCRATCH") or tempfile.gettempdir()
HOME = os.environ.get("PLAN32_HOME") or os.path.join(SCRATCH, "plan32-home")
RUNS = os.environ.get("PLAN32_RUNS") or os.path.join(SCRATCH, "plan32-runs")
STACK = os.path.join(HOME, "cross-skills")
INSTALLED = os.path.join(HOME, ".claude", "skills")
CHECKER = os.path.join(INSTALLED, "cross-verification", "tools", "check-coverage-maps")
PRACTICE = os.path.join(FIXTURES, "plan-32", "practice")
EVIDENCE = os.path.join(ROOT, "plan", "plan-32", "evidence")
REAL_CLAUDE = os.path.expanduser("~/.claude")
GUARDED = ["skills", "agents", "rules", "hooks", "settings.json", "CLAUDE.md"]
PROJECTS = {"this project": os.path.dirname(os.path.dirname(os.path.dirname(ROOT))) if ".claude/worktrees" in ROOT
            else ROOT,
            "cross-skills-trial": os.path.expanduser("~/Desktop/cross-skills-trial"),
            "Evonics_Gym": os.path.expanduser("~/Evonics_Gym")}
FINGERPRINT = os.path.join(SCRATCH, "plan32-fingerprint.json")
MARKER = os.path.join(SCRATCH, "plan32-marker")
GIT = ["git", "-c", "user.name=practice", "-c", "user.email=practice@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false"]


def git(cwd, *args):
    return subprocess.run(GIT + list(args), cwd=cwd, check=True, capture_output=True, text=True).stdout


def env_for_home():
    keep = ("PATH", "LANG", "TERM", "USER", "LOGNAME", "SHELL")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    env.update(HOME=HOME)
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
    print("test home: %s\ninstalled checker: %s (%s)" % (HOME, CHECKER, "ok" if os.path.isfile(CHECKER) else "MISSING"))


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
                                capture_output=True, text=True).stdout
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=folder, capture_output=True, text=True).stdout.strip()
        out["projects"][name] = {"folder": folder, "head": head, "status": status}
    return out


def newer_than_marker():
    """Files changed since the marker, in the guarded parts of ~/.claude and in each project outside .git and the
    worktrees other sessions work in."""
    found = []
    roots = [os.path.join(REAL_CLAUDE, n) for n in GUARDED] + [p for p in PROJECTS.values()]
    for top in roots:
        if not os.path.exists(top):
            continue
        cmd = ["find", top, "-newer", MARKER, "-not", "-path", "*/.git/*", "-not", "-path", "*/.claude/worktrees/*",
               "-not", "-path", "*/.cross-worktrees/*", "-not", "-path", "*/__pycache__/*", "-type", "f"]
        found += subprocess.run(cmd, capture_output=True, text=True).stdout.split()
    return sorted(found)


def fingerprint():
    with open(MARKER, "w") as handle:
        handle.write("plan 32 practice runs start\n")
    with open(FINGERPRINT, "w") as handle:
        json.dump(real_setup(), handle, indent=1)
    print(FINGERPRINT)


def verify():
    before = json.load(open(FINGERPRINT))
    after = real_setup()
    changed_claude = sorted(k for k in set(before["claude"]) | set(after["claude"])
                            if before["claude"].get(k) != after["claude"].get(k))
    lines = ["~/.claude (%s): %d files hashed, %s" % (", ".join(GUARDED), len(after["claude"]),
                                                    "unchanged" if not changed_claude else "CHANGED: %r" % changed_claude)]
    for name, now in after["projects"].items():
        was = before["projects"][name]
        same = (was["head"], was["status"]) == (now["head"], now["status"])
        lines.append("%s (%s): HEAD %s, git status %s" % (name, now["folder"], now["head"][:7],
                                                          "unchanged" if same else "CHANGED"))
    newer = newer_than_marker()
    lines.append("files written since the runs started, in those places: %s" % (newer or "none"))
    ok = not changed_claude and not newer and all(
        (before["projects"][n]["head"], before["projects"][n]["status"]) == (v["head"], v["status"])
        for n, v in after["projects"].items())
    lines.append("Must-have 6: %s" % ("PASS" if ok else "FAIL"))
    os.makedirs(EVIDENCE, exist_ok=True)
    with open(os.path.join(EVIDENCE, "must-have-6.txt"), "w") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


def copy_in(src, dest):
    shutil.copytree(src, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))


def checker_line(text):
    return text.replace("python3 CHECKER test", "python3 %s test" % CHECKER)


def new_project(run):
    project = os.path.join(RUNS, run, "project")
    shutil.rmtree(os.path.join(RUNS, run), ignore_errors=True)
    os.makedirs(project)
    return project


def commit(project, message):
    git(project, "add", "-A")
    git(project, "commit", "-qm", message)


def prepare(run):
    project = new_project(run)
    if run == "1":
        copy_in(os.path.join(PRACTICE, "shelf", "start"), project)
        git(project, "init", "-q", "-b", "main")
        commit(project, "Shelf, before plan 1")
        git(project, "checkout", "-qb", "cross/plan-1")
    elif run in ("2", "2b"):
        copy_in(os.path.join(PRACTICE, "ledger"), project)
        if run == "2b":
            os.makedirs(os.path.join(project, "test", "coverage"))
            shutil.copy(os.path.join(ROOT, "skills", "cross-verification", "templates", "layer.md"),
                        os.path.join(project, "test", "coverage", "layer.md"))
        git(project, "init", "-q", "-b", "main")
        commit(project, "Ledger, filed by plan")
        git(project, "checkout", "-qb", "cross/plan-2")
    elif run == "3":
        later = os.path.join(PRACTICE, "shelf-later")
        copy_in(os.path.join(later, "main"), project)
        layer = os.path.join(project, "test", "coverage", "layer.md")
        text = checker_line(open(layer).read())
        open(layer, "w").write(text)
        git(project, "init", "-q", "-b", "main")
        commit(project, "Shelf in main: plans 1 and 2, and Task 3.1")
        for branch in ("plan-3", "plan-4"):
            git(project, "checkout", "-qb", "cross/%s" % branch, "main")
            copy_in(os.path.join(later, "%s-branch" % branch), project)
            commit(project, "%s's work on its Plan Branch" % branch)
        git(project, "checkout", "-q", "main")
    else:
        raise SystemExit("no run %s" % run)
    print(project)


def step(name):
    project = os.path.join(RUNS, "1", "project")
    if name != "1-built":
        raise SystemExit("no step %s" % name)
    shutil.copy(os.path.join(PRACTICE, "shelf", "plan-1-built", "shelf.py"), os.path.join(project, "shelf.py"))
    commit(project, "Build plan 1")
    git(project, "checkout", "-q", "main")
    git(project, "merge", "-q", "--no-ff", "-m", "Merge plan 1", "cross/plan-1")
    copy_in(os.path.join(PRACTICE, "shelf", "by-hand"), project)
    commit(project, "A test added by hand")
    copy_in(os.path.join(PRACTICE, "shelf", "plan-2"), project)
    commit(project, "Plan 2, approved")
    git(project, "checkout", "-qb", "cross/plan-2")
    print(project)


def collect(run):
    project = os.path.join(RUNS, run, "project")
    out = os.path.join(EVIDENCE, "run-%s" % run)
    os.makedirs(out, exist_ok=True)
    branches = git(project, "branch", "--format=%(refname:short)").split()
    log = git(project, "log", "--all", "--graph", "--stat", "--format=%h %s (%D)")
    status = git(project, "status", "--porcelain", "--untracked-files=all")
    open(os.path.join(out, "git-log.txt"), "w").write(log + "\n== git status ==\n" + status)
    diffs = []
    for branch in branches:
        if branch != "main":
            diffs.append("== main...%s ==\n%s" % (branch, git(project, "diff", "--name-status", "main...%s" % branch)))
    open(os.path.join(out, "changed-files.txt"), "w").write("\n".join(diffs))
    layers = []
    for branch in branches:
        view = tempfile.mkdtemp(prefix="plan32-collect-")
        git(project, "worktree", "add", "-q", "--detach", view, branch)
        coverage = os.path.join(view, "test", "coverage")
        if os.path.isdir(coverage):
            dest = os.path.join(out, "layer-%s" % branch.replace("/", "-"))
            shutil.rmtree(dest, ignore_errors=True)
            shutil.copytree(coverage, dest)
            proc = subprocess.run(["python3", CHECKER, "test"], cwd=view, capture_output=True, text=True)
            layers.append("== %s: check-coverage-maps test (exit %d) ==\n%s%s"
                          % (branch, proc.returncode, proc.stdout, proc.stderr))
        else:
            layers.append("== %s: no coverage/ folder ==" % branch)
        git(project, "worktree", "remove", "--force", view)
    open(os.path.join(out, "checker.txt"), "w").write("\n".join(layers) + "\n")
    print(out)


def trimmed(jsonl):
    """The agent's text, each tool call with its input, and each tool result cut to 1500 characters."""
    out = []
    for line in open(jsonl, encoding="utf-8"):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        content = event.get("message", {}).get("content")
        if isinstance(content, str):
            out.append("**%s:**\n\n%s\n" % (event.get("type"), content))
            continue
        for part in content or []:
            if part.get("type") == "text":
                out.append("**%s:**\n\n%s\n" % (event.get("type"), part["text"]))
            elif part.get("type") == "tool_use":
                call = json.dumps(part["input"], ensure_ascii=False)[:3000]
                out.append("**tool call %s:**\n\n~~~\n%s\n~~~\n" % (part["name"], call))
            elif part.get("type") == "tool_result":
                body = part.get("content")
                body = body if isinstance(body, str) else "\n".join(c.get("text", "") for c in body or [])
                cut = body[:1500] + ("\n[... %d more characters]" % (len(body) - 1500) if len(body) > 1500 else "")
                out.append("**tool result:**\n\n~~~\n%s\n~~~\n" % cut.replace("~~~", "~ ~ ~"))
    return "\n".join(out)


def transcript(run, jsonl, name):
    out = os.path.join(EVIDENCE, "run-%s" % run)
    os.makedirs(out, exist_ok=True)
    full = os.path.join(out, "transcript-%s.md" % name)
    with open(full, "w", encoding="utf-8") as handle:
        handle.write("# Practice run %s: %s (trimmed)\n\n%s" % (run, name, trimmed(jsonl)))
    questions = os.path.join(RUNS, run, "questions.md")
    if os.path.isfile(questions):
        shutil.copy(questions, os.path.join(out, "questions.md"))
    print(full)


def main(argv):
    stage = argv[0] if argv else ""
    if stage == "home":
        make_home()
    elif stage == "fingerprint":
        fingerprint()
    elif stage == "verify":
        return verify()
    elif stage == "prepare":
        prepare(argv[1])
    elif stage == "step":
        step(argv[1])
    elif stage == "collect":
        collect(argv[1])
    elif stage == "transcript":
        transcript(argv[1], argv[2], argv[3])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
