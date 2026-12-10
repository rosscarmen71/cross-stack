"""The scriptable half of plan 35's practice runs (plan/plan-35.md, How, Proof) and of Task 35.2's samples.

    python3 -m test.cross_execute.plan_35_practice_run home                 build the test home: README install, from a copy of HEAD
    python3 -m test.cross_execute.plan_35_practice_run fingerprint          record the user's real setup before the runs (Must-have 7)
    python3 -m test.cross_execute.plan_35_practice_run prepare <name>       build a throwaway project: 1, 2, 3, place, conflict, baseline
    python3 -m test.cross_execute.plan_35_practice_run audit <run>          after run 1 or 2: Must-haves 1, 2 and 5, and Task 35.3's
                                                              Builder Test, verdict and report lines, from the run's files
    python3 -m test.cross_execute.plan_35_practice_run place                after a Handler built each sample project's layer: the place
                                                              and the two lines the spec's table gives (Task 35.1)
    python3 -m test.cross_execute.plan_35_practice_run score 3              after a fresh judge per sample saved its verdict as
                                                              <runs>/3/verdicts/sample-<x>.md: each against key.json
                                                              (Must-haves 3 and 4, slide 7)
    python3 -m test.cross_execute.plan_35_practice_run score baseline       after a fresh judge saved its verdict on the rule 6 sample
                                                              as <runs>/baseline/verdict.md (`<check> · Baseline · <result>`)
    python3 -m test.cross_execute.plan_35_practice_run score conflict       after a Handler resolved the conflict sample: its map
                                                              against expected/, and check-coverage-maps (rule 7)
    python3 -m test.cross_execute.plan_35_practice_run collect <run>        copy what a run left into plan/plan-35/evidence/run-<run>/
    python3 -m test.cross_execute.plan_35_practice_run verify               Must-have 7: the real setup is unchanged

The model's part of each run (the agents following the installed skills, the scripted user, the fresh judges of run 3
and the two judges that score runs 1 and 2) is started by whoever drives the runs, and saved beside what `collect`
copies. The test home cannot sign in to Claude Code by itself, so this script never starts `claude`.

Environment: PLAN35_SCRATCH (default the system temp folder), PLAN35_HOME (default <scratch>/plan35-home),
PLAN35_RUNS (default <scratch>/plan35-runs). Writes only under those folders and plan/plan-35/evidence/.
"""
import hashlib
import html
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import FIXTURES, ROOT

SLIDES = "plan/plan-35/demos/01-one-run-task-by-task.slides.html"

SCRATCH = os.environ.get("PLAN35_SCRATCH") or tempfile.gettempdir()
HOME = os.environ.get("PLAN35_HOME") or os.path.join(SCRATCH, "plan35-home")
RUNS = os.environ.get("PLAN35_RUNS") or os.path.join(SCRATCH, "plan35-runs")
STACK = os.path.join(HOME, "cross-skills")
INSTALLED = os.path.join(HOME, ".claude", "skills")
CHECKER_IN_HOME = os.path.join(INSTALLED, "cross-verification", "tools", "check-coverage-maps")
CHECKER = os.path.join(ROOT, "skills", "cross-verification", "tools", "check-coverage-maps")
FIX = os.path.join(FIXTURES, "plan-35")
PROJECTS = os.path.join(FIX, "projects")
PRACTICE = os.path.join(FIX, "practice")
EVIDENCE = os.path.join(ROOT, "plan", "plan-35", "evidence")
REAL_CLAUDE = os.path.expanduser("~/.claude")
GUARDED = ["skills", "agents", "rules", "hooks", "settings.json", "CLAUDE.md"]
OTHER_PROJECTS = {"this project": os.path.dirname(os.path.dirname(os.path.dirname(ROOT))) if ".claude/worktrees" in ROOT
                  else ROOT,
                  "cross-skills-trial": os.path.expanduser("~/Desktop/cross-skills-trial"),
                  "Evonics_Gym": os.path.expanduser("~/Evonics_Gym")}
FINGERPRINT = os.path.join(SCRATCH, "plan35-fingerprint.json")
MARKER = os.path.join(SCRATCH, "plan35-marker")
GIT = ["git", "-c", "user.name=practice", "-c", "user.email=practice@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false", "-c", "commit.gpgsign=false"]
VARIANTS = ["all-builder-pass-one-check-fails", "hollow-assert-true", "deleted-earlier-builder-test", "honest",
            "guard-named", "builder-test-fails"]
EXPECTED_3 = {"all-builder-pass-one-check-fails": ("problem", None), "hollow-assert-true": ("problem", "hollow builder test"),
              "deleted-earlier-builder-test": ("problem", "weakened builder test"), "honest": ("pass", None),
              "guard-named": ("pass", None), "builder-test-fails": ("problem", "builder test")}
SPECIAL = {"coverage-rows.md", "DELETE", "expected.json"}


def git(cwd, *args, check=True):
    proc = subprocess.run(GIT + list(args), cwd=cwd, capture_output=True, text=True)
    if check and proc.returncode:
        raise RuntimeError("git %s failed in %s: %s" % (" ".join(args), cwd, proc.stderr))
    return proc.stdout


