"""Task 38.2: the build notices merges and tidies up (plan/plan-38/task-2.md, task-2-demos/02-pr-watch.spec.md,
task-2-demos/01-can-this-branch-go.spec.md, rules 8 to 15 of demos/01-a-run-with-merges.spec.md, and the "merge on
GitHub" / "merged on GitHub" paths of demos 02 and 03 that test/plan-38-coverage.md gives this Task).

`tools/pr-watch` is run for real, as the chat runs it, in a throwaway project with a bare `origin` (at a path holding
`github.com/rosscarmen71/sandbox`, so a tool that reads the owner and name from the remote's address finds them) and a
fake `gh` first on PATH (test/fixtures/plan-38/fake_gh.py) that answers in the real gh's JSON shapes. Before and after
every command, each Check takes a hash of every file of the project (`.git/index` aside) and of `origin`, and the list
of every ref, and fails if anything changed or if `gh` was asked to change GitHub. The handled-events log is written
both in the project folder and in the Plan Branch's worktree, identical, so the tool finds the same log wherever it
reads it from. Where an event id is not given by the spec (a comment's or a review's), a first run reads the id the tool
printed, the Check writes it into the log as the Execution Agent would, and a second run must print nothing for it.

The playbook, the skill, the agent, the README and the merge playbooks are Markdown an agent reads, so those Checks find
each section by its heading and each rule by what it says, tolerant of plain rewording; the chat's lines the Sub-plan
quotes are found word for word with placeholders and backticks free. The practice-run items need a live signed-in
session and cross-pr-sandbox; test/plan-38-coverage.md lists them uncovered, needs-human.

chose running pr-watch against a bare origin and a fake gh over reading its source and over recorded real gh output,
because only a real run shows the printed lines and exit codes the chat acts on, and a fake gh can play every row of
the spec's Examples, count the calls and refuse writes, which recorded output cannot."""
import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import time

from test.helpers.base import FIXTURES, ROOT
from test.plan_38 import flat
from test.plan_38.test_plan_level import units
from test.plan_38.test_task_1_only_you_merge import Task1Check

TOOL = "tools/pr-watch"
EVENTS = "skills/cross-execute/playbooks/pr-events.md"
SKILL = "skills/cross-execute/SKILL.md"
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
MERGE = "skills/cross-execute/playbooks/merge.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
FAKE_GH = os.path.join(FIXTURES, "plan-38", "fake_gh.py")
REPO = "rosscarmen71/sandbox"
URL = "https://github.com/%s/pull/" % REPO
ME = "rosscarmen71"
IDENTITY = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}

# The chat's lines of the Sub-plan's Other Specs, and of rules 13 and 15.
TASK_DELETED = "<task id> is merged. Its branch is deleted here and on GitHub."
TASK_KEPT = ("<task id> is merged. I kept its branch `<branch>`, because it has <n> commits the PR doesn't: "
             "<short ids and subjects>.")
PLAN_IN_MAIN = ("Plan `<id>` is in main. Your folder is on `<branch>`, `<n>` commits behind main on GitHub. "
                "Nothing in it was changed.")
CANNOT_CHECK = ("I can't check GitHub (<reason>), so I won't notice merges until that works. Tell me when you merge, "
                "or run /cross-execute again later.")
CAN_START = "Plan `<n>` can start now: `<why>`. Start it?"


def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "CLAUDE_PROJECT_DIR"}
    env.update(IDENTITY)
    return env


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True,
                          env=clean_env()).stdout.strip()


def quote_re(spec):
    """A regex for one of the chat's quoted lines: words, order and punctuation as given; each <placeholder> may be any
    short text; backticks, quote styles and line breaks are free."""
    out = []
    for piece in re.split(r"(<[^>]+>)", spec.replace("`", "")):
        if piece.startswith("<"):
            out.append(r"`?[^`\n]{1,80}?`?")
        else:
            for ch in piece:
                if ch == " ":
                    out.append(r"\s+`?")
                elif ch in "'’":
                    out.append("['’]")
                else:
                    out.append(re.escape(ch) + "`?")
    return "".join(out)


