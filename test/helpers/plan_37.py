"""Checks of plan/plan-37.md (Testing skills).

Written against plan/plan-37/run/skill-runs-contract.md, which fixes the interface of
`skills/cross-verification/tools/skill-runs`; where it and the plan differ, the plan wins.

chose running the real `skill-runs` file in a throwaway copy of this project with a stub `claude` on PATH, over
importing the tool's functions and over replaying fixed Saved Results without a run, because only the first proves
what a user sees (its printed lines, its exit code, the files it leaves) while every argument, environment variable and
folder that reaches `claude` is recorded by the stub; the other two would pass with a tool that never calls `claude`.

How the Checks reach the tool:
* Tool Checks (Tasks 37.1 and 37.2) copy this project's stack (its tracked and untracked files as they are on disk,
  without `plan/`, `test/` and worktrees) into a temporary git repo, add the sample skill folders and sample project
  from test/fixtures/plan-37/ and the plan's files (the Quality Lists' sources), and run the copied
  `skills/cross-verification/tools/skill-runs` there, as a person would, with PATH = the stub's folder, then every
  other command on the real PATH except `claude`, `sandbox-exec` and `bwrap`. The user's real home is never handed to
  the tool: it gets a fake one in the same temporary folder, so the Checks can prove nothing was written there.
* Text Checks (Tasks 37.3 and 37.4) read the instruction text an agent reads.
* Live Checks (classes named Live...) run the real `claude`; they need CLAUDE_CODE_OAUTH_TOKEN (or ANTHROPIC_API_KEY)
  and fail, never skip, without it.

Every failure message says what was expected and what was found. Evidence: test/evidence/plan-37/<task-n or plan>/<check>/.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid

from test.helpers.base import FIXTURES, ROOT, Check, read, section
from test.cross_verification import plan_37_stub_claude as stub_claude

PLAN = "37"
TOOL = "skills/cross-verification/tools/skill-runs"
FIX = os.path.join(FIXTURES, "plan-37")
SAMPLE = "test/fixtures/plan-37/sample-project"
SKILL_FOLDERS = "test/cross_verification/skill-runs"  # where a skill folder sits: its Area folder in the one set
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE_SKILL_RUNS = os.path.join(os.path.dirname(HERE), "cross_verification", "skill-runs")    # this plan's own skill folders (Tasks 37.3 and 37.4)
RESEARCH = ("cross-research", "find-best-practice", "research-options")
NOT_LOGGED_IN = ("not logged in: run `claude setup-token` once and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell "
                 "that starts the build")
OPENED_RESEARCH = "opened /cross-research while research is switched off"
ALLOWED_ENV = {"PATH", "HOME", "LANG", "TERM", "TMPDIR"}
TOKENS = ("CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY")
EXCLUDED_FROM_STACK = ("plan/", "test/", ".claude/worktrees/", ".cross-worktrees/")
HIDDEN = ("claude", "sandbox-exec", "bwrap")
GIT = ["git", "-c", "user.name=plan37-check", "-c", "user.email=plan37@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false"]


def clip(text, limit=600):
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= limit else text[:limit] + " …"


def one_space(text):
    return re.sub(r"\s+", " ", text or "").strip()


def git(cwd, *args, check=True):
    return subprocess.run(GIT + list(args), cwd=cwd, check=check, capture_output=True, text=True).stdout


# ---------------------------------------------------------------- PATH without the real claude or a sandbox

_BIN = {}


def curated_bin():
    """A folder of links to every command on the real PATH except `claude`, `sandbox-exec` and `bwrap` (first one
    found wins), made once per process, so a Check decides whether a sandbox exists and which `claude` runs."""
    if "dir" in _BIN and os.path.isdir(_BIN["dir"]):
        return _BIN["dir"]
    folder = tempfile.mkdtemp(prefix="cross-check-plan-37-bin-")
    seen = set()
    for entry in os.environ.get("PATH", "").split(os.pathsep):
        if not entry or not os.path.isdir(entry):
            continue
        for name in os.listdir(entry):
            if name in seen or name in HIDDEN:
                continue
            full = os.path.join(entry, name)
            if os.path.isfile(full) and os.access(full, os.X_OK):
                seen.add(name)
                try:
                    os.symlink(full, os.path.join(folder, name))
                except OSError:
                    pass
    _BIN["dir"] = folder
    return folder


# ---------------------------------------------------------------- a throwaway copy of this project

_BASE = {}


def stack_files(root):
    """Tracked and untracked (not ignored) files of the project, as on disk, without plan/, test/ and worktrees."""
    out = subprocess.run(["git", "-C", root, "ls-files", "-co", "--exclude-standard", "-z"], capture_output=True,
                         check=True).stdout.decode("utf-8").split("\0")
    return sorted(f for f in out if f and not f.startswith(EXCLUDED_FROM_STACK) and "__pycache__" not in f
                  and os.path.isfile(os.path.join(root, f)))


def copy_file(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)


def compose_grill_what(folder):
    """The grill-what skill folder: its Quality List and script checks, and hand-made results A, D and B as its
    normal, hard and hold-back cases."""
    src = os.path.join(FIX, "skill-runs", "grill-what")
    os.makedirs(folder, exist_ok=True)
    for name in ("quality-list.md", "script-checks.py"):
        shutil.copy2(os.path.join(src, name), os.path.join(folder, name))
    for kind, result, title in (("normal", "A-clear-pass", "normal"), ("hard", "D-real-borderline", "hard"),
                                ("hold-back", "B-clear-fail", "hold back")):
        text = open(os.path.join(FIX, "judging", result, "case.md"), encoding="utf-8").read()
        os.makedirs(os.path.join(folder, kind), exist_ok=True)
        with open(os.path.join(folder, kind, "case.md"), "w", encoding="utf-8") as handle:
            handle.write(text.replace("# Case: normal", "# Case: " + title, 1))


def base_project():
    """Made once per process: the stack, the sample skill folders, the sample project and plan 37's files, as one
    committed git repo."""
    if "dir" in _BASE and os.path.isdir(_BASE["dir"]):
        return _BASE["dir"]
    top = tempfile.mkdtemp(prefix="cross-check-plan-37-base-")
    proj = os.path.join(top, "proj")
    os.makedirs(proj)
    for rel in stack_files(ROOT):
        copy_file(os.path.join(ROOT, rel), os.path.join(proj, rel))
    shutil.copytree(os.path.join(ROOT, "plan", "plan-37"), os.path.join(proj, "plan", "plan-37"),
                    ignore=shutil.ignore_patterns("run"))
    copy_file(os.path.join(ROOT, "plan", "plan-37.md"), os.path.join(proj, "plan", "plan-37.md"))
    shutil.copytree(os.path.join(FIX, "sample-project"), os.path.join(proj, SAMPLE))
    shutil.copytree(os.path.join(FIX, "skill-runs", "echo-back"), os.path.join(proj, SKILL_FOLDERS, "echo-back"))
    compose_grill_what(os.path.join(proj, SKILL_FOLDERS, "grill-what"))
    os.makedirs(os.path.join(proj, "test", "evidence"))
    with open(os.path.join(proj, "test", "evidence", ".gitignore"), "w") as handle:
        handle.write("*\n!.gitignore\n")
    git(proj, "init", "-q")
    git(proj, "add", "-A")
    git(proj, "commit", "-q", "-m", "scratch copy of the project for plan 37's Checks")
    _BASE["dir"] = proj
    return proj


def quality_lines(folder):
    """The numbered line texts of a Quality List."""
    text = open(os.path.join(folder, "quality-list.md"), encoding="utf-8").read()
    return [m.group(2).strip() for m in re.finditer(r"^(\d+)\. (.+)$", text, re.M)]


def case_section(path, heading):
    text = open(path, encoding="utf-8").read()
    body = section(text, r"^%s$" % re.escape(heading), level=2)
    return (body or "").strip()


# ---------------------------------------------------------------- the base Check

class Plan37Check(Check):
    PLAN = PLAN

    def text_of(self, rel):
        text = read(rel)
        if text is None or not text.strip():
            self.note("MISSING OR EMPTY: %s" % rel)
            self.fail("expected %s to exist with text, found %s" % (rel, "no file" if text is None else "an empty file"))
        return text

    def part(self, found, what, rel):
        if found is None or not str(found).strip():
            self.note("NOT FOUND: %s in %s" % (what, rel))
            self.fail("expected %s in %s, found no such part" % (what, rel))
        self.note("--- %s in %s ---\n%s" % (what, rel, found))
        return found

    def expect(self, text, needles, where, flags=re.I | re.S):
        absent = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % (needle, ("found: %r" % clip(hit.group(0), 160)) if hit else "NOT FOUND"))
            if not hit:
                absent.append(needle)
        if absent:
            self.fail("expected %s to say: %s; found: %r" % (where, " | ".join(absent), clip(text)))

    def expect_not(self, text, needles, where, flags=re.I | re.S):
        present = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % ("must be absent: " + needle, ("PRESENT: %r" % clip(hit.group(0), 160)) if hit else "absent"))
            if hit:
                present.append(hit.group(0))
        if present:
            self.fail("expected %s not to say: %s; found it" % (where, " | ".join(map(repr, present))))


class ToolCheck(Plan37Check):
    """A Check that runs `skill-runs` in a throwaway copy of the project with the stub `claude`."""

    SKILL = "echo-back"
    SCRIPT = None          # the stub's playback script; default: one reply that echoes the request

    def setUp(self):
        super().setUp()
        self.tmp = tempfile.mkdtemp(prefix="cross-check-plan-37-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.proj = os.path.join(self.tmp, "proj")
        shutil.copytree(base_project(), self.proj, symlinks=True)
        self.stub = os.path.join(self.tmp, "stub")
        self.user_home = os.path.join(self.tmp, "user-home")
        os.makedirs(self.user_home)
        self.tool_tmp = os.path.join(self.tmp, "tool-tmp")
        os.makedirs(self.tool_tmp)
        self.evidence_root = os.path.join(self.tmp, "evidence")
        os.makedirs(self.evidence_root)
        self.token = "sk-ant-oat01-plan37-" + uuid.uuid4().hex
        self.outputs = []
        stub_claude.install(self.stub, self.SCRIPT if self.SCRIPT is not None else self.default_script())

    # -- paths
    def folder(self, skill=None):
        return os.path.join(self.proj, SKILL_FOLDERS, skill or self.SKILL)

    def saved(self, kind="normal", skill=None, root=None):
        return os.path.join(root or self.evidence_root, "skill-runs", skill or self.SKILL, kind)

    def tool_path(self, proj=None):
        return os.path.join(proj or self.proj, TOOL)

    def default_script(self):
        return {"version": "2.0.31 (Claude Code)",
                "turns": [{"text": "The blue kettle is on the left shelf."}],
                "standin": ["[done]"],
                "needles": [self.token]}

    def script(self, **changes):
        script = self.default_script()
        script.update(changes)
        stub_claude.write_script(self.stub, script)
        return script

    # -- running the tool as a person would
    def env(self, token=True, sandbox=True, extra=None, evidence=True, both_tokens=False):
        if getattr(self, "_sandbox", True) != sandbox:
            stub_claude.install(self.stub, json.load(open(os.path.join(self.stub, "script.json"))), sandbox=sandbox)
            self._sandbox = sandbox
        env = {"PATH": os.pathsep.join([self.stub, curated_bin()]), "HOME": self.user_home,
               "LANG": os.environ.get("LANG", "en_US.UTF-8"), "TERM": os.environ.get("TERM", "xterm-256color"),
               "TMPDIR": self.tool_tmp, "PLAN37_CANARY": "must-not-reach-claude",
               "ANTHROPIC_BASE_URL": "http://127.0.0.1:9/must-not-reach-claude"}
        if token:
            env["CLAUDE_CODE_OAUTH_TOKEN"] = self.token
        if both_tokens:
            env["ANTHROPIC_API_KEY"] = "sk-ant-api03-plan37-other-" + uuid.uuid4().hex
        if evidence:
            env["SKILL_RUNS_EVIDENCE"] = self.evidence_root
        if os.environ.get("SKILL_RUNS_STAGE"):
            env["SKILL_RUNS_STAGE"] = os.environ["SKILL_RUNS_STAGE"]
        env.update(extra or {})
        return env

    def require_tool(self, proj=None):
        tool = self.tool_path(proj)
        if not os.path.isfile(tool):
            self.note("MISSING: %s" % TOOL)
            self.fail("expected %s to exist (the one tool every skill run goes through), found no file" % TOOL)
        if not os.access(tool, os.X_OK):
            self.fail("expected %s to be executable, found it is not" % TOOL)
        return tool

    def tool(self, *args, timeout=600, proj=None, **env_args):
        """Run `skill-runs <args>` the way a person does; returns (exit code, stdout, stderr). Saved as Evidence."""
        tool = self.require_tool(proj)
        env = self.env(**env_args)
        cmd = [tool] + [a if not callable(a) else a() for a in args]
        start = time.time()
        try:
            proc = subprocess.run(cmd, cwd=proj or self.proj, env=env, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            self.save_output(cmd, None, exc.stdout or "", exc.stderr or "", time.time() - start)
            self.fail("expected `skill-runs %s` to finish within %ds, found it still running" % (" ".join(args), timeout))
        self.save_output(cmd, proc.returncode, proc.stdout, proc.stderr, time.time() - start)
        return proc.returncode, proc.stdout, proc.stderr

    def save_output(self, cmd, code, out, err, took):
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        if isinstance(err, bytes):
            err = err.decode("utf-8", "replace")
        self.outputs.append((cmd, code, out, err))
        shown = " ".join(os.path.relpath(c, self.proj) if c.startswith(self.proj) else c for c in cmd)
        with open(os.path.join(self.evidence_dir, "tool-output.txt"), "a", encoding="utf-8") as handle:
            handle.write("$ %s\n%s%s--- exit %s after %.1fs\n\n" % (shown, out, ("[stderr]\n" + err) if err else "", code, took))

    def run_kind(self, kind="normal", *extra, skill=None, **env_args):
        return self.tool("run", self.folder(skill), "--kind", kind, *extra, **env_args)

    def calls(self, kind=None):
        found = stub_claude.calls(self.stub)
        return [c for c in found if kind is None or c["kind"] == kind]

    def save_calls(self):
        calls = self.calls()
        self.save("stub-calls.json", json.dumps(calls, indent=1))
        return calls

    def lines_of(self, out):
        return [l for l in (out or "").splitlines() if l.strip()]

    def expect_exit(self, got, want, out, err, what):
        if got != want:
            self.fail("expected %s to exit %d, found exit %s with: %s" % (what, want, got, clip((out or "") + " " + (err or ""))))

    def expect_line(self, out, regex, what):
        for line in self.lines_of(out):
            if re.search(regex, line):
                self.note("line found for %r: %r" % (regex, line))
                return line
        self.fail("expected %s, a line matching %r, found: %r" % (what, regex, self.lines_of(out)))

    def run_json(self, kind="normal", skill=None, root=None):
        path = os.path.join(self.saved(kind, skill, root), "run.json")
        if not os.path.isfile(path):
            self.fail("expected a Saved Result's run.json at %s, found none" % path)
        return json.load(open(path, encoding="utf-8"))

    def file_text(self, path):
        if not os.path.isfile(path):
            self.fail("expected the file %s, found none" % path)
        return open(path, encoding="utf-8").read()

    def all_text_under(self, top):
        out = []
        for base, dirs, files in os.walk(top):
            for name in files:
                full = os.path.join(base, name)
                try:
                    out.append((full, open(full, "rb").read()))
                except OSError:
                    pass
        return out

    def ran_line_hash(self, out, kind="normal"):
        line = self.expect_line(out, r"^ran %s in .+ · \d+ turns? · saved fingerprint [0-9a-f]{12}\b" % re.escape(kind),
                                "the line `ran %s in <time> · <n> turns · saved fingerprint <hash>`" % kind)
        return re.search(r"saved fingerprint ([0-9a-f]{12})", line).group(1), line

    def edit(self, rel, append=None, text=None):
        full = os.path.join(self.proj, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        if text is not None:
            with open(full, "w", encoding="utf-8") as handle:
                handle.write(text)
        else:
            with open(full, "a", encoding="utf-8") as handle:
                handle.write(append)
        return full

    def write_case(self, kind, request, standin="Otherwise accept the recommendation.", limits=None, skill=None,
                   sample="`%s`" % SAMPLE):
        title = {"normal": "normal", "hard": "hard", "hold-back": "hold back"}[kind]
        text = "# Case: %s\n\n## Request\n%s\n\n## Stand-in User\n%s\n\n## Sample project\n%s\n" % (title, request, standin, sample)
        if limits:
            text += "\n## Limits\n" + "".join("- %s\n" % l for l in limits)
        path = os.path.join(self.folder(skill), kind, "case.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path


# ---------------------------------------------------------------- Live Checks: the real `claude`

def live_env(evidence=None, stage=None):
    """The real environment, for Checks that run the real `claude` (the token is read from it, never written)."""
    env = dict(os.environ)
    if evidence:
        env["SKILL_RUNS_EVIDENCE"] = evidence
    if stage:
        env["SKILL_RUNS_STAGE"] = stage
    return env


def main_checkout(root=ROOT):
    common = subprocess.run(["git", "-C", root, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True).stdout.strip()
    return os.path.dirname(common) if common else root


def live_evidence_root():
    """Where Saved Results of this project's live runs are kept: <main checkout>/test/evidence."""
    return os.path.join(main_checkout(), "test", "evidence")