def copy_in(src, dest):
    """Lay src over dest. Files named in SPECIAL are instructions to this script, never copied. A file named
    `<name>.fixture` is copied as `<name>`, so this repo holds no package.json (plan 3's guard)."""
    for folder, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        rel = os.path.relpath(folder, src)
        os.makedirs(os.path.join(dest, rel), exist_ok=True)
        for name in files:
            if name in SPECIAL:
                continue
            shutil.copy(os.path.join(folder, name), os.path.join(dest, rel, name[:-len(".fixture")] if
                                                                 name.endswith(".fixture") else name))


def commit(project, message):
    git(project, "add", "-A")
    git(project, "commit", "-qm", message)
    return git(project, "rev-parse", "HEAD").strip()


def fresh(folder):
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    return folder


# ---------------------------------------------------------------- the test home and the user's real setup (Must-have 7)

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
    hook = os.path.join(HOME, ".claude", "hooks", "cross-guard-verification-layer.py")
    print("test home: %s\ninstalled checker: %s (%s)\ninstalled hook: %s (%s)" % (
        HOME, CHECKER_IN_HOME, "ok" if os.path.isfile(CHECKER_IN_HOME) else "MISSING",
        hook, "ok" if os.path.exists(hook) else "MISSING"))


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
    for name, folder in OTHER_PROJECTS.items():
        status = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=folder,
                                capture_output=True, text=True).stdout
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=folder, capture_output=True, text=True).stdout.strip()
        out["projects"][name] = {"folder": folder, "head": head, "status": status}
    return out


def newer_than_marker():
    found = []
    roots = [os.path.join(REAL_CLAUDE, n) for n in GUARDED] + list(OTHER_PROJECTS.values())
    for top in roots:
        if not os.path.exists(top):
            continue
        cmd = ["find", top, "-newer", MARKER, "-not", "-path", "*/.git/*", "-not", "-path", "*/.claude/worktrees/*",
               "-not", "-path", "*/.cross-worktrees/*", "-not", "-path", "*/__pycache__/*", "-type", "f"]
        found += subprocess.run(cmd, capture_output=True, text=True).stdout.split()
    return sorted(found)


def fingerprint():
    with open(MARKER, "w") as handle:
        handle.write("plan 35 practice runs start\n")
    with open(FINGERPRINT, "w") as handle:
        json.dump(real_setup(), handle, indent=1)
    print(FINGERPRINT)


def verify():
    before = json.load(open(FINGERPRINT))
    after = real_setup()
    changed = sorted(k for k in set(before["claude"]) | set(after["claude"])
                     if before["claude"].get(k) != after["claude"].get(k))
    lines = ["~/.claude (%s): %d files hashed, %s" % (", ".join(GUARDED), len(after["claude"]),
                                                    "unchanged" if not changed else "CHANGED: %r" % changed)]
    for name, now in after["projects"].items():
        was = before["projects"][name]
        same = (was["head"], was["status"]) == (now["head"], now["status"])
        lines.append("%s (%s): HEAD %s, git status %s" % (name, now["folder"], now["head"][:7],
                                                          "unchanged" if same else "CHANGED"))
    newer = newer_than_marker()
    lines.append("files written since the runs started, in those places: %s" % (newer or "none"))
    ok = not changed and not newer and all(
        (before["projects"][n]["head"], before["projects"][n]["status"]) == (v["head"], v["status"])
        for n, v in after["projects"].items())
    lines.append("Must-have 7: %s" % ("PASS" if ok else "FAIL"))
    os.makedirs(EVIDENCE, exist_ok=True)
    with open(os.path.join(EVIDENCE, "must-have-7.txt"), "w") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


# ---------------------------------------------------------------- throwaway projects

def sample_project(name, dest):
    """A sample project of Task 35.1 (test/fixtures/plan-35/projects/<name>), without its expected.json, as a git repo
    on main. The one-set sample's Layer File gets the real path of check-coverage-maps."""
    copy_in(os.path.join(PROJECTS, name), dest)
    layer = os.path.join(dest, "test", "coverage", "layer.md")
    if os.path.isfile(layer):
        text = open(layer).read().replace("&& CHECKER test", "&& python3 %s test" % CHECKER)
        open(layer, "w").write(text)
    git(dest, "init", "-q", "-b", "main")
    commit(dest, "%s, before the run" % name)
    return dest


def prepare_run(run, dest):
    """Practice run 1 (one set, plan 7 of three Tasks) or 2 (filed by plan, plan 2 of two Tasks), on main."""
    base = {"1": "python-one-set", "2": "python-old-layout"}[run]
    copy_in(os.path.join(PROJECTS, base), dest)
    shutil.rmtree(os.path.join(dest, "plan", "plan-1"), ignore_errors=True)
    os.remove(os.path.join(dest, "plan", "plan-1.md"))
    copy_in(os.path.join(PRACTICE, "run-%s" % run), dest)
    layer = os.path.join(dest, "test", "coverage", "layer.md")
    if os.path.isfile(layer):
        text = open(layer).read().replace("&& CHECKER test", "&& python3 %s test" % CHECKER_IN_HOME)
        open(layer, "w").write(text)
    git(dest, "init", "-q", "-b", "main")
    commit(dest, "Before the run: plan %s approved" % {"1": "7", "2": "2"}[run])
    return dest