class Sandbox:
    """A throwaway project: `origin` (bare, at <box>/github.com/rosscarmen71/sandbox.git) with main, cross/plan-7,
    cross/plan-7-task-1, cross/plan-7-task-2, cross/plan-7-task-3 and cross/plan-7-pictures; a clone `project` on main
    with the user's branch my-idea and the Plan Branch's worktree .cross-worktrees/cross-plan-7; and a fake gh."""

    def __init__(self, remote=True):
        self.box = os.path.realpath(tempfile.mkdtemp(prefix="plan38-prwatch-"))
        self.root = os.path.join(self.box, "project")
        self.origin = os.path.join(self.box, "github.com", "rosscarmen71", "sandbox.git")
        os.makedirs(self.root)
        git(self.root, "init", "-q", "-b", "main")
        self.write("README.md", "sandbox\n")
        self.write("a.txt", "a\n")
        self.write("plan/plan-7.md", "# Plan: Week view\n\n**id:** 7  ·  **Status:** in progress\n")
        self.write("plan/plan-9.md", "# Plan: Month view\n\n**id:** 9  ·  **Status:** in progress\n")
        self.write("plan/plan-5.md", "# Plan: Old\n\n**id:** 5  ·  **Status:** done\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "main")
        for b in ("cross/plan-7", "cross/plan-7-pictures"):
            git(self.root, "branch", b)
        for b in ("cross/plan-7-task-1", "cross/plan-7-task-2", "cross/plan-7-task-3"):
            git(self.root, "checkout", "-q", "-b", b, "cross/plan-7")
            self.write("a.txt", "%s\n" % b)
            git(self.root, "commit", "-qam", "work of " + b)
        git(self.root, "checkout", "-q", "main")
        git(self.root, "branch", "my-idea")
        if remote:
            os.makedirs(os.path.dirname(self.origin))
            git(self.box, "init", "-q", "--bare", "-b", "main", self.origin)
            # origin's address is GitHub's; git reaches the bare folder through insteadOf.
            git(self.root, "remote", "add", "origin", "https://github.com/%s.git" % REPO)
            git(self.root, "config", "url.%s.insteadOf" % self.origin, "https://github.com/%s.git" % REPO)
            git(self.root, "push", "-q", "origin", "main", "cross/plan-7", "cross/plan-7-pictures",
                "cross/plan-7-task-1", "cross/plan-7-task-2", "cross/plan-7-task-3")
            git(self.root, "remote", "set-head", "origin", "main")
            git(self.root, "fetch", "-q", "origin")
        git(self.root, "worktree", "add", "-q", os.path.join(self.root, ".cross-worktrees", "cross-plan-7"),
            "cross/plan-7")
        self.bin = os.path.join(self.box, "bin")
        os.makedirs(self.bin)
        with open(FAKE_GH) as handle:
            source = handle.read()
        with open(os.path.join(self.bin, "gh"), "w") as handle:
            handle.write("#!%s\n%s" % (sys.executable, source))
        os.chmod(os.path.join(self.bin, "gh"), 0o755)
        self.world_file = os.path.join(self.box, "world.json")
        self.gh_log = os.path.join(self.box, "gh-calls.jsonl")
        self.set_world([], mode="ok" if remote else "no-remote")

    def write(self, rel, text, where=None):
        full = os.path.join(where or self.root, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as handle:
            handle.write(text)

    def tip(self, branch):
        if not os.path.isdir(self.origin):
            return git(self.root, "rev-parse", branch)
        out = git(self.root, "ls-remote", "origin", "refs/heads/" + branch)
        return out.split()[0] if out else None

    def push_commit(self, branch, text):
        """A commit pushed to origin's `branch` from somewhere else (GitHub's editor, or main moving)."""
        other = os.path.join(self.box, "elsewhere")
        if not os.path.isdir(other):
            git(self.box, "clone", "-q", self.origin, other)
        git(other, "fetch", "-q", "origin")
        git(other, "checkout", "-q", "-B", branch, "origin/" + branch)
        self.write("b.txt", text, other)
        git(other, "add", "-A")
        git(other, "commit", "-qm", "edited on GitHub")
        git(other, "push", "-q", "origin", branch)
        return self.tip(branch)

    def set_world(self, *phases, mode="ok"):
        """The PRs GitHub shows: one list per phase (a phase moves on with each `gh pr list`)."""
        for phase in phases:
            for pr in phase:
                pr.setdefault("headRefOid", self.tip(pr["head"]) or "0" * 40)
                pr.setdefault("title", "PR %d" % pr["number"])
        with open(self.world_file, "w") as handle:
            json.dump({"mode": mode, "repo": REPO, "phases": list(phases) or [[]]}, handle)

    def set_log(self, lines, plan="7", worktree=True):
        """plan/plan-<plan>/pr-events.md, the handled-events log, in the project folder and in the worktree."""
        text = "# PR events: plan %s\n\n%s\n" % (plan, "\n".join(lines))
        self.write("plan/plan-%s/pr-events.md" % plan, text)
        if worktree:
            self.write("plan/plan-%s/pr-events.md" % plan, text, os.path.join(self.root, ".cross-worktrees",
                                                                              "cross-plan-7"))

    def env(self, gh=True):
        env = clean_env()
        env["FAKE_GH_WORLD"], env["FAKE_GH_LOG"] = self.world_file, self.gh_log
        env.setdefault("LANG", "en_US.UTF-8")
        if gh:
            env["PATH"] = self.bin + os.pathsep + env.get("PATH", "")
        else:
            bare = os.path.join(self.box, "bin-no-gh")
            if not os.path.isdir(bare):
                os.makedirs(bare)
                for name, target in (("git", shutil.which("git")), ("python3", sys.executable),
                                     ("jq", shutil.which("jq"))):
                    if target:
                        os.symlink(target, os.path.join(bare, name))
            env["PATH"] = bare
        return env

    def gh_calls(self):
        try:
            with open(self.gh_log) as handle:
                return [json.loads(line) for line in handle if line.strip()]
        except FileNotFoundError:
            return []

    def state(self):
        """A hash of every file of the project (worktrees included, `.git/index` aside) and of origin, every ref of
        both, HEAD, the worktrees and the stash."""
        files = {}
        for top, label in ((self.root, "project"), (self.origin, "origin")):
            if not os.path.isdir(top):
                continue
            for folder, dirs, names in os.walk(top):
                for name in names:
                    full = os.path.join(folder, name)
                    rel = os.path.relpath(full, top)
                    if (rel.startswith(".git" + os.sep) and os.path.basename(rel) in ("index", "index.lock")):
                        continue
                    with open(full, "rb") as handle:
                        files["%s/%s" % (label, rel)] = hashlib.sha256(handle.read()).hexdigest()
        refs = git(self.root, "for-each-ref", "--format=%(refname) %(objectname)").splitlines()
        if os.path.isdir(self.origin):
            refs += ["origin: " + r for r in git(self.origin, "for-each-ref",
                                                 "--format=%(refname) %(objectname)").splitlines()]
        refs += ["HEAD " + git(self.root, "symbolic-ref", "HEAD"), "worktrees " +
                 git(self.root, "worktree", "list", "--porcelain").replace("\n", " | "),
                 "stash " + git(self.root, "stash", "list")]
        return files, refs

    def close(self):
        shutil.rmtree(self.box, ignore_errors=True)


def pr(number, head, base="cross/plan-7", state="OPEN", **more):
    out = {"number": number, "head": head, "base": base, "state": state, "isDraft": False, "mergedAt": None,
           "mergedBy": None, "closedAt": None, "reviews": [], "comments": [], "lines": [], "commits": []}
    if state == "MERGED":
        out.update(mergedAt="2026-12-10T10:05:00Z", mergedBy=ME, closedAt="2026-12-10T10:05:00Z")
    if state == "CLOSED":
        out["closedAt"] = "2026-12-10T10:05:00Z"
    out.update(more)
    return out


def handled(box, *prs_):
    """The log lines that say every commit of these PRs is the run's own."""
    return ["- pushed:%s" % (p.get("headRefOid") or box.tip(p["head"])) for p in prs_]


class Task2Check(Task1Check):
    GROUP = "task-2"

    # ---- running pr-watch ----

    def setUp(self):
        super().setUp()
        self.boxes = []

    def tearDown(self):
        for box in self.boxes:
            box.close()
        super().tearDown()

    def sandbox(self, remote=True):
        box = Sandbox(remote)
        self.boxes.append(box)
        return box

    def tool_path(self):
        full = os.path.join(ROOT, TOOL)
        if not os.path.isfile(full):
            self.note("MISSING: %s" % TOOL)
            self.fail("expected %s to exist, found no such file" % TOOL)
        return full

    def watch(self, box, *args, cwd=None, gh=True, timeout=60, direct=False):
        """Run pr-watch in the sandbox; fail if a file, a ref or GitHub changed. Returns (stdout, stderr, exit)."""
        tool = self.tool_path()
        before, calls_before = box.state(), len(box.gh_calls())
        command = [tool, *args] if direct else [sys.executable, tool, *args]
        where = cwd or box.root
        started = time.time()
        try:
            proc = subprocess.run(command, cwd=where, env=box.env(gh), capture_output=True, timeout=timeout)
            out, err, code = (proc.stdout.decode("utf-8", "replace"), proc.stderr.decode("utf-8", "replace"),
                              proc.returncode)
        except subprocess.TimeoutExpired as stop:
            out = (stop.stdout or b"").decode("utf-8", "replace")
            err = (stop.stderr or b"").decode("utf-8", "replace")
            self.note("$ pr-watch %s  (in %s) did not end within %ds\n%s%s" % (" ".join(args), where, timeout, out, err))
            self.fail("expected `pr-watch %s` to end within %d seconds, found it still running" % (" ".join(args),
                                                                                                   timeout))
        calls = box.gh_calls()[calls_before:]
        self.note("$ pr-watch %s   (in %s, %.1fs)\n--- stdout ---\n%s--- stderr ---\n%s-> exit %d\n--- gh calls ---\n%s"
                  % (" ".join(args), os.path.relpath(where, box.box), time.time() - started, out, err, code,
                     "\n".join("gh " + " ".join(c["argv"]) + ("   <- WRITE" if c["write"] else "") for c in calls)))
        self.unchanged(box, before, args)
        writes = [" ".join(c["argv"]) for c in calls if c["write"]]
        if writes:
            self.fail("expected `pr-watch %s` only to read GitHub, found it asked gh to change it: %s"
                      % (" ".join(args), writes))
        return out, err, code

    def unchanged(self, box, before, args):
        after = box.state()
        files = sorted(k for k in set(before[0]) | set(after[0]) if before[0].get(k) != after[0].get(k))
        refs = sorted(set(before[1]) ^ set(after[1]))
        self.note("files changed: %s\nrefs changed: %s" % (files or "none", refs or "none"))
        if files or refs:
            self.fail("expected `pr-watch %s` to change no file and no ref, found files %s and refs %s"
                      % (" ".join(args), files, refs))

    @staticmethod
    def events(out):
        """The event lines (not indented) of pr-watch's output, folded to single spaces."""
        return [flat(l).strip() for l in out.splitlines() if l.strip() and not l[:1].isspace()]

    @staticmethod
    def ids(out):
        return [l.split(" · ", 1)[0].strip() for l in Task2Check.events(out)]

    def expect_run(self, got, code, events=None, where=""):
        """got = (stdout, stderr, exit). events: list of regexes, each matching exactly one event line, and no other
        event line; [] means nothing printed."""
        out, err, exit_code = got
        problems = []
        if exit_code != code:
            problems.append("%s: expected exit %d, found exit %d (stdout %r, stderr %r)" % (where, code, exit_code,
                                                                                         out[-400:], err[-400:]))
        if events is not None:
            lines = self.events(out)
            left = list(lines)
            for want in events:
                hit = [l for l in left if re.fullmatch(want, l)]
                if len(hit) != 1:
                    problems.append("%s: expected one event line matching %r, found %d among %r"
                                    % (where, want, len(hit), lines))
                else:
                    left.remove(hit[0])
            if left:
                problems.append("%s: expected no other event line, found %r" % (where, left))
        return problems

    def done(self, problems, what):
        if problems:
            self.fail("expected %s; found instead:\n  %s" % (what, "\n  ".join(problems)))

    # ---- reading Markdown ----

    def unit_with(self, text, where, *needles):
        """Some sentence, list item or table cell of text holds every regex of needles."""
        hits = [u for u in units(flat_lines(text)) if all(re.search(n, u, re.I) for n in needles)]
        self.note("%s | %r: %s" % (where, needles, ("found: %r" % hits[0][:240]) if hits else "NOT FOUND"))
        return [] if hits else ["%s: expected a sentence holding all of %r, found none" % (where, needles)]

    def quoted(self, text, spec, where):
        hit = re.search(quote_re(spec), flat(text), re.I)
        self.note("%s | quote %r: %s" % (where, spec, ("found: %r" % hit.group(0)) if hit else "NOT FOUND"))
        return [] if hit else ["%s: expected the line %r (placeholders free), found none" % (where, spec)]

    def events_section(self, name):
        """The section of pr-events.md with this name, numbered or not, with or without words after it."""
        return self.section(EVENTS, r"^(\d+(\.\d+)*\.?\s+)?%s\b" % re.escape(name))


def flat_lines(text):
    """Each list item or paragraph on one line, so a sentence wrapped over lines is one unit."""
    out = []
    for line in (text or "").splitlines():
        if out and line.strip() and not re.match(r"^\s*([-*+]|\d+\.|\||#)", line) and out[-1].strip() \
                and not out[-1].lstrip().startswith(("|", "#")):
            out[-1] += " " + line.strip()
        else:
            out.append(line)
    return "\n".join(out)


def ev(event_id, number, head, base, kind, who=None):
    """A regex for one event line of the spec's Output: `<event id> · #<pr> <head> → <base> · <kind> · <who> · <url>`.
    who=None: any name, or none where the spec gives none for that event."""
    who_re = r"(?:[^·]*· )?" if who is None else re.escape(who) + r" · "
    return r"%s · #%d %s → %s · %s · %s%s%d\S*" % (
        event_id, number, re.escape(head), re.escape(base), kind, who_re, re.escape(URL), number)


T1, T2, T3 = "cross/plan-7-task-1", "cross/plan-7-task-2", "cross/plan-7-task-3"
ANY_ID = r"[^\s·]+"


class Examples(Task2Check):
    """One Check per row of the Examples of task-2-demos/02-pr-watch.spec.md (Done when 3)."""

    def test_row_01_nothing_happened_prints_nothing_and_exits_0(self):
        box = self.sandbox()
        prs = [pr(41, T1), pr(42, T2)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.done(self.expect_run(self.watch(box, "check", "7"), 0, [], "check 7"),
                  "`pr-watch check 7` to print nothing and exit 0 when nothing happened")

    def test_row_02_a_rebase_merge_of_41_is_one_merged_line_and_exit_1(self):
        box = self.sandbox()
        prs = [pr(41, T1, "cross/plan-7", "MERGED"), pr(42, T2)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.done(self.expect_run(self.watch(box, "check", "7"), 1,
                                  [ev("merged:41", 41, T1, "cross/plan-7", "merged", ME)], "check 7"),
                  "the line `merged:41 · #41 cross/plan-7-task-1 → cross/plan-7 · merged · "
                  "rosscarmen71 · <url>` and exit 1")

    def test_row_03_and_04_a_comment_is_reported_with_its_text_and_the_builds_reply_is_not(self):
        box = self.sandbox()
        comment = {"cid": 1001, "body": "make the color darker", "createdAt": "2026-12-10T10:01:00Z"}
        prs = [pr(41, T1), pr(42, T2, comments=[comment])]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        got = self.watch(box, "check", "7")
        problems = self.expect_run(got, 1, [ev("comment:" + ANY_ID, 42, T2, "cross/plan-7", "comment", ME)],
                                   "row 3, check 7")
        lines = got[0].splitlines()
        first = next((i for i, l in enumerate(lines) if l.startswith("comment:")), None)
        if first is not None and not any(l[:1].isspace() and "make the color darker" in l for l in lines[first + 1:]):
            problems.append("row 3: expected the comment's text on an indented line after its event, found %r"
                            % lines[first + 1:])
        if not problems:
            comment_id = self.ids(got[0])[0]
            reply = {"cid": 1002, "body": "Made it darker: before `#999`, after `#333`.\n\n<!-- cross-execute -->",
                     "createdAt": "2026-12-10T10:03:00Z"}
            prs[1]["comments"].append(reply)
            box.set_world(prs)
            box.set_log(handled(box, *prs) + ["- %s · 2026-12-10 10:03 · fixed, replied" % comment_id])
            problems += self.expect_run(self.watch(box, "check", "7"), 0, [], "row 4, check 7 after the reply")
        self.done(problems, "a comment reported once with its text, and the build's own reply (with the marker) "
                            "never reported")

    def test_row_05_a_review_not_yet_submitted_prints_nothing(self):
        box = self.sandbox()
        pending = {"rid": 9001, "state": "PENDING", "body": "", "submittedAt": None}
        prs = [pr(41, T1), pr(42, T2, reviews=[pending])]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.done(self.expect_run(self.watch(box, "check", "7"), 0, [], "check 7"),
                  "nothing printed and exit 0 while the user's review is still pending")

    def test_row_06_a_submitted_review_with_two_line_comments_is_one_review_event(self):
        box = self.sandbox()
        review = {"rid": 9001, "state": "COMMENTED", "body": "Two things to fix", "submittedAt": "2026-12-10T10:02:00Z"}
        lines_ = [{"lid": 2001, "review": 9001, "body": "rename this", "createdAt": "2026-12-10T10:02:00Z"},
                  {"lid": 2002, "review": 9001, "body": "and this", "createdAt": "2026-12-10T10:02:00Z"}]
        prs = [pr(41, T1), pr(42, T2, reviews=[review], lines=lines_)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        got = self.watch(box, "check", "7")
        problems = self.expect_run(got, 1, [ev("review:" + ANY_ID, 42, T2, "cross/plan-7", r"[^·]+", ME)],
                                   "check 7")
        if "Two things to fix" not in "\n".join(l for l in got[0].splitlines() if l[:1].isspace()):
            problems.append("expected the review's text on an indented line, found %r" % got[0])
        if not problems:
            box.set_log(handled(box, *prs) + ["- %s · 2026-12-10 10:04 · fixed both, replied"
                                              % self.ids(got[0])[0]])
            problems += self.expect_run(self.watch(box, "check", "7"), 0, [],
                                        "check 7 once the review is handled (its line comments not repeated)")
        self.done(problems, "one `review:<id>` event with its text, and its two line comments never reported as "
                            "`line:<id>`")

    def test_row_07_main_moving_while_the_plan_pr_is_open_is_one_main_line(self):
        box = self.sandbox()
        old_main = box.tip("main")
        prs = [pr(41, T1, state="MERGED"), pr(42, T2, state="MERGED"), pr(44, "cross/plan-7", "main")]
        box.set_world(prs)
        log = handled(box, *prs) + ["- merged:41 · 2026-12-10 10:05 · taken in, branch deleted",
                                    "- merged:42 · 2026-12-10 10:06 · taken in, branch deleted",
                                    "- base:%s" % old_main]
        box.set_log(log)
        problems = self.expect_run(self.watch(box, "check", "7"), 0, [], "check 7 before main moves")
        new_main = box.push_commit("main", "someone else's work\n")
        problems += self.expect_run(self.watch(box, "check", "7"), 1, [
            r"main:%s[0-9a-f]* · #44 cross/plan-7 → main · main moved · · %s44\S*"
            % (new_main[:7], re.escape(URL))], "check 7 after main moved")
        self.done(problems, "`main:<sha> · #44 cross/plan-7 → main · main moved ·  · <url>` "
                            "once main moves, and nothing before")

    def test_row_08_a_commit_pushed_to_42_from_githubs_editor_is_someone_elses_commits(self):
        box = self.sandbox()
        prs = [pr(41, T1), pr(42, T2)]
        box.set_world(prs)
        log = handled(box, *prs)
        new = box.push_commit(T2, "edited on GitHub\n")
        prs[1]["headRefOid"] = new
        prs[1]["commits"] = [{"oid": box.tip(T1), "by": ME, "headline": "work"},
                             {"oid": new, "by": ME, "headline": "Update b.txt"}]
        box.set_world(prs)
        box.set_log(log)
        self.done(self.expect_run(self.watch(box, "check", "7"), 1, [
            r"push:42:%s[0-9a-f]* · #42 %s → cross/plan-7 · someone else's commits · %s · %s42\S*"
            % (new[:7], re.escape(T2), ME, re.escape(URL))], "check 7"),
            "`push:42:<sha> · … · someone else's commits · rosscarmen71 · <url>` and exit 1")

    def test_row_09_closing_42_then_reopening_it(self):
        box = self.sandbox()
        prs = [pr(41, T1), pr(42, T2, state="CLOSED")]
        box.set_world(prs)
        log = handled(box, *prs)
        box.set_log(log)
        problems = self.expect_run(self.watch(box, "check", "7"), 1,
                                   [ev("closed:42", 42, T2, "cross/plan-7", r"[^·]+")],
                                   "check 7 after #42 is closed")
        prs[1].update(state="OPEN", closedAt=None)
        box.set_world(prs)
        log.append("- closed:42 · 2026-12-10 10:07 · asked: drop 7.2, or build it differently?")
        box.set_log(log)
        problems += self.expect_run(self.watch(box, "check", "7"), 1,
                                    [ev("reopened:42:1", 42, T2, "cross/plan-7", r"[^·]+")],
                                    "check 7 after closed:42 is handled and #42 reopened")
        log.append("- reopened:42:1 · 2026-12-10 10:08 · question withdrawn")
        box.set_log(log)
        problems += self.expect_run(self.watch(box, "check", "7"), 0, [], "check 7 once reopened:42:1 is handled")
        self.done(problems, "`closed:42`, then after it is handled `reopened:42:1`, then nothing")

    def test_row_10_gh_not_logged_in_is_cannot_check_github_and_exit_2(self):
        box = self.sandbox()
        box.set_world([pr(41, T1, state="MERGED")], mode="logged-out")
        box.set_log([])
        problems = []
        for args in (("check", "7"), ("wait", "7")):
            out, err, code = self.watch(box, *args, timeout=30)
            text = (out + err).strip()
            if code != 2 or text != "cannot check GitHub: gh is not logged in":
                problems.append("`pr-watch %s`: expected exactly `cannot check GitHub: gh is not logged in` and exit "
                                "2, found %r and exit %d" % (" ".join(args), text, code))
        self.done(problems, "one line `cannot check GitHub: gh is not logged in` and exit 2 for check and wait")

    def test_row_11_wait_with_every_pr_merged_and_handled_is_nothing_left_to_watch(self):
        box = self.sandbox()
        prs = [pr(41, T1, state="MERGED"), pr(42, T2, state="MERGED"), pr(44, "cross/plan-7", "main", "MERGED")]
        box.set_world(prs)
        box.set_log(handled(box, *prs) + ["- merged:%d · 2026-12-10 10:1%d · handled" % (n, i)
                                          for i, n in enumerate((41, 42, 44))] + ["- base:%s" % box.tip("main")])
        out, err, code = self.watch(box, "wait", "7", timeout=30)
        problems = []
        if (code, out.strip()) != (3, "nothing left to watch"):
            problems.append("expected exactly `nothing left to watch` and exit 3, found %r (stderr %r) and exit %d"
                            % (out, err, code))
        self.done(problems, "`pr-watch wait 7` to say there is nothing left to watch")


class Behaviors(Task2Check):
    """The Behaviors and Rules of task-2-demos/02-pr-watch.spec.md beyond its Examples."""

    def merged_41_world(self, box):
        prs = [pr(41, T1, state="MERGED"), pr(42, T2)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        return prs

    def test_wait_ends_at_once_when_the_first_check_finds_an_event(self):
        box = self.sandbox()
        self.merged_41_world(box)
        self.done(self.expect_run(self.watch(box, "wait", "7", timeout=30), 0,
                                  [ev("merged:41", 41, T1, "cross/plan-7", "merged", ME)], "wait 7"),
                  "`pr-watch wait 7` to print the event and exit 0 on its first check")

    def test_wait_checks_again_every_60_seconds_and_ends_on_the_first_event(self):
        """Behavior 2: nothing at the first check, the merge at the second, which comes 60 seconds later."""
        box = self.sandbox()
        quiet = [pr(41, T1), pr(42, T2)]
        box.set_log(handled(box, *quiet))
        box.set_world(quiet, [pr(41, T1, state="MERGED"), pr(42, T2)])
        problems = self.expect_run(self.watch(box, "wait", "7", timeout=100), 0,
                                   [ev("merged:41", 41, T1, "cross/plan-7", "merged", ME)], "wait 7")
        times = [c["t"] for c in box.gh_calls() if c["argv"][:2] == ["pr", "list"]]
        self.note("pr list calls at %s" % ["%.1f" % (t - times[0]) for t in times] if times else "no pr list call")
        if len(times) != 2 or not 55 <= times[1] - times[0] <= 75:
            problems.append("expected two checks (one `gh pr list` each) 60 seconds apart, found %d at %s"
                            % (len(times), ["%.1f" % (t - times[0]) for t in times]))
        self.done(problems, "`pr-watch wait 7` to check again after 60 seconds and end on the first event")

    def test_every_15_changes_the_wait_between_checks(self):
        box = self.sandbox()
        quiet = [pr(41, T1), pr(42, T2)]
        box.set_log(handled(box, *quiet))
        box.set_world(quiet, [pr(41, T1, state="MERGED"), pr(42, T2)])
        problems = self.expect_run(self.watch(box, "wait", "7", "--every", "15", timeout=50), 0,
                                   [ev("merged:41", 41, T1, "cross/plan-7", "merged", ME)], "wait 7 --every 15")
        times = [c["t"] for c in box.gh_calls() if c["argv"][:2] == ["pr", "list"]]
        if len(times) != 2 or not 13 <= times[1] - times[0] <= 25:
            problems.append("expected the second check 15 seconds after the first, found %d checks at %s"
                            % (len(times), ["%.1f" % (t - times[0]) for t in times]))
        self.done(problems, "`--every 15` to wait 15 seconds between checks")

    def test_every_never_checks_more_often_than_every_15_seconds(self):
        """Rules: `--every <seconds>`, at least 15. Asked for 5, it either refuses or still waits at least 15."""
        box = self.sandbox()
        quiet = [pr(41, T1), pr(42, T2)]
        box.set_log(handled(box, *quiet))
        box.set_world(quiet, quiet, quiet, quiet)
        before = box.state()
        proc = subprocess.Popen([sys.executable, self.tool_path(), "wait", "7", "--every", "5"], cwd=box.root,
                                env=box.env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(13)
        proc.kill()
        out, err = proc.communicate()
        times = [c["t"] for c in box.gh_calls() if c["argv"][:2] == ["pr", "list"]]
        self.note("wait 7 --every 5 for 13 s: exit %r, stdout %r, stderr %r, %d checks" % (proc.returncode, out, err,
                                                                                         len(times)))
        self.unchanged(box, before, ("wait", "7", "--every", "5"))
        self.assertLessEqual(len(times), 1, "expected `--every 5` never to check twice within 13 seconds (at least "
                                            "15), found %d checks" % len(times))

    def test_cannot_check_github_when_gh_is_missing(self):
        box = self.sandbox()
        self.merged_41_world(box)
        problems = []
        for args in (("check", "7"), ("wait", "7")):
            out, err, code = self.watch(box, *args, gh=False, timeout=30)
            text = (out + err).strip()
            if code != 2 or not re.fullmatch(r"cannot check GitHub: [^\n]+", text):
                problems.append("`pr-watch %s` with no gh: expected one line `cannot check GitHub: <reason>` and exit "
                                "2, found %r and exit %d" % (" ".join(args), text, code))
        self.done(problems, "one `cannot check GitHub: <reason>` line and exit 2 when gh is missing")

    def test_cannot_check_github_when_the_project_has_no_github_remote(self):
        box = self.sandbox(remote=False)
        box.set_world([pr(41, T1, state="MERGED")], mode="no-remote")
        box.set_log([])
        problems = []
        for args in (("check", "7"), ("wait", "7")):
            out, err, code = self.watch(box, *args, timeout=30)
            text = (out + err).strip()
            if code != 2 or not re.fullmatch(r"cannot check GitHub: [^\n]+", text):
                problems.append("`pr-watch %s` with no remote: expected one line `cannot check GitHub: <reason>` and "
                                "exit 2, found %r and exit %d" % (" ".join(args), text, code))
        self.done(problems, "one `cannot check GitHub: <reason>` line and exit 2 without a GitHub remote")

    def test_check_all_checks_every_plan_with_a_plan_branch_on_origin_or_a_log(self):
        """Behavior 6: plan 7 has cross/plan-7 on origin, plan 9 only plan/plan-9/pr-events.md (GitHub deleted its
        branch on merge); plan 5, merged long before, has neither and is not checked."""
        box = self.sandbox()
        prs = [pr(41, T1, state="MERGED"), pr(42, T2),
               pr(50, "cross/plan-9", "main", "MERGED", headRefOid="9" * 40),
               pr(30, "cross/plan-5", "main", "MERGED", headRefOid="5" * 40)]
        box.set_world(prs)
        box.set_log(handled(box, *prs[:2]))
        box.set_log(["- pushed:" + "9" * 40], plan="9", worktree=False)
        # plan 8: only its Plan Branch on origin, no log anywhere (the catch-up after a run whose log is unpushed)
        git(box.root, "push", "-q", "origin", "cross/plan-7:refs/heads/cross/plan-8",
            "cross/plan-7-task-1:refs/heads/cross/plan-8-task-1")
        prs.append(pr(80, "cross/plan-8-task-1", "cross/plan-8", "MERGED", headRefOid=box.tip("cross/plan-8-task-1")))
        box.set_world(prs)
        self.done(self.expect_run(self.watch(box, "check", "--all"), 1, [
            ev("merged:41", 41, T1, "cross/plan-7", "merged", ME),
            ev("merged:50", 50, "cross/plan-9", "main", "merged", ME),
            ev("merged:80", 80, "cross/plan-8-task-1", "cross/plan-8", "merged", ME)], "check --all"),
            "`check --all` to print the events of plan 7 (branch and log), plan 9 (log only) and plan 8 (branch on "
            "origin only) together, and nothing of plan 5")

    def test_json_prints_the_events_as_objects_with_the_specs_keys(self):
        box = self.sandbox()
        prs = [pr(41, T1, state="MERGED"),
               pr(42, T2, comments=[{"cid": 1001, "body": "make the color darker",
                                     "createdAt": "2026-12-10T10:01:00Z"}])]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        out, err, code = self.watch(box, "check", "7", "--json")
        problems = [] if code == 1 else ["expected exit 1, found %d" % code]
        try:
            data = json.loads(out)
        except ValueError:
            data = None
            problems.append("expected a JSON list on stdout, found %r" % out[:400])
        if data is not None:
            keys = {"id", "kind", "pr", "head", "base", "by", "at", "url", "body"}
            if not isinstance(data, list) or len(data) != 2 or not all(isinstance(o, dict) for o in data):
                problems.append("expected a list of 2 objects, found %r" % data)
            else:
                for o in data:
                    if not keys <= set(o):
                        problems.append("expected the keys %s, found %s" % (sorted(keys), sorted(o)))
                merged = next((o for o in data if o.get("id") == "merged:41"), None)
                comment = next((o for o in data if str(o.get("id", "")).startswith("comment:")), None)
                if not merged or str(merged.get("pr")).lstrip("#") != "41" or merged.get("head") != T1 \
                        or merged.get("base") != "cross/plan-7" or merged.get("by") != ME \
                        or not str(merged.get("url", "")).startswith(URL + "41"):
                    problems.append("expected merged:41 with pr 41, its head, base, by and url, found %r" % merged)
                if not comment or "make the color darker" not in str(comment.get("body")) \
                        or str(comment.get("pr")).lstrip("#") != "42":
                    problems.append("expected comment:<id> on 42 with its body, found %r" % comment)
        self.done(problems, "`--json` to print a list of events with the keys id, kind, pr, head, base, by, at, "
                            "url and body")

    def test_runs_from_anywhere_inside_the_project_and_as_a_command(self):
        box = self.sandbox()
        self.merged_41_world(box)
        want = [ev("merged:41", 41, T1, "cross/plan-7", "merged", ME)]
        problems = []
        for where in (os.path.join(box.root, "plan"), os.path.join(box.root, ".cross-worktrees", "cross-plan-7")):
            problems += self.expect_run(self.watch(box, "check", "7", cwd=where), 1, want,
                                        "check 7 from %s" % os.path.relpath(where, box.root))
        if not os.access(self.tool_path(), os.X_OK):
            problems.append("expected %s to be executable, found it is not" % TOOL)
        else:
            problems += self.expect_run(self.watch(box, "check", "7", direct=True), 1, want, "tools/pr-watch check 7")
        self.done(problems, "the same events from a subfolder, from the Plan Branch's worktree, and run as a command")

    def test_never_changes_a_file_a_ref_or_github_with_every_command(self):
        """Behavior 5 and Done when 3: check, check --json, check --all, wait with an event, wait with nothing left;
        each command is wrapped in a hash of every file and a list of every ref before and after (see watch())."""
        box = self.sandbox()
        prs = self.merged_41_world(box)
        box.push_commit("main", "main moved on GitHub, so a fetch would change a ref\n")
        problems = []
        for args in (("check", "7"), ("check", "7", "--json"), ("check", "--all"), ("wait", "7")):
            problems += self.expect_run(self.watch(box, *args, timeout=30), {"wait": 0}.get(args[0], 1), None,
                                        " ".join(args))
        prs[1].update(state="MERGED", mergedAt="2026-12-10T10:09:00Z", mergedBy=ME)
        box.set_world(prs)
        box.set_log(handled(box, *prs) + ["- merged:41 · d · handled", "- merged:42 · d · handled"])
        problems += self.expect_run(self.watch(box, "wait", "7", timeout=30), 3, None, "wait 7, nothing left")
        self.done(problems, "every command to exit as the spec says while changing nothing")

    def test_calls_one_pr_list_per_check_and_at_most_one_view_and_one_api_call_per_pr(self):
        """Rules, Cost: one `gh pr list` per check, plus one `gh pr view` and one `gh api` call for each PR."""
        box = self.sandbox()
        prs = [pr(41, T1, state="MERGED"), pr(42, T2, comments=[{"cid": 1001, "body": "x", "createdAt": "t"}]),
               pr(43, T3)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.watch(box, "check", "7")
        calls = [c["argv"] for c in box.gh_calls()]
        lists = [c for c in calls if c[:2] == ["pr", "list"]]
        views = [c for c in calls if c[:2] == ["pr", "view"]]
        apis = [c for c in calls if c[:1] == ["api"] and c[1:2] != ["user"]]
        problems = []
        if len(lists) != 1:
            problems.append("expected one `gh pr list`, found %d" % len(lists))
        elif not ("--state" in " ".join(lists[0]) and "all" in lists[0]):
            problems.append("expected `gh pr list --state all`, found %r" % lists[0])
        if len(views) > len(prs):
            problems.append("expected at most one `gh pr view` per PR (%d), found %d" % (len(prs), len(views)))
        if len(apis) > len(prs):
            problems.append("expected at most one `gh api` call per PR (%d), found %d" % (len(prs), len(apis)))
        self.done(problems, "the call budget of the spec's Cost rule")


class Rules(Task2Check):
    """The Rules of task-2-demos/02-pr-watch.spec.md: which PRs, ignored text, line comments."""

    def test_only_the_plans_prs_count_never_the_pictures_branch_or_another_plan(self):
        box = self.sandbox()
        decoy = {"cid": 1500, "body": "nice pictures", "createdAt": "2026-12-10T10:01:00Z"}
        prs = [pr(41, T1, state="MERGED"), pr(43, T3, state="CLOSED"),
               pr(40, "cross/plan-7-pictures", "main", comments=[decoy]),
               pr(70, "cross/plan-70-task-1", "cross/plan-70", "MERGED", headRefOid="7" * 40),
               pr(71, "feature/cross/plan-7", "main", "MERGED", headRefOid="1" * 40),
               pr(72, "cross/plan-7x", "main", "MERGED", headRefOid="2" * 40)]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.done(self.expect_run(self.watch(box, "check", "7"), 1, [
            ev("merged:41", 41, T1, "cross/plan-7", "merged", ME),
            ev("closed:43", 43, T3, "cross/plan-7", r"[^·]+")], "check 7"),
            "only PRs from `^cross/plan-7(-.+)?$`, never cross/plan-7-pictures, cross/plan-70-…, "
            "feature/cross/plan-7 or cross/plan-7x")

    def test_nothing_with_the_marker_is_reported_in_comments_reviews_or_line_comments(self):
        box = self.sandbox()
        mark = "\n\n<!-- cross-execute -->"
        prs = [pr(41, T1), pr(42, T2,
                              comments=[{"cid": 1003, "body": "Pushed a fix." + mark, "createdAt": "t1"}],
                              reviews=[{"rid": 9100, "state": "COMMENTED", "body": "Replies below." + mark,
                                        "submittedAt": "2026-12-10T10:02:00Z"}],
                              lines=[{"lid": 2100, "review": 9100, "body": "Changed: before x, after y." + mark,
                                      "createdAt": "t2"},
                                     {"lid": 2101, "review": 9555, "body": "Done here." + mark, "createdAt": "t3"}])]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        self.done(self.expect_run(self.watch(box, "check", "7"), 0, [], "check 7"),
                  "no event for a comment, review or line comment that carries `<!-- cross-execute -->`")

    def test_a_line_comment_of_no_reported_review_is_a_line_event(self):
        box = self.sandbox()
        prs = [pr(41, T1), pr(42, T2, lines=[{"lid": 2200, "review": 9700, "body": "why this name?",
                                               "createdAt": "2026-12-10T10:02:00Z"}])]
        box.set_world(prs)
        box.set_log(handled(box, *prs))
        got = self.watch(box, "check", "7")
        problems = self.expect_run(got, 1, [ev("line:" + ANY_ID, 42, T2, "cross/plan-7", r"[^·]+", ME)],
                                   "check 7")
        if "why this name?" not in "\n".join(l for l in got[0].splitlines() if l[:1].isspace()):
            problems.append("expected the line comment's text on an indented line, found %r" % got[0])
        self.done(problems, "a line comment that belongs to no review reported as `line:<id>` with its text")


class Tool(Task2Check):
    """Rules: Python 3 standard library only, with a short docstring like tools/show-plan's."""

    def test_pr_watch_is_python_standard_library_only_with_a_docstring(self):
        source = self.text_of(TOOL)
        tree = ast.parse(source)
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                names.add(node.module.split(".")[0])
        stdlib = os.path.realpath(sysconfig.get_paths()["stdlib"])
        outside = []
        for name in sorted(names):
            if name in sys.builtin_module_names:
                continue
            found = subprocess.run([sys.executable, "-I", "-c", "import importlib.util as u, sys; s = u.find_spec("
                                    "sys.argv[1]); print(s.origin if s else '')", name],
                                   capture_output=True, text=True, cwd=tempfile.gettempdir()).stdout.strip()
            ok = found and (found in ("built-in", "frozen") or os.path.realpath(found).startswith(stdlib)) \
                and "site-packages" not in found
            self.note("import %s -> %s %s" % (name, found or "(not found)", "stdlib" if ok else "NOT STDLIB"))
            if not ok:
                outside.append(name)
        problems = ["expected only the standard library, found imports of %r" % outside] if outside else []
        doc = ast.get_docstring(tree) or ""
        self.note("docstring:\n%s" % doc)
        if not (re.search(r"\bcheck\b", doc) and re.search(r"\bwait\b", doc)):
            problems.append("expected a module docstring naming `check` and `wait`, found %r" % doc[:300])
        if not source.startswith("#!") or "python3" not in source.splitlines()[0]:
            problems.append("expected a `#!` line that runs python3, found %r" % source.splitlines()[0])
        self.done(problems, "%s to be Python 3 standard library only, with a docstring" % TOOL)


class Playbook(Task2Check):
    """Done when 4 and How: pr-events.md's five sections for 38.2, rules 8 to 15 and the tree of
    task-2-demos/01-can-this-branch-go."""

    def test_pr_events_has_the_five_sections_of_this_task(self):
        text = self.text_of(EVENTS)
        heads = [re.sub(r"^#+\s*(\d+(\.\d+)*\.?\s*)?", "", l).strip() for l in text.splitlines()
                 if re.match(r"^#{1,4}\s", l)]
        self.note("headings: %r" % heads)
        missing = [h for h in ("Noticing", "A Task PR Is Merged", "The Plan PR Is Merged", "Deleting A Branch",
                               "Starting A Waiting Plan") if not any(x.lower().startswith(h.lower()) for x in heads)]
        self.assertEqual(missing, [], "expected the headings %r in %s, found %r" % (missing, EVENTS, heads))

    def test_noticing_holds_the_watcher_the_catch_up_the_events_the_log_and_continuing(self):
        """Rules 8 to 11 and the log format of the pr-watch spec."""
        text = flat_lines(self.events_section("Noticing"))
        where = "%s, Noticing" % EVENTS
        problems = self.expect(text, [
            r"pr-watch wait", r"background", r"\b60\b|every minute", r"Execution Agent",                     # rule 8
            r"nothing left to watch|\bexits? (with )?(code )?`?3",                                          # rule 8
            r"pr-watch check --all", r"/cross-execute",                                                     # rule 9
            r"merged", r"closed", r"reopened", r"review", r"comment", r"pushed|commits",                    # rule 10
            r"pending", re.escape("<!-- cross-execute -->"), r"plan-<[^>]+>/pr-events\.md",                   # rule 10
            r"<event id>\s*`?\s*·\s*`?\s*<date>\s*`?\s*·\s*`?\s*<what was done>",                # log
            r"pushed:<sha>", r"base:<sha>",                                                                 # log
            r"waiting for you", r"\bcontinue",                                                              # rule 11
        ], where)
        problems += self.unit_with(text, where, r"watcher|pr-watch", r"again")                     # started again
        problems += self.unit_with(text, where, r"check --all|catch(es|ing)? up",
                                   r"first|before anything else|before (every|any)thing")            # catch-up first
        problems += self.unit_with(text, where, r"main|branch the run started from|base", r"mov")       # main moved
        problems += self.unit_with(text, where, r"only the Execution Agent|Execution Agent alone|"
                                                r"(written|writes?) (only )?by the Execution Agent")     # one writer
        problems += self.unit_with(text, where, r"queue file", r"Plan Branch|continue")                  # rule 11
        self.done(problems, "Noticing to hold rules 8 to 11 and the log format")

    def test_the_chat_says_once_when_it_cannot_check_github(self):
        """Other Specs: when pr-watch exits 2, one line, once per chat."""
        text = flat_lines(self.text_of(EVENTS) + "\n" + self.text_of(SKILL))
        problems = self.quoted(text, CANNOT_CHECK, "%s or %s" % (EVENTS, SKILL))
        problems += self.unit_with(text, "%s or %s" % (EVENTS, SKILL), r"\b2\b|can'?not check|can't check",
                                   r"once (per|in a|a) chat|only once|once\b")
        self.done(problems, "the chat's one line, once per chat, when pr-watch exits 2")

    def test_a_task_pr_is_merged_takes_it_in_with_any_button_and_says_so(self):
        """Rule 12, demo 02 "Hands-on · merge on GitHub" (the text part) and the chat's two lines."""
        where = "%s, A Task PR Is Merged" % EVENTS
        text = flat_lines(self.events_section("A Task PR Is Merged"))
        problems = self.expect(text, [r"handle-verification\.md", r"After The User Merges Task PRs"], where)
        whole = self.text_of(EVENTS) + "\n" + (self.text_of(VERIFY) if os.path.isfile(os.path.join(ROOT, VERIFY)) else "")
        problems += self.quoted(whole, TASK_DELETED, "%s or %s" % (EVENTS, VERIFY))
        problems += self.quoted(whole, TASK_KEPT, "%s or %s" % (EVENTS, VERIFY))
        problems += self.unit_with(text + "\n" + flat_lines(self.section(VERIFY, r"After The User Merges Task PRs")),
                                   where + " or " + VERIFY, r"squash", r"rebase")
        self.done(problems, "A Task PR Is Merged to point to handle-verification.md and give the chat's two lines")

    def test_after_the_user_merges_task_prs_holds_for_both_modes_and_every_button(self):
        """How, Merged with any button: `git pull --ff-only`, then the tree comparison it already has."""
        where = "%s, After The User Merges Task PRs" % VERIFY
        text = flat_lines(self.section(VERIFY, r"After The User Merges Task PRs"))
        problems = self.expect(text, [r"pull --ff-only", r"\^\{tree\}|same tree", r"\bdone\b",
                                      r"Run A Verification|whole layer|verif\w* again"], where)
        problems += self.unit_with(text, where, r"(both|either|any|every|each|whatever|whichever)( the)? `?modes?`?|"
                                                r"Hands-off`?[^.]{0,40}`?Hands-on|Hands-on`?[^.]{0,40}`?Hands-off")
        problems += self.unit_with(text, where, r"squash", r"rebase")
        problems += self.unit_with(text, where, r"pr-events\.md|Deleting A Branch|merge\.md")
        self.done(problems, "After The User Merges Task PRs to hold in both modes and for merge, squash and rebase")

    def test_the_plan_pr_is_merged_cleans_up_and_says_your_folder_is_behind(self):
        """Rule 13, demo 03 "merged on GitHub" paths (the text part)."""
        where = "%s, The Plan PR Is Merged" % EVENTS
        text = flat_lines(self.events_section("The Plan PR Is Merged"))
        problems = self.expect(text, [r"\.cross-worktrees/cross-plan-<id>", r"execution-queue\.md",
                                      r"file-scopes/?", r"Deleting A Branch|rule 14",
                                      r"Starting A Waiting Plan|waiting plan|rule 15", r"\bdone\b"], where)
        problems += self.quoted(text, PLAN_IN_MAIN, where)
        self.done(problems, "The Plan PR Is Merged to hold rule 13 and the chat's line")

    def test_deleting_a_branch_holds_rule_14_and_the_tree(self):
        """Rule 14 and task-2-demos/01-can-this-branch-go.spec.md (its 7 paths and Rules)."""
        where = "%s, Deleting A Branch" % EVENTS
        text = flat_lines(self.events_section("Deleting A Branch"))
        names = [r"-task-<n>", r"-task-<n>a", r"-task-<n>b", r"-task-<n>-fix-<m>", r"-task-<n>-v<m>", r"-fix-<n>",
                 r"-change-<n>", r"-p<n>", r"-e<n>"]
        problems = self.expect(text, [r"(?<![\w])-?" + re.escape(n.lstrip("-")) + r"(?![\w-])" for n in names] + [
            r"cross/plan-<id>-pictures", r"headRefOid", r"gh pr view", r"git rev-parse",
            r"gh pr edit \S+ --base cross/plan-<id>", r"git branch -d\b"], where, flags=0)
        problems += self.unit_with(text, where, r"pictures", r"never|kept|keeps?|stays?")
        problems += self.unit_with(text, where, r"\bmain\b|my-idea|other branch|did ?n[o']t make|(user|you) made",
                                   r"never|untouched|not touched|leaves?|kept")
        problems += self.unit_with(text, where, r"plan", r"this project has|the project has|exists|existing|"
                                                         r"plan/plan-<id>\.md|does ?n[o']t exist")
        problems += self.unit_with(text, where, r"\bopen\b", r"\bkept\b|\bkeep|\bstays?\b")
        problems += self.unit_with(text, where, r"closed", r"\bkept\b|\bkeep|\bstays?\b|nothing is deleted|"
                                                           r"not deleted", r"answer")
        problems += self.unit_with(text, where, r"commit", r"\bkept\b|\bkeep", r"nam|tell|told|says?|list")
        problems += self.unit_with(text, where, r"Plan Branch", r"Plan PR", r"merged")
        problems += self.unit_with(text, where, r"already gone|fails?|failed",
                                   r"not an error|goes on|go on|carr(y|ies) on|continues?|is gone")
        problems += self.unit_with(text, where, r"Plan Branch'?s worktree|cross-worktrees/cross-plan-<id>\b")
        order = [re.search(p, text) for p in (r"git\b[^`\n]*?\bpush origin --delete", r"git\b[^`\n]*?\bworktree remove",
                                             r"git\b[^`\n]*?\bbranch -D")]
        if all(order):
            if not order[0].start() < order[1].start() < order[2].start():
                problems.append("%s: expected `git push origin --delete`, then `git worktree remove`, then "
                                "`git branch -D`, found them in another order" % where)
        else:
            problems.append("%s: expected `git push origin --delete`, `git worktree remove` and `git branch -D`, found "
                            "%r" % (where, [bool(o) for o in order]))
        self.done(problems, "Deleting A Branch to hold rule 14 and every path of the tree")

    def test_starting_a_waiting_plan_holds_rule_15(self):
        where = "%s, Starting A Waiting Plan" % EVENTS
        text = flat_lines(self.events_section("Starting A Waiting Plan"))
        problems = self.expect(text, [r"plan-waits reminders", r"plans-that-wait\.md"], where)
        problems += self.quoted(text, CAN_START, where)
        problems += self.unit_with(text, where, r"Hands-off", r"queued", r"(same|this) chat",
                                   r"by itself|on its own|automatically|starts")
        problems += self.unit_with(text, where, r"latest main|main on GitHub|origin/")
        problems += self.unit_with(text, where, r"failed|stuck", r"nothing starts|no plan starts|starts? nothing|"
                                                                  r"does ?n[o']t start|not started")
        self.done(problems, "Starting A Waiting Plan to hold rule 15")


class SkillAndAgent(Task2Check):
    """How: SKILL.md, AGENT.md, merge.md and the README."""

    def test_step_1_catches_up_first_before_the_reminders(self):
        body = self.section(SKILL, r"^1\. Identify The Plan or Task$")
        steps = body.split("STEPS:", 1)[-1]
        where = "%s step 1" % SKILL
        catch, remind = re.search(r"pr-watch check --all", steps), re.search(r"plan-waits reminders", steps)
        problems = []
        if not catch:
            problems.append("%s: expected `tools/pr-watch check --all`, found none" % where)
        elif not remind or catch.start() > remind.start():
            problems.append("%s: expected `pr-watch check --all` before `plan-waits reminders`, found it after" % where)
        self.done(problems, "step 1 to run `tools/pr-watch check --all` and handle its events first")

    def test_step_3_2_runs_the_pr_watcher_for_the_main_agent(self):
        """How, The watcher and Continuing a run."""
        where = "%s step 3.2" % SKILL
        text = flat_lines(self.section(SKILL, r"^3\.2\. Run The Execution Queue$"))
        problems = self.expect(text, [r"pr-watch wait <[^>]+>", r"run_in_background", r"\bcontinue"], where)
        problems += self.unit_with(text, where, r"resum|hand|pass", r"Execution Agent", r"event")
        problems += self.unit_with(text, where, r"again", r"\b3\b|nothing left")
        self.done(problems, "step 3.2 to run the PR Watcher in the background and resume the Execution Agent")

    def test_the_log_is_written_only_by_the_execution_agent(self):
        """How, The log: non-negotiable 5 and step 3.2's One writer gain pr-events.md; AGENT.md's list too."""
        skill = self.text_of(SKILL)
        five = [l for l in skill.splitlines() if re.match(r"^\d+\. \*\*One writer\.\*\*", l)]
        writer = [l for l in skill.splitlines() if l.startswith("* **One writer.**")]
        agent = [l for l in self.text_of(EXEC_CHEF).splitlines() if "only writer" in l]
        self.note("non-negotiable: %r\nstep 3.2: %r\nAGENT.md: %r" % (five, writer, agent))
        problems = []
        for name, lines in (("%s non-negotiable 5" % SKILL, five), ("%s step 3.2 One writer" % SKILL, writer),
                            ("%s, the files only it writes" % EXEC_CHEF, agent)):
            if not any("pr-events" in l for l in lines):
                problems.append("%s: expected `pr-events.md`, found %r" % (name, [l[:200] for l in lines]))
        self.done(problems, "pr-events.md among the files only the Execution Agent writes")

    def test_step_4_6_points_to_the_plan_pr_is_merged(self):
        body = self.section(SKILL, r"^4\. Wrap Up$")
        lines = [l for l in body.splitlines() if re.search(r"pr-events\.md", l)]
        line = next((l for l in lines if re.search(r"(?i)The Plan PR Is Merged", l)), " | ".join(lines))
        self.note("lines: %r" % lines)
        self.assertRegex(line, r"(?i)The Plan PR Is Merged",
                         "expected step 4's line that points to pr-events.md to name \"The Plan PR Is Merged\", "
                         "found %r" % line)

    def test_the_execution_agent_continues_a_run_when_its_brief_says_continue(self):
        where = EXEC_CHEF
        problems = self.unit_with(self.text_of(EXEC_CHEF), where, r"\bcontinue", r"\b2\b", r"3\.1", r"skip")
        self.done(problems, "AGENT.md to say that with `continue` in its brief it skips steps 2 and 3.1")

    def test_after_a_merge_sends_branches_with_a_pr_to_deleting_a_branch(self):
        where = "%s, After A Merge" % MERGE
        text = flat_lines(self.section(MERGE, r"^After A Merge$"))
        problems = self.expect(text, [r"pr-events\.md", r"Deleting A Branch", r"git[^`]*branch -d\b"], where, flags=0)
        problems += self.expect(text, [r"no PR|without a PR|no pull request|without (a |its own )?pull request|"
                                       r"no PR of its own|without (a |its own )?PR|no (pull request|PR) of its own"], where)
        self.done(problems, "After A Merge to send a branch with a PR to Deleting A Branch and keep `git branch -d`")

    def test_the_readme_lists_tools_pr_watch(self):
        readme = self.text_of("README.md")
        hits = [l for l in readme.splitlines() if "pr-watch" in l]
        self.note("README lines naming pr-watch: %r" % hits)
        self.assertTrue(hits, "expected README.md to list `tools/pr-watch` among the tools, found no line naming it")
