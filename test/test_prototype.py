"""prototype.py: what is kept and what is deleted (skills/cross-prototype/tools/prototype.py, templates/note.md).

Each Check runs the real command on scratch git projects with bare remotes, with a `sleep` process standing in
for the chat, and asserts what a user can find afterwards: in the temporary files, on the side branch, on the
remote and in the project. The real ~/.cache/cross-prototype is never used.
"""
import http.server
import contextlib
import importlib.util
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time

from test.helpers.base import Check, ROOT

PROGRAM = os.path.join(ROOT, "skills", "cross-prototype", "tools", "prototype.py")
GUARD = os.path.join(ROOT, "agents", "hooks", "guard-cross-map.py")
KILL_SAVE = "kill -9 $(ps -o ppid= -p $PPID)\n"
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
        """All that must never change: files, index, branch, uncommitted changes, settings and other branches."""
        git_dir = os.path.join(project, self.git(project, "rev-parse", "--git-dir"))
        with open(os.path.join(git_dir, "index"), "rb") as handle:
            index = handle.read()
        with open(os.path.join(project, self.git(project, "rev-parse", "--git-common-dir"), "config"), "rb") as handle:
            config = handle.read()
        refs = [ref for ref in self.git(project, "for-each-ref").splitlines() if "/prototype/" not in ref]
        return {"files": tree(project, skip=(".git",)), "index": index, "config": config, "refs": refs,
                "branch": self.git(project, "symbolic-ref", "HEAD"), "stash": self.git(project, "stash", "list"),
                "status": self.git(project, "--no-optional-locks", "status", "--porcelain=v2", "--ignored"),
                "worktrees": self.git(project, "worktree", "list", "--porcelain")}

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
        """{path: content} on a branch."""
        rows = self.git(where, "ls-tree", "-rz", "--name-only", branch, text=False).split(b"\0")
        return {row.decode(): self.git(where, "cat-file", "blob", "%s:%s" % (branch, row.decode()), text=False) for row in rows if row}

    def prototypes(self, where):
        branches = self.git(where, "for-each-ref", "--format=%(refname:lstrip=2)", "refs/heads").split()
        return sorted(branch for branch in branches if branch.startswith("prototype/"))

    def picked(self, folder, letter="b"):
        return {path: content for path, (_, content) in tree("%s/versions/%s" % (folder, letter)).items() if content is not None}

    def assertPick(self, saved, expected, name="calendar"):
        prefix = "prototypes/%s/" % name
        self.assertEqual(set(saved), {prefix + "note.md"} | {prefix + "pick/" + path for path in expected})
        for path, content in expected.items():
            self.assertEqual(saved[prefix + "pick/" + path], content, path)

    def assertGone(self, folder, seconds=0):
        deadline = time.time() + seconds
        while os.path.lexists(folder) and time.time() < deadline:
            time.sleep(0.1)
        self.assertFalse(os.path.lexists(folder), "the temporary files are still there")

    def assertNothingSaved(self, project, before):
        self.assertEqual(self.prototypes(project), [])
        self.assertEqual(self.snapshot(project), before)


