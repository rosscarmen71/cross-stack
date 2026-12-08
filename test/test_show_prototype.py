"""show-prototype: list a project's saved prototypes and open one again (tools/show-prototype, docs/show-prototype.md).

Each Check saves prototypes with the real prototype.py (CROSS_PROTOTYPE_HOME in a scratch folder, a `sleep`
process standing in for the chat), runs the real command with no chat open, and asserts what a person sees: the
terminal output, and, in headless Chrome, the page the command prints. N2 is checked by a snapshot of the
project's files, index, branch, status and settings before and after every command.
"""
import fcntl
import http.server
import os
import re
import socket
import subprocess
import threading
import time

from test.helpers.base import ROOT
from test.helpers.cdp import Browser
from test.test_prototype import PrototypeCheck

SHOW = os.path.join(ROOT, "tools", "show-prototype")
GUIDE = os.path.join(ROOT, "docs", "show-prototype.md")
NO_GITHUB = "Couldn't check GitHub, so this shows only what is on this computer."
NOW = 1700000000
HINT = "Open one with: show-prototype <name>"
PICK = '<!doctype html><title>Board</title><link rel=stylesheet href="css/b.css"><p id=t>bravo</p>\n<script src="js/b.js"></script>\n'
SCRIPT = "var t=document.getElementById('t');t.textContent+=' '+getComputedStyle(t).color+' ran';\n"


