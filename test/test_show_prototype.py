"""show-prototype: list a project's saved prototypes and open one again (tools/show-prototype, docs/show-prototype.md).

Each test saves prototypes with the real prototype.py (CROSS_PROTOTYPE_HOME in a scratch folder, a `sleep`
process standing in for the chat) into the project's prototype/<name>/ folder, crafts old prototype/<name>
branches as they were saved before plan 53, runs the real command with no chat open, and asserts what a person
sees: the terminal output, and, in headless Chrome, the page the command prints. That the project never changes
is checked by a snapshot of its files, prototype/ folder, index, branch, status and settings before and after
every command.
"""
import fcntl
import http.server
import os
import re
import socket
import subprocess
import tempfile
import threading
import time

from test.helpers.base import ROOT
from test.helpers.cdp import Browser
from test.test_prototype import PrototypeCheck, tree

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

    def state(self, project):
        """All of a project that show-prototype must never change, prototype/ included. Without git, every file.
        The remote-tracking copies of origin's prototype/* branches are left out: listing fetches them."""
        if not os.path.exists(os.path.join(project, ".git")):
            return tree(project)
        found = dict(self.snapshot(project), prototype=tree(os.path.join(project, "prototype")))
        found["refs"] = [row for row in found["refs"].splitlines() if "\trefs/remotes/origin/prototype/" not in row]
        return found

    def show(self, *args, cwd, project=None, ok=True, env=None, timeout=60):
        """Run the real command. With `project`, it must come out the same, prototype/ folder included."""
        before = self.state(project) if project else None
        started = time.time()
        done = subprocess.run([SHOW, *args], cwd=cwd, env=dict(self.env, **(env or {})), stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=timeout)
        self.last_seconds = time.time() - started
        self.note("$ show-prototype %s\nexit %s\n%s%s" % (" ".join(args), done.returncode, done.stdout, done.stderr))
        self.assertEqual(done.returncode == 0, ok, done.stdout + done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        if project:
            self.assertEqual(self.state(project), before, "the project changed")
        return done.stdout + done.stderr

    def make(self, project, name, question="How should the calendar look?", verdict=("--pick", "B"), board="Board", why="I see it all", **decision):
        """Save a prototype into project/prototype/<name>/ with the real prototype.py."""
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

    def old(self, project, name, question="How should the calendar look?", verdict=("--pick", "B"), board="Board",
            date=None, stamp=None):
        """An old prototype/<name> branch, as prototypes were saved before plan 53: prototypes/<name>/note.md and
        prototypes/<name>/pick/..., made from a real save in a scratch folder."""
        scratch = tempfile.mkdtemp(dir=self.top, prefix="old-")
        self.make(scratch, name, question, verdict, board)
        files = {}
        for path, content in self.kept(scratch, name).items():
            files["prototypes/%s/%s" % (name, path)] = content
        if date:
            note = files["prototypes/%s/note.md" % name].decode()
            files["prototypes/%s/note.md" % name] = re.sub(r"\*\*Date:\*\* \S+", "**Date:** " + date, note).encode()
        self.commit_files(project, "prototype/" + name, files, stamp)

    def redate(self, project, name, date, stamp):
        """Give a folder prototype another day in its note, and another time to its note file."""
        path = os.path.join(project, "prototype", name, "note.md")
        with open(path, encoding="utf-8") as handle:
            note = handle.read()
        self.write(path, re.sub(r"\*\*Date:\*\* \S+", "**Date:** " + date, note))
        os.utime(path, (stamp, stamp))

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

    def names(self, out):
        """The first word of each listed prototype's first line, with "old" for an old branch one."""
        return [row.split()[0] + (" old" if row.endswith("(old branch)") else "")
                for row in out.splitlines() if row and row[0] != " " and not row.startswith("Open ")]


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
        self.assertEqual(self.names(self.show(cwd=project, project=project)),
                         ["third", "second", "first", "tied-a", "tied-b", "yesterday"])

    def test_none_saved_yet_says_so(self):
        project = self.project()
        out = self.show(cwd=project, project=project)
        self.assertIn("No saved prototypes in this project yet.", out)
        self.assertNotIn(HINT, out)
        self.assertNotIn("GitHub", out)

    def test_folder_ones_and_old_branches_are_listed_together_newest_first(self):
        project = self.project()
        self.make(project, "calendar")
        self.make(project, "calendar", verdict=("--pick", "B", "--no-code"))
        self.assertEqual(self.saved_names(project), ["calendar", "calendar-2"])
        self.redate(project, "calendar", "2026-12-11", NOW + 2000)
        self.redate(project, "calendar-2", "2026-12-12", NOW + 3000)
        self.old(project, "todo", "How should a to-do list look?", board="List", date="2026-12-08", stamp=NOW + 1000)
        out = self.show(cwd=project, project=project)
        self.assertEqual(out, "\n".join([
            "calendar-2  2026-12-12  Board (only a note)", "    How should the calendar look?",
            "calendar    2026-12-11  Board", "    How should the calendar look?",
            "todo        2026-12-08  List  (old branch)", "    How should a to-do list look?",
            "", HINT, ""]))
        self.assertEqual(self.prototypes(project), ["prototype/todo"], "listing makes and changes no branch")

    def test_a_name_in_the_folder_and_on_an_old_branch_is_listed_twice(self):
        project = self.project()
        self.make(project, "calendar", board="New board")
        self.redate(project, "calendar", "2026-12-11", NOW + 2000)
        self.old(project, "calendar", board="Old board", date="2026-12-01", stamp=NOW + 1000)
        out = self.show(cwd=project, project=project)
        self.assertEqual(self.names(out), ["calendar", "calendar old"])
        self.assertRegex(out, r"calendar +2026-12-11 +New board\n")
        self.assertRegex(out, r"calendar +2026-12-01 +Old board  \(old branch\)\n")
        self.assertIn("Open the old branch calendar with: show-prototype --old-branch calendar", out.splitlines())

    def test_folders_that_are_not_prototypes_are_skipped_quietly(self):
        project = self.project()
        self.make(project, "calendar")
        base = project + "/prototype/"
        with open(base + "calendar/note.md", "rb") as handle:
            note = handle.read()
        self.write(base + "old-map/notes.txt", "made by /cross-map long ago\n")
        self.write(base + "garbage/note.md", "not a note at all\n")
        self.write(base + "Bad_Name/note.md", note)
        self.write(base + "a-file", note)
        os.makedirs(base + "linked-note")
        os.symlink(base + "calendar/note.md", base + "linked-note/note.md")
        os.symlink(base + "calendar", base + "linked-folder")
        os.makedirs(base + "empty")
        out = self.show(cwd=project, project=project)
        self.assertEqual(self.names(out), ["calendar"])
        for name in ("old-map", "garbage", "Bad_Name", "a-file", "linked-note", "linked-folder", "empty"):
            self.assertIn("no prototype", self.show(name, cwd=project, project=project, ok=False))
        only_junk = self.project(name="junk")
        self.write(only_junk + "/prototype/old-map/notes.txt", "x\n")
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=only_junk, project=only_junk))

    def test_a_prototype_folder_that_is_a_link_or_a_file_is_not_read(self):
        project = self.project()
        elsewhere = self.project(name="elsewhere", remote=False)
        self.make(elsewhere, "calendar")
        os.symlink(elsewhere + "/prototype", project + "/prototype")
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=project, project=project))
        plain = os.path.join(self.top, "plain")
        self.write(plain + "/prototype", "a file\n")
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=plain, project=plain))

    def test_branches_that_are_not_prototypes_are_skipped_quietly(self):
        project = self.project()
        self.old(project, "calendar")
        mapped = {"prototypes/old-map/notes.txt": b"made by /cross-map long ago\n"}
        self.commit_files(project, "prototype/old-map", mapped)
        self.commit_files(project, "prototype/garbage", {"prototypes/garbage/note.md": b"not a note at all\n"})
        self.commit_files(project, "prototype/other-place", {"prototypes/elsewhere/note.md": self.saved(project)["prototypes/calendar/note.md"]})
        self.commit_files(project, "prototype/no-note", {"prototypes/no-note/pick/index.html": b"<p>x"})
        self.commit_files(project, "prototype/Bad_Name", {"prototypes/Bad_Name/note.md": b"# x\n"})
        out = self.show(cwd=project, project=project)
        self.assertEqual([row for row in out.splitlines() if row and row[0] != " "], [
            "calendar  %s  Board  (old branch)" % time.strftime("%Y-%m-%d"), HINT])
        for name in ("old-map", "garbage", "other-place", "no-note"):
            self.show(name, cwd=project, project=project, ok=False)
        only_junk = self.project(name="junk")
        self.commit_files(only_junk, "prototype/old-map", mapped)
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=only_junk, project=only_junk))

    def test_text_from_a_folder_cannot_write_to_the_terminal_or_outside_the_copy(self):
        project = self.project()
        self.make(project, "calendar", question="How should it look?")
        saved = project + "/prototype/calendar/"
        with open(saved + "note.md", "rb") as handle:
            note = handle.read().replace(b"How should it look?", b"Look \x1b]0;hacked\x07\x1b[31mred\x1b[0m")
        self.write(saved + "note.md", note)
        program = self.helpers_module()
        with open(saved + "pick.zip", "rb") as handle:
            files = program.unpack(handle.read())
        files["out"] = ("120000", b"/etc/passwd")
        files["up"] = ("120000", b"../../note.md")
        files["css/same"] = ("120000", b"b.css")
        self.write(saved + "pick.zip", program.pack(files))
        out = self.show(cwd=project, project=project)
        self.assertNotIn("\x1b", out)
        self.assertIn("Look ", out)
        out = self.show("calendar", "--no-open", cwd=project, project=project)
        self.assertNotIn("\x1b", out)
        files_dir = os.path.dirname(self.page_of(out)) + "/files"
        self.assertEqual(sorted(os.listdir(files_dir)), ["note.md", "pick"])
        self.assertEqual(sorted(os.listdir(files_dir + "/pick")), ["css", "index.html", "js"])
        self.assertEqual(os.readlink(files_dir + "/pick/css/same"), "b.css", "a link inside the pick is kept")

    def test_text_from_a_branch_cannot_write_to_the_terminal_or_the_disk(self):
        project = self.project()
        self.old(project, "calendar", question="How should it look?")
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

    def helpers_module(self):
        from test.test_prototype import load_program
        return load_program()