class Verdicts(PrototypeCheck):
    def test_pick_is_saved_pushed_and_the_rest_deleted(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        expected = self.picked(folder)
        out = self.run_program("save", folder, "--pick", "B")
        self.assertIn("prototype/calendar", out)
        self.assertNotIn("not on GitHub", out)
        self.assertGone(folder)
        for where in (project, self.remote):
            self.assertPick(self.saved(where), expected)
            self.assertEqual(self.git(where, "rev-list", "--count", "prototype/calendar"), "1")
        self.assertTrue(self.git(project, "ls-tree", "prototype/calendar", "prototypes/calendar/pick/run me.sh").startswith("100755"))
        self.assertEqual(self.snapshot(project), before)

    def test_nothing_is_deleted_before_it_is_saved_and_pushed(self):
        project = self.project()
        folder = self.versions(project)
        for hook in ("pre-commit", "pre-push"):
            self.hook(project, hook, "ls '%s/versions' > '%s/%s.txt'\ngit -C '%s' rev-parse -q --verify prototype/calendar >> '%s/%s.txt'\nexit 0\n"
                      % (folder, self.top, hook, project, self.top, hook))
        self.run_program("save", folder, "--pick", "B")
        with open(self.top + "/pre-commit.txt") as handle:
            self.assertEqual(handle.read().split(), ["a", "b", "c"])
        with open(self.top + "/pre-push.txt") as handle:
            self.assertEqual(handle.read().split(), ["a", "b", "c", self.git(project, "rev-parse", "prototype/calendar")])

    def test_versions_that_lost_never_reach_the_remote(self):
        project = self.project()
        self.run_program("save", self.versions(project), "--pick", "B")
        names = self.git(self.remote, "rev-list", "--objects", "prototype/calendar", "--not", "main")
        paths = {row.split(" ", 1)[1] for row in names.splitlines() if " " in row} - {""}
        self.assertTrue(all(path == "prototypes" or path.startswith("prototypes/calendar") for path in paths), paths)
        everything = self.git(self.remote, "cat-file", "--batch-all-objects", "--batch", text=False)
        self.assertIn(b"bravo-wins", everything)
        self.assertNotIn(b"alpha-secret", everything)
        self.assertNotIn(b"charlie-secret", everything)

    def test_only_the_note_is_kept(self):
        for verdict, says in ((["--pick", "b", "--no-code"], "B (Board)"), (["--rejected"], "None of them")):
            with self.subTest(verdict=verdict):
                project = self.project(name="project" + verdict[0])
                before = self.snapshot(project)
                folder = self.versions(project)
                self.run_program("save", folder, *verdict)
                self.assertGone(folder)
                for where in (project, self.remote):
                    saved = self.saved(where)
                    self.assertEqual(list(saved), ["prototypes/calendar/note.md"])
                    self.assertIn("\n%s\n" % says, saved["prototypes/calendar/note.md"].decode())
                self.assertNotIn("show-prototype", saved["prototypes/calendar/note.md"].decode())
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
                self.assertPick(self.saved(self.remote, "prototype/" + name),
                                dict({"index.html": expected}, **{"b/" + path: content for path, content in own.items()}), name)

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

    def test_project_without_a_remote(self):
        project = self.project(remote=False)
        folder = self.versions(project)
        self.assertIn("this computer only", self.run_program("save", folder, "--pick", "B"))
        self.assertGone(folder)
        self.assertEqual(self.prototypes(project), ["prototype/calendar"])

    def test_project_without_git(self):
        project = os.path.join(self.top, "plain")
        self.write(project + "/app.html", "the app")
        before = tree(project)
        folder = self.versions(project)
        files, expected = tree(folder), self.picked(folder)
        self.assertIn("Ask the user", self.run_program("save", folder, "--pick", "B", ok=False))
        self.run_program("save", folder, "--pick", "B", "--to", folder + "/versions", ok=False)
        self.assertEqual(tree(folder), files)

        kept = os.path.join(self.top, "kept")
        self.write(kept + "/calendar/mine.txt", "already here")
        out = self.run_program("save", folder, "--pick", "B", "--to", kept)
        self.assertIn(kept + "/calendar-2", out)
        self.assertGone(folder)
        found = {"prototypes/calendar-2/" + path: content for path, (_, content) in tree(kept + "/calendar-2").items() if content is not None}
        self.assertPick(found, expected, "calendar-2")
        self.assertEqual(sorted(os.listdir(kept)), ["calendar", "calendar-2"])
        self.assertEqual(os.listdir(kept + "/calendar"), ["mine.txt"])
        self.assertEqual(tree(project), before)

    def test_failed_save_without_git_keeps_the_versions(self):
        project = os.path.join(self.top, "plain")
        os.makedirs(project)
        folder = self.versions(project)
        versions = tree(folder + "/versions")
        locked = os.path.join(self.top, "locked")
        os.makedirs(locked, 0o500)
        self.run_program("save", folder, "--rejected", "--to", locked, ok=False)
        self.assertEqual(os.listdir(locked), [])
        self.assertEqual(tree(folder + "/versions"), versions)

    def test_killed_save_without_git_can_be_run_again(self):
        project, kept = os.path.join(self.top, "plain"), os.path.join(self.top, "kept")
        os.makedirs(project)
        folder = self.versions(project)
        with open(folder + "/versions/b/big.bin", "wb") as handle:
            handle.truncate(100 * 1024 * 1024)
        save = self.popen("save", folder, "--pick", "B", "--to", kept)
        while save.poll() is None and not (os.path.isdir(kept) and os.listdir(kept)):
            time.sleep(0.001)
        save.kill()
        self.finish(save, ok=False)
        self.assertNotIn("calendar", os.listdir(kept), "the save was not stopped halfway, so this proves nothing")
        self.assertEqual(sorted(os.listdir(folder + "/versions")), ["a", "b", "c"])
        self.run_program("save", folder, "--pick", "B", "--to", kept)
        self.assertEqual(os.listdir(kept), ["calendar"])
        self.assertEqual(os.path.getsize(kept + "/calendar/pick/big.bin"), 100 * 1024 * 1024)
        self.assertGone(folder)

    def test_to_is_refused_in_a_git_project(self):
        project = self.project()
        folder = self.versions(project)
        self.run_program("save", folder, "--pick", "B", "--to", self.top + "/kept", ok=False)
        self.assertFalse(os.path.exists(self.top + "/kept"))
        self.assertTrue(os.path.isdir(folder + "/versions/a"))


class Places(PrototypeCheck):
    def test_taken_names_get_the_next_number(self):
        project = self.project()
        commit = self.git(project, "rev-parse", "main")
        self.git(project, "branch", "prototype/calendar", "main")
        self.git(self.remote, "branch", "prototype/calendar-2", "main")
        self.git(project, "update-ref", "refs/remotes/origin/prototype/calendar-3", commit)
        folder = self.versions(project)
        expected = self.picked(folder)
        self.assertIn("prototype/calendar-4", self.run_program("save", folder, "--pick", "B"))
        saved = self.saved(self.remote, "prototype/calendar-4")
        self.assertPick(saved, expected, "calendar-4")
        self.assertIn("show-prototype calendar-4\n", saved["prototypes/calendar-4/note.md"].decode())
        self.assertEqual(self.git(project, "rev-parse", "prototype/calendar"), commit)
        self.assertEqual(self.git(self.remote, "rev-parse", "prototype/calendar-2"), commit)

    def test_from_a_linked_worktree_and_a_subfolder(self):
        project = self.project()
        linked = os.path.join(self.top, "linked")
        self.git(project, "worktree", "add", "-q", "-b", "other-work", linked, "main")
        self.write(linked + "/sub/new.txt", "untracked")
        before = self.snapshot(project), self.snapshot(linked)
        folder = self.versions(linked + "/sub")
        self.run_program("save", folder, "--pick", "B", cwd=linked)
        self.assertGone(folder)
        self.assertEqual(self.prototypes(self.remote), ["prototype/calendar"])
        self.assertEqual((self.snapshot(project), self.snapshot(linked)), before)

    def test_project_with_no_commits_yet(self):
        project = os.path.join(self.top, "new")
        self.git(self.top, "init", "-q", project)
        folder = self.versions(project)
        expected = self.picked(folder)
        self.run_program("save", folder, "--pick", "B")
        self.assertPick(self.saved(project), expected)
        self.assertEqual(self.git(project, "symbolic-ref", "HEAD"), "refs/heads/main")

    def test_inherited_git_variables_do_not_redirect_the_save(self):
        project, other = self.project(), self.project(name="other", remote=False)
        before = self.snapshot(project), self.snapshot(other)
        redirect = {"GIT_DIR": other + "/.git", "GIT_WORK_TREE": other, "GIT_INDEX_FILE": other + "/.git/index",
                    "GIT_OBJECT_DIRECTORY": other + "/.git/objects", "GIT_CONFIG_COUNT": "1",
                    "GIT_CONFIG_KEY_0": "core.worktree", "GIT_CONFIG_VALUE_0": other}
        folder = self.versions(project, env=redirect)
        self.run_program("save", folder, "--pick", "B", env=redirect)
        self.assertEqual(self.prototypes(project), ["prototype/calendar"])
        self.assertEqual(self.prototypes(other), [])
        self.assertEqual((self.snapshot(project), self.snapshot(other)), before)

    def test_git_settings_cannot_change_or_drop_files(self):
        project = self.project()
        self.git(project, "config", "core.autocrlf", "true")
        self.git(project, "config", "core.safecrlf", "true")
        self.git(project, "config", "filter.shout.clean", "tr a-z A-Z")
        self.write(project + "/.git/info/attributes", "*.html ident text\n*.js filter=shout\n")
        self.write(project + "/.git/info/exclude", "prototypes/\n")
        before = self.snapshot(project)
        folder = self.versions(project)
        self.write(folder + "/versions/b/.gitattributes", "* text eol=crlf\n")
        self.write(folder + "/versions/b/.gitignore", "*\n")
        expected = self.picked(folder)
        for junk in ("node_modules/x/i.js", "js/__pycache__/x.pyc", ".venv/bin/x", ".DS_Store"):
            self.write(folder + "/versions/b/" + junk, "junk")
        self.run_program("save", folder, "--pick", "B")
        self.assertPick(self.saved(self.remote), expected)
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
                        "save '%s' --rejected" % folder, "push prototype/calendar"):
            self.assertEqual(guard("Bash", command=program + command), 0, command)