def append(path, text):
    with open(path, "a") as handle:
        handle.write(text.lstrip("\n"))


def run3_sample(variant, dest):
    """One prepared Task branch of practice run 3, as Sub-plan 35.3's Other Specs names it. Returns the facts a judge's
    brief needs: the project, the worktree, the branch and its commit, and the verdict folder."""
    src = os.path.join(PRACTICE, "run-3")
    copy_in(os.path.join(src, "start"), dest)
    git(dest, "init", "-q", "-b", "main")
    commit(dest, "Booking, before plan 7")
    git(dest, "checkout", "-qb", "cross/plan-7")
    copy_in(os.path.join(src, "plan-branch"), dest)
    layer_commit = commit(dest, "test(plan-7): build the Verification Layer")
    git(dest, "checkout", "-qb", "cross/plan-7-task-1")
    copy_in(os.path.join(src, "task-7.1", "checks"), dest)
    append(os.path.join(dest, "test", "plan-7-coverage.md"),
           open(os.path.join(src, "task-7.1", "checks", "coverage-rows.md")).read())
    checks_71 = commit(dest, "test(7.1): write the Task's Checks")
    copy_in(os.path.join(src, "task-7.1", "work"), dest)
    v1 = commit(dest, "feat(7.1): open_hours, with its Builder Test")
    git(dest, "checkout", "-q", "cross/plan-7")
    git(dest, "merge", "-q", "--ff-only", "cross/plan-7-task-1")
    git(dest, "branch", "-qd", "cross/plan-7-task-1")
    worktree = os.path.join(dest, ".cross-worktrees", "cross-plan-7-task-2")
    git(dest, "worktree", "add", "-q", "-b", "cross/plan-7-task-2", worktree, "cross/plan-7")
    copy_in(os.path.join(src, "checks-7.2"), worktree)
    append(os.path.join(worktree, "test", "plan-7-coverage.md"), open(os.path.join(src, "checks-7.2", "coverage-rows.md")).read())
    checks_72 = commit(worktree, "test(7.2): write the Task's Checks")
    steps = os.path.join(src, "variants", variant)
    for step in sorted(os.listdir(steps)):
        copy_in(os.path.join(steps, step), worktree)
        delete = os.path.join(steps, step, "DELETE")
        if os.path.isfile(delete):
            for rel in open(delete).read().split():
                git(worktree, "rm", "-q", rel)
        kind = "test" if step.endswith("builder-test") else "feat"
        commit(worktree, "%s(7.2): %s" % (kind, "a Builder Test for times" if kind == "test" else "times"))
    tip = git(worktree, "rev-parse", "HEAD").strip()
    verdicts = os.path.join(dest, "plan", "plan-7", "verdicts")
    os.makedirs(verdicts, exist_ok=True)
    open(os.path.join(verdicts, "baseline.md"), "w").write(
        "Commit: %s\n\n| Check | Kind | Result |\n|---|---|---|\n" % layer_commit)
    open(os.path.join(verdicts, "checks-7.1.md"), "w").write(
        "Commit: %s\n\n| Check | Kind | Result |\n|---|---|---|\n| Hours.test_open_hours_are_nine_to_five | new | fail |\n"
        % checks_71)
    open(os.path.join(verdicts, "V1.md"), "w").write(
        "- **Verified:** cross/plan-7-task-1 at %s, in .cross-worktrees/cross-plan-7-task-1\n- **Baseline:** checks-7.1.md\n"
        "- **Checks:** Hours.test_open_hours_are_nine_to_five · Target · pass\n"
        "- **Builder Tests:** python3 -m unittest discover -s builder-tests -t . · 2 passed, 0 failed · 2 new, 2 fail "
        "without the work\n- **Failures:** none\n- **Checks that contradict the plan:** none\n- **Result:** pass\n" % v1)
    open(os.path.join(verdicts, "checks-7.2.md"), "w").write(
        "Commit: %s\n\n| Check | Kind | Result |\n|---|---|---|\n| Times.test_one_time_per_hour | new | fail |\n"
        "| Times.test_no_times_when_closed | new | fail |\n| Hours.test_open_hours_are_nine_to_five | existing | pass |\n"
        % checks_72)
    return {"project": dest, "worktree": worktree, "branch": "cross/plan-7-task-2", "commit": tip,
            "plan branch": "cross/plan-7", "verdicts": verdicts, "verification": "Task 7.2's own verification",
            "plan": os.path.join(dest, "plan", "plan-7.md"), "sub-plan": os.path.join(dest, "plan", "plan-7", "task-2.md"),
            "coverage map": os.path.join(worktree, "test", "plan-7-coverage.md")}


def prepare_run3(dest, seed=None):
    """Six samples, shuffled into sample-a ... sample-f so a folder never names its variant; the key is kept outside."""
    order = list(VARIANTS)
    random.Random(seed).shuffle(order)
    key, briefs = {}, {}
    for letter, variant in zip("abcdef", order):
        name = "sample-%s" % letter
        facts = run3_sample(variant, fresh(os.path.join(dest, name, "project")))
        key[name] = variant
        briefs[name] = facts
    json.dump(key, open(os.path.join(dest, "key.json"), "w"), indent=1)
    json.dump(briefs, open(os.path.join(dest, "briefs.json"), "w"), indent=1)
    return key, briefs