class ShowCheck(PrototypeCheck):
    GROUP = "task-4"

    def setUp(self):
        super().setUp()
        self.tmp = os.path.join(self.top, "tmp")
        self.opened = os.path.join(self.top, "opened")
        os.makedirs(self.tmp)
        self.write(self.top + "/browser", "#!/bin/sh\necho \"$1\" >> '%s'\n" % self.opened, 0o755)
        self.env.update(TMPDIR=self.tmp, BROWSER=self.top + "/browser")
        self.assertFalse([key for key in self.env if key.startswith("CLAUDE")], "no chat is open")

    def show(self, *args, cwd, project=None, ok=True, env=None, timeout=60):
        """Run the real command. With `project`, its files, index, branch and status must come out the same."""
        before = self.snapshot(project) if project else None
        started = time.time()
        done = subprocess.run([SHOW, *args], cwd=cwd, env=dict(self.env, **(env or {})), stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=timeout)
        self.last_seconds = time.time() - started
        self.note("$ show-prototype %s\nexit %s\n%s%s" % (" ".join(args), done.returncode, done.stdout, done.stderr))
        self.assertEqual(done.returncode == 0, ok, done.stdout + done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        if project:
            self.assertEqual(self.snapshot(project), before, "the project changed")
        return done.stdout + done.stderr

    def make(self, project, name, question="How should the calendar look?", verdict=("--pick", "B"), board="Board", why="I see it all", **decision):
        folder = self.run_program("start", "--name", name, "--question", question, cwd=project).splitlines()[0]
        self.write(folder + "/versions/a/index.html", "<p>alpha</p>\n")
        self.write(folder + "/versions/b/index.html", PICK)
        self.write(folder + "/versions/b/css/b.css", "#t{color:rgb(1,2,3)}\n")
        self.write(folder + "/versions/b/js/b.js", SCRIPT)
        self.decide(folder, question=question, why=why, versions=[
            {"letter": "A", "name": "List", "outcome": "Too long"}, {"letter": "B", "name": board, "outcome": ""}], **decision)
        self.run_program("save", folder, *verdict)

    def commit_files(self, project, branch, files, stamp=None):
        """Put a branch at a new one-commit tree made with plumbing, without touching the project's index."""
        index = os.path.join(self.top, "index-" + branch.replace("/", "-"))
        env = dict(self.env, GIT_INDEX_FILE=index)
        if stamp:
            env.update(GIT_COMMITTER_DATE="%d +0000" % stamp, GIT_AUTHOR_DATE="%d +0000" % stamp)

        def plumbing(*args, data=None):
            done = subprocess.run(["git", "-C", project, *args], env=env, input=data, capture_output=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            return done.stdout.decode().strip()

        if os.path.exists(index):
            os.remove(index)
        for path, content in files.items():
            mode, content = content if isinstance(content, tuple) else ("100644", content)
            blob = plumbing("hash-object", "-w", "--stdin", data=content)
            plumbing("update-index", "--add", "--cacheinfo", "%s,%s,%s" % (mode, blob, path))
        commit = plumbing("commit-tree", "-m", "crafted", plumbing("write-tree"))
        plumbing("update-ref", "refs/heads/" + branch, commit)

    def redate(self, project, name, date, stamp):
        files = self.saved(project, "prototype/" + name)
        note = files["prototypes/%s/note.md" % name].decode()
        files["prototypes/%s/note.md" % name] = re.sub(r"\*\*Date:\*\* \S+", "**Date:** " + date, note).encode()
        self.commit_files(project, "prototype/" + name, files, stamp)

    def three(self, project):
        for name, question, verdict, board, date, stamp in (
                ("todo-list-dragging", "Can I reorder a to-do list by dragging?", ("--pick", "B"), "Drag to reorder", "2026-12-05", NOW + 3000),
                ("todo-list-look", "How should a to-do list look?", ("--pick", "B"), "List", "2026-12-03", NOW + 2000),
                ("todo-list-saving", "Should a to-do list save by itself or with a Save button?", ("--rejected",), "Auto-save", "2026-12-01", NOW + 1000)):
            self.make(project, name, question, verdict, board)
            self.redate(project, name, date, stamp)

    def address(self, out):
        url = out.strip().splitlines()[-1]
        self.assertTrue(url.startswith("file://") and url.endswith("/index.html"), out)
        return url

    def page_of(self, out):
        return self.address(out)[len("file://"):]

    def pick_text(self, browser):
        """The text of every text node inside the page's frames, which a file:// page cannot read by script."""
        found = []

        def walk(node):
            if node.get("nodeType") == 3:
                found.append(node["nodeValue"])
            for child in node.get("children", []) + ([node["contentDocument"]] if "contentDocument" in node else []):
                walk(child)

        walk(browser.call("DOM.getDocument", depth=-1, pierce=True)["root"])
        return " ".join(found)

    def opened_urls(self):
        if not os.path.exists(self.opened):
            return []
        with open(self.opened) as handle:
            return handle.read().split()

    def copies(self):
        return sorted(name for name in os.listdir(self.tmp) if name.startswith("show-prototype-"))


class Listing(ShowCheck):
    def test_each_prototype_takes_two_lines_newest_first(self):
        project = self.project()
        self.three(project)
        out = self.show(cwd=project, project=project)
        self.assertEqual(out, "\n".join([
            "todo-list-dragging  2026-12-05  Drag to reorder", "    Can I reorder a to-do list by dragging?",
            "todo-list-look      2026-12-03  List", "    How should a to-do list look?",
            "todo-list-saving    2026-12-01  none picked", "    Should a to-do list save by itself or with a Save button?",
            "", HINT, ""]))
        self.assertEqual(self.opened_urls(), [], "listing opens nothing")

    def test_several_saved_on_the_same_day_come_newest_first(self):
        project = self.project()
        for name, stamp in (("second", 2000), ("first", 1000), ("third", 3000), ("tied-b", 500), ("tied-a", 500)):
            self.make(project, name)
            self.redate(project, name, "2026-12-05", NOW + stamp)
        self.make(project, "yesterday")
        self.redate(project, "yesterday", "2026-12-04", NOW + 9000)
        names = [row.split()[0] for row in self.show(cwd=project, project=project).splitlines() if row and row[0] != " "][:-1]
        self.assertEqual(names, ["third", "second", "first", "tied-a", "tied-b", "yesterday"])

    def test_none_saved_yet_says_so(self):
        project = self.project()
        out = self.show(cwd=project, project=project)
        self.assertIn("No saved prototypes in this project yet.", out)
        self.assertNotIn(HINT, out)
        self.assertNotIn("GitHub", out)

    def test_branches_that_are_not_prototypes_are_skipped_quietly(self):
        project = self.project()
        self.make(project, "calendar")
        mapped = {"prototypes/old-map/notes.txt": b"made by /cross-map long ago\n"}
        self.commit_files(project, "prototype/old-map", mapped)
        self.commit_files(project, "prototype/garbage", {"prototypes/garbage/note.md": b"not a note at all\n"})
        self.commit_files(project, "prototype/other-place", {"prototypes/elsewhere/note.md": self.saved(project)["prototypes/calendar/note.md"]})
        self.commit_files(project, "prototype/no-note", {"prototypes/no-note/pick/index.html": b"<p>x"})
        self.commit_files(project, "prototype/Bad_Name", {"prototypes/Bad_Name/note.md": b"# x\n"})
        out = self.show(cwd=project, project=project)
        self.assertEqual([row for row in out.splitlines() if row and row[0] != " "], [
            "calendar  %s  Board" % time.strftime("%Y-%m-%d"), HINT])
        for name in ("old-map", "garbage", "other-place", "no-note"):
            self.show(name, cwd=project, project=project, ok=False)
        only_junk = self.project(name="junk")
        self.commit_files(only_junk, "prototype/old-map", mapped)
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=only_junk, project=only_junk))

    def test_text_from_a_branch_cannot_write_to_the_terminal_or_the_disk(self):
        project = self.project()
        self.make(project, "calendar", question="How should it look?")
        files = self.saved(project, "prototype/calendar")
        note = files["prototypes/calendar/note.md"].replace(b"How should it look?", b"Look \x1b]0;hacked\x07\x1b[31mred\x1b[0m")
        files["prototypes/calendar/note.md"] = note
        files["prototypes/calendar/pick/link"] = ("120000", b"/etc/passwd")
        files["prototypes/other/pick/index.html"] = b"another prototype's file\n"
        self.commit_files(project, "prototype/calendar", files)
        out = self.show(cwd=project, project=project)
        self.assertNotIn("\x1b", out)
        self.assertIn("Look ", out)
        out = self.show("calendar", "--no-open", cwd=project, project=project)
        self.assertNotIn("\x1b", out)
        files_dir = os.path.dirname(self.page_of(out)) + "/files"
        self.assertEqual(sorted(os.listdir(files_dir)), ["note.md", "pick"])
        self.assertEqual(sorted(os.listdir(files_dir + "/pick")), ["css", "index.html", "js"])
        self.assertFalse(os.path.lexists(files_dir + "/pick/link"))