class FailedSaves(PrototypeCheck):
    def refused(self, project, folder, *verdict):
        before, versions = self.snapshot(project), tree(folder + "/versions")
        out = self.run_program("save", folder, *(verdict or ("--pick", "B")), ok=False)
        self.assertEqual(tree(folder + "/versions"), versions)
        self.assertNothingSaved(project, before)
        self.assertEqual(self.prototypes(self.remote), [])
        return out

    def test_refusing_commit_hook_keeps_everything(self):
        project = self.project()
        folder = self.versions(project)
        self.hook(project, "pre-commit", "echo 'prototypes are not welcome' >&2\nexit 1\n")
        self.assertIn("prototypes are not welcome", self.refused(project, folder))
        self.refused(project, folder, "--rejected")
        os.remove(project + "/.git/hooks/pre-commit")
        self.run_program("save", folder, "--pick", "B")
        self.assertEqual(self.prototypes(self.remote), ["prototype/calendar"])

    def test_commit_hook_kept_in_the_project_itself_is_not_skipped(self):
        project = self.project()
        folder = self.versions(project)
        for hooks in (".husky", "./tools/git hooks"):
            self.write(os.path.join(project, hooks, "pre-commit"), "#!/bin/sh\necho 'found a password'\nexit 1\n", 0o755)
            self.git(project, "config", "core.hooksPath", hooks)
            self.assertIn("found a password", self.refused(project, folder))

    def test_files_shared_between_versions_are_not_lost(self):
        project = self.project()
        folder = self.versions(project)
        self.write(folder + "/versions/shared/theme.css", "p{}")
        self.assertIn("shared", self.refused(project, folder))

    def test_commit_hook_that_changes_the_pick_keeps_everything(self):
        project = self.project()
        folder = self.versions(project)
        for change in ("echo changed > prototypes/calendar/pick/js/app.js\ngit add -f prototypes\n",
                       "echo extra > extra.txt\ngit add -f extra.txt\n", "git rm -qrf --cached prototypes/calendar/pick/js\n"):
            self.hook(project, "pre-commit", change)
            self.refused(project, folder)

    def test_branch_that_cannot_be_made_keeps_everything(self):
        project = self.project()
        folder = self.versions(project)
        self.git(project, "branch", "prototype")
        self.assertIn("rename", self.refused(project, folder))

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
        self.assertEqual(self.saved(self.remote)["prototypes/calendar/pick/extra"], b"js/app.js")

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

    def test_stopped_or_killed_save_can_be_run_again(self):
        stop = KILL_SAVE.replace("-9", "-TERM") + "sleep 5\n"
        published = 'if [ "$1" = committed ] && grep -q "refs/heads/prototype/calendar$"; then %s fi\n' % KILL_SAVE
        for hook, body in (("pre-commit", stop), ("pre-commit", KILL_SAVE), ("post-commit", KILL_SAVE),
                           ("reference-transaction", published), ("pre-push", KILL_SAVE)):
            with self.subTest(hook=hook, body=body):
                project = self.project(name="p%d" % time.time_ns())
                before = self.snapshot(project)
                folder = self.versions(project)
                versions, expected = tree(folder + "/versions"), self.picked(folder)
                self.hook(project, hook, body)
                self.run_program("save", folder, "--pick", "B", ok=None)
                self.assertEqual(tree(folder + "/versions"), versions)
                if body == stop:
                    self.assertNothingSaved(project, before)
                os.remove(project + "/.git/hooks/" + hook)
                time.sleep(0.5)
                self.run_program("save", folder, "--pick", "B")
                self.assertGone(folder)
                for where in (project, self.remote):
                    self.assertEqual(self.prototypes(where), ["prototype/calendar"])
                    self.assertPick(self.saved(where), expected)
                self.assertEqual(self.snapshot(project), before)

    def test_killed_save_run_again_with_another_pick_keeps_that_pick(self):
        project = self.project()
        folder = self.versions(project)
        expected = self.picked(folder, "c")
        self.hook(project, "pre-push", KILL_SAVE)
        self.run_program("save", folder, "--pick", "B", ok=None)
        os.remove(project + "/.git/hooks/pre-push")
        self.run_program("save", folder, "--pick", "C")
        self.assertPick(self.saved(self.remote, "prototype/calendar-2"), expected, "calendar-2")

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
        self.assertEqual(self.prototypes(self.remote), ["prototype/calendar"])