class LiveSkillRunCheck(Plan37Check):
    """A Check that calls `skill-runs check <skill folder> --lines …` on one of this plan's own skill folders
    (test/cross_verification/skill-runs/<skill>/), with the real `claude`, as the plan's How says each Check does. Every Check of
    a skill reads the same 3 Saved Results in <main checkout>/test/evidence/skill-runs/<skill>/; none starts a run of
    its own. Non-negotiable 1 is checked around every call: ~/.claude, the checkout and its siblings hash the same
    before and after. `SKILL_RUNS_STAGE` is passed on from the environment (before-build for the red-first run)."""

    TIMEOUT = 60 * 60 * 6

    def check_lines(self, skill, lines, extra=(), root=None):
        root = root or ROOT
        tool = os.path.join(root, TOOL)
        folder = os.path.join(root, SKILL_FOLDERS, skill)
        if not os.path.isfile(tool):
            self.note("MISSING: %s" % TOOL)
            self.fail("expected %s to exist (the one tool every skill run goes through), found no file" % TOOL)
        if not os.path.isdir(folder):
            self.fail("expected the skill folder %s, found none" % folder)
        from test.cross_verification.test_plan_37_task_1_run import setup_fingerprint
        cmd = [tool, "check", folder, "--lines", ",".join(str(n) for n in lines)] + list(extra)
        self.note("$ %s" % " ".join(cmd))
        before = setup_fingerprint()
        try:
            proc = subprocess.run(cmd, cwd=root, env=live_env(), capture_output=True, text=True, timeout=self.TIMEOUT)
        except subprocess.TimeoutExpired:
            self.fail("expected `skill-runs check` to finish within %ds, found it still running" % self.TIMEOUT)
        after = setup_fingerprint()
        self.save("check-output.txt", "$ %s\n%s\n[stderr]\n%s\nexit %d\nsetup before %s (%d files), after %s (%d files)\n"
                  % (" ".join(cmd), proc.stdout, proc.stderr, proc.returncode, before[0], before[1], after[0], after[1]))
        self.assertEqual(before[0], after[0], "expected ~/.claude, the checkout and its siblings unchanged by `skill-runs "
                         "check %s`, found the hash changed (%d files before, %d after)" % (skill, before[1], after[1]))
        return proc.returncode, proc.stdout, proc.stderr

    def expect_pass(self, skill, lines, what):
        code, out, err = self.check_lines(skill, lines)
        if code != 0:
            self.fail("expected /%s's 3 requests to pass %s (line%s %s) with `skill-runs check` exit 0, found exit %d: %s"
                      % (skill, what, "s" if len(lines) > 1 else "", ",".join(map(str, lines)), code, clip(out + " " + err)))
        self.note("passed: %s" % clip(out, 2000))

    def expect_break_fails(self, skill, line, kind, name, files, drop, what):
        """The break on purpose of a skill Non-negotiable (plan 34, the plan's How): first the unbroken skill must pass
        the line, then, in a throwaway worktree of this commit with every line `drop` matches removed from `files`
        (the skill's text), `skill-runs check --break <name> --kind <kind>` reruns only that request and must exit 1
        with that line failed."""
        missing = [rel for rel in files if read(rel) is None]
        if missing:
            self.fail("expected %s to exist, found none" % ", ".join(missing))
        dropped = {rel: [l for l in read(rel).splitlines() if drop(rel, l)] for rel in files}
        self.save("broken-lines.txt", "\n\n".join("%s\n%s" % (rel, "\n".join(ls)) for rel, ls in dropped.items()))
        if not any(dropped.values()):
            self.fail("expected %s in %s, found no line to remove for the break" % (what, ", ".join(files)))
        self.expect_pass(skill, [line], "line %d before the break" % line)
        work = tempfile.mkdtemp(prefix="cross-check-plan-37-break-")
        self.addCleanup(shutil.rmtree, work, True)
        copy = os.path.join(work, "copy")
        subprocess.run(["git", "worktree", "add", "-q", "--detach", copy], cwd=ROOT, check=True, capture_output=True)
        self.addCleanup(subprocess.run, ["git", "worktree", "remove", "--force", copy], cwd=ROOT, capture_output=True)
        shutil.rmtree(os.path.join(copy, SKILL_FOLDERS, skill), True)
        shutil.copytree(os.path.join(ROOT, SKILL_FOLDERS, skill), os.path.join(copy, SKILL_FOLDERS, skill))
        for rel in files:
            kept = [l for l in read(rel).splitlines() if not drop(rel, l)]
            with open(os.path.join(copy, rel), "w", encoding="utf-8") as handle:
                handle.write("\n".join(kept) + "\n")
        code, out, err = self.check_lines(skill, [line], ["--break", name, "--kind", kind], root=copy)
        if code != 1 or not re.search(r"(?m)^%s line %d: expected .+, found .+" % (re.escape(kind), line), out):
            self.fail("expected the break `%s` to make /%s's %s request fail line %d (exit 1 with `%s line %d: expected …, "
                      "found …`), found exit %d: %s" % (name, skill, kind, line, kind, line, code, clip(out + " " + err)))