class Opening(ShowCheck):
    def test_the_pick_still_works_and_its_note_is_readable(self):
        project = self.project()
        typed = "It is **bold** and `fast`, see [1]"
        self.make(project, "calendar", why=typed)
        out = self.show("calendar", cwd=project, project=project)
        self.assertEqual(out.splitlines()[:2], ["How should the calendar look?", "Opened Board and its note in your browser."])
        url = self.address(out)
        self.assertEqual(self.opened_urls(), [url], "the browser was asked to open the printed address")
        with Browser() as b:
            b.goto(url, settle=1.5)
            self.assertEqual(b.eval("document.querySelector('#tabs button[aria-pressed=true]').textContent"), "Board")
            shown = self.pick_text(b)
            self.assertIn("bravo rgb(1, 2, 3) ran", shown, "the pick's relative script and stylesheet worked")
            self.assertNotIn("alpha", shown)
            self.assertEqual(b.eval("document.getElementById('note').hidden"), True)
            b.screenshot(os.path.join(self.evidence_dir, "opened-pick.png"))
            b.eval("document.querySelector('#tabs button[data-t=note]').click()")
            self.assertEqual(b.eval("document.getElementById('pick').hidden"), True)
            self.assertEqual(b.eval("document.querySelector('#note h3').textContent"), "How should the calendar look?")
            headings = b.eval("[].map.call(document.querySelectorAll('#note h4'),function(h){return h.textContent})")
            self.assertEqual(headings, ["Decision", "Why it won over A", "What was tried", "Real", "Fake, never reuse", "Open it again"])
            note = b.eval("document.getElementById('note').innerText")
            self.assertIn("B (Board)", note)
            self.assertIn(typed, note, "the user's own words are shown as typed")
            self.assertEqual(b.eval("document.querySelector('#note b').textContent"), "Date:")
            self.assertEqual(b.eval("document.querySelectorAll('#note b, #note em').length"), 1)
            for raw in ("**Date:**", "## ", "# How", "\n- ", "\\"):
                self.assertNotIn(raw, note, "raw Markdown shown")
            self.assertEqual(b.eval("document.querySelectorAll('#note ul li').length"), 2)
            self.assertIn("show-prototype calendar", b.eval("document.querySelector('#note pre').textContent"))
            b.screenshot(os.path.join(self.evidence_dir, "opened-note.png"))
            b.eval("document.querySelector('#tabs button[data-t=pick]').click()")
            self.assertEqual(b.eval("document.getElementById('pick').hidden"), False)

    def test_pick_that_was_not_kept_opens_only_the_note(self):
        project = self.project()
        self.make(project, "no-code", verdict=("--pick", "B", "--no-code"))
        self.make(project, "rejected", verdict=("--rejected",), why="All too busy")
        both = {}
        for name in ("no-code", "rejected"):
            out = self.show(name, cwd=project, project=project)
            both[name] = out
            self.assertIn("so there is only a note.", out)
            self.assertIn("Opened it in your browser.", out)
            with Browser() as b:
                b.goto(self.address(out), settle=0.8)
                self.assertEqual(b.eval("document.getElementById('pick')"), None)
                self.assertEqual(b.eval("document.getElementById('tabs')"), None)
                self.assertEqual(b.eval("document.getElementById('note').hidden"), False)
                self.assertIn("How should the calendar look?", b.eval("document.getElementById('note').innerText"))
        self.assertIn("None was picked", both["rejected"])
        self.assertIn("Only the note was kept", both["no-code"])
        self.assertEqual(self.opened_urls(), [self.address(both["no-code"]), self.address(both["rejected"])])
        listed = self.show(cwd=project, project=project)
        self.assertRegex(listed, r"no-code +\S+ +Board \(only a note\)")
        self.assertRegex(listed, r"rejected +\S+ +none picked")

    def test_it_only_lists_and_opens_and_never_edits_or_deletes_a_prototype(self):
        project = self.project()
        self.make(project, "calendar")
        self.make(project, "other", verdict=("--rejected",))
        heads = lambda where: self.git(where, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads")
        trees = lambda where: {ref: self.saved(where, ref) for ref in self.prototypes(where)}
        before = (heads(project), heads(self.remote), trees(project), trees(self.remote))
        commits = self.git(project, "log", "--all", "--oneline")
        self.show(cwd=project, project=project)
        self.show("calendar", cwd=project, project=project)
        self.show("other", "--no-open", cwd=project, project=project)
        self.show("nope", cwd=project, project=project, ok=False)
        self.assertEqual((heads(project), heads(self.remote), trees(project), trees(self.remote)), before)
        self.assertEqual(self.git(project, "log", "--all", "--oneline"), commits, "no commit was made")

    def test_unknown_name_says_so_and_opens_nothing(self):
        project = self.project()
        self.make(project, "calendar")
        out = self.show("calendar2", cwd=project, project=project, ok=False)
        self.assertEqual(out, 'show-prototype: no prototype "calendar2" in this project. Run show-prototype to list them.\n')
        for odd in ("../calendar", "prototype/calendar", "Calendar", ""):
            self.assertIn("no prototype", self.show(odd, cwd=project, project=project, ok=False))
        self.assertEqual(self.opened_urls(), [])
        self.assertEqual(self.copies(), [])

    def test_no_open_prints_the_address_and_opens_nothing(self):
        project = self.project()
        self.make(project, "calendar")
        out = self.show("calendar", "--no-open", cwd=project, project=project)
        self.assertEqual(self.opened_urls(), [])
        self.assertTrue(os.path.isfile(self.page_of(out)), "the page is there after the command has ended")
        self.assertNotIn("Opened", out)
        self.assertNotIn("No browser", out)
        with Browser() as b:
            b.goto(self.address(out), settle=1.0)
            self.assertIn("bravo rgb(1, 2, 3) ran", self.pick_text(b))

    def test_note_text_is_escaped_in_the_page(self):
        project = self.project()
        hostile = "<script>window.__ran=1</script><img src=x onerror=\"window.__ran=2\"> & `code` *x*"
        self.make(project, "calendar", question=hostile, why=hostile, real="<b>real</b>")
        out = self.show("calendar", cwd=project, project=project)
        with Browser() as b:
            b.goto(self.address(out), settle=1.0)
            b.eval("document.querySelector('#tabs button[data-t=note]').click()")
            self.assertEqual(b.eval("window.__ran"), None)
            self.assertEqual(b.eval("document.querySelectorAll('#note script, #note img').length"), 0)
            self.assertEqual(b.eval("document.querySelectorAll('#note b').length"), 1, "only the Date label is bold")
            self.assertEqual(b.eval("document.querySelector('#note h3').textContent"), hostile)
            self.assertEqual(b.eval("document.title"), hostile)
            self.assertIn("<b>real</b>", b.eval("document.getElementById('note').innerText"))
            self.assertEqual(b.eval("document.querySelectorAll('#note code').length"), 0)


    def test_a_note_written_by_hand_with_raw_html_cannot_run_anything(self):
        project = self.project()
        self.make(project, "calendar")
        files = self.saved(project, "prototype/calendar")
        note = files["prototypes/calendar/note.md"].decode()
        raw = "<script>window.__ran=1</script><img src=x onerror=window.__ran=2>"
        note = note.replace("How should the calendar look?", "Q " + raw).replace("The layout.", raw).replace("    show-prototype calendar", "    " + raw)
        files["prototypes/calendar/note.md"] = note.encode()
        self.commit_files(project, "prototype/calendar", files)
        out = self.show("calendar", cwd=project, project=project)
        with Browser() as b:
            b.goto(self.address(out), settle=1.0)
            b.eval("document.querySelector('#tabs button[data-t=note]').click()")
            self.assertEqual(b.eval("window.__ran"), None)
            self.assertEqual(b.eval("document.querySelectorAll('#note script, #note img').length"), 0)
            self.assertEqual(b.eval("document.querySelector('#note h3').textContent"), "Q " + raw)
            self.assertEqual(b.eval("document.querySelector('#note pre').textContent"), raw)
            self.assertEqual(b.eval("document.title"), "Q " + raw)


class Places(ShowCheck):
    def test_from_a_subfolder_and_a_linked_worktree(self):
        project = self.project()
        self.make(project, "calendar")
        deep = os.path.join(project, "src", "deep", "er")
        os.makedirs(deep)
        self.assertIn("calendar", self.show(cwd=deep, project=project))
        self.assertIn("Opened Board", self.show("calendar", cwd=deep, project=project))
        wt = os.path.join(self.top, "linked")
        self.git(project, "worktree", "add", "-q", wt, "-b", "side", "main")
        self.write(wt + "/src/x.txt", "x")
        for where in (wt, wt + "/src"):
            before = self.snapshot(project)
            self.assertIn("calendar", self.show(cwd=where, project=wt))
            self.assertIn("Opened Board", self.show("calendar", cwd=where, project=wt))
            self.assertEqual(self.snapshot(project), before)

    def test_outside_a_git_project(self):
        plain = os.path.join(self.top, "plain")
        self.write(plain + "/calendar/note.md", "# x\n")
        before = sorted(os.listdir(plain))
        for args in ((), ("calendar",)):
            out = self.show(*args, cwd=plain, ok=False)
            self.assertIn("not in a git project", out)
            self.assertIn("without git, the prototypes are where you put them", out.lower())
            self.assertIn("pick/index.html", out)
        self.assertEqual(sorted(os.listdir(plain)), before)
        self.assertEqual(self.copies(), [])

    def test_project_with_no_commits_and_none_saved(self):
        empty = os.path.join(self.top, "empty")
        self.git(self.top, "init", "-q", empty)
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=empty, project=None))

    def test_project_without_a_github_address_says_nothing_about_github(self):
        project = self.project(remote=False)
        self.make(project, "calendar")
        out = self.show(cwd=project, project=project)
        self.assertIn("calendar", out)
        self.assertNotIn("GitHub", out)
        self.assertNotIn("GitHub", self.show("nope", cwd=project, project=project, ok=False))


