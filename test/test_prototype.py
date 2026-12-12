"""prototype.py: what is kept and what is deleted (skills/cross-prototype/tools/prototype.py, templates/note.md).

Each Check runs the real command on scratch projects, git ones with bare remotes and plain folders, with a
`sleep` process standing in for the chat, and asserts what a user can find afterwards: in the temporary files,
in the project's prototype/ folder, in git and on the remote. The real ~/.cache/cross-prototype is never used.
"""
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import zipfile

from test.helpers.base import Check, ROOT

PROGRAM = os.path.join(ROOT, "skills", "cross-prototype", "tools", "prototype.py")
GUARD = os.path.join(ROOT, "agents", "hooks", "guard-cross-map.py")
SWITCHER = """<!doctype html><title>Prototype</title>
<style>body{margin:0}</style>
<!-- version A -->
<template data-letter="A" data-name="List" data-fake="Fake list.">
  <p>alpha-secret</p>
</template>
<!-- end version A -->
<!-- version B -->
<template data-letter="B" data-name="Board" data-fake="The to-dos > are made up."%s>
  <p>bravo-wins</p>\r
    <script>let x = "<!-- not a marker -->"</script>
</template>
<!-- end version B -->
<!-- version C -->
<template data-letter="C" data-name="One at a time" data-fake="Fake one.">
  <p>charlie-secret</p>
</template>
<!-- end version C -->
<script>/* the buttons */</script>
"""


def tree(top, skip=()):
    """Every file, folder and link under a folder, with its content and permissions."""
    found = {}
    for folder, folders, files in os.walk(top):
        folders[:] = [name for name in folders if name not in skip]
        for name in folders + files:
            full = os.path.join(folder, name)
            mode = os.lstat(full).st_mode
            if stat.S_ISLNK(mode):
                content = os.readlink(full)
            elif stat.S_ISREG(mode):
                with open(full, "rb") as handle:
                    content = handle.read()
            else:
                content = None
            found[os.path.relpath(full, top)] = (mode, content)
    return found


def load_program():
    spec = importlib.util.spec_from_file_location("prototype", PROGRAM)
    module = importlib.util.module_from_spec(spec)
    writes, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = writes
    return module