class Opening(ShowCheck):
    def test_the_pick_still_works_and_its_note_is_readable(self):
        project = self.project()
        typed = "It is **bold** and `fast`, see [1]"
        self.make(project, "calendar", why=typed)
        out = self.show("calendar", cwd=project, project=project)
        self.assertEqual(out.splitlines()[:2], ["How should the calendar look?", "Opened Board and its note in your browser."])
        url = self.address(out)
        self.assertEqual(self.opened_urls(), [url], "the browser was asked to open the printed address")
        self.assertFalse(self.page_of(out).startswith(project + os.sep), "the copy is not in the project")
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

    def test_an_old_branch_one_still_opens(self):
        project = self.project()
        self.old(project, "todo", "How should a to-do list look?", board="List")
        out = self.show("todo", cwd=project, project=project)
        self.assertEqual(out.splitlines()[:2], ["How should a to-do list look?", "Opened List and its note in your browser."])
        with Browser() as b:
            b.goto(self.address(out), settle=1.0)
            self.assertIn("bravo rgb(1, 2, 3) ran", self.pick_text(b))

    def test_the_folder_one_opens_first_and_the_old_branch_one_on_request(self):
        project = self.project()
        self.make(project, "calendar", board="New board")
        self.old(project, "calendar", board="Old board")
        self.assertIn("Opened New board and its note", self.show("calendar", cwd=project, project=project))
        self.assertIn("Opened Old board and its note", self.show("--old-branch", "calendar", cwd=project, project=project))
        self.make(project, "only-here")
        out = self.show("--old-branch", "only-here", cwd=project, project=project, ok=False)
        self.assertEqual(out, 'show-prototype: no old branch prototype "only-here" in this project. Run show-prototype to list them.\n')
        self.assertIn("needs the name", self.show("--old-branch", cwd=project, project=project, ok=False))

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
        self.old(project, "todo")
        self.git(project, "push", "-q", "origin", "prototype/todo")
        heads = lambda where: self.git(where, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads")
        trees = lambda where: {ref: self.saved(where, ref) for ref in self.prototypes(where)}
        before = (heads(project), heads(self.remote), trees(project), trees(self.remote), tree(project + "/prototype"))
        commits = self.git(project, "log", "--all", "--oneline")
        self.show(cwd=project, project=project)
        self.show("calendar", cwd=project, project=project)
        self.show("other", "--no-open", cwd=project, project=project)
        self.show("todo", "--no-open", cwd=project, project=project)
        self.show("nope", cwd=project, project=project, ok=False)
        self.assertEqual((heads(project), heads(self.remote), trees(project), trees(self.remote), tree(project + "/prototype")), before)
        self.assertEqual(self.git(project, "log", "--all", "--oneline"), commits, "no commit was made")

    def test_unknown_name_says_so_and_opens_nothing(self):
        project = self.project()
        self.make(project, "calendar")
        out = self.show("calendar2", cwd=project, project=project, ok=False)
        self.assertEqual(out, 'show-prototype: no prototype "calendar2" in this project. Run show-prototype to list them.\n')
        for odd in ("../calendar", "prototype/calendar", "Calendar", "", ".", "calendar/"):
            self.assertIn("no prototype", self.show(odd, cwd=project, project=project, ok=False))
        self.assertEqual(self.opened_urls(), [])
        self.assertEqual(self.copies(), [])

    def test_a_broken_pick_zip_says_so(self):
        project = self.project()
        self.make(project, "calendar")
        self.write(project + "/prototype/calendar/pick.zip", "not a zip\n")
        out = self.show("calendar", cwd=project, project=project, ok=False)
        self.assertIn("show-prototype: pick.zip cannot be read", out)
        self.assertEqual(self.opened_urls(), [])
        self.assertEqual(self.copies(), [], "no half-made copy is left")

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
            self.assertEqual(b.eval("[].map.call(document.querySelectorAll('#note code'),function(c){return c.textContent})"),
                             ["pick.zip"], "only the note's own `pick.zip` is code, not the user's backticks")

    def test_a_note_written_by_hand_with_raw_html_cannot_run_anything(self):
        project = self.project()
        self.make(project, "calendar")
        path = project + "/prototype/calendar/note.md"
        with open(path, encoding="utf-8") as handle:
            note = handle.read()
        raw = "<script>window.__ran=1</script><img src=x onerror=window.__ran=2>"
        note = note.replace("How should the calendar look?", "Q " + raw).replace("The layout.", raw).replace("    show-prototype calendar", "    " + raw)
        self.write(path, note)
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
    def test_from_a_subfolder_it_reads_the_git_top_folder(self):
        project = self.project()
        self.make(project, "calendar")
        deep = os.path.join(project, "src", "deep", "er")
        os.makedirs(deep)
        self.assertIn("calendar", self.show(cwd=deep, project=project))
        self.assertIn("Opened Board", self.show("calendar", cwd=deep, project=project))
        self.assertFalse(os.path.exists(os.path.join(project, "src", "prototype")))

    def test_from_a_linked_worktree(self):
        project = self.project()
        self.old(project, "todo", board="List")
        wt = os.path.join(self.top, "linked")
        self.git(project, "worktree", "add", "-q", wt, "-b", "side", "main")
        self.write(wt + "/src/x.txt", "x")
        self.make(wt, "calendar")
        for where in (wt, wt + "/src"):
            before = self.state(project)
            out = self.show(cwd=where, project=wt)
            self.assertEqual(self.names(out), ["calendar", "todo old"])
            self.assertIn("Opened Board", self.show("calendar", cwd=where, project=wt))
            self.assertIn("Opened List", self.show("todo", cwd=where, project=wt))
            self.assertEqual(self.state(project), before)

    def test_without_git_it_lists_and_opens_the_folder_ones(self):
        plain = os.path.join(self.top, "plain")
        self.write(plain + "/app.html", "the app\n")
        self.make(plain, "calendar")
        self.make(plain, "calendar", verdict=("--rejected",))
        out = self.show(cwd=plain, project=plain)
        self.assertEqual(self.names(out), ["calendar-2", "calendar"])
        self.assertNotIn("git", out.lower())
        self.assertNotIn("GitHub", out)
        page = self.page_of(self.show("calendar", cwd=plain, project=plain))
        self.assertFalse(page.startswith(plain + os.sep))
        with Browser() as b:
            b.goto("file://" + page, settle=1.0)
            self.assertIn("bravo rgb(1, 2, 3) ran", self.pick_text(b))
        self.assertIn("None was picked", self.show("calendar-2", cwd=plain, project=plain))
        self.assertIn('no prototype "nope"', self.show("nope", cwd=plain, project=plain, ok=False))
        empty = os.path.join(self.top, "empty-plain")
        os.makedirs(empty)
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=empty, project=empty))

    def test_project_with_no_commits(self):
        empty = os.path.join(self.top, "empty")
        self.git(self.top, "init", "-q", empty)
        self.assertIn("No saved prototypes in this project yet.", self.show(cwd=empty))
        self.make(empty, "calendar")
        before = tree(empty)
        self.assertEqual(self.names(self.show(cwd=empty)), ["calendar"])
        self.assertIn("Opened Board", self.show("calendar", cwd=empty))
        self.assertEqual(tree(empty), before)

    def test_project_without_a_github_address_says_nothing_about_github(self):
        project = self.project(remote=False)
        self.make(project, "calendar")
        out = self.show(cwd=project, project=project)
        self.assertIn("calendar", out)
        self.assertNotIn("GitHub", out)
        self.assertNotIn("GitHub", self.show("nope", cwd=project, project=project, ok=False))