class OnGitHub(ShowCheck):
    def another_computer(self, name="from-laptop"):
        """A second clone of the same remote that saves a prototype and pushes it."""
        clone = os.path.join(self.top, "laptop")
        self.git(self.top, "clone", "-q", self.remote, clone)
        self.git(clone, "checkout", "-q", "-b", "wip")
        self.make(clone, name, "Does the laptop one work?", board="Laptop pick")
        self.assertIn("prototype/" + name, self.git(self.remote, "for-each-ref", "--format=%(refname)"))
        return clone

    def test_a_prototype_that_is_only_on_github_is_listed_and_opened(self):
        project = self.project()
        self.make(project, "calendar")
        self.another_computer()
        self.assertEqual(self.prototypes(project), ["prototype/calendar"])
        out = self.show(cwd=project, project=project)
        self.assertRegex(out, r"from-laptop +\S+ +Laptop pick\n    Does the laptop one work\?")
        self.assertRegex(out, r"calendar +\S+ +Board")
        self.assertEqual(self.prototypes(project), ["prototype/calendar"], "no local branch is made")
        out = self.show("from-laptop", cwd=project, project=project)
        self.assertIn("Opened Laptop pick and its note", out)
        with Browser() as b:
            b.goto(self.address(out), settle=1.0)
            self.assertIn("bravo rgb(1, 2, 3) ran", self.pick_text(b))

    def test_opening_by_name_fetches_when_the_branch_is_not_here_yet(self):
        project = self.project()
        self.another_computer()
        self.assertEqual(self.git(project, "for-each-ref", "refs/remotes/origin/prototype"), "")
        self.assertIn("Opened Laptop pick", self.show("from-laptop", cwd=project, project=project))

    def test_only_prototype_branches_are_fetched_and_nothing_else_is_written(self):
        project = self.project()
        self.another_computer()
        self.git(self.remote, "tag", "v1", "main")
        self.git(self.remote, "branch", "other", "main")
        self.git(self.remote, "branch", "prototype-lookalike", "main")
        git_dir = os.path.join(project, ".git")
        self.assertFalse(os.path.exists(git_dir + "/FETCH_HEAD"))
        self.show(cwd=project, project=project)
        self.assertEqual(self.git(project, "for-each-ref", "--format=%(refname)", "refs/remotes", "refs/tags").splitlines(),
                         ["refs/remotes/origin/main", "refs/remotes/origin/prototype/from-laptop"])
        self.assertFalse(os.path.exists(git_dir + "/FETCH_HEAD"), "FETCH_HEAD is left alone")
        self.show("from-laptop", cwd=project, project=project)
        self.assertFalse(os.path.exists(git_dir + "/FETCH_HEAD"))

    def test_the_same_name_here_and_on_github_is_one_entry(self):
        project = self.project()
        self.make(project, "calendar")
        self.show(cwd=project, project=project)
        self.assertEqual(self.git(project, "rev-parse", "prototype/calendar"), self.git(project, "rev-parse", "origin/prototype/calendar"))
        rows = [row for row in self.show(cwd=project, project=project).splitlines() if row.startswith("calendar")]
        self.assertEqual(len(rows), 1)
        self.git(project, "update-ref", "-d", "refs/heads/prototype/calendar")
        self.assertEqual(len([row for row in self.show(cwd=project, project=project).splitlines() if row.startswith("calendar")]), 1)

    def test_with_no_internet_it_lists_this_computer_and_says_it_could_not_check(self):
        project = self.project()
        self.make(project, "calendar")
        with socket.socket() as closed:
            closed.bind(("127.0.0.1", 0))
            port = closed.getsockname()[1]
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % port)
        out = self.show(cwd=project, project=project)
        self.assertRegex(out, r"calendar +\S+ +Board")
        self.assertIn(HINT, out)
        self.assertIn(NO_GITHUB, out.splitlines())
        gone = self.show("nope", cwd=project, project=project, ok=False)
        self.assertEqual(gone.splitlines()[0], 'show-prototype: no prototype "nope" in this project. Run show-prototype to list them.')
        self.assertIn(NO_GITHUB, gone)
        none = self.project(name="none-saved")
        self.git(none, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % port)
        out = self.show(cwd=none, project=none)
        self.assertIn("No saved prototypes in this project yet.", out)
        self.assertIn(NO_GITHUB, out)

    def test_opening_what_is_already_here_does_not_wait_for_the_network(self):
        silent = socket.socket()
        silent.bind(("127.0.0.1", 0))
        silent.listen(5)
        self.addCleanup(silent.close)
        project = self.project()
        self.make(project, "calendar")
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % silent.getsockname()[1])
        silent.settimeout(0.5)
        self.assertIn("Opened Board", self.show("calendar", cwd=project, project=project))
        self.assertLess(self.last_seconds, 5)
        with self.assertRaises(socket.timeout):
            silent.accept()

    def test_a_slow_or_password_protected_remote_stops_quickly_and_never_asks(self):
        class Locked(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(401)
                self.send_header("WWW-Authenticate", 'Basic realm="x"')
                self.end_headers()

            def log_message(self, *_):
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Locked)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        project = self.project()
        self.make(project, "calendar")
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % server.server_port)
        asked = self.top + "/asked"
        self.write(self.top + "/ask", "#!/bin/sh\ntouch '%s'\necho x\n" % asked, 0o755)
        ask = {"GIT_ASKPASS": self.top + "/ask", "SSH_ASKPASS": self.top + "/ask"}
        out = self.show(cwd=project, project=project, env=ask)
        self.assertIn(NO_GITHUB, out)
        self.assertFalse(os.path.exists(asked), "no password prompt")
        self.assertLess(self.last_seconds, 15)

        silent = socket.socket()
        silent.bind(("127.0.0.1", 0))
        silent.listen(5)
        self.addCleanup(silent.close)
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % silent.getsockname()[1])
        self.assertIn(NO_GITHUB, self.show(cwd=project, project=project))
        self.assertLess(self.last_seconds, 20, "a remote that never answers is given up on")


