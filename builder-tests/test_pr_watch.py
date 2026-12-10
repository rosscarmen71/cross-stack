import base64
import hashlib
import json
import os
import subprocess
import sys
import textwrap

import pytest

TOOL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools", "pr-watch")
URL = "https://github.com/o/r/pull/%d"
MARKER = "<!-- cross-execute -->"

FAKE_GH = textwrap.dedent("""\
    #!/usr/bin/env python3
    import os, pathlib, re, sys
    d = pathlib.Path(os.environ["FAKE_GH"])
    a = sys.argv[1:]
    with open(d / "calls.log", "a") as f:
        f.write(" ".join(a) + "\\n")
    if a[:2] == ["auth", "status"]:
        sys.exit(1 if (d / "logged-out").exists() else 0)
    if a[:2] == ["pr", "list"]:
        n = sum(1 for line in open(d / "calls.log") if line.startswith("pr list"))
        later = d / ("prs-%d.json" % n)
        print((later if later.exists() else d / "prs.json").read_text())
        sys.exit(0)
    if a[:2] == ["pr", "view"]:
        p = d / ("view-%s.json" % a[2])
        print(p.read_text() if p.exists() else '{"reviews": [], "comments": [], "commits": []}')
        sys.exit(0)
    if a[0] == "api":
        p = d / ("lines-%s.json" % re.search(r"pulls/(\\d+)/comments", a[1]).group(1))
        print(p.read_text() if p.exists() else "[]")
        sys.exit(0)
    sys.exit(1)
""")


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), "-c", "user.email=a@b", "-c", "user.name=a", *args],
                          check=True, capture_output=True, text=True).stdout.strip()


class Project:
    def __init__(self, tmp_path):
        self.tmp = tmp_path
        self.origin = tmp_path / "origin.git"
        subprocess.run(["git", "init", "--bare", "-b", "main", str(self.origin)], check=True, capture_output=True)
        self.root = tmp_path / "work"
        subprocess.run(["git", "clone", str(self.origin), str(self.root)], check=True, capture_output=True)
        (self.root / "plan").mkdir()
        (self.root / "plan" / "plan-7.md").write_text("# Plan: Seven\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-m", "first")
        git(self.root, "push", "origin", "HEAD:main")
        git(self.root, "push", "origin", "HEAD:cross/plan-7")
        self.main = git(self.root, "rev-parse", "HEAD")
        self.gh = tmp_path / "gh"
        self.gh.mkdir()
        self.bin = tmp_path / "bin"
        self.bin.mkdir()
        (self.bin / "gh").write_text(FAKE_GH)
        (self.bin / "gh").chmod(0o755)
        self.prs = []
        self.write_prs()

    def pr(self, number, head, base="cross/plan-7", state="OPEN", sha=None, merged_by=None):
        pr = dict(number=number, title="t", url=URL % number, headRefName=head, baseRefName=base, state=state,
                  isDraft=False, headRefOid=sha or ("%040x" % number), mergedAt="2026-12-10T10:00:00Z"
                  if state == "MERGED" else None, mergedBy={"login": merged_by} if merged_by else None,
                  closedAt=None)
        self.prs.append(pr)
        self.write_prs()
        return pr

    def write_prs(self, name="prs.json"):
        (self.gh / name).write_text(json.dumps(self.prs))

    def view(self, number, reviews=(), comments=(), commits=()):
        (self.gh / ("view-%d.json" % number)).write_text(
            json.dumps(dict(reviews=list(reviews), comments=list(comments), commits=list(commits))))

    def lines(self, number, items):
        (self.gh / ("lines-%d.json" % number)).write_text(json.dumps(items))

    def log(self, plan, *lines):
        folder = self.root / "plan" / ("plan-%d" % plan)
        folder.mkdir(exist_ok=True)
        (folder / "pr-events.md").write_text("".join("- %s\n" % line for line in lines))

    def pushed_all(self, plan=7, *extra):
        self.log(plan, *(["pushed:%s" % p["headRefOid"] for p in self.prs] + list(extra)))

    def snapshot(self):
        files = {}
        for folder in (self.root, self.origin):
            for dirpath, _, names in os.walk(folder):
                for name in names:
                    path = os.path.join(dirpath, name)
                    with open(path, "rb") as f:
                        files[path] = hashlib.sha256(f.read()).hexdigest()
        refs = git(self.root, "for-each-ref"), git(self.origin, "for-each-ref")
        return files, refs

    def run(self, *args, path=None, cwd=None):
        env = dict(os.environ, FAKE_GH=str(self.gh), PATH=path or "%s:%s" % (self.bin, os.environ["PATH"]))
        before = self.snapshot()
        proc = subprocess.run([sys.executable, TOOL, *args], cwd=str(cwd or self.root), env=env,
                              capture_output=True, text=True, timeout=120)
        assert self.snapshot() == before, "pr-watch changed a file or a ref"
        return proc