class PrototypeCheck(Check):
    PLAN = "19"
    GROUP = "task-1"

    def setUp(self):
        super().setUp()
        self.top = os.path.realpath(tempfile.mkdtemp(prefix="cross-check-prototype-"))
        self.home = os.path.join(self.top, "home")
        self.store = os.path.join(self.top, "store")
        self.chats = []
        os.makedirs(self.home)
        self.write(os.path.join(self.home, ".gitconfig"),
                   "[user]\n\tname = Tester\n\temail = tester@example.com\n[init]\n\tdefaultBranch = main\n")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "CLAUDE"))}
        self.env.update(HOME=self.home, CROSS_PROTOTYPE_HOME=self.store, PYTHONDONTWRITEBYTECODE="1")
        self.chat = self.open_chat()

    def tearDown(self):
        for chat in self.chats:
            self.end_chat(chat)
        for pid in self.helpers():
            # A helper stops by itself once its chat has ended, perhaps just now.
            with contextlib.suppress(ProcessLookupError):
                os.kill(pid, signal.SIGKILL)
        for folder, folders, _ in os.walk(self.top):
            for name in folders:
                if not os.path.islink(os.path.join(folder, name)):
                    os.chmod(os.path.join(folder, name), 0o700)
        shutil.rmtree(self.top, ignore_errors=True)
        super().tearDown()

    def write(self, path, content, mode=None):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as handle:
            handle.write(content if isinstance(content, bytes) else content.encode())
        if mode:
            os.chmod(path, mode)

    def open_chat(self):
        chat = subprocess.Popen(["sleep", "600"])
        self.chats.append(chat)
        return chat

    def end_chat(self, chat):
        chat.kill()
        chat.wait()

    def helpers(self):
        shown = subprocess.run(["ps", "-axww", "-o", "pid=,command="], capture_output=True, text=True).stdout
        return [int(row.split()[0]) for row in shown.splitlines() if " watch " in row and self.store + "/" in row]

    def git(self, where, *args, ok=True, text=True):
        done = subprocess.run(["git", "-C", where, *args], env=self.env, capture_output=True, text=text)
        if ok:
            self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip() if text else done.stdout

    def project(self, remote=True, name="project"):
        """A project in the middle of work: something staged, changed, untracked and ignored."""
        path = os.path.join(self.top, name)
        self.write(path + "/app.html", "<p>the app\n")
        self.write(path + "/style.css", "p{}\n")
        self.write(path + "/.gitignore", "*.log\npick/\n*.html\n")
        self.git(self.top, "init", "-q", path)
        self.git(path, "add", "-f", ".")
        self.git(path, "commit", "-qm", "the project")
        if remote:
            self.remote = os.path.join(self.top, name + "-remote.git")
            self.git(self.top, "init", "-q", "--bare", self.remote)
            self.git(path, "remote", "add", "origin", self.remote)
            self.git(path, "push", "-q", "origin", "main")
        self.git(path, "checkout", "-qb", "my-work")
        self.write(path + "/app.html", "<p>staged\n")
        self.git(path, "add", "-f", "app.html")
        self.write(path + "/app.html", "<p>staged, then changed\n")
        self.write(path + "/new.txt", "untracked\n")
        self.write(path + "/debug.log", "ignored\n")
        return path

    def snapshot(self, project):
        """All that must never change: files outside prototype/, index, branch, uncommitted changes, settings,
        branches and worktrees. git status is read without what info/exclude now hides."""
        git_dir = os.path.join(project, self.git(project, "rev-parse", "--git-dir"))
        with open(os.path.join(git_dir, "index"), "rb") as handle:
            index = handle.read()
        with open(os.path.join(project, self.git(project, "rev-parse", "--git-common-dir"), "config"), "rb") as handle:
            config = handle.read()
        status = self.git(project, "--no-optional-locks", "status", "--porcelain=v2", "--ignored").splitlines()
        return {"files": self.files_outside(project), "index": index, "config": config,
                "refs": self.git(project, "for-each-ref"),
                "branch": self.git(project, "symbolic-ref", "HEAD"), "stash": self.git(project, "stash", "list"),
                "status": [row for row in status if not row.startswith("! prototype/")],
                "worktrees": self.git(project, "worktree", "list", "--porcelain")}

    def files_outside(self, top):
        return {path: entry for path, entry in tree(top, skip=(".git",)).items()
                if path != "prototype" and not path.startswith("prototype" + os.sep)}

    def exclude(self, project):
        path = self.git(project, "rev-parse", "--git-path", "info/exclude")
        with open(os.path.join(project, path), "rb") as handle:
            return handle.read()

    def hook(self, project, name, body):
        self.write(os.path.join(project, ".git", "hooks", name), "#!/bin/sh\n" + body, 0o755)

    def popen(self, *args, cwd=None, chat=None, env=None):
        full = dict(self.env, CLAUDE_PID=str((chat or self.chat).pid), **(env or {}))
        return subprocess.Popen([sys.executable, PROGRAM, *args], cwd=cwd or self.top, env=full, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    def finish(self, process, ok=True):
        out, err = process.communicate(timeout=100)
        self.note("$ %s\nexit %s\n%s%s" % (" ".join(process.args[1:]), process.returncode, out, err))
        if ok is not None:
            self.assertEqual(process.returncode == 0, ok, out + err)
            self.assertNotIn("Traceback", err)
        return out + err

    def run_program(self, *args, ok=True, **where):
        return self.finish(self.popen(*args, **where), ok)

    def start(self, project, name="calendar", **where):
        out = self.run_program("start", "--name", name, "--question", "How should the calendar look?", cwd=project, **where)
        folder = out.splitlines()[0]
        self.assertTrue(os.path.isdir(os.path.join(folder, "versions")), out)
        return folder

    def decide(self, folder, **changes):
        decision = {"question": "How should the calendar look?",
                    "versions": [{"letter": "A", "name": "List", "outcome": "Too long to scroll"},
                                 {"letter": "B", "name": "Board", "outcome": ""},
                                 {"letter": "C", "name": "One at a time", "outcome": ""}],
                    "why": "I can see what I have started", "real": "The layout.", "fake": "The events."}
        decision.update(changes)
        self.write(folder + "/decision.json", json.dumps({k: v for k, v in decision.items() if v is not None}))

    def versions(self, project, **where):
        """A started prototype with versions A, B and C in folders of their own, ready for a verdict."""
        folder = self.start(project, **where)
        for letter, word in (("a", "alpha-secret"), ("b", "bravo-wins"), ("c", "charlie-secret")):
            self.write("%s/versions/%s/index.html" % (folder, letter), "<p>%s\r\n$Id$\n" % word)
        self.write(folder + "/versions/b/js/app.js", "let b\n")
        self.write(folder + "/versions/b/debug.log", "ignored by the project, needed by B\n")
        self.write(folder + "/versions/b/run me.sh", "#!/bin/sh\n", 0o755)
        self.write(folder + "/versions/b/bë.bin", bytes(range(256)))
        self.decide(folder)
        return folder

    def saved(self, where, branch="prototype/calendar"):
        """{path: content} on a branch, as prototypes were saved before plan 53."""
        rows = self.git(where, "ls-tree", "-rz", "--name-only", branch, text=False).split(b"\0")
        return {row.decode(): self.git(where, "cat-file", "blob", "%s:%s" % (branch, row.decode()), text=False) for row in rows if row}

    def prototypes(self, where):
        branches = self.git(where, "for-each-ref", "--format=%(refname:lstrip=2)", "refs/heads").split()
        return sorted(branch for branch in branches if branch.startswith("prototype/"))

    def kept(self, project, name="calendar"):
        """{path: content} in prototype/<name>/, with pick.zip unpacked as pick/<path>; links as their target."""
        found = {}
        for path, (mode, content) in tree(os.path.join(project, "prototype", name)).items():
            if path == "pick.zip":
                found.update({"pick/" + item: data for item, (_, data) in self.zipped(content).items()})
            elif content is not None:
                found[path] = content
        return found

    def zipped(self, data):
        """{path: (mode, content)} of a zip, read with the standard library only."""
        with zipfile.ZipFile(io.BytesIO(data)) as packed:
            return {info.filename: (info.external_attr >> 16, packed.read(info)) for info in packed.infolist()}

    def saved_names(self, project):
        return sorted(os.listdir(os.path.join(project, "prototype")))

    def picked(self, folder, letter="b"):
        return {path: content for path, (_, content) in tree("%s/versions/%s" % (folder, letter)).items() if content is not None}

    def assertPick(self, found, expected):
        self.assertEqual(set(found), {"note.md"} | {"pick/" + path for path in expected})
        for path, content in expected.items():
            self.assertEqual(found["pick/" + path], content, path)

    def assertGone(self, folder, seconds=0):
        deadline = time.time() + seconds
        while os.path.lexists(folder) and time.time() < deadline:
            time.sleep(0.1)
        self.assertFalse(os.path.lexists(folder), "the temporary files are still there")

    def assertNothingSaved(self, project, before):
        found = os.path.join(project, "prototype")
        self.assertEqual(os.listdir(found) if os.path.isdir(found) else [], [])
        self.assertEqual(self.prototypes(project), [])
        self.assertEqual(self.snapshot(project), before)

    def stop_mid_save(self, save, folder):
        """Pause a running save once it has started writing to the project, and return it paused."""
        deadline = time.time() + 30
        while True:
            with contextlib.suppress(OSError, ValueError):
                with open(folder + "/session.json") as handle:
                    if "save" in json.load(handle):
                        break
            self.assertIsNone(save.poll(), "the save ended before it could be paused, so this proves nothing")
            self.assertLess(time.time(), deadline)
            time.sleep(0.001)
        os.kill(save.pid, signal.SIGSTOP)

    def big(self, folder, megabytes=32):
        """A pick so big that writing it takes long enough to stop a save halfway."""
        with open(folder + "/versions/b/big.bin", "wb") as handle:
            handle.write(os.urandom(megabytes * 1024 * 1024))


class Verdicts(PrototypeCheck):
    def test_pick_is_saved_packed_in_the_project_and_nothing_else_changes(self):
        project = self.project()
        for hook in ("pre-commit", "pre-push", "reference-transaction"):
            self.hook(project, hook, "echo 'git ran %s' >&2\nexit 1\n" % hook)
        before, remote = self.snapshot(project), self.git(self.remote, "for-each-ref")
        folder = self.versions(project)
        expected = self.picked(folder)
        out = self.run_program("save", folder, "--pick", "B")
        self.assertIn(os.path.join(project, "prototype", "calendar"), out)
        self.assertIn("this computer only", out)
        self.assertGone(folder)
        self.assertEqual(sorted(os.listdir(project + "/prototype/calendar")), ["note.md", "pick.zip"])
        self.assertPick(self.kept(project), expected)
        with open(project + "/prototype/calendar/pick.zip", "rb") as handle:
            packed = self.zipped(handle.read())
        self.assertEqual(packed["run me.sh"][0] & 0o777, 0o755)
        self.assertEqual(packed["index.html"][0] & 0o777, 0o644)
        self.assertEqual(self.exclude(project).splitlines()[-1], b"/prototype/")
        self.assertEqual(self.git(project, "status", "--porcelain", "--untracked-files=all"),
                         "MM app.html\n?? new.txt")
        self.assertEqual(self.prototypes(project), [])
        self.assertEqual(self.git(self.remote, "for-each-ref"), remote)
        self.assertEqual(self.snapshot(project), before)

    def test_versions_that_lost_are_not_kept(self):
        project = self.project()
        self.run_program("save", self.versions(project), "--pick", "B")
        everything = b"".join(content for content in self.kept(project).values())
        self.assertIn(b"bravo-wins", everything)
        self.assertNotIn(b"alpha-secret", everything)
        self.assertNotIn(b"charlie-secret", everything)
        self.assertEqual(os.listdir(project + "/prototype"), ["calendar"])

    def test_only_the_note_is_kept(self):
        for verdict, says in ((["--pick", "b", "--no-code"], "B (Board)"), (["--rejected"], "None of them")):
            with self.subTest(verdict=verdict):
                project = self.project(name="project" + verdict[0])
                before = self.snapshot(project)
                folder = self.versions(project)
                self.run_program("save", folder, *verdict)
                self.assertGone(folder)
                self.assertEqual(os.listdir(project + "/prototype/calendar"), ["note.md"])
                note = self.kept(project)["note.md"].decode()
                self.assertIn("\n%s\n" % says, note)
                self.assertNotIn("show-prototype", note)
                self.assertEqual(self.snapshot(project), before)

    def test_looks_pick_is_cut_out_of_the_switcher_page(self):
        project = self.project()
        for source, own in (("", {}), (' data-src="b/index.html"', {"index.html": b"<p>a copied page\n", "x/y.css": b"p{}"})):
            with self.subTest(source=source):
                name = "with-files" if own else "inline"
                folder = self.start(project, name=name)
                page = (SWITCHER % source).encode()
                self.write(folder + "/versions/index.html", page)
                self.write(folder + "/versions/c/index.html", "charlie-secret")
                for path, content in own.items():
                    self.write(folder + "/versions/b/" + path, content)
                self.decide(folder)
                self.run_program("save", folder, "--pick", "B")
                start, end = page.index(b"<!-- version B"), page.index(b"<!-- version C")
                expected = page[:page.index(b"<!-- version A")] + page[start:end] + page[page.index(b"<script>/* the buttons"):]
                self.assertPick(self.kept(project, name),
                                dict({"index.html": expected}, **{"b/" + path: content for path, content in own.items()}))

    def test_broken_switcher_page_is_refused(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.start(project)
        self.decide(folder)
        good = SWITCHER % ""
        for page in (good.replace("<!-- end version B -->\n", ""), good.replace("<!-- end version A -->\n", ""),
                     good.replace("version C", "version B"), good.replace("version B", "version D"),
                     SWITCHER % ' data-src="b/index.html"', SWITCHER % ' data-src="c/index.html"',
                     good.replace("<!-- version A -->", "<!--version A-->").replace("<!-- end version A -->", "<!--end version A-->"),
                     good.replace("<!-- end version B -->\n<!-- version C -->\n", "").replace("end version C", "end version B")):
            self.write(folder + "/versions/index.html", page)
            files = tree(folder + "/versions")
            self.run_program("save", folder, "--pick", "B", ok=False)
            self.assertEqual(tree(folder + "/versions"), files)
        self.assertNothingSaved(project, before)
        self.assertFalse(os.path.exists(project + "/prototype"))

    def test_project_without_a_remote(self):
        project = self.project(remote=False)
        folder = self.versions(project)
        self.assertIn("this computer only", self.run_program("save", folder, "--pick", "B"))
        self.assertGone(folder)
        self.assertEqual(self.saved_names(project), ["calendar"])

    def test_project_without_git_saves_in_its_folder_without_asking(self):
        project = os.path.join(self.top, "plain")
        self.write(project + "/app.html", "the app")
        self.write(project + "/prototype/calendar/mine.txt", "already here")
        before = tree(project)
        folder = self.versions(project)
        expected = self.picked(folder)
        out = self.run_program("save", folder, "--pick", "B")
        self.assertIn(project + "/prototype/calendar-2", out)
        self.assertGone(folder)
        self.assertPick(self.kept(project, "calendar-2"), expected)
        self.assertEqual(self.saved_names(project), ["calendar", "calendar-2"])
        after = tree(project)
        self.assertEqual({path: entry for path, entry in after.items() if "calendar-2" not in path}, before)

    def test_failed_save_keeps_the_versions(self):
        for kind in ("plain", "git"):
            with self.subTest(kind=kind):
                project = os.path.join(self.top, kind)
                os.makedirs(project)
                if kind == "git":
                    self.git(project, "init", "-q")
                folder = self.versions(project)
                versions = tree(folder + "/versions")
                os.chmod(project, 0o500)
                try:
                    self.run_program("save", folder, "--rejected", ok=False)
                finally:
                    os.chmod(project, 0o700)
                self.assertFalse(os.path.exists(project + "/prototype"))
                self.assertEqual(tree(folder + "/versions"), versions)

    def test_to_is_no_longer_accepted(self):
        project = self.project()
        folder = self.versions(project)
        self.run_program("save", folder, "--pick", "B", "--to", self.top + "/kept", ok=False)
        self.run_program("push", "prototype/calendar", cwd=project, ok=False)
        self.assertFalse(os.path.exists(self.top + "/kept"))
        self.assertFalse(os.path.exists(project + "/prototype"))
        self.assertTrue(os.path.isdir(folder + "/versions/a"))


class Places(PrototypeCheck):
    def test_taken_names_get_the_next_number_and_are_never_changed(self):
        project = self.project()
        self.git(project, "branch", "prototype/calendar-5", "main")
        self.write(project + "/prototype/calendar/note.md", "mine")
        os.makedirs(project + "/prototype/calendar-2")
        self.write(project + "/prototype/calendar-3", "a file")
        before = tree(project + "/prototype")
        folder = self.versions(project)
        expected = self.picked(folder)
        self.assertIn("prototype/calendar-4", self.run_program("save", folder, "--pick", "B"))
        found = self.kept(project, "calendar-4")
        self.assertPick(found, expected)
        self.assertIn("show-prototype calendar-4", found["note.md"].decode())
        self.assertEqual({path: entry for path, entry in tree(project + "/prototype").items() if "calendar-4" not in path}, before)

    def test_second_save_of_a_name_goes_next_to_the_first(self):
        project = self.project()
        self.run_program("save", self.versions(project), "--pick", "B")
        first = tree(project + "/prototype/calendar")
        self.run_program("save", self.versions(project), "--rejected")
        self.assertEqual(self.saved_names(project), ["calendar", "calendar-2"])
        self.assertEqual(tree(project + "/prototype/calendar"), first)
        self.assertEqual(self.exclude(project).count(b"/prototype/"), 1)

    def test_from_a_subfolder_it_goes_in_the_git_top_folder(self):
        project = self.project()
        self.write(project + "/src/main.js", "x")
        folder = self.versions(project + "/src")
        self.run_program("save", folder, "--pick", "B", cwd=project + "/src")
        self.assertEqual(self.saved_names(project), ["calendar"])
        self.assertFalse(os.path.exists(project + "/src/prototype"))

    def test_from_a_linked_worktree_and_a_subfolder(self):
        project = self.project()
        linked = os.path.join(self.top, "linked")
        self.git(project, "worktree", "add", "-q", "-b", "other-work", linked, "main")
        self.write(linked + "/sub/new.txt", "untracked")
        before = self.snapshot(project), self.snapshot(linked)
        folder = self.versions(linked + "/sub")
        self.run_program("save", folder, "--pick", "B", cwd=linked)
        self.assertGone(folder)
        self.assertEqual(self.saved_names(linked), ["calendar"])
        self.assertFalse(os.path.exists(project + "/prototype"))
        self.assertIn(b"/prototype/", self.exclude(project).splitlines())
        self.assertEqual(self.git(linked, "status", "--porcelain"), "?? sub/")
        self.assertEqual((self.snapshot(project), self.snapshot(linked)), before)

    def test_project_with_no_commits_yet(self):
        project = os.path.join(self.top, "new")
        self.git(self.top, "init", "-q", project)
        folder = self.versions(project)
        expected = self.picked(folder)
        self.run_program("save", folder, "--pick", "B")
        self.assertPick(self.kept(project), expected)
        self.assertEqual(self.git(project, "symbolic-ref", "HEAD"), "refs/heads/main")
        self.assertEqual(self.git(project, "status", "--porcelain"), "")

    def test_inherited_git_variables_do_not_redirect_the_save(self):
        project, other = self.project(), self.project(name="other", remote=False)
        before, exclude = (self.snapshot(project), self.snapshot(other)), self.exclude(other)
        redirect = {"GIT_DIR": other + "/.git", "GIT_WORK_TREE": other, "GIT_INDEX_FILE": other + "/.git/index",
                    "GIT_OBJECT_DIRECTORY": other + "/.git/objects", "GIT_CONFIG_COUNT": "1",
                    "GIT_CONFIG_KEY_0": "core.worktree", "GIT_CONFIG_VALUE_0": other}
        folder = self.versions(project, env=redirect)
        self.run_program("save", folder, "--pick", "B", env=redirect)
        self.assertEqual(self.saved_names(project), ["calendar"])
        self.assertFalse(os.path.exists(other + "/prototype"))
        self.assertEqual(self.exclude(other), exclude)
        self.assertEqual((self.snapshot(project), self.snapshot(other)), before)

    def test_pick_is_kept_exactly_whatever_the_project_settings(self):
        project = self.project()
        self.git(project, "config", "core.autocrlf", "true")
        self.git(project, "config", "filter.shout.clean", "tr a-z A-Z")
        self.write(project + "/.git/info/attributes", "*.html ident text\n*.js filter=shout\n")
        self.write(project + "/.git/info/exclude", "prototypes/")
        before = self.snapshot(project)
        folder = self.versions(project)
        self.write(folder + "/versions/b/.gitattributes", "* text eol=crlf\n")
        self.write(folder + "/versions/b/.gitignore", "*\n")
        expected = self.picked(folder)
        for junk in ("node_modules/x/i.js", "js/__pycache__/x.pyc", ".venv/bin/x", ".DS_Store"):
            self.write(folder + "/versions/b/" + junk, "junk")
        self.run_program("save", folder, "--pick", "B")
        self.assertPick(self.kept(project), expected)
        self.assertEqual(self.exclude(project), b"prototypes/\n/prototype/\n")
        self.assertEqual(self.snapshot(project), before)

    def test_usable_from_a_cross_map_chat(self):
        project = self.project()
        folder = self.versions(project)

        def guard(tool, **given):
            call = json.dumps({"tool_name": tool, "tool_input": given, "cwd": project})
            return subprocess.run([sys.executable, GUARD], input=call, text=True, capture_output=True,
                                  env=dict(self.env, CLAUDE_PROJECT_DIR=project)).returncode

        self.assertEqual(guard("Write", file_path=project + "/app.html"), 2, "the hook is not working")
        self.assertEqual(guard("Write", file_path=folder + "/versions/a/index.html"), 0)
        self.assertEqual(guard("Write", file_path=folder + "/decision.json"), 0)
        program = "python3 '%s' " % PROGRAM
        for command in ("start --name calendar --question 'Is a > b; or not?'", "save '%s' --pick B" % folder,
                        "save '%s' --rejected" % folder):
            self.assertEqual(guard("Bash", command=program + command), 0, command)


class FailedSaves(PrototypeCheck):
    def refused(self, project, folder, *verdict):
        before, versions = self.snapshot(project), tree(folder + "/versions")
        out = self.run_program("save", folder, *(verdict or ("--pick", "B")), ok=False)
        self.assertEqual(tree(folder + "/versions"), versions)
        self.assertNothingSaved(project, before)
        return out

    def test_files_shared_between_versions_are_not_lost(self):
        project = self.project()
        folder = self.versions(project)
        self.write(folder + "/versions/shared/theme.css", "p{}")
        self.assertIn("shared", self.refused(project, folder))

    def test_prototype_that_is_not_a_folder_keeps_everything(self):
        project = self.project()
        folder = self.versions(project)
        self.write(project + "/prototype", "a file of the project")
        self.git(project, "add", "-f", "prototype")
        self.git(project, "commit", "-qm", "a file named prototype")
        before, versions = self.snapshot(project), tree(folder + "/versions")
        self.run_program("save", folder, "--pick", "B", ok=False)
        self.assertEqual(tree(folder + "/versions"), versions)
        self.assertEqual(self.snapshot(project), before)
        with open(project + "/prototype") as handle:
            self.assertEqual(handle.read(), "a file of the project")

    def test_branch_named_prototype_is_no_obstacle(self):
        project = self.project()
        self.git(project, "branch", "prototype")
        self.run_program("save", self.versions(project), "--pick", "B")
        self.assertEqual(self.saved_names(project), ["calendar"])

    def test_pick_that_would_not_be_complete_is_refused(self):
        project = self.project()
        folder = self.versions(project)
        extra = folder + "/versions/b/extra"
        for target in (project + "/style.css", "../../a/index.html", folder + "/versions/b/index.html"):
            os.symlink(target, extra)
            self.assertIn("link", self.refused(project, folder))
            os.remove(extra)
        os.mkfifo(extra)
        self.refused(project, folder)
        os.remove(extra)
        self.write(extra + "/.git/HEAD", "x")
        self.refused(project, folder)
        shutil.rmtree(extra)
        os.symlink("js/app.js", extra)
        self.run_program("save", folder, "--pick", "B")
        with open(project + "/prototype/calendar/pick.zip", "rb") as handle:
            mode, target = self.zipped(handle.read())["extra"]
        self.assertTrue(stat.S_ISLNK(mode))
        self.assertEqual(target, b"js/app.js")

    def test_wrong_decision_is_refused(self):
        project = self.project()
        folder = self.versions(project)
        version = {"letter": "B", "name": "Board", "outcome": ""}
        for changes in ({"versions": None}, {"versions": []}, {"versions": "B"}, {"versions": ["B"]}, {"versions": [version, version]},
                        {"versions": [dict(version, letter="A")]}, {"versions": [dict(version, letter="b")]},
                        {"versions": [dict(version, name=3)]}, {"versions": [dict(version, name="")]},
                        {"versions": [dict(version, outcome=["x"])]}, {"question": None}, {"question": 5}, {"why": 5}, {"why": "x" * 5000},
                        {"real": None}, {"fake": " "}, {"run": ["npm"]}, {"run": "a\nb"}):
            with self.subTest(changes=changes):
                self.decide(folder, **changes)
                self.refused(project, folder)
        for text in ("not json", "[]", "\xff"):
            self.write(folder + "/decision.json", text.encode("latin-1"))
            self.refused(project, folder)
        os.remove(folder + "/decision.json")
        self.assertIn("decision.json", self.refused(project, folder))
        self.decide(folder)
        for pick in ("D", "BB", "", "../a"):
            self.refused(project, folder, "--pick", pick)
        shutil.rmtree(folder + "/versions/b")
        self.refused(project, folder)
        self.assertFalse(os.path.exists(project + "/prototype"))

    def test_stopped_or_killed_save_can_be_run_again(self):
        for kind, how in (("git", signal.SIGTERM), ("git", signal.SIGKILL), ("plain", signal.SIGKILL)):
            with self.subTest(kind=kind, how=how):
                project = os.path.join(self.top, "p%d" % time.time_ns())
                if kind == "git":
                    project = self.project(name=os.path.basename(project))
                else:
                    os.makedirs(project)
                folder = self.versions(project)
                self.big(folder)
                versions, expected = tree(folder + "/versions"), self.picked(folder)
                save = self.popen("save", folder, "--pick", "B")
                self.stop_mid_save(save, folder)
                self.assertFalse(os.path.exists(project + "/prototype/calendar"), "the save had already finished")
                os.kill(save.pid, how)
                os.kill(save.pid, signal.SIGCONT)
                self.finish(save, ok=False)
                self.assertEqual(tree(folder + "/versions"), versions)
                if how == signal.SIGTERM:
                    left = project + "/prototype"
                    self.assertEqual(os.listdir(left) if os.path.isdir(left) else [], [])
                self.run_program("save", folder, "--pick", "B")
                self.assertGone(folder)
                self.assertEqual(self.saved_names(project), ["calendar"])
                self.assertPick(self.kept(project), expected)

    def saved_but_not_deleted(self, project, pick):
        """A save that was stopped after it saved and before it deleted the versions, as session.json then says."""
        folder = self.versions(project)
        copy = self.top + "/copy"
        shutil.copytree(folder, copy, symlinks=True)
        self.run_program("save", folder, "--pick", pick)
        shutil.copytree(copy, folder, symlinks=True)
        shutil.rmtree(copy)
        with open(folder + "/session.json") as handle:
            session = json.load(handle)
        session["save"] = {"project": project, "to": project + "/prototype", "date": time.strftime("%Y-%m-%d"),
                           "what": "version B", "name": "calendar"}
        self.write(folder + "/session.json", json.dumps(session))
        return folder

    def test_save_run_again_after_it_saved_keeps_one_copy(self):
        project = self.project()
        folder = self.saved_but_not_deleted(project, "B")
        first = tree(project + "/prototype")
        self.run_program("save", folder, "--pick", "B")
        self.assertGone(folder)
        self.assertEqual(tree(project + "/prototype"), first)

    def test_save_run_again_with_another_pick_keeps_that_pick(self):
        project = self.project()
        folder = self.saved_but_not_deleted(project, "B")
        expected = self.picked(folder, "c")
        first = tree(project + "/prototype/calendar")
        self.run_program("save", folder, "--pick", "C")
        self.assertPick(self.kept(project, "calendar-2"), expected)
        self.assertEqual(tree(project + "/prototype/calendar"), first)

    def test_files_that_cannot_be_deleted_yet(self):
        if not hasattr(os, "chflags"):
            self.skipTest("needs a file that its owner cannot delete")
        project = self.project()
        folder = self.versions(project)
        stuck = folder + "/versions/c/index.html"
        os.chflags(stuck, stat.UF_IMMUTABLE)
        try:
            self.assertIn("could not be deleted", self.run_program("save", folder, "--pick", "B"))
        finally:
            os.chflags(stuck, 0)
        self.run_program("save", folder, "--pick", "B")
        self.assertGone(folder)
        self.assertEqual(self.saved_names(project), ["calendar"])


class NothingLeavesTheComputer(PrototypeCheck):
    def test_nothing_is_pushed_and_no_password_is_asked(self):
        project = self.project()
        remote = self.git(self.remote, "for-each-ref")
        self.git(project, "remote", "set-url", "--push", "origin", "http://127.0.0.1:9/x.git")
        asked = self.top + "/asked"
        self.write(self.top + "/ask", "#!/bin/sh\ntouch '%s'\necho x\n" % asked, 0o755)
        self.git(project, "config", "core.askPass", self.top + "/ask")
        ask = {"GIT_ASKPASS": self.top + "/ask", "SSH_ASKPASS": self.top + "/ask"}
        self.run_program("save", self.versions(project, env=ask), "--pick", "B", env=ask)
        self.assertFalse(os.path.exists(asked))
        self.assertEqual(self.git(self.remote, "for-each-ref"), remote)
        self.assertEqual(self.git(project, "log", "--all", "--oneline").count("\n"), 0)


class ChatsEnding(PrototypeCheck):
    def test_killed_chat_deletes_its_versions_and_saves_nothing(self):
        project = self.project()
        before, exclude = self.snapshot(project), self.exclude(project)
        folder = self.versions(project)
        os.chmod(folder + "/versions/a", 0o500)
        self.chat.kill()
        self.assertGone(folder, seconds=10)
        self.assertNothingSaved(project, before)
        self.assertEqual(self.exclude(project), exclude)
        deadline = time.time() + 5
        while self.helpers() and time.time() < deadline:
            time.sleep(0.1)
        self.assertEqual(self.helpers(), [], "the helper is still running")

    def test_helper_stops_after_a_save(self):
        folder = self.versions(self.project())
        self.assertEqual(len(self.helpers()), 1)
        self.run_program("save", folder, "--rejected")
        time.sleep(2.5)
        self.assertEqual(self.helpers(), [])

    def test_other_chats_are_not_touched(self):
        project = self.project()
        mine, other_chat = self.versions(project), self.open_chat()
        theirs = self.versions(project, chat=other_chat, env={"TZ": "Asia/Tokyo"})
        files = tree(theirs)
        second = self.versions(project, name="second", env={"TZ": "America/New_York"})
        self.assertEqual(tree(theirs), files)
        self.run_program("save", second, "--rejected")
        self.assertTrue(os.path.isdir(mine + "/versions/a"))
        self.end_chat(self.chat)
        self.assertGone(mine, seconds=10)
        time.sleep(1.5)
        self.assertEqual(tree(theirs), files)

    def test_leftovers_are_deleted_by_the_next_start(self):
        project = self.project()
        left, other_chat = self.versions(project), self.open_chat()
        for pid in self.helpers():
            os.kill(pid, signal.SIGKILL)
        self.end_chat(self.chat)
        time.sleep(1.5)
        self.assertTrue(os.path.isdir(left + "/versions/a"), "the helper was not stopped, so this proves nothing")
        fresh = self.start(project, chat=other_chat)
        self.assertGone(left)
        self.assertEqual(os.listdir(self.store), [os.path.basename(fresh)])

    def test_reused_process_number_is_not_the_chat(self):
        project = self.project()
        same, reused = self.versions(project), self.versions(project)
        for folder, seconds in ((same, 2), (reused, 60)):
            with open(folder + "/session.json") as handle:
                session = json.load(handle)
            session["owner"]["started"] -= seconds
            self.write(folder + "/session.json", json.dumps(session))
        self.assertGone(reused, seconds=10)
        self.assertTrue(os.path.isdir(same + "/versions/a"))

    def test_chat_that_cannot_be_checked_counts_as_open(self):
        project, marker = self.project(), self.top + "/broken"
        self.write(self.top + "/bin/ps", "#!/bin/sh\n[ -e '%s' ] && case \"$*\" in *' %d') exit 1;; esac\nexec /bin/ps \"$@\"\n"
                   % (marker, self.chat.pid), 0o755)
        broken = {"PATH": self.top + "/bin:" + self.env["PATH"]}
        folder = self.versions(project, env=broken)
        self.write(marker, "")
        self.start(project, name="next", chat=self.open_chat(), env=broken)
        time.sleep(2.5)
        self.assertTrue(os.path.isdir(folder + "/versions/a"))
        self.end_chat(self.chat)
        self.assertGone(folder, seconds=10)

    def test_start_without_a_chat_makes_nothing(self):
        project = self.project()
        ended = self.open_chat()
        self.end_chat(ended)
        for pid in ("", "nonsense", "0", "1", str(ended.pid)):
            self.assertIn("chat", self.start_as(project, pid))
        self.assertFalse(os.path.exists(self.store))

    def start_as(self, project, pid):
        env = dict(self.env, CLAUDE_PID=pid)
        done = subprocess.run([sys.executable, PROGRAM, "start", "--name", "calendar", "--question", "q"], cwd=project,
                              env=env, capture_output=True, text=True)
        self.assertNotEqual(done.returncode, 0)
        return done.stderr

    def test_chat_that_ends_during_a_save_does_not_lose_the_pick(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        self.big(folder)
        expected = self.picked(folder)
        save = self.popen("save", folder, "--pick", "B")
        self.stop_mid_save(save, folder)
        self.end_chat(self.chat)
        self.start(project, name="next", chat=self.open_chat())
        time.sleep(1.5)
        self.assertIn("still running", self.run_program("save", folder, "--pick", "A", ok=False))
        os.kill(save.pid, signal.SIGCONT)
        self.finish(save)
        self.assertGone(folder)
        self.assertPick(self.kept(project), expected)
        self.assertEqual(self.saved_names(project), ["calendar"])
        self.assertEqual(self.snapshot(project), before)

    def test_chat_that_ends_together_with_its_save_leaves_nothing_half_saved(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        self.big(folder)
        save = self.popen("save", folder, "--pick", "B")
        self.stop_mid_save(save, folder)
        os.kill(save.pid, signal.SIGKILL)
        self.end_chat(self.chat)
        self.finish(save, ok=None)
        self.assertGone(folder, seconds=10)
        self.assertNothingSaved(project, before)

    def test_two_chats_saving_the_same_name_at_once(self):
        project = self.project()
        before = self.snapshot(project)
        chats = [(self.versions(project, chat=chat), pick) for chat, pick in ((self.chat, "A"), (self.open_chat(), "B"))]
        picks = [self.picked(folder, pick.lower()) for folder, pick in chats]
        for save in [self.popen("save", folder, "--pick", pick) for folder, pick in chats]:
            self.finish(save)
        self.assertEqual(self.saved_names(project), ["calendar", "calendar-2"])
        first = self.kept(project)
        order = picks if b"alpha" in first["pick/index.html"] else picks[::-1]
        self.assertPick(first, order[0])
        self.assertPick(self.kept(project, "calendar-2"), order[1])
        self.assertEqual(self.exclude(project).count(b"/prototype/"), 1)
        self.assertEqual(self.snapshot(project), before)


class OnlyItsOwnFolders(PrototypeCheck):
    def test_folders_it_did_not_make_are_never_deleted(self):
        project = self.project()
        ended, live = self.open_chat(), self.open_chat()
        left = self.versions(project, chat=ended)
        for pid in self.helpers():
            os.kill(pid, signal.SIGKILL)
        self.end_chat(ended)
        outside = self.top + "/outside"
        shutil.copytree(left, outside)
        shutil.copytree(left, self.store + "/calendar-copy")
        os.symlink(outside, self.store + "/calendar-link")
        self.write(self.store + "/mine/notes.txt", "mine")
        self.write(self.store + "/odd/session.json", '{"made_by": "cross-prototype"}')
        self.write(self.store + "/file.txt", "mine")
        os.symlink(outside, left + "/versions/a/link")
        os.symlink(outside, left + "/versions/link")
        strangers = ["calendar-copy", "calendar-link", "file.txt", "mine", "odd"]
        before = {name: tree(os.path.join(self.store, name)) for name in strangers}, tree(outside)

        fresh = self.start(project, chat=live)
        self.assertGone(left)
        for target in strangers + [".", "../outside", os.path.basename(fresh) + "/versions"]:
            self.run_program("save", os.path.join(self.store, target), "--rejected", ok=False)
        self.assertEqual(({name: tree(os.path.join(self.store, name)) for name in strangers}, tree(outside)), before)
        self.assertEqual(sorted(os.listdir(self.store)), sorted(strangers + [os.path.basename(fresh)]))

    def test_names_and_the_private_folder(self):
        project = self.project()
        for name in ("", "Calendar", "a b", "../x", "a/b", "-a", "a-", "a--b", "a.lock", "café", "x" * 51, "a\n"):
            self.run_program("start", "--name=" + name, "--question", "q", cwd=project, ok=False)
        self.assertFalse(os.path.exists(self.store))
        folder = self.start(project, name="todo-2")
        self.assertEqual(os.path.dirname(folder), self.store)
        self.assertEqual(stat.S_IMODE(os.stat(self.store).st_mode), 0o700)
        self.assertFalse(os.path.exists(self.home + "/.cache"))


class Notes(PrototypeCheck):
    def note_after(self, *verdict, **changes):
        project = self.project(name="p%d" % time.time_ns())
        folder = self.versions(project)
        self.decide(folder, **changes)
        self.run_program("save", folder, *verdict)
        self.saved_project = project
        with open(project + "/prototype/calendar/note.md") as handle:
            return handle.read()

    def part(self, note, heading):
        return re.search(r"^## %s\n\n(.*?)(?=\n\n## |\Z)" % heading, note, re.S | re.M).group(1).strip("\n")

    def test_note_after_a_pick(self):
        note = self.note_after("--pick", "B")
        self.save("note.md", note)
        self.assertTrue(note.startswith("# How should the calendar look?\n"))
        self.assertIn(time.strftime("%Y-%m-%d"), note)
        self.assertEqual(self.part(note, "Decision"), "B (Board)")
        self.assertEqual(self.part(note, "Why it won over A and C"), "I can see what I have started")
        self.assertEqual(self.part(note, "What was tried").splitlines(), [
            "- A (List): not picked, deleted. Too long to scroll", "- B (Board): picked",
            "- C (One at a time): not picked, deleted. No reason given"])
        self.assertEqual(self.part(note, "Real"), "The layout.")
        self.assertEqual(self.part(note, "Fake, never reuse"), "The events.")
        again = self.part(note, "Open it again")
        self.assertIn("pick.zip", again)
        self.assertIn("Ask Claude to show the saved prototype calendar", again)
        self.assertIn("    show-prototype calendar", again)
        self.assertNotIn("git", again.replace("show-prototype", ""))
        self.assertLessEqual(len(note.splitlines()), 45)

    def test_note_never_invents_a_reason(self):
        self.assertEqual(self.part(self.note_after("--pick", "B", why=""), "Why it won over A and C"), "No reason given")
        note = self.note_after("--rejected", why=None)
        self.assertEqual(self.part(note, "What was wrong"), "No reason given")
        note = self.note_after("--rejected", why="All too busy")
        self.assertEqual(self.part(note, "What was wrong"), "All too busy")
        self.assertIn("- B (Board): rejected, deleted", note.splitlines())

    def unpacked(self):
        """The pick, unpacked with prototype.py's own reader into a temporary folder."""
        program = load_program()
        with open(self.saved_project + "/prototype/calendar/pick.zip", "rb") as handle:
            files = program.unpack(handle.read())
        top = tempfile.mkdtemp(dir=self.top)
        program.write_tree(program.Path(top), files)
        return top

    def test_pick_unpacks_to_a_working_copy(self):
        self.note_after("--pick", "B")
        before = self.snapshot(self.saved_project)
        top = self.unpacked()
        with open(top + "/index.html") as handle:
            self.assertIn("bravo-wins", handle.read())
        self.assertTrue(os.access(top + "/run me.sh", os.X_OK))
        self.assertEqual(self.snapshot(self.saved_project), before)

    def test_extra_run_command_runs_in_the_unpacked_pick(self):
        note = self.note_after("--pick", "B", run="echo '`'$(cat js/app.js)'` | done'")
        commands = [row.strip() for row in self.part(note, "Open it again").splitlines() if row.startswith("    ")]
        self.assertEqual(commands[0], "show-prototype calendar")
        done = subprocess.run(["sh", "-c", commands[1]], cwd=self.unpacked(), capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("`let b` | done", done.stdout)

    def test_unpack_refuses_paths_that_leave_the_folder(self):
        program = load_program()
        for name in ("../x", "/etc/x", "a/../../x", ".git/config"):
            out = io.BytesIO()
            with zipfile.ZipFile(out, "w") as packed:
                packed.writestr(name, "x")
            with self.assertRaises(program.Failed, msg=name):
                program.unpack(out.getvalue())

    def test_user_text_cannot_break_the_note(self):
        program = load_program()
        for nasty in ("a\n## Decision\n\nC (Evil)\n", "**Date:** 1999-01-01", "`x` | y | ```", "1. one", "- two", "# $date ${why} %s",
                      "\\ back\\slash \\_", "<!-- a --> <script>", "a b\x00c\r\nd", "None of them", "snake_case &lt; ~~x~~ [a](b)", "x\ud83dy"):
            with self.subTest(text=nasty):
                version = {"letter": "B", "name": nasty[:60], "outcome": nasty}
                note = self.note_after("--pick", "B", question=nasty, why=nasty, real=nasty, fake=nasty,
                                       versions=[version, dict(version, letter="A")])
                shown = " ".join(re.sub("[\x00-\x1f \ud83d]", " ", nasty).split())
                self.assertEqual(program.parse_note(note), {
                    "question": shown, "date": time.strftime("%Y-%m-%d"), "pick": "B (%s)" % shown})
                self.assertEqual([row for row in note.splitlines() if row.startswith("## ")], [
                    "## Decision", "## Why it won over A", "## What was tried", "## Real", "## Fake, never reuse", "## Open it again"])
                self.assertEqual(len([row for row in note.splitlines() if row.startswith("- ")]), 2)

    def test_reading_a_note_back(self):
        program = load_program()
        today = time.strftime("%Y-%m-%d")
        question = "How should the calendar look?"
        self.assertEqual(program.parse_note(self.note_after("--rejected")), {"question": question, "date": today, "pick": None})
        note = self.note_after("--pick", "B", "--no-code")
        for text in (note, note.replace("\n", "\r\n")):
            self.assertEqual(program.parse_note(text), {"question": question, "date": today, "pick": "B (Board)"})
        self.assertIsNone(program.parse_note("# Some other file\n"))


if __name__ == "__main__":
    import unittest
    unittest.main()