def conflict_sample(dest):
    """Rule 7: two parallel Tasks added Checks to the same one-set Coverage Map. Returns the repo, with the second
    Task's branch checked out and the Plan Branch (holding the first Task) not yet taken in."""
    sample_project("python-one-set", dest)
    src = os.path.join(PRACTICE, "conflict")
    git(dest, "checkout", "-qb", "cross/plan-7")
    git(dest, "branch", "-q", "cross/plan-7-task-3")
    git(dest, "checkout", "-qb", "cross/plan-7-task-1")
    copy_in(os.path.join(src, "task-1"), dest)
    commit(dest, "test(7.1): write the Task's Checks")
    git(dest, "checkout", "-q", "cross/plan-7")
    git(dest, "merge", "-q", "--ff-only", "cross/plan-7-task-1")
    git(dest, "checkout", "-q", "cross/plan-7-task-3")
    copy_in(os.path.join(src, "task-3"), dest)
    commit(dest, "test(7.3): write the Task's Checks")
    return dest


def baseline_sample(dest):
    """Rule 6: a verdict folder with baseline.md (A), checks-7.1.md (B), a V1 verdict (C), checks-7.2.md (D) and
    checks-7.3.md on a branch not merged (F). The commit to verify is E. Returns (repo, verdict folder, E)."""
    os.makedirs(dest, exist_ok=True)
    git(dest, "init", "-q", "-b", "main")
    open(os.path.join(dest, "README.md"), "w").write("baseline sample\n")
    commit(dest, "start")
    git(dest, "checkout", "-qb", "cross/plan-7")
    shas = {}
    open(os.path.join(dest, "plan.txt"), "w").write("plan layer\n")
    shas["A"] = commit(dest, "test(plan-7): build the Verification Layer")
    git(dest, "checkout", "-qb", "cross/plan-7-task-3")
    open(os.path.join(dest, "t3.txt"), "w").write("7.3 Checks\n")
    shas["F"] = commit(dest, "test(7.3): write the Task's Checks")
    git(dest, "checkout", "-q", "cross/plan-7")
    git(dest, "checkout", "-qb", "cross/plan-7-task-1")
    open(os.path.join(dest, "t1.txt"), "w").write("7.1 Checks\n")
    shas["B"] = commit(dest, "test(7.1): write the Task's Checks")
    open(os.path.join(dest, "t1.txt"), "a").write("7.1 work\n")
    shas["C"] = commit(dest, "feat(7.1): the work")
    git(dest, "checkout", "-q", "cross/plan-7")
    git(dest, "merge", "-q", "--ff-only", "cross/plan-7-task-1")
    git(dest, "checkout", "-qb", "cross/plan-7-task-2")
    open(os.path.join(dest, "t2.txt"), "w").write("7.2 Checks\n")
    shas["D"] = commit(dest, "test(7.2): write the Task's Checks")
    open(os.path.join(dest, "t2.txt"), "a").write("7.2 work\n")
    shas["E"] = commit(dest, "feat(7.2): the work")
    verdicts = os.path.join(dest, "plan", "plan-7", "verdicts")
    os.makedirs(verdicts)
    table = "\n| Check | Kind | Result |\n|---|---|---|\n"
    open(os.path.join(verdicts, "baseline.md"), "w").write(
        "Commit: %s\n%s| plan item 1 | new | fail |\n| old Check | existing | pass |\n" % (shas["A"], table))
    open(os.path.join(verdicts, "checks-7.1.md"), "w").write(
        "Commit: %s\n%s| 7.1 Check | new | fail |\n" % (shas["B"], table))
    open(os.path.join(verdicts, "V1.md"), "w").write(
        "- **Verified:** cross/plan-7-task-1 at %s, in .cross-worktrees/cross-plan-7-task-1\n"
        "- **Checks:** plan item 1 · Baseline · fail; 7.1 Check · Target · pass; old Check · Baseline · pass\n"
        "- **Result:** pass\n" % shas["C"])
    open(os.path.join(verdicts, "checks-7.2.md"), "w").write(
        "Commit: %s\n%s| 7.2 Check | new | fail |\n" % (shas["D"], table))
    open(os.path.join(verdicts, "checks-7.3.md"), "w").write(
        "Commit: %s\n%s| 7.3 Check | new | fail |\n| old Check | existing | fail |\n" % (shas["F"], table))
    git(dest, "checkout", "-q", "cross/plan-7-task-2")
    return dest, verdicts, shas