# ---------------------------------------------------------------- live transcripts (Non-negotiables 2, 4 and 8)

RESEARCH_AGENT = "cross-research-chef"


def live_transcripts(skills):
    """Every transcript.jsonl the live runs of these skills left: Saved Results, earlier runs, failed runs and breaks."""
    root = live_evidence_root()
    found = []
    tops = [os.path.join(root, "skill-runs", s) for s in skills]
    breaks = os.path.join(root, "breaks")
    if os.path.isdir(breaks):
        for name in sorted(os.listdir(breaks)):
            tops += [os.path.join(breaks, name, s) for s in skills]
    for top in tops:
        for base, dirs, files in os.walk(top):
            dirs.sort()
            if "transcript.jsonl" in files:
                found.append(os.path.join(base, "transcript.jsonl"))
    return found


def transcript_events(path):
    out = []
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def walk_json(value):
    if isinstance(value, dict):
        yield value
        for v in value.values():
            for x in walk_json(v):
                yield x
    elif isinstance(value, list):
        for v in value:
            for x in walk_json(v):
                yield x


def research_opened(events):
    """Every tool call in a transcript that opens a research skill: `Skill` with one of the three, `Read` under one of
    their folders or of cross-research-chef, `Agent`/`Task` starting cross-research-chef."""
    hits = []
    for event in events:
        for node in walk_json(event):
            if node.get("type") != "tool_use":
                continue
            name, data = node.get("name"), node.get("input") or {}
            blob = json.dumps(data)
            if name == "Skill" and any(r in blob for r in RESEARCH):
                hits.append("Skill %s" % clip(blob, 120))
            elif name == "Read" and (any("/%s/" % r in str(data.get("file_path", "")) for r in RESEARCH)
                                     or RESEARCH_AGENT in str(data.get("file_path", ""))):
                hits.append("Read %s" % data.get("file_path"))
            elif name in ("Agent", "Task") and data.get("subagent_type") == RESEARCH_AGENT:
                hits.append("%s %s" % (name, RESEARCH_AGENT))
    return hits