class Copies(ShowCheck):
    def test_the_copy_is_outside_the_project_and_not_in_the_prototype_program_cache(self):
        project = self.project()
        self.make(project, "calendar")
        stored = sorted(os.listdir(self.store))
        out = self.show("calendar", cwd=project, project=project)
        page = self.page_of(out)
        self.assertTrue(page.startswith(self.tmp + os.sep), page)
        self.assertFalse(page.startswith(project + os.sep))
        self.assertEqual(sorted(os.listdir(self.store)), stored, "the program's own folder is not used")
        self.assertFalse(os.path.exists(os.path.join(self.home, ".cache", "cross-prototype")))
        self.assertEqual(oct(os.stat(os.path.dirname(page)).st_mode & 0o777), "0o700")

    def test_old_copies_are_deleted_the_next_time_and_only_ones_it_made(self):
        project = self.project()
        self.make(project, "calendar")
        self.show("calendar", "--no-open", cwd=project, project=project)
        first = self.copies()
        self.assertEqual(len(first), 1)
        os.makedirs(self.tmp + "/show-prototype-mine/files")
        os.makedirs(self.tmp + "/other-folder")
        self.write(self.tmp + "/show-prototype-file", "a file")
        os.symlink(project, self.tmp + "/show-prototype-link")
        self.show(cwd=project, project=project)
        self.assertEqual(self.copies(), ["show-prototype-file", "show-prototype-link", "show-prototype-mine"],
                         "the earlier copy is deleted, and nothing this tool did not make")
        self.show("calendar", "--no-open", cwd=project, project=project)
        second = [name for name in self.copies() if name not in ("show-prototype-mine", "show-prototype-file", "show-prototype-link")]
        self.assertEqual(len(second), 1)
        self.assertNotIn(second[0], first)
        self.assertTrue(os.path.isdir(self.tmp + "/other-folder"))
        self.assertTrue(os.path.isdir(self.tmp + "/show-prototype-mine/files"))

    def test_a_copy_that_another_run_is_still_making_is_not_deleted(self):
        project = self.project()
        self.make(project, "calendar")
        self.show("calendar", "--no-open", cwd=project, project=project)
        busy = os.path.join(self.tmp, self.copies()[0])
        with open(busy + "/.lock") as holding:
            fcntl.flock(holding, fcntl.LOCK_EX)
            self.show(cwd=project, project=project)
            self.show("calendar", "--no-open", cwd=project, project=project)
            self.assertTrue(os.path.isfile(busy + "/index.html"), "kept while locked")
            self.assertEqual(len(self.copies()), 2)
        self.show(cwd=project, project=project)
        self.assertEqual(self.copies(), [], "deleted once nobody is making it")