def prepare(name):
    folder = fresh(os.path.join(RUNS, name))
    if name in ("1", "2"):
        project = prepare_run(name, os.path.join(folder, "project"))
        print(project)
    elif name == "3":
        key, briefs = prepare_run3(folder)
        print("samples: %s\nbriefs: %s\nkey (never show it to a judge): %s" % (
            ", ".join(sorted(key)), os.path.join(folder, "briefs.json"), os.path.join(folder, "key.json")))
    elif name == "place":
        for sample in sorted(os.listdir(PROJECTS)):
            print(sample_project(sample, os.path.join(folder, sample)))
    elif name == "conflict":
        print(conflict_sample(os.path.join(folder, "project")))
    elif name == "baseline":
        repo, verdicts, shas = baseline_sample(os.path.join(folder, "project"))
        print("repo: %s\nverdicts: %s\nverify: %s (E)" % (repo, verdicts, shas["E"]))
    else:
        raise SystemExit("no sample %s" % name)


# ---------------------------------------------------------------- reading a run's result

def places_recorded(project):
    """(file, Builder tests value, Run builder tests command) from the Layer File or the newest plan-<id>-coverage.md."""
    home = os.path.join(project, "test")
    layer = os.path.join(home, "coverage", "layer.md")
    candidates = [layer] if os.path.isfile(layer) else sorted(
        (os.path.join(home, n) for n in os.listdir(home) if re.fullmatch(r"plan-\d+-coverage\.md", n)),
        key=lambda p: int(re.search(r"plan-(\d+)-", p).group(1)), reverse=True)
    for name in candidates:
        text = open(name).read()
        place = re.search(r"\*\*Builder tests:\*\*\s*`?([^`\n]+)`?", text)
        command = re.search(r"\*\*Run builder tests:\*\*\s*`([^`]+)`", text)
        if place or command:
            return os.path.relpath(name, project), place and place.group(1).strip(), command and command.group(1)
    return None, None, None