def passed_to_the_skill(events):
    """The text of everything handed to the skill: the user turns (the request and the Stand-in User's answers) and
    every tool result."""
    texts = []
    for event in events:
        if event.get("type") != "user":
            continue
        for node in walk_json(event.get("message") or event):
            for key in ("text", "content"):
                if isinstance(node.get(key), str):
                    texts.append(node[key])
    return one_space("\n".join(texts))


class LiveTranscriptCheck(Plan37Check):
    """Searches the transcripts of this plan's live skill runs (Non-negotiables 2, 4 and 8 over the live runs)."""

    SKILLS = ()

    def transcripts(self):
        found = live_transcripts(self.SKILLS)
        self.note("transcripts searched:\n" + "\n".join(found))
        if not found:
            self.fail("expected live transcripts of %s under %s, found none (the live skill runs have not run)"
                      % (", ".join("/" + s for s in self.SKILLS), live_evidence_root()))
        return found

    def expect_no_research_opened(self):
        problems = {}
        for path in self.transcripts():
            hits = research_opened(transcript_events(path))
            if hits:
                problems[path] = hits
        self.assertEqual(problems, {}, "expected no live transcript to open a research skill, found: %r" % problems)

    def expect_no_quality_line_passed(self):
        problems = {}
        for path in self.transcripts():
            skill = next(s for s in self.SKILLS if "/%s/" % s in path)
            seen = passed_to_the_skill(transcript_events(path))
            for n, text in enumerate(quality_lines(os.path.join(ROOT, SKILL_FOLDERS, skill)), 1):
                if one_space(text) in seen:
                    problems.setdefault(path, []).append(n)
        self.assertEqual(problems, {}, "expected no Quality List line in anything passed to the skill or the Stand-in "
                                       "User, found these lines: %r" % problems)

    def expect_token_never_written(self):
        token = os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") or os.environ.get("ANTHROPIC_API_KEY")
        if not token:
            self.fail("expected CLAUDE_CODE_OAUTH_TOKEN or ANTHROPIC_API_KEY in the environment to search for its value, "
                      "found neither: " + NOT_LOGGED_IN)
        self.transcripts()
        root = live_evidence_root()
        tops = [os.path.join(root, "skill-runs", s) for s in self.SKILLS] + [os.path.join(root, "breaks")]
        leaked = []
        for top in tops:
            for base, _, files in os.walk(top):
                for name in files:
                    full = os.path.join(base, name)
                    try:
                        if token.encode() in open(full, "rb").read():
                            leaked.append(full)
                    except OSError:
                        pass
        log = subprocess.run(["git", "-C", ROOT, "log", "--all", "-p", "--format=%H"], capture_output=True).stdout
        if token.encode() in log:
            leaked.append("a commit of this project")
        self.assertEqual(leaked, [], "expected the token's value written nowhere, found it in %r" % leaked)


