"""Checks of plan/plan-33.md (move this project's tests into one set: move.md, check-move, the sorting table and the
move itself).

check-move is run as a user runs it, as its own process, on the sample moves in test/fixtures/plan-33/moves/
(README.md there says how each is built). The project's own move is read through git: the old Checks are listed in a
throwaway copy of the commit before Task 33.2, and the move's PR through `gh`."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import FIXTURES, ROOT, Check, path

CHECK_MOVE = "skills/cross-verification/tools/check-move"
CHECKER = "skills/cross-verification/tools/check-coverage-maps"
MOVE = "skills/cross-verification/playbooks/move.md"
SKILL = "skills/cross-verification/SKILL.md"
SORTING = "plan/plan-33/sorting.md"
MOVES = os.path.join(FIXTURES, "plan-33", "moves")
EVIDENCE_33 = "plan/plan-33/evidence"
FRESH = EVIDENCE_33 + "/fresh-check"
GIT = ["git", "-c", "user.name=check", "-c", "user.email=check@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false"]

LEAVES = ("sorted in", "last result", "moved, not run", "moved", "real bug", "repaired", "removed", "unclear")
BEFORE_WORDS = ("pass", "fail", "flaky", "skipped", "not run")
COLUMNS = ["Old Check", "Before", "Leaf", "Area", "New file", "Label", "Reason"]
# The proof-run Checks the plan names (plan/plan-33.md, Final Verification), as module paths.
PROOF_RUN_MODULES = ("test/plan_20/words_run.py", "plan/plan-22/run/install_test.py")
PROOF_RUN_CHECKS = "test.plan_5.research_run_checks"


def git(cwd, *args, check=True):
    proc = subprocess.run(GIT + list(args), cwd=cwd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise AssertionError("git %s failed in %s: %s" % (" ".join(args), cwd, proc.stderr))
    return proc.stdout


def snapshot(root, skip=(".git",)):
    """Every file under root (outside `skip`) with its size and modification time, to prove nothing was written."""
    out = {}
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in skip]
        for name in files:
            full = os.path.join(folder, name)
            stat = os.stat(full)
            out[os.path.relpath(full, root)] = (stat.st_size, stat.st_mtime_ns)
    return out


# ---------------------------------------------------------------- sample moves (Task 33.1)

def _lay(src, dest, subst):
    for folder, _, files in os.walk(src):
        for name in files:
            full = os.path.join(folder, name)
            rel = os.path.relpath(full, src)
            target = os.path.join(dest, rel)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(full, encoding="utf-8") as handle:
                text = handle.read()
            for key, value in subst.items():
                text = text.replace(key, value)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)


def make_sample(name, overlays=()):
    """Build sample move `name` (plus the `after/` overlays and DELETE files of `overlays`, for a sample that breaks
    two things) as a scratch git repo, following test/fixtures/plan-33/moves/README.md. Returns (root, before commit).
    The caller removes root."""
    root = tempfile.mkdtemp(prefix="cross-check-plan-33-move-")
    sample = os.path.join(MOVES, name)
    base_file = os.path.join(sample, "BASE")
    base = open(base_file).read().strip() if os.path.isfile(base_file) else "before"
    checker = path(CHECKER)
    earlier = {"@THIS_BEFORE@": "e5f6a7b", "@BEFORE@": "e5f6a7b", "@CHECKER@": checker}
    if base == "after":
        # A moved project: the product and plans of `before/`, with the one set of `after/` in place of its test/.
        _lay(os.path.join(MOVES, "before"), root, earlier)
        shutil.rmtree(os.path.join(root, "test"))
    _lay(os.path.join(MOVES, base), root, earlier)
    if os.path.isdir(os.path.join(sample, "before")):
        _lay(os.path.join(sample, "before"), root, earlier)
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "before the move")
    before = git(root, "rev-parse", "--short=7", "HEAD").strip()
    git(root, "checkout", "-qb", "move")
    shutil.rmtree(os.path.join(root, "test"))
    subst = {"@THIS_BEFORE@": before, "@BEFORE@": before if base == "before" else "e5f6a7b", "@CHECKER@": checker}
    _lay(os.path.join(MOVES, "after"), root, subst)
    for part in (name,) + tuple(overlays):
        if os.path.isdir(os.path.join(MOVES, part, "after")):
            _lay(os.path.join(MOVES, part, "after"), root, subst)
        delete = os.path.join(MOVES, part, "DELETE")
        if os.path.isfile(delete):
            for rel in open(delete).read().split():
                os.remove(os.path.join(root, rel))
    git(root, "add", "-A")
    git(root, "commit", "-qm", "the move")
    return root, before


class Plan33Check(Check):
    PLAN = "33"

    def sample(self, name, overlays=()):
        root, before = make_sample(name, overlays)
        self.addCleanup(self._remove_sample, root)
        self.note("sample %s%s at %s, --before %s" % (name, "".join(" + " + o for o in overlays), root, before))
        return root, before

    def _remove_sample(self, root):
        for line in git(root, "worktree", "list", "--porcelain", check=False).splitlines()[1:]:
            if line.startswith("worktree "):
                shutil.rmtree(line.split(" ", 1)[1], ignore_errors=True)
        shutil.rmtree(root, ignore_errors=True)

    def check_move(self, root, *args, env=None):
        """(exit code, output) of `check-move <args>` run from root, saved as Evidence."""
        proc = subprocess.run([path(CHECK_MOVE)] + list(args), cwd=root, capture_output=True, text=True, env=env,
                              timeout=600)
        out = proc.stdout + proc.stderr
        self.note("$ check-move %s\n%s\nexit %d" % (" ".join(args), out, proc.returncode))
        self.save("output.txt", out)
        return proc.returncode, out

    def move_sample(self, name, overlays=(), plan=None):
        root, before = self.sample(name, overlays)
        table = "plan/plan-%s/sorting.md" % (plan or "9")
        args = ["test", "--before", before, "--table", table] + (["--plan", plan] if plan else [])
        return self.check_move(root, *args)

    def problems(self, out):
        return [line.strip() for line in out.splitlines() if line.strip().startswith("✗")]

    def require_tool(self):
        if not os.path.isfile(path(CHECK_MOVE)):
            self.fail("%s does not exist" % CHECK_MOVE)


# ---------------------------------------------------------------- the sorting table and the real move (33.2, 33.3)

def strip_ticks(cell):
    return cell.strip().strip("`").strip()


def sorting_rows(text):
    """(columns, rows) of the sorting table: rows are dicts by column, with backticks taken off each cell."""
    lines = [l for l in text.splitlines() if l.startswith("|")]
    if len(lines) < 2:
        return [], []
    columns = [c.strip() for c in lines[0].strip().strip("|").split("|")]
    rows = []
    for line in lines[2:]:
        cells = [strip_ticks(c) for c in line.strip().strip("|").split("|")]
        rows.append(dict(zip(columns, cells + [""] * len(columns))))
    return columns, rows


def module_path(old):
    """An old Check id or proof-run module as a path: `test.a.b.C.test_x` -> `test/a/b.py`."""
    if old.endswith(".py"):
        return old
    return "/".join(old.split(".")[:-2]) + ".py"


def before_33_2():
    """The commit before Task 33.2: PLAN33_BEFORE, else the first parent of the earliest commit whose subject names
    `(33.2)`. None when Task 33.2 has no commit yet."""
    if os.environ.get("PLAN33_BEFORE"):
        return os.environ["PLAN33_BEFORE"]
    out = subprocess.run(["git", "log", "--reverse", "--format=%H", "--fixed-strings", "--grep=(33.2)", "HEAD"],
                         cwd=ROOT, capture_output=True, text=True).stdout.split()
    return (out[0] + "^") if out else None


LISTER = r'''
import json, os, sys, unittest
sys.path.insert(0, os.getcwd())
def walk(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from walk(test)
        else:
            yield test
def own(cls, name):
    # PLAN or GROUP as the Check's own classes set it, not the default of test.helpers.base.Check.
    for c in cls.__mro__:
        if c.__module__ == "test.helpers.base":
            return ""
        if name in c.__dict__:
            return str(c.__dict__[name])
    return ""
out = {}
loader = unittest.TestLoader()
suites = [loader.discover("test", top_level_dir=".")]
try:
    suites.append(loader.loadTestsFromName("%s"))
except Exception as error:
    pass
for suite in suites:
    for test in walk(suite):
        cls = type(test)
        out[test.id()] = {"PLAN": own(cls, "PLAN"), "GROUP": own(cls, "GROUP"),
                          "file": cls.__module__.replace(".", "/") + ".py"}
print(json.dumps(out))
''' % PROOF_RUN_CHECKS


def old_checks_at(commit):
    """{unittest id: {PLAN, GROUP, file}} of every test the old whole-layer run collects at `commit`, plus every
    test.plan_5.research_run_checks test, listed (not run) in a throwaway copy of that commit (`git archive`, so the
    project's git is not touched), and every file under test/ and plan/ at that commit."""
    folder = tempfile.mkdtemp(prefix="cross-check-plan-33-old-")
    try:
        archive = subprocess.run(["git", "archive", commit], cwd=ROOT, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", folder], input=archive, check=True)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        proc = subprocess.run([sys.executable, "-c", LISTER], cwd=folder, capture_output=True, text=True, env=env,
                              timeout=600)
        if proc.returncode != 0:
            raise AssertionError("listing the old Checks at %s failed: %s" % (commit, proc.stderr[-2000:]))
        ids = json.loads(proc.stdout.strip().splitlines()[-1])
        files = git(ROOT, "ls-tree", "-r", "--name-only", commit, "--", "test", "plan").split()
        return ids, files
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def first_commit_plan(commit, rel):
    """The plan number the first commit of `rel` names (`feat(plan-21): ...` -> "21"), or None."""
    subjects = subprocess.run(["git", "log", "--diff-filter=A", "--format=%s", commit, "--", rel], cwd=ROOT,
                              capture_output=True, text=True).stdout.splitlines()
    for subject in reversed(subjects):
        hit = re.search(r"plan[- ](\d+)", subject)
        if hit:
            return hit.group(1)
    return None


def expected_label(old_id, info, commit):
    """The label demo 02's spec gives an old Check (Rules, Labels)."""
    rel = info["file"] if info else module_path(old_id)
    folder = re.match(r"(?:test/plan_|plan/plan-)(\d+)/", rel)
    if folder:
        n = folder.group(1)
        task = re.match(r"test_task_(\d+)_", os.path.basename(rel))
        return "plan %s · %s.%s" % (n, n, task.group(1)) if task else "plan %s" % n
    if info and re.fullmatch(r"\d+", info.get("PLAN") or ""):
        group = re.fullmatch(r"task-(\d+)", info.get("GROUP") or "")
        return "plan %s · %s.%s" % (info["PLAN"], info["PLAN"], group.group(1)) if group else "plan %s" % info["PLAN"]
    named = first_commit_plan(commit, rel)
    return "plan %s" % named if named else "by hand"


def find_pr():
    """The move's PR as gh's JSON (number, title, body, files, state, headRefName, baseRefName), from PLAN33_MOVE_PR
    (a number or URL) or else the PR of the current branch. Raises AssertionError naming why when there is none."""
    target = os.environ.get("PLAN33_MOVE_PR") or ""
    cmd = ["gh", "pr", "view"] + ([target] if target else []) + [
        "--json", "number,title,body,files,state,headRefName,baseRefName,url"]
    try:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        raise AssertionError("gh is not installed, so the move's PR cannot be read")
    if proc.returncode != 0:
        raise AssertionError("no PR for the move (%s): %s" % (target or "current branch", proc.stderr.strip()))
    return json.loads(proc.stdout)