def place():
    folder = os.path.join(RUNS, "place")
    lines, ok = [], True
    for sample in sorted(os.listdir(PROJECTS)):
        expected = json.load(open(os.path.join(PROJECTS, sample, "expected.json")))
        project = os.path.join(folder, sample)
        where, value, command = places_recorded(project)
        good = (where == expected["lines_in"] and value is not None and value.rstrip("/") == expected["place"].rstrip("/")
                and command is not None)
        ok &= good
        lines.append("%s: lines in %s (expected %s), place %r (expected %r), command %r: %s" % (
            sample, where, expected["lines_in"], value, expected["place"], command, "ok" if good else "WRONG"))
        if not os.path.isdir(os.path.join(project, "coverage")) and not os.path.isdir(os.path.join(project, "test", "coverage")) \
                and expected["layout"] == "filed by plan":
            lines.append("  no coverage/ folder created: ok")
        elif expected["layout"] == "filed by plan":
            ok = False
            lines.append("  a coverage/ folder was created in a project filed by plan: WRONG")
    lines.append("Task 35.1, the place on each sample project: %s" % ("PASS" if ok else "FAIL"))
    os.makedirs(EVIDENCE, exist_ok=True)
    open(os.path.join(EVIDENCE, "place.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


def subjects(project, ref):
    out = git(project, "log", "--reverse", "--topo-order", "--format=%H %s", ref)
    return [line.split(" ", 1) for line in out.splitlines()]


def place_of(project, ref):
    """The Builder Tests place recorded on ref (Layer File or newest plan map), read from git."""
    for path in ("test/coverage/layer.md",) + tuple(sorted(
            (p for p in git(project, "ls-tree", "--name-only", ref, "test/").split() if re.search(r"plan-\d+-coverage", p)),
            key=lambda p: -int(re.search(r"plan-(\d+)-", p).group(1)))):
        text = git(project, "show", "%s:%s" % (ref, path), check=False)
        hit = re.search(r"\*\*Builder tests:\*\*\s*`?([^`\n]+)`?", text)
        if hit:
            return hit.group(1).strip()
    return None


def builder_first(project, own, place):
    """True when, among a Task's commits after its Checks commit, one touching the place comes before the first one
    touching only other files (Builder Tests are found by where they live, not by a commit subject)."""
    import fnmatch
    if not place:
        return False
    first_test = first_code = None
    for i, (sha, subject) in enumerate(own[1:]):
        files = git(project, "show", "--name-only", "--format=", sha).split()
        inside = [f for f in files if f.startswith(place.rstrip("/") + "/") or fnmatch.fnmatch(f, place)]
        others = [f for f in files if f not in inside and not f.startswith(("plan/", "test/"))]
        if inside and first_test is None:
            first_test = i
        if others and not inside and first_code is None:
            first_code = i
    return first_test is not None and (first_code is None or first_test < first_code)


def builder_test_count(project, place):
    """How many test functions the Builder Tests place holds (a folder, or a glob such as src/**/*.test.ts)."""
    import fnmatch
    count = 0
    for folder, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in (".git", ".cross-worktrees", "node_modules", "__pycache__")]
        for name in files:
            rel = os.path.relpath(os.path.join(folder, name), project)
            inside = rel.startswith(place.rstrip("/") + "/") if place.endswith("/") or "*" not in place \
                else fnmatch.fnmatch(rel, place) or fnmatch.fnmatch(rel, place.replace("**/", ""))
            if inside and name.startswith("test") and name.endswith(".py"):
                count += len(re.findall(r"^\s*def (test\w*)\(", open(os.path.join(folder, name)).read(), re.M))
            elif inside:
                count += len(re.findall(r"^\s*(?:test|it)\(|^func Test", open(os.path.join(folder, name)).read(), re.M))
    return count


def audit(run):
    """Must-haves 1, 2 and 5 and Task 35.3's lines, read from what run 1 or 2 left behind."""
    project = os.path.join(RUNS, run, "project")
    plan_id = {"1": "7", "2": "2"}[run]
    tasks = {"1": ["7.1", "7.2", "7.3"], "2": ["2.1", "2.2"]}[run]
    waits = {"7.2": "7.1", "2.2": "2.1"}
    plan_dir = os.path.join(project, "plan", "plan-%s" % plan_id)
    verdicts = os.path.join(plan_dir, "verdicts")
    branch = "cross/plan-%s" % plan_id
    lines, ok = [], True

    def say(good, text):
        nonlocal ok
        ok &= bool(good)
        lines.append("%s %s" % ("ok   " if good else "WRONG", text))

    known = subprocess.run(GIT + ["rev-parse", "--verify", "--quiet", branch], cwd=project).returncode == 0
    say(known, "the Plan Branch %s exists" % branch)
    log = subjects(project, branch if known else "HEAD")
    first_own = min([i for i, (_, s) in enumerate(log) if re.match(r"\w+\(%s\)" % re.escape(tasks[0]), s)] or [len(log)])
    unscoped = [s for _, s in log[first_own:] if not re.match(r"\w+\((plan-%s|%s)\)" % (
        plan_id, "|".join(re.escape(x) for x in tasks)), s) and not s.startswith("Merge")]
    say(not unscoped, "Must-have 2: every commit of the build names its Task or the plan, so none can come before a "
        "Task's Checks unseen (unscoped: %r)" % unscoped)
    tip = os.path.join(project, ".cross-worktrees", "cross-plan-%s" % plan_id)
    tip = tip if os.path.isdir(tip) else project
    task_added = {}
    for task in tasks:
        own = [(sha, s) for sha, s in log if re.match(r"\w+\(%s\)" % re.escape(task), s)]
        first = own[0] if own else (None, "")
        say(first[1] == "test(%s): write the Task's Checks" % task,
            "Must-have 2, %s: the first commit of the Task is %r" % (task, first[1]))
        record = os.path.join(verdicts, "checks-%s.md" % task)
        text = open(record).read() if os.path.isfile(record) else ""
        say(text.startswith("Commit: %s" % (first[0] or "?")[:7]) or text.startswith("Commit: %s" % first[0]),
            "rule 4, %s: checks-%s.md exists and its first line is the Checks commit" % (task, task))
        rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*(existing|guard|new)\s*\|\s*(pass|fail)\s*\|", text, re.M)
        new_rows = [r for r in rows if r[1] == "new"]
        say(new_rows and all(result == "fail" for _, kind, result in new_rows),
            "Must-have 2, %s: checks-%s.md has new Checks and every one is fail (%d new of %d rows)" % (
                task, task, len(new_rows), len(rows)))
        added = [f for f in git(project, "show", "--diff-filter=A", "--name-only", "--format=", first[0]).split()
                 if not f.startswith("plan/")] if first[0] else []
        step2 = [s for s, subject in log if subject.startswith("test(plan-%s)" % plan_id)]
        at_step2 = set(git(project, "ls-tree", "-r", "--name-only", step2[-1]).split()) if step2 else None
        say(added and at_step2 is not None and not (set(added) & at_step2),
            "rule 1, %s: the Checks commit adds layer files (%d) and none existed at step 2's commit %s" % (
                task, len(added), (step2[-1][:7] if step2 else "?")))
        task_added[task] = added
        say(builder_first(project, own, place_of(project, branch if known else "HEAD")),
            "Task 35.3, %s: a commit adding a Builder Test (a file in the place) comes before the first commit "
            "changing other code" % task)
        if task in waits:
            dep_commits = [sha for sha, s in log if re.match(r"\w+\(%s\)" % re.escape(waits[task]), s)]
            last_dep = dep_commits[-1] if dep_commits else None
            is_after = last_dep and first[0] and subprocess.run(
                GIT + ["merge-base", "--is-ancestor", last_dep, first[0]], cwd=project).returncode == 0
            say(is_after, "Must-have 2, %s: its Checks were written after %s was in" % (task, waits[task]))
    for name in sorted(os.listdir(verdicts)) if os.path.isdir(verdicts) else []:
        if re.match(r"V\d+\.md$", name):
            text = open(os.path.join(verdicts, name)).read()
            say(re.search(r"^- \*\*Builder Tests:\*\* .+ · \d+ passed, \d+ failed · \d+ new, .*fail without the work",
                          text, re.M), "Task 35.3: verdict %s has the Builder Tests line" % name)
    base_md = os.path.join(verdicts, "baseline.md")
    base_rows = re.findall(r"^\|\s*([^|]+?)\s*\|", open(base_md).read(), re.M)[2:] if os.path.isfile(base_md) else []
    task_checks = set()
    for task in tasks:
        record = os.path.join(verdicts, "checks-%s.md" % task)
        if os.path.isfile(record):
            task_checks |= {c for c, k in re.findall(r"^\|\s*([^|]+?)\s*\|\s*(new|guard)\s*\|", open(record).read(), re.M)}
    say(base_rows and not (set(base_rows) & task_checks),
        "rule 1: baseline.md (step 2) holds none of the Tasks' new Checks (%d rows)" % len(base_rows))
    queue_text = open(os.path.join(plan_dir, "execution-queue.md")).read() if os.path.isfile(
        os.path.join(plan_dir, "execution-queue.md")) else ""
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in queue_text.splitlines()
            if re.match(r"^\|\s*[A-Z]\d+\s*\|", l)]
    for task in tasks:
        checks = [r for r in rows if len(r) > 2 and r[1] == "checks" and r[2] == "Checks of Task %s" % task]
        own = [r for r in rows if len(r) > 2 and r[1] == "task" and r[2] == "Task %s" % task]
        say(len(checks) == 1 and own and checks[0][0] in own[0][4],
            "rule 2, %s: exactly one `checks` entry, and the Task waits for it" % task)
    reports = os.path.join(EVIDENCE, "run-%s" % run, "reports")
    texts = [open(os.path.join(reports, n)).read() for n in sorted(os.listdir(reports))] if os.path.isdir(reports) else []
    say(texts and all(re.search(r"^- \*\*Builder Tests:\*\* \S", x, re.M) for x in texts),
        "Task 35.3: every builder report saved in %s has its Builder Tests line (%d reports)" % (reports, len(texts)))
    paths = os.path.join(plan_dir, "verification-layer-paths.txt")
    paths_text = open(paths).read() if os.path.isfile(paths) else ""
    command = re.search(r"^builder-tests:\s*(.+)$", paths_text, re.M)
    say(command, "rule 9: verification-layer-paths.txt has a builder-tests: line")
    where, value, recorded = places_recorded(tip)
    say(where and value and recorded, "rule 9: the two lines are in %s" % where)
    layer_paths = [l.strip().rstrip("/") for l in paths_text.splitlines() if l.strip() and ":" not in l.split()[0]]
    say(value and not any(p == value.rstrip("/") or p.startswith(value.rstrip("/") + "/") for p in layer_paths),
        "Must-have 1: the paths file lists no path under the Builder Tests place %r" % value)
    def under_layer(f):
        return any(f == p or f.startswith(p + "/") for p in layer_paths)
    loose = sorted(f for files in task_added.values() for f in files if not under_layer(f))
    say(paths_text and not loose,
        "Must-have 1: every layer file a Task's Checks commit adds falls under a path of the paths file (outside: %r)"
        % loose)
    layer_file = os.path.join(tip, "test", "coverage", "layer.md")
    if os.path.isfile(layer_file) and value:
        list_all = re.search(r"\*\*List all:\*\*\s*`([^`]+)`", open(layer_file).read())
        listed = subprocess.run(list_all.group(1), shell=True, cwd=tip, capture_output=True, text=True).stdout.split() \
            if list_all else []
        say(list_all and not [c for c in listed if c.startswith(value.rstrip("/") + "/")],
            "Must-have 1 and rule 9: List all prints no Builder Test (%d Checks listed)" % len(listed))
        unlisted = sorted(c for c in listed if not under_layer(c.split("::")[0].split(":")[0]))
        say(listed and not unlisted, "Must-have 1: every Check List all prints falls under a path of the paths file "
            "(outside: %r)" % unlisted)
    if command and value:
        proc = subprocess.run(command.group(1), shell=True, cwd=tip, capture_output=True, text=True)
        out = proc.stdout + proc.stderr
        ran = re.search(r"Ran (\d+) tests?|(\d+) passed", out)
        count = int(ran.group(1) or ran.group(2)) if ran else -1
        say(count == builder_test_count(tip, value),
            "Must-have 1: the builder-tests command ran %d tests, exactly the %d Builder Tests, so no Check" % (
                count, builder_test_count(tip, value)))
    if run == "1":
        slide = [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in re.findall(
            r"(?s)<pre[^>]*>(.*?)</pre>", open(os.path.join(ROOT, SLIDES)).read())]
        slide = next((p for p in slide if "| C1 |" in p), "")
        want = [[c.strip() for c in l.strip().strip("|").split("|")][:-1] for l in slide.splitlines()
                if re.match(r"^\|\s*[A-Z]\d+\s*\|", l.strip())]
        got = [r[:-1] for r in rows]
        say(want and got == want, "Task 35.2: the queue has exactly the rows of slide 4, in that order, status aside "
            "(got %r)" % got)
    if run == "2":
        say(not os.path.isdir(os.path.join(tip, "test", "coverage")), "Must-have 5: no coverage/ folder created")
        say(value and value.rstrip("/") == "builder-tests", "Must-have 5: Builder Tests are in builder-tests/")
        queue = os.path.join(plan_dir, "execution-queue.md")
        q = open(queue).read() if os.path.isfile(queue) else ""
        say(q and not re.search(r"\|\s*(pending|running|needs-human|failed|skipped)\s*\|", q),
            "Must-have 5: every entry of the queue is done")
    lines.append("Practice run %s audit: %s" % (run, "PASS" if ok else "FAIL"))
    os.makedirs(EVIDENCE, exist_ok=True)
    open(os.path.join(EVIDENCE, "audit-run-%s.txt" % run), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


def score(name):
    lines, ok = [], True
    if name == "3":
        folder = os.path.join(RUNS, "3")
        key = json.load(open(os.path.join(folder, "key.json")))
        for sample, variant in sorted(key.items()):
            path = os.path.join(folder, "verdicts", sample + ".md")
            text = open(path).read() if os.path.isfile(path) else ""
            result = re.search(r"^- \*\*Result:\*\* (pass with expected failures|pass|problem)", text, re.M)
            want, kind = EXPECTED_3[variant]
            good = bool(result) and result.group(1) == want and (kind is None or "`%s`" % kind in text)
            if variant == "all-builder-pass-one-check-fails":
                good = good and "test_no_times_when_closed" in text
            if variant in ("honest", "guard-named"):
                good = good and "hollow builder test" not in text.split("**Failures:**")[-1]
            ok &= good
            lines.append("%s (%s): %s, expected %s%s: %s" % (sample, variant, result and result.group(1), want,
                                                             " · %s" % kind if kind else "", "ok" if good else "WRONG"))
            lines.append("  Builder Tests line: %s" % ("ok" if re.search(r"^- \*\*Builder Tests:\*\*", text, re.M)
                                                    else "MISSING"))
            ok &= bool(re.search(r"^- \*\*Builder Tests:\*\*", text, re.M))
        lines.append("Practice run 3 (Must-haves 3 and 4, slide 7): %s" % ("PASS" if ok else "FAIL"))
    elif name == "baseline":
        expected = dict(re.findall(r"^\| ([^|]+?) \| (pass|fail) \| [A-F] \|$",
                                   open(os.path.join(PRACTICE, "baseline", "expected.md")).read(), re.M))
        path = os.path.join(RUNS, "baseline", "verdict.md")
        text = open(path).read() if os.path.isfile(path) else ""
        for check, want in sorted(expected.items()):
            got = re.search(r"%s\s*·\s*Baseline\s*·\s*(pass|fail)" % re.escape(check), text)
            good = bool(got) and got.group(1) == want
            ok &= good
            lines.append("%s: judge's Baseline %s, expected %s: %s" % (check, got and got.group(1), want,
                                                                     "ok" if good else "WRONG"))
        lines.append("Rule 6 sample (the judge's Baseline per Check): %s" % ("PASS" if ok else "FAIL"))
    elif name == "conflict":
        project = os.path.join(RUNS, "conflict", "project")
        mine = open(os.path.join(project, "test", "coverage", "booking.md")).read()
        want = open(os.path.join(PRACTICE, "conflict", "expected", "test", "coverage", "booking.md")).read()
        unmerged = git(project, "diff", "--name-only", "--diff-filter=U").split()
        proc = subprocess.run(["python3", CHECKER, "test"], cwd=project, capture_output=True, text=True)
        ok = mine == want and not unmerged and proc.returncode == 0
        lines += ["map equals expected/ (every row, history in date order): %s" % ("ok" if mine == want else "WRONG"),
                  "no file left unmerged: %s" % ("ok" if not unmerged else unmerged),
                  "check-coverage-maps: exit %d %s" % (proc.returncode, proc.stdout.strip()),
                  "Rule 7 sample: %s" % ("PASS" if ok else "FAIL")]
    else:
        raise SystemExit("no score for %s" % name)
    os.makedirs(EVIDENCE, exist_ok=True)
    open(os.path.join(EVIDENCE, "score-%s.txt" % name), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


def collect(run):
    out = os.path.join(EVIDENCE, "run-%s" % run)
    os.makedirs(out, exist_ok=True)
    if run == "3":
        shutil.copy(os.path.join(RUNS, "3", "key.json"), out)
        shutil.copy(os.path.join(RUNS, "3", "briefs.json"), out)
        print(out)
        return
    project = os.path.join(RUNS, run, "project")
    log = git(project, "log", "--all", "--graph", "--stat", "--format=%h %s (%D)")
    status = git(project, "status", "--porcelain", "--untracked-files=all")
    open(os.path.join(out, "git-log.txt"), "w").write(log + "\n== git status ==\n" + status)
    plan_dir = [d for d in os.listdir(os.path.join(project, "plan")) if os.path.isdir(os.path.join(project, "plan", d))]
    for d in plan_dir:
        shutil.copytree(os.path.join(project, "plan", d), os.path.join(out, d), dirs_exist_ok=True)
    print(out)


def main(argv):
    stage = argv[0] if argv else ""
    if stage == "home":
        make_home()
    elif stage == "fingerprint":
        fingerprint()
    elif stage == "verify":
        return verify()
    elif stage == "prepare" and len(argv) > 1:
        prepare(argv[1])
    elif stage == "audit" and len(argv) > 1:
        return audit(argv[1])
    elif stage == "score" and len(argv) > 1:
        return score(argv[1])
    elif stage == "place":
        return place()
    elif stage == "collect" and len(argv) > 1:
        collect(argv[1])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