@pytest.fixture
def p(tmp_path):
    return Project(tmp_path)


def test_nothing_happened_prints_nothing_and_exits_0(p):
    p.pr(41, "cross/plan-7-task-1")
    p.pushed_all()
    proc = p.run("check", "7")
    assert (proc.returncode, proc.stdout) == (0, "")


def test_a_merge_with_any_button_is_one_line(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="rosscarmen71")
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout == ("merged:41 · #41 cross/plan-7-task-1 → cross/plan-7 · merged · rosscarmen71 · %s\n"
                           % (URL % 41))


def test_a_handled_merge_is_not_reported_again(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="rosscarmen71")
    p.log(7, "merged:41 · 2026-12-10 · deleted its branch")
    assert p.run("check", "7").returncode == 0


def test_a_single_comment_prints_its_text_indented(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.view(42, comments=[dict(id="IC_1", author={"login": "rosscarmen71"}, body="make the color darker",
                              createdAt="2026-12-10T10:00:00Z", url=URL % 42 + "#issuecomment-1")])
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout == ("comment:IC_1 · #42 cross/plan-7-task-2 → cross/plan-7 · comment · rosscarmen71 · %s\n"
                           "    make the color darker\n" % (URL % 42 + "#issuecomment-1"))


def test_the_builds_own_reply_is_ignored(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.log(7, "pushed:%s" % p.prs[0]["headRefOid"], "comment:IC_1 · 2026-12-10 · fixed")
    p.view(42, comments=[dict(id="IC_1", author={"login": "u"}, body="make it darker"),
                         dict(id="IC_2", author={"login": "u"}, body="Done: darker now.\n" + MARKER)])
    assert p.run("check", "7").returncode == 0


def test_a_pending_review_is_invisible(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.view(42, reviews=[dict(id=500, author={"login": "u"}, body="", state="PENDING")])
    p.lines(42, [dict(id=9, user={"login": "u"}, body="hmm", pull_request_review_id=500, path="a.py", line=3)])
    assert p.run("check", "7").returncode == 0


def test_a_submitted_review_carries_its_line_comments_and_they_are_not_repeated(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.view(42, reviews=[dict(id=501, author={"login": "u"}, body="two things", state="CHANGES_REQUESTED")])
    p.lines(42, [dict(id=9, user={"login": "u"}, body="rename", pull_request_review_id=501, path="a.py", line=3),
                 dict(id=10, user={"login": "u"}, body="drop", pull_request_review_id=501, path="b.py", line=5)])
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout.splitlines()[0].startswith("review:501 · #42 cross/plan-7-task-2 → cross/plan-7 · review · u · ")
    assert "    two things" in proc.stdout and "a.py:3: rename" in proc.stdout and "b.py:5: drop" in proc.stdout
    assert "line:" not in proc.stdout


def test_a_review_id_from_github_matches_its_line_comments(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    node = "PRR_" + base64.urlsafe_b64encode(
        b"\x93\x00\xce" + (123456789).to_bytes(4, "big") + b"\xce" + (987654321).to_bytes(4, "big")).decode().rstrip("=")
    p.view(42, reviews=[dict(id=node, author={"login": "u"}, body="", state="COMMENTED")])
    p.lines(42, [dict(id=9, user={"login": "u"}, body="rename", pull_request_review_id=987654321, path="a.py", line=3)])
    proc = p.run("check", "7")
    assert proc.stdout.startswith("review:%s" % node) and "line:" not in proc.stdout


def test_a_line_comment_of_no_reported_review_is_its_own_event(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.lines(42, [dict(id=9, user={"login": "u"}, body="rename", pull_request_review_id=777, path="a.py", line=3,
                      html_url=URL % 42 + "#discussion_r9")])
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout.startswith("line:9 · #42 cross/plan-7-task-2 → cross/plan-7 · line comment · u · ")


def test_the_builds_own_reply_in_a_thread_makes_no_review_event(p):
    p.pr(42, "cross/plan-7-task-2")
    p.pushed_all()
    p.view(42, reviews=[dict(id=502, author={"login": "u"}, body="", state="COMMENTED")])
    p.lines(42, [dict(id=11, user={"login": "u"}, body="Changed it.\n" + MARKER, pull_request_review_id=502)])
    assert p.run("check", "7").returncode == 0


def test_main_moving_while_the_plan_pr_is_open(p):
    p.pr(44, "cross/plan-7", base="main")
    p.pushed_all(7, "base:%s" % p.main)
    assert p.run("check", "7").returncode == 0
    git(p.root, "commit", "--allow-empty", "-m", "elsewhere")
    git(p.root, "push", "origin", "HEAD:main")
    new = git(p.root, "rev-parse", "HEAD")
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout == "main:%s · #44 cross/plan-7 → main · main moved · · %s\n" % (new, URL % 44)


def test_someone_elses_commit(p):
    p.pr(42, "cross/plan-7-task-2", sha="c" * 40)
    p.view(42, commits=[dict(oid="c" * 40, authors=[{"login": "rosscarmen71"}])])
    proc = p.run("check", "7")
    assert proc.returncode == 1
    assert proc.stdout == ("push:42:%s · #42 cross/plan-7-task-2 → cross/plan-7 · someone else's commits · "
                           "rosscarmen71 · %s\n" % ("c" * 40, URL % 42))


def test_closed_then_reopened(p):
    pr = p.pr(42, "cross/plan-7-task-2", state="CLOSED")
    proc = p.run("check", "7")
    assert proc.stdout.startswith("closed:42 · ") and proc.returncode == 1
    pr["state"] = "OPEN"
    p.write_prs()
    p.log(7, "pushed:%s" % pr["headRefOid"], "closed:42 · 2026-12-10 · asked")
    proc = p.run("check", "7")
    assert proc.stdout.startswith("reopened:42:1 · ") and proc.returncode == 1


def test_not_logged_in(p):
    (p.gh / "logged-out").write_text("")
    proc = p.run("check", "7")
    assert (proc.returncode, proc.stdout) == (2, "cannot check GitHub: gh is not logged in\n")


def test_gh_missing(p):
    only_git = p.tmp / "only-git"
    only_git.mkdir()
    (only_git / "git").symlink_to(subprocess.run(["which", "git"], capture_output=True, text=True).stdout.strip())
    proc = p.run("check", "7", path=str(only_git))
    assert (proc.returncode, proc.stdout) == (2, "cannot check GitHub: gh is not installed\n")


def test_no_remote(p):
    git(p.root, "remote", "remove", "origin")
    proc = p.run("wait", "7")
    assert (proc.returncode, proc.stdout) == (2, "cannot check GitHub: the project has no GitHub remote\n")


def test_wait_with_everything_merged_and_handled(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    p.pr(44, "cross/plan-7", base="main", state="MERGED", merged_by="u")
    p.log(7, "merged:41 · d · x", "merged:44 · d · x")
    proc = p.run("wait", "7")
    assert (proc.returncode, proc.stdout) == (3, "nothing left to watch\n")


def test_wait_ends_on_events_with_0(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    proc = p.run("wait", "7")
    assert proc.returncode == 0 and proc.stdout.startswith("merged:41 · ")


def test_wait_checks_again_until_something_happens(p):
    pr = p.pr(41, "cross/plan-7-task-1")
    p.pushed_all()
    pr["state"], pr["mergedBy"] = "MERGED", {"login": "u"}
    p.write_prs("prs-2.json")
    proc = p.run("wait", "7", "--every", "15")
    assert proc.returncode == 0 and proc.stdout.startswith("merged:41 · ")


def test_wait_keeps_waiting_while_the_plan_has_no_pr_yet(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    p.write_prs("prs-2.json")
    p.prs.clear()
    p.write_prs()
    proc = p.run("wait", "7", "--every", "15")
    assert proc.returncode == 0 and proc.stdout.startswith("merged:41 · ")


def test_every_must_be_at_least_15(p):
    assert p.run("wait", "7", "--every", "5").returncode == 2


def test_only_the_plans_own_branches_count(p):
    p.pr(50, "cross/plan-7-pictures", state="MERGED", merged_by="u")
    p.pr(51, "cross/plan-70-task-1", state="MERGED", merged_by="u")
    p.pr(52, "my-idea", base="main", state="MERGED", merged_by="u")
    assert p.run("check", "7").returncode == 0


def test_all_checks_plans_with_a_branch_on_origin_or_a_log(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    p.pr(91, "cross/plan-9-task-1", state="MERGED", merged_by="u")
    p.pr(81, "cross/plan-8-task-1", state="MERGED", merged_by="u")
    p.log(9, "pushed:%s" % ("0" * 40))
    proc = p.run("check", "--all", cwd=p.root / "plan")
    assert proc.returncode == 1
    assert [line.split(" ")[0] for line in proc.stdout.splitlines()] == ["merged:41", "merged:91"]


def test_json_keys(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    proc = p.run("check", "7", "--json")
    events = json.loads(proc.stdout)
    assert proc.returncode == 1
    assert set(events[0]) == {"id", "kind", "pr", "head", "base", "by", "at", "url", "body"}
    assert (events[0]["id"], events[0]["pr"], events[0]["by"]) == ("merged:41", 41, "u")


def test_a_finished_plan_reads_no_pr_details(p):
    p.pr(41, "cross/plan-7-task-1", state="MERGED", merged_by="u")
    p.pr(44, "cross/plan-7", base="main", state="MERGED", merged_by="u")
    p.log(7, "merged:41 · d · x", "merged:44 · d · x")
    assert p.run("check", "7").returncode == 0
    assert not [c for c in (p.gh / "calls.log").read_text().splitlines() if c.startswith(("pr view", "api"))]