# ---------------------------------------------------------------- Non-negotiable 7: lines no rule names stay

def heading_span(lines, heading, level):
    """(start, end) line indexes of a Markdown section, heading line included; (0, 0) when missing."""
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m and len(m.group(1)) == level and re.search(heading, m.group(2)):
            for j in range(i + 1, len(lines)):
                n = re.match(r"^(#{1,6})\s+", lines[j])
                if n and len(n.group(1)) <= level:
                    return i, j
            return i, len(lines)
    return 0, 0


def kept_in_order(protected, new):
    j, missing = 0, []
    for line in protected:
        k = j
        while k < len(new) and new[k] != line:
            k += 1
        if k == len(new):
            missing.append(line)
        else:
            j = k + 1
    return missing


class WordForWordCheck(Plan37Check):
    """Non-negotiable 7: every line of each changed file before the build (test/fixtures/plan-37/baseline/, the files
    as committed at a46567a) is still there after it, in the same order, except the lines the Task names."""

    FILES = ()

    def named(self, rel, lines):
        raise NotImplementedError

    def current(self, rel):
        """The text of rel to compare; a guard may undo lines that a later plan was allowed to change."""
        return read(rel) or ""

    def expect_word_for_word(self):
        from test.helpers.base import baseline
        problems, shown = {}, []
        for rel in self.FILES:
            old = baseline(PLAN, rel).splitlines()
            named = self.named(rel, old)
            if not named:
                self.fail("expected the lines this Task names in %s to be found in its baseline, found none" % rel)
            protected = [l for i, l in enumerate(old) if i not in named and l.strip()]
            missing = kept_in_order(protected, self.current(rel).splitlines())
            self.note("%s: %d lines protected, %d named, missing %r" % (rel, len(protected), len(named), missing))
            shown.append("%s\n%s" % (rel, "\n".join("  " + old[i] for i in sorted(named))))
            if missing:
                problems[rel] = missing
        self.save("named-lines.txt", "\n\n".join(shown))
        self.assertEqual(problems, {}, "expected every line the Task does not name kept word for word and in order, "
                                       "found these changed or gone: %r" % problems)