class OnGitHub(ShowCheck):
    def another_computer(self, name="from-laptop"):
        """A second clone of the same remote that has an old prototype branch and pushed it."""
        clone = os.path.join(self.top, "laptop")
        self.git(self.top, "clone", "-q", self.remote, clone)
        self.git(clone, "checkout", "-q", "-b", "wip")
        self.old(clone, name, "Does the laptop one work?", board="Laptop pick")
        self.git(clone, "push", "-q", "origin", "prototype/" + name)
        self.assertIn("prototype/" + name, self.git(self.remote, "for-each-ref", "--format=%(refname)"))
        return clone

    def test_an_old_branch_that_is_only_on_github_is_listed_and_opened(self):
        project = self.project()
        self.make(project, "calendar")
        self.another_computer()
        out = self.show(cwd=project, project=project)
        self.assertRegex(out, r"from-laptop +\S+ +Laptop pick  \(old branch\)\n    Does the laptop one work\?")
        self.assertRegex(out, r"calendar +\S+ +Board\n")
        self.assertEqual(self.prototypes(project), [], "no local branch is made")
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

    def test_the_same_old_branch_here_and_on_github_is_one_entry(self):
        project = self.project()
        self.old(project, "calendar")
        self.git(project, "push", "-q", "origin", "prototype/calendar")
        self.show(cwd=project, project=project)
        self.assertEqual(self.git(project, "rev-parse", "prototype/calendar"), self.git(project, "rev-parse", "origin/prototype/calendar"))
        self.assertEqual(self.names(self.show(cwd=project, project=project)), ["calendar old"])
        self.git(project, "update-ref", "-d", "refs/heads/prototype/calendar")
        self.assertEqual(self.names(self.show(cwd=project, project=project)), ["calendar old"])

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
        self.old(project, "todo", board="List")
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % silent.getsockname()[1])
        silent.settimeout(0.5)
        self.assertIn("Opened Board", self.show("calendar", cwd=project, project=project))
        self.assertIn("Opened List", self.show("todo", cwd=project, project=project))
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
        said = self.show(cwd=plain) + self.show("calendar", cwd=project, project=project, ok=False)
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % port)
        said += self.show(cwd=project, project=project)
        self.make(project, "broken")
        self.write(project + "/prototype/broken/pick.zip", "not a zip\n")
        said += self.show("broken", cwd=project, project=project, ok=False)
        quoted = re.findall(r"^\| `([^`]+)` \|", guide, re.M)
        self.assertGreaterEqual(len(quoted), 5)
        for message in quoted:
            if not message.startswith("command not found"):
                self.assertIn(message.replace("...", ""), said, "the guide quotes what the command does not say")
        self.assertIn("command not found: show-prototype", quoted)