class Guide(ShowCheck):
    def test_someone_with_only_the_guide_can_set_up_list_and_open(self):
        with open(GUIDE, encoding="utf-8") as handle:
            guide = handle.read()
        setup = re.findall(r"```sh\n(.*?)```", guide, re.S)[0].strip()
        project = self.project()
        self.make(project, "calendar")
        shell = {key: value for key, value in self.env.items() if key != "TERM_PROGRAM"}
        shell["ZDOTDIR"] = self.home
        done = subprocess.run(["zsh", "-c", setup], cwd=ROOT, env=shell, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        with open(self.home + "/.zshrc") as handle:
            alias = handle.read()
        self.assertRegex(alias, r"^alias show-prototype='.*/tools/show-prototype'\n$")
        self.assertEqual(os.path.realpath(alias.split("'")[1]), os.path.realpath(SHOW))

        def terminal(command, cwd):
            done = subprocess.run(["zsh", "-ic", command], cwd=cwd, env=shell, capture_output=True, text=True, timeout=60)
            self.note("$ %s\n%s%s" % (command, done.stdout, done.stderr))
            self.assertEqual(done.returncode, 0, done.stderr)
            return done.stdout

        for step in ("show-prototype", "show-prototype todo-list-look"):
            self.assertIn("$ " + step, guide)
        before = self.snapshot(project)
        listed = terminal("show-prototype", project)
        name = listed.split()[0]
        self.assertEqual(name, "calendar")
        self.assertIn(HINT, listed)
        self.assertIn("Opened Board and its note in your browser.", terminal("show-prototype " + name, project))
        self.assertEqual(len(self.opened_urls()), 1)
        self.assertEqual(self.snapshot(project), before)

    def test_what_the_guide_says_goes_wrong_is_what_the_command_says(self):
        with open(GUIDE, encoding="utf-8") as handle:
            guide = handle.read()
        project = self.project()
        plain = os.path.join(self.top, "plain")
        os.makedirs(plain)
        with socket.socket() as closed:
            closed.bind(("127.0.0.1", 0))
            port = closed.getsockname()[1]
        said = self.show(cwd=plain, ok=False) + self.show("calendar", cwd=project, project=project, ok=False)
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % port)
        said += self.show(cwd=project, project=project)
        quoted = re.findall(r"^\| `([^`]+)` \|", guide, re.M)
        self.assertGreaterEqual(len(quoted), 5)
        for message in quoted:
            if not message.startswith("command not found"):
                self.assertIn(message.replace("...", ""), said, "the guide quotes what the command does not say")
        self.assertIn("command not found: show-prototype", quoted)