class Pushes(PrototypeCheck):
    def test_failed_push_is_reported_and_can_be_tried_again(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        expected = self.picked(folder)
        os.rename(self.remote, self.remote + ".away")
        out = self.run_program("save", folder, "--pick", "B")
        self.assertIn("not on GitHub yet", out)
        self.assertGone(folder)
        self.assertPick(self.saved(project), expected)
        retry = out[out.index("To try again:"):].splitlines()[1].strip()
        self.assertIn("not on GitHub yet", self.run_program("push", "prototype/calendar", cwd=project, ok=False))
        os.rename(self.remote + ".away", self.remote)
        done = subprocess.run(retry, shell=True, cwd=self.top, env=self.env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertPick(self.saved(self.remote), expected)
        self.run_program("push", "prototype/calendar", cwd=project)
        self.assertEqual(self.snapshot(project), before)

    def test_refusing_push_hook_is_not_skipped(self):
        project = self.project()
        folder = self.versions(project)
        self.hook(project, "pre-push", "echo 'no pushing today' >&2\nexit 1\n")
        out = self.run_program("save", folder, "--pick", "B")
        self.assertIn("not on GitHub yet", out)
        self.assertIn("no pushing today", out)
        self.assertGone(folder)
        self.assertEqual(self.prototypes(self.remote), [])

    def test_push_never_overwrites_another_prototype(self):
        project = self.project()
        os.rename(self.remote, self.remote + ".away")
        self.run_program("save", self.versions(project), "--pick", "B")
        os.rename(self.remote + ".away", self.remote)
        self.git(self.remote, "branch", "prototype/calendar", "main")
        self.run_program("push", "prototype/calendar", cwd=project, ok=False)
        self.assertEqual(self.git(self.remote, "rev-parse", "prototype/calendar"), self.git(self.remote, "rev-parse", "main"))

    def test_only_a_saved_prototype_can_be_pushed(self):
        project = self.project()
        for branch in ("my-work", "prototype/missing", "prototype/../my-work", "+prototype/x", "--all"):
            self.run_program("push", branch, cwd=project, ok=False)
        self.assertEqual(self.git(self.remote, "for-each-ref", "--format=%(refname)"), "refs/heads/main")

    def test_never_asks_for_a_password(self):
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
        self.git(project, "remote", "set-url", "origin", "http://127.0.0.1:%d/x.git" % server.server_port)
        asked = self.top + "/asked"
        self.write(self.top + "/ask", "#!/bin/sh\ntouch '%s'\necho x\n" % asked, 0o755)
        self.git(project, "config", "core.askPass", self.top + "/ask")
        ask = {"GIT_ASKPASS": self.top + "/ask", "SSH_ASKPASS": self.top + "/ask"}
        self.assertIn("not on GitHub yet", self.run_program("save", self.versions(project), "--pick", "B", env=ask))
        self.assertFalse(os.path.exists(asked))


class ChatsEnding(PrototypeCheck):
    def test_killed_chat_deletes_its_versions_and_saves_nothing(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        os.chmod(folder + "/versions/a", 0o500)
        self.chat.kill()
        self.assertGone(folder, seconds=10)
        self.assertNothingSaved(project, before)
        self.assertEqual(self.prototypes(self.remote), [])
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
        expected = self.picked(folder)
        self.hook(project, "pre-commit", "touch '%s/saving'\nsleep 4\n" % self.top)
        save = self.popen("save", folder, "--pick", "B")
        self.wait_for(self.top + "/saving")
        self.end_chat(self.chat)
        self.start(project, name="next", chat=self.open_chat())
        self.assertIn("still running", self.run_program("save", folder, "--pick", "A", ok=False))
        self.finish(save)
        self.assertGone(folder)
        self.assertPick(self.saved(self.remote), expected)
        self.assertEqual(self.snapshot(project), before)

    def test_chat_that_ends_together_with_its_save_leaves_nothing(self):
        project = self.project()
        before = self.snapshot(project)
        folder = self.versions(project)
        self.hook(project, "post-commit", KILL_SAVE + "kill -9 %d\n" % self.chat.pid)
        self.run_program("save", folder, "--pick", "B", ok=None)
        self.assertGone(folder, seconds=10)
        self.assertNothingSaved(project, before)

    def test_two_chats_saving_the_same_name_at_once(self):
        project = self.project()
        before = self.snapshot(project)
        self.hook(project, "pre-commit", "sleep 1\n")
        chats = [(self.versions(project, chat=chat), pick) for chat, pick in ((self.chat, "A"), (self.open_chat(), "B"))]
        picks = [self.picked(folder, pick.lower()) for folder, pick in chats]
        for save in [self.popen("save", folder, "--pick", pick) for folder, pick in chats]:
            self.finish(save)
        self.assertEqual(self.prototypes(project), ["prototype/calendar", "prototype/calendar-2"])
        self.assertEqual(self.prototypes(self.remote), ["prototype/calendar", "prototype/calendar-2"])
        first = self.saved(self.remote)
        order = picks if b"alpha" in first["prototypes/calendar/pick/index.html"] else picks[::-1]
        self.assertPick(first, order[0])
        self.assertPick(self.saved(self.remote, "prototype/calendar-2"), order[1], "calendar-2")
        self.assertEqual(self.git(self.remote, "rev-list", "--count", "prototype/calendar-2"), "1")
        self.assertEqual(self.snapshot(project), before)

    def wait_for(self, path):
        deadline = time.time() + 20
        while not os.path.exists(path):
            self.assertLess(time.time(), deadline, "timed out waiting for " + path)
            time.sleep(0.05)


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
        return self.saved(project)["prototypes/calendar/note.md"].decode()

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
        self.assertIn("show-prototype calendar", self.part(note, "Open it again"))
        self.assertLessEqual(len(note.splitlines()), 45)

    def test_note_never_invents_a_reason(self):
        self.assertEqual(self.part(self.note_after("--pick", "B", why=""), "Why it won over A and C"), "No reason given")
        note = self.note_after("--rejected", why=None)
        self.assertEqual(self.part(note, "What was wrong"), "No reason given")
        note = self.note_after("--rejected", why="All too busy")
        self.assertEqual(self.part(note, "What was wrong"), "All too busy")
        self.assertIn("- B (Board): rejected, deleted", note.splitlines())

    def open_by_hand(self, note):
        commands = [row.strip() for row in self.part(note, "Open it again").splitlines() if row.startswith("    ")]
        self.assertEqual(commands[0], "show-prototype calendar")
        before = self.snapshot(self.saved_project)
        self.write(self.top + "/browser", "#!/bin/sh\necho \"$1\" > '%s/opened'\n" % self.top, 0o755)
        done = subprocess.run(["sh", "-c", "\n".join(commands[1:])], cwd=self.saved_project, capture_output=True, text=True,
                              env=dict(self.env, BROWSER=self.top + "/browser", TMPDIR=self.top))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.snapshot(self.saved_project), before)
        return done.stdout

    def test_command_in_the_note_opens_the_pick(self):
        self.open_by_hand(self.note_after("--pick", "B"))
        with open(self.top + "/opened") as handle:
            page = handle.read().strip()[len("file://"):]
        with open(page) as handle:
            self.assertIn("bravo-wins", handle.read())

    def test_extra_run_command_runs_in_the_pick(self):
        self.assertIn("`let b` | done", self.open_by_hand(self.note_after("--pick", "B", run="echo '`'$(cat js/app.js)'` | done'")))

    def test_user_text_cannot_break_the_note(self):
        program = load_program()
        for nasty in ("a\n## Decision\n\nC (Evil)\n", "**Date:** 1999-01-01", "`x` | y | ```", "1. one", "- two", "# $date ${why} %s",
                      "\\ back\\slash \\_", "<!-- a --> <script>", "a b\x00c\r\nd", "None of them", "snake_case &lt; ~~x~~ [a](b)", "x\ud83dy"):
            with self.subTest(text=nasty):
                version = {"letter": "B", "name": nasty[:60], "outcome": nasty}
                note = self.note_after("--pick", "B", question=nasty, why=nasty, real=nasty, fake=nasty,
                                       versions=[version, dict(version, letter="A")])
                shown = " ".join(re.sub("[\x00-\x1f \ud83d]", " ", nasty).split())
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
