#!/usr/bin/env python3
"""Hold a prototype's versions while the user tries them, save what is kept, and delete the rest.

    prototype.py start --name calendar --question "How should the calendar look?"
    prototype.py save <folder> --pick B              keep B and a note
    prototype.py save <folder> --pick B --no-code    keep only a note that names B
    prototype.py save <folder> --rejected            keep only a note
    prototype.py push prototype/calendar             try a failed push again

`start` prints a new folder outside the project. Put the versions in its versions/ folder, and
decision.json next to that at the verdict. What is kept goes on a branch of its own,
prototype/<name>, without touching the project's files. When the chat ends without a verdict, a
small background helper deletes the folder. Python 3 standard library only.

A session folder is <root>/<name>-<random>/. Its session.json says who owns it and how far a save got:
    {"made_by": "cross-prototype", "folder": "calendar-1f2e3d4c", "name": "calendar", "question": "...",
     "project": "/path", "owner": {"pid": 123, "started": 1796600000},
     "save": {"project": "/path", "to": null, "date": "2026-12-07", "what": "...",
              "name": "calendar-2", "commit": "<id>", "done": true}}
Files that are kept are held as {path: (git mode, bytes)}.
"""

import argparse
import calendar
import contextlib
import datetime
import fcntl
import itertools
import json
import os
import re
import secrets
import select
import shlex
import shutil
import signal
import stat
import string
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(os.path.realpath(os.environ.get("CROSS_PROTOTYPE_HOME") or os.path.expanduser("~/.cache/cross-prototype")))
TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "note.md"
MADE_BY = "cross-prototype"
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
NOT_KEPT = {"node_modules", "__pycache__", ".venv", ".DS_Store"}
NO_REASON = "No reason given"
NONE_WON = "None of them"
LONGEST = {"question": 200, "why": 400, "real": 400, "fake": 400, "run": 300, "name": 60, "outcome": 200}
CLOCK_DRIFT = 5
KEPT_GIT_VARIABLES = re.compile(r"GIT_((AUTHOR|COMMITTER)_(NAME|EMAIL)|SSH.*|SSL.*|CONFIG_(GLOBAL|SYSTEM|NOSYSTEM)|EXEC_PATH)")


class Failed(Exception):
    """The reason, in words that can be passed on to the user."""


# Running git

def git_environment():
    env = {key: value for key, value in os.environ.items()
           if not key.startswith("GIT_") or KEPT_GIT_VARIABLES.fullmatch(key)}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="", SSH_ASKPASS_REQUIRE="never", GCM_INTERACTIVE="never",
               GIT_EDITOR="true", GIT_OPTIONAL_LOCKS="0")
    env.pop("SSH_ASKPASS", None)
    return env


def git(where, *args, data=b"", timeout=60):
    """Run git in a folder and return its output as bytes. Raises Failed with git's own words."""
    # Output goes to files, because a hook's leftover background process would keep a pipe open. The new
    # session leaves no terminal to ask for a password on, and lets a timeout stop git's children too.
    with tempfile.TemporaryFile() as stdin, tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        stdin.write(data)
        stdin.seek(0)
        try:
            process = subprocess.Popen(["git", "-C", str(where), *map(str, args)], stdin=stdin, stdout=out, stderr=err,
                                       cwd="/", env=git_environment(), start_new_session=True)
        except FileNotFoundError:
            raise Failed("git is not installed on this computer.")
        try:
            code = process.wait(timeout)
        except BaseException as error:
            with contextlib.suppress(ProcessLookupError, PermissionError):
                os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            if isinstance(error, subprocess.TimeoutExpired):
                raise Failed("git %s took longer than %d seconds and was stopped." % (args[0], timeout))
            raise
        out.seek(0)
        err.seek(0)
        output = out.read()
        if code:
            said = (err.read() + output).decode("utf-8", "replace").strip()
            said = re.sub(r"//[^/@\s]+@", "//", said)
            raise Failed(said[-1500:] or "git %s failed without saying why." % args[0])
        return output


def line(output):
    return output.decode("utf-8", "replace").strip()


def has_git(project):
    try:
        git(project, "rev-parse", "--git-dir")
        return True
    except Failed as error:
        if any(os.path.lexists(folder / ".git") for folder in [project, *project.parents]):
            raise Failed("The project uses git, but git cannot read it. %s" % error)
        return False


# The chat that owns a session

def started_at(pid):
    """When a running process started, in seconds since 1970. None when that cannot be told, 0 when it has ended."""
    try:
        os.kill(pid, 0)
    except (ProcessLookupError, OverflowError):
        return 0
    except PermissionError:
        pass
    # ps prints local time, which changes when a laptop travels.
    env = dict(os.environ, TZ="UTC", LC_ALL="C")
    try:
        shown = subprocess.run(["ps", "-o", "stat=,lstart=", "-p", str(pid)], env=env, stdin=subprocess.DEVNULL,
                               capture_output=True, text=True, timeout=10).stdout
        state, when = shown.strip().split(None, 1)
        if state.startswith("Z"):
            return 0
        return calendar.timegm(time.strptime(" ".join(when.split()), "%a %b %d %H:%M:%S %Y"))
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def has_ended(owner):
    now = started_at(owner["pid"])
    return now is not None and abs(now - owner["started"]) > CLOCK_DRIFT


def this_chat():
    pid = os.environ.get("CLAUDE_PID", "")
    if not re.fullmatch(r"[0-9]+", pid) or int(pid) < 2:
        raise Failed("This was not run from a Claude Code chat (CLAUDE_PID is not set), so nothing could "
                     "delete the versions when the chat ends.")
    started = started_at(int(pid))
    if not started:
        raise Failed("The chat's process (CLAUDE_PID %s) could not be found or checked, so nothing could "
                     "delete the versions when the chat ends." % pid)
    return {"pid": int(pid), "started": started}


# Session folders

def write_session(folder, session):
    part = folder / "session.json.part"
    part.write_text(json.dumps(session, indent=1), encoding="utf-8")
    os.replace(part, folder / "session.json")


def load_session(folder):
    """The session of a folder that this program made. Anything else is refused, so it is never deleted."""
    marker = folder / "session.json"
    if not os.path.lexists(folder):
        raise Failed("%s is gone. Either it was already saved, or its chat ended and the versions were deleted. "
                     "Saved prototypes are on the branches named prototype/..." % folder)
    try:
        if folder.parent != ROOT or folder.is_symlink() or marker.is_symlink():
            raise ValueError
        session = json.loads(marker.read_text(encoding="utf-8"))
        owner = session["owner"]
        valid = (session["made_by"] == MADE_BY and session["folder"] == folder.name
                 and NAME.fullmatch(session["name"]) and isinstance(session["project"], str)
                 and type(owner["pid"]) is int and type(owner["started"]) is int
                 and isinstance(session.get("save", {}), dict))
    except (OSError, ValueError, KeyError, TypeError):
        valid = False
    if not valid:
        raise Failed("%s is not a folder that this program made, so it was left alone." % folder)
    return session


@contextlib.contextmanager
def locked(folder):
    """Hold a session, so that nothing else saves or deletes it. The system lets go if this process dies."""
    load_session(folder)
    try:
        handle = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except OSError:
        raise Failed("%s was just deleted." % folder)
    try:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Failed("Another save of this prototype is still running. Wait for it to finish.")
        yield load_session(folder)
    finally:
        os.close(handle)


def remove(path):
    """Delete a file or folder. Links are deleted, never followed."""
    if path.is_symlink() or not path.is_dir():
        with contextlib.suppress(FileNotFoundError):
            path.unlink()
        return
    try:
        shutil.rmtree(path)
    except OSError:
        path.chmod(0o700)
        for folder, children, _ in os.walk(path):
            for child in children:
                if not os.path.islink(os.path.join(folder, child)):
                    os.chmod(os.path.join(folder, child), 0o700)
        shutil.rmtree(path)


def delete_session(folder):
    load_session(folder)
    # session.json goes last: without it, nothing would recognise a half-deleted folder.
    for child in list(folder.iterdir()):
        if child.name != "session.json":
            remove(child)
    remove(folder)


def undo_save(folder, session):
    """Remove whatever an unfinished save left outside and inside the session folder."""
    save = session.get("save")
    if not save:
        return
    if save["to"]:
        remove(Path(save["to"]) / ("." + folder.name))
        return
    remove(folder / "saving")
    for args in (["worktree", "remove", "--force", "--force", folder / "saving"], ["update-ref", "-d", private_ref(folder)]):
        with contextlib.suppress(Failed):
            git(save["project"], *args)


def delete_if_ended(folder):
    """Delete a session whose chat has ended. Returns whether it did."""
    if not has_ended(load_session(folder)["owner"]):
        return False
    with locked(folder) as session:
        undo_save(folder, session)
        delete_session(folder)
    return True


# decision.json and the note

def without_controls(text):
    return re.sub("[\x00-\x1f\x7f-\x9f\u2028\u2029\ud800-\udfff]", " ", text)


def one_line(text):
    return " ".join(without_controls(text).split())


def load_decision(folder):
    path = folder / "decision.json"

    def text(source, key, where, needed=False):
        value = source.get(key, "")
        if not isinstance(value, str):
            raise Failed('%s: "%s" must be text.' % (where, key))
        if key == "run" and len(value.strip().splitlines()) > 1:
            raise Failed('%s: "run" must be one line.' % where)
        value = without_controls(value.strip()) if key == "run" else one_line(value)
        if needed and not value:
            raise Failed('%s: "%s" is missing.' % (where, key))
        if len(value) > LONGEST[key]:
            raise Failed('%s: "%s" is longer than %d characters. The note must fit on one screen.' % (where, key, LONGEST[key]))
        return value

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Failed("There is no decision.json in %s. Write it first." % folder)
    except ValueError as error:
        raise Failed("decision.json cannot be read: %s" % error)
    if not isinstance(raw, dict) or not isinstance(raw.get("versions"), list) or not raw["versions"]:
        raise Failed('decision.json must have a list "versions" with every version that was tried.')
    decision = {key: text(raw, key, "decision.json", key in ("question", "real", "fake"))
                for key in ("question", "why", "real", "fake", "run")}
    decision["versions"] = {}
    for version in raw["versions"]:
        letter = version.get("letter") if isinstance(version, dict) else None
        if not isinstance(letter, str) or not re.fullmatch("[A-Z]", letter) or letter in decision["versions"]:
            raise Failed('decision.json: every version needs its own "letter", from A to Z.')
        where = "decision.json, version " + letter
        decision["versions"][letter] = {"name": text(version, "name", where, True), "outcome": text(version, "outcome", where)}
    return decision


def escape(text):
    """Text that Markdown shows exactly as it was given. parse_note undoes it."""
    return re.sub(r"^(\d*)([-+=.)])", r"\1\\\2", re.sub(r"([\\`*_\[\]<>|#~&])", r"\\\1", text))


def join(words):
    return " and ".join(filter(None, [", ".join(words[:-1]), *words[-1:]]))


def titled(letter, decision):
    return "%s (%s)" % (letter, decision["versions"][letter]["name"])


def render_note(decision, pick, keep_code, name, date, in_git):
    others = [letter for letter in decision["versions"] if letter != pick]
    tried = []
    for letter, version in sorted(decision["versions"].items()):
        if letter == pick:
            result = "picked" if keep_code else "picked, code not kept"
        elif pick:
            result = "not picked, deleted. " + (escape(version["outcome"]) or NO_REASON)
        else:
            result = "rejected, deleted" + (". " + escape(version["outcome"]) if version["outcome"] else "")
        tried.append("- %s: %s" % (escape(titled(letter, decision)), result))

    run = decision["run"]
    if not keep_code:
        open_again = "The code was not kept."
    elif not in_git:
        open_again = "Open `pick/index.html`, next to this note, in a browser."
        if run:
            open_again += " To run it by hand, in the `pick` folder:\n\n    " + run
    else:
        pick_folder = "$d/prototypes/%s/pick" % name
        copy = 'd=$(mktemp -d) && git archive prototype/%s | tar -x -C "$d" && ' % name
        show = 'cd "%s"\n    %s' % (pick_folder, run) if run else 'python3 -m webbrowser "file://%s/index.html"' % pick_folder
        open_again = ("    show-prototype %s\n\nOr by hand, in the project's folder. It opens a temporary copy:\n\n    %s%s"
                      % (name, copy, show))

    return string.Template(TEMPLATE.read_text(encoding="utf-8")).substitute(
        question=escape(decision["question"]), date=date,
        decision=escape(titled(pick, decision)) if pick else NONE_WON,
        why_heading="What was wrong" if not pick else "Why it won" + (" over " + join(sorted(others)) if others else ""),
        why=escape(decision["why"]) or NO_REASON, tried="\n".join(tried),
        real=escape(decision["real"]), fake=escape(decision["fake"]), open_again=open_again).encode("utf-8")


def parse_note(text):
    """{"question", "date", "pick"} of a rendered note, or None for any other text.
    "pick" is such as "B (Board)", or None when every version was rejected."""
    match = re.match(r"# (.+)\n\n\*\*Date:\*\* (\d{4}-\d\d-\d\d)\n\n## Decision\n\n(.+)\n", text.replace("\r\n", "\n"))
    if not match:
        return None
    question, date, decision = match.groups()
    unescape = lambda shown: re.sub(r"\\([^A-Za-z0-9\s])", r"\1", shown)
    return {"question": unescape(question), "date": date, "pick": None if decision == NONE_WON else unescape(decision)}


# What is kept

def read_tree(top):
    """Every file under a folder, except what NOT_KEPT names."""
    files = {}

    def add(folder):
        for entry in os.scandir(folder):
            path = os.path.relpath(entry.path, top)
            if entry.name in NOT_KEPT:
                continue
            if entry.name.lower() == ".git":
                raise Failed("%s is a git repository of its own. Remove its .git first." % folder)
            mode = entry.stat(follow_symlinks=False).st_mode
            if stat.S_ISLNK(mode):
                target = os.readlink(entry.path)
                inside = os.path.realpath(entry.path).startswith(os.path.realpath(top) + os.sep)
                if os.path.isabs(target) or not inside:
                    raise Failed("%s is a link to something outside the version, which would be lost. "
                                 "Replace it with a copy." % entry.path)
                files[path] = ("120000", os.fsencode(target))
            elif stat.S_ISDIR(mode):
                add(entry.path)
            elif stat.S_ISREG(mode):
                files[path] = ("100755" if mode & 0o100 else "100644", Path(entry.path).read_bytes())
            else:
                raise Failed("%s is not an ordinary file, so it cannot be saved." % entry.path)

    add(top)
    return files


def write_tree(top, files):
    for path, (mode, content) in files.items():
        full = top / path
        full.parent.mkdir(parents=True, exist_ok=True)
        if mode == "120000":
            os.symlink(os.fsdecode(content), full)
        else:
            full.write_bytes(content)
            full.chmod(0o755 if mode == "100755" else 0o644)


def cut_switcher(page, letter):
    """The switcher page with every version's block cut out except one. Returns (page, block), or None without that block."""
    kept, block, current, seen = [], [], None, set()
    for row in page.splitlines(keepends=True):
        mark = re.fullmatch(rb"\s*<!-- (end )?version ([A-Z]) -->\s*", row)
        if mark:
            end, found = mark.group(1), mark.group(2).decode()
            if (found != current) if end else (current or found in seen):
                raise Failed("The markers around version %s in versions/index.html are not in order." % found)
            seen.add(found)
            current = found
        if current in (None, letter):
            kept.append(row)
        if current == letter:
            block.append(row)
        if mark and mark.group(1):
            current = None
    if current:
        raise Failed("Version %s in versions/index.html has no end marker." % current)
    return (b"".join(kept), b"".join(block)) if letter in seen else None


def read_pick(folder, letter):
    versions, own = folder / "versions", folder / "versions" / letter.lower()
    page = versions / "index.html"
    for path in (versions, own, page):
        if path.is_symlink():
            raise Failed("%s is a link. Replace it with a copy." % path)
    shared = [entry.name for entry in versions.iterdir()
              if not re.fullmatch("[A-Za-z]|index.html", entry.name) and entry.name not in NOT_KEPT]
    if shared:
        raise Failed("%s would be lost, because only version %s's own folder is kept. Give each version that uses it "
                     "a copy in its own folder." % (join(sorted(shared)), letter))
    own_files = read_tree(own) if own.is_dir() else {}
    cut = cut_switcher(page.read_bytes(), letter) if page.is_file() else None
    if cut is None:
        if "index.html" not in own_files:
            raise Failed("Version %s was not found. It is not in versions/index.html, and there is no %s/index.html."
                         % (letter, own))
        return own_files
    letters = [mark.decode("utf-8", "replace").upper() for mark in
               re.findall(rb"<template\b[^>]*?\sdata-letter\s*=\s*[\"']?\s*([^\"'\s>]+)", cut[0], re.IGNORECASE)]
    if letters != [letter]:
        raise Failed("With only version %s left, versions/index.html would still hold the versions %s. Put every version "
                     "between its own two marker lines, as templates/switcher.html shows." % (letter, join(letters) or "(none)"))
    files = {"index.html": ("100644", cut[0])}
    files.update({"%s/%s" % (letter.lower(), path): entry for path, entry in own_files.items()})
    tag = re.search(rb"<template\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*>", cut[1])
    source = tag and re.search(rb"\sdata-src=[\"']([^\"'?#]+)", tag.group())
    if source and os.path.normpath(os.fsdecode(source.group(1))) not in files:
        raise Failed("Version %s shows %s, which is not in its own folder, so it would not be kept."
                     % (letter, os.fsdecode(source.group(1))))
    return files


def numbered(name):
    return itertools.chain([name], ("%s-%d" % (name, n) for n in itertools.count(2)))


# Saving

def private_ref(folder):
    return "refs/heads/prototype/" + folder.name


def branch_commit(project, branch):
    try:
        return line(git(project, "rev-parse", "--verify", "--quiet", "refs/heads/%s^{commit}" % branch))
    except Failed:
        return None


def has_origin(project):
    try:
        git(project, "remote", "get-url", "origin")
        return True
    except Failed:
        return False


def taken_names(project):
    refs = line(git(project, "for-each-ref", "--format=%(refname)", "refs/heads", "refs/remotes", "refs/tags"))
    if has_origin(project):
        with contextlib.suppress(Failed):
            refs += "\n" + line(git(project, "ls-remote", "--heads", "origin", "prototype/*", timeout=15))
    return {name.lower() for name in re.findall(r"/prototype/([^/\n]+)", refs)}


def read_commit(project, commit):
    rows = [row.split(b"\t", 1) for row in git(project, "ls-tree", "-r", "-z", "--full-tree", commit).split(b"\0") if row]
    blobs = git(project, "cat-file", "--batch", data=b"".join(info.split()[2] + b"\n" for info, _ in rows))
    files, at = {}, 0
    for info, path in rows:
        header_end = blobs.index(b"\n", at)
        size = int(blobs[at:header_end].split()[2])
        files[os.fsdecode(path)] = (info.split()[0].decode(), blobs[header_end + 1:header_end + 1 + size])
        at = header_end + size + 2
    return files


def on_branch(name, files):
    return {"prototypes/%s/%s" % (name, path): entry for path, entry in files.items()}


def commit_checks(project):
    """Git options that make the project's commit checks run in another folder too."""
    try:
        hooks = os.fsdecode(git(project, "config", "--type=path", "--get", "core.hooksPath")).rstrip("\n")
    except Failed:
        return []
    # Git looks for a relative path, such as Husky's, in the folder of the commit, where the project's files are not.
    top = os.fsdecode(git(project, "rev-parse", "--show-toplevel")).rstrip("\n")
    return ["-c", "core.hooksPath=" + os.path.join(top, hooks)]


def commit_files(project, folder, name, files):
    """Commit files, and nothing else, on this session's private branch. Returns the commit."""
    # An empty commit to start from works in every git version, also in a project with no commits yet.
    # Blobs are stored straight from memory, so ignore rules, line-ending settings and filters cannot change them.
    work = folder / "saving"
    tree = line(git(project, "hash-object", "-t", "tree", "-w", "--stdin"))
    start = line(git(project, "-c", "user.name=cross-prototype", "-c", "user.email=cross-prototype@localhost",
                     "commit-tree", tree, "-m", "empty"))
    git(project, "worktree", "add", "--detach", "--no-checkout", work, start)
    git(work, "symbolic-ref", "HEAD", private_ref(folder))
    write_tree(work, files)
    index = [b"%s %s\t%s\0" % (mode.encode(), git(work, "hash-object", "-w", "--stdin", data=content).strip(), os.fsencode(path))
             for path, (mode, content) in files.items()]
    git(work, "update-index", "-z", "--index-info", data=b"".join(index))
    try:
        git(work, *commit_checks(project), "commit", "--quiet", "-m", "chore: save prototype " + name, timeout=300)
    except Failed as error:
        raise Failed("Git, or the project's own commit checks, refused the save:\n%s" % error)
    commit = line(git(work, "rev-parse", "HEAD"))
    if line(git(work, "rev-list", "--count", commit)) != "1":
        raise Failed("The side branch would hold more than the prototype.")
    remove(work)
    git(project, "worktree", "remove", "--force", "--force", work)
    return commit


def save_on_branch(folder, session, kept):
    save = session["save"]
    project, taken = save["project"], taken_names(save["project"])
    if branch_commit(project, "prototype"):
        raise Failed("The project has a branch named \"prototype\", so git cannot make one named \"prototype/...\". "
                     "Ask the user whether they want to rename that branch.")
    for name in numbered(session["name"]):
        if name in taken:
            continue
        commit = commit_files(project, folder, name, on_branch(name, kept(name)))
        # Read the versions again, so that this compares with what is about to be deleted.
        if read_commit(project, commit) != on_branch(name, kept(name)):
            raise Failed("What was saved is not the same as the version that was picked. "
                         "The project's commit checks may have changed the files.")
        save.update(name=name, commit=commit)
        write_session(folder, session)
        # From here a stop signal could leave a saved branch that is reported as not saved.
        on_stop(signal.SIG_IGN)
        problem = None
        try:
            git(project, "update-ref", "--stdin", data=("create refs/heads/prototype/%s %s\ndelete %s %s\n" % (
                name, commit, private_ref(folder), commit)).encode())
        except Failed as error:
            problem = error
        found = branch_commit(project, "prototype/" + name)
        if found == commit:
            undo_save(folder, session)
            return
        on_stop(stop)
        if found is None:
            raise problem or Failed("The side branch could not be made.")
        undo_save(folder, session)


def save_in_folder(folder, session, kept):
    save = session["save"]
    to = Path(save["to"])
    to.mkdir(parents=True, exist_ok=True)
    part = to / ("." + folder.name)
    for name in numbered(session["name"]):
        if os.path.lexists(to / name):
            continue
        remove(part)
        write_tree(part, kept(name))
        # Only the content: some disks cannot store whether a file is a program.
        contents = [{path: content for path, (_, content) in files.items()} for files in (read_tree(part), kept(name))]
        if contents[0] != contents[1]:
            raise Failed("What was saved is not the same as the version that was picked.")
        save["name"] = name
        write_session(folder, session)
        on_stop(signal.SIG_IGN)
        try:
            os.rename(part, to / name)
            return
        except OSError:
            on_stop(stop)
            if not os.path.lexists(to / name):
                raise


def already_saved(save, kept):
    """Whether an earlier run, stopped before it could delete the versions, saved exactly this."""
    name = save.get("name")
    if not name:
        return False
    try:
        if save["to"]:
            return read_tree(Path(save["to"]) / name) == kept(name)
        return (branch_commit(save["project"], "prototype/" + name) == save["commit"]
                and read_commit(save["project"], save["commit"]) == on_branch(name, kept(name)))
    except (Failed, OSError):
        return False


def push_branch(project, branch):
    """Push one branch to origin. Returns why it failed, or None."""
    ref = "refs/heads/" + branch
    try:
        git(project, "push", "--quiet", "--no-follow-tags", "--recurse-submodules=no", "origin", ref + ":" + ref, timeout=60)
        return None
    except Failed as error:
        return str(error)


def push_again(project, branch):
    return "python3 %s push %s --project %s" % (shlex.quote(os.path.abspath(__file__)), branch, shlex.quote(str(project)))


# Commands

def stop(*_):
    raise KeyboardInterrupt("The command was stopped before it finished.")


def on_stop(action):
    for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(number, action)


def project_folder(path):
    project = Path(os.path.realpath(path))
    if not project.is_dir():
        raise Failed("The project folder %s does not exist. Name it with --project." % project)
    return project


def start_helper(folder):
    helper = subprocess.Popen([sys.executable, os.path.abspath(__file__), "watch", str(folder)], cwd="/",
                              env=dict(os.environ, CROSS_PROTOTYPE_HOME=str(ROOT)), stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, start_new_session=True)
    ready, _, _ = select.select([helper.stdout], [], [], 15)
    if not ready or helper.stdout.readline() != b"watching\n":
        helper.kill()
        raise Failed("The helper that deletes the versions when the chat ends did not start.")


def start(args):
    if not NAME.fullmatch(args.name) or len(args.name) > 50:
        raise Failed("The short name may have only lowercase letters, digits and single hyphens between them, "
                     "and at most 50 characters. Such as todo-list-look.")
    if not one_line(args.question):
        raise Failed("The question is empty.")
    project, owner = project_folder(args.project or os.getcwd()), this_chat()
    ROOT.mkdir(parents=True, exist_ok=True)
    ROOT.chmod(0o700)

    leftovers = 0
    for folder in list(ROOT.iterdir()):
        with contextlib.suppress(Failed, OSError):
            leftovers += delete_if_ended(folder)

    folder = ROOT / ("%s-%s" % (args.name, secrets.token_hex(4)))
    try:
        # Another chat's start leaves this folder alone until session.json is there, and then because its owner is alive.
        (folder / "versions").mkdir(parents=True)
        write_session(folder, {"made_by": MADE_BY, "folder": folder.name, "name": args.name,
                               "question": one_line(args.question), "project": str(project), "owner": owner})
        start_helper(folder)
    except BaseException:
        remove(folder)
        raise
    if leftovers:
        print("Deleted %d old prototype%s left behind by chats that have ended." % (leftovers, "s"[leftovers == 1:]), file=sys.stderr)
    print(folder)


def watch(args):
    folder = Path(args.folder)
    load_session(folder)
    print("watching", flush=True)
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)
    tries = 0
    while tries < 600:
        try:
            owner = load_session(folder)["owner"]
        except Failed:
            return
        if has_ended(owner):
            tries += 1
            with contextlib.suppress(Failed, OSError):
                delete_if_ended(folder)
        time.sleep(1)


def save(args):
    folder = Path(os.path.abspath(args.folder))
    folder = Path(os.path.realpath(folder.parent)) / folder.name
    with locked(folder) as session:
        if not session.get("save", {}).get("done"):
            save_kept(args, folder, session)
        finish(folder, session)


def save_kept(args, folder, session):
    decision = load_decision(folder)
    pick = None if args.rejected else args.pick.upper()
    if not args.rejected and pick not in decision["versions"]:
        raise Failed("Version \"%s\" is not in decision.json. It has %s." % (args.pick, join(sorted(decision["versions"]))))
    keep_code = bool(pick) and not args.no_code
    project = project_folder(args.project or session["project"])
    in_git = has_git(project)
    if in_git and args.to:
        raise Failed("This project uses git, so the prototype goes on a side branch. Leave out --to.")
    if not in_git and not args.to:
        raise Failed("This project does not use git, so there is no side branch to save on. Ask the user which folder "
                     "to save in, then run the same command with --to <that folder>.")
    to = Path(os.path.realpath(os.path.expanduser(args.to))) if args.to else None
    if to and ROOT in [to, *to.parents]:
        raise Failed("%s is inside the temporary files, which are deleted. Choose another folder." % to)

    earlier = session.get("save", {})
    date = datetime.date.today().isoformat()

    def kept(name, date=date):
        files = {"note.md": ("100644", render_note(decision, pick, keep_code, name, date, in_git))}
        if keep_code:
            files.update({"pick/" + path: entry for path, entry in read_pick(folder, pick).items()})
        return files

    kept(session["name"])
    undo_save(folder, session)
    if (earlier.get("project"), earlier.get("to")) == (str(project), to and str(to)):
        if already_saved(earlier, lambda name: kept(name, earlier["date"])):
            return

    what = ("version %s and a note of the decision" % titled(pick, decision) if keep_code else
            "only a note, which says that %s was picked. Its code is not kept" % titled(pick, decision) if pick else
            "only a note, which says that every version was rejected")
    session["save"] = {"project": str(project), "to": to and str(to), "date": date, "what": what}
    write_session(folder, session)
    try:
        (save_in_folder if to else save_on_branch)(folder, session, kept)
    except BaseException:
        undo_save(folder, session)
        raise


def finish(folder, session):
    """Push what is saved, delete the temporary files and say what happened. Nothing here can undo the save."""
    on_stop(signal.SIG_IGN)
    save = session["save"]
    said = ["Saved %s." % save["what"]]
    if save["to"]:
        said.append("Folder: %s" % (Path(save["to"]) / save["name"]))
    else:
        branch = "prototype/" + save["name"]
        said.append("Side branch: %s (never merge it)" % branch)
        if has_origin(save["project"]):
            problem = push_branch(save["project"], branch)
            if problem:
                said.append("It is safe on this computer, but it is not on GitHub yet. The reason:\n  %s\nTo try again:\n  %s"
                            % (problem.replace("\n", "\n  "), push_again(save["project"], branch)))
            else:
                said.append("It is on GitHub too.")
        else:
            said.append("It is on this computer only, because the project has no GitHub address (no remote named origin).")
        said.append("The project's own files have not changed.")
    os.sync()
    save["done"] = True
    with contextlib.suppress(OSError):
        write_session(folder, session)
    try:
        delete_session(folder)
        said.append("The temporary files of every version are deleted.")
    except (OSError, Failed) as error:
        said.append("Some temporary files could not be deleted yet (%s). They are deleted when this chat ends." % error)
    print("\n".join(said))


def push(args):
    project = project_folder(args.project or os.getcwd())
    if not args.branch.startswith("prototype/") or not NAME.fullmatch(args.branch[len("prototype/"):]):
        raise Failed("Only a saved prototype can be pushed, such as prototype/calendar.")
    if not has_git(project) or not branch_commit(project, args.branch):
        raise Failed("There is no branch %s in %s." % (args.branch, project))
    if not has_origin(project):
        raise Failed("The project has no GitHub address (no remote named origin).")
    problem = push_branch(project, args.branch)
    if problem:
        raise Failed("%s is safe on this computer, but it is not on GitHub yet. The reason:\n%s\nTo try again:\n%s"
                     % (args.branch, problem, push_again(project, args.branch)))
    print("%s is on GitHub now." % args.branch)


def main():
    parser = argparse.ArgumentParser(prog="prototype.py", description="Hold, save and delete the versions of a prototype.")
    commands = parser.add_subparsers(dest="command", required=True, metavar="{start,save,push}")
    command = commands.add_parser("start", help="make a folder for the versions, and print it")
    command.add_argument("--name", required=True, help="a short name, such as todo-list-look")
    command.add_argument("--question", required=True, help="what the prototype decides")
    command.add_argument("--project", help="the project's folder; this folder when left out")
    command = commands.add_parser("save", help="save what is kept after a verdict, then delete the versions")
    command.add_argument("folder", help="the folder that start printed")
    verdict = command.add_mutually_exclusive_group(required=True)
    verdict.add_argument("--pick", metavar="LETTER", help="the version the user picked")
    verdict.add_argument("--rejected", action="store_true", help="the user rejected every version")
    command.add_argument("--no-code", action="store_true", help="keep only the note, not the picked version")
    command.add_argument("--to", metavar="DIR", help="where to save, for a project without git")
    command.add_argument("--project", help="the project's folder, if it is not the one given to start")
    command = commands.add_parser("push", help="try a failed push again")
    command.add_argument("branch", help="such as prototype/calendar")
    command.add_argument("--project", help="the project's folder; this folder when left out")
    command = commands.add_parser("watch")
    command.add_argument("folder")
    args = parser.parse_args()

    if args.command != "watch":
        on_stop(stop)
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")
    failed = {"start": "Nothing was started. ", "save": "This command saved nothing and deleted nothing. "}.get(args.command, "")
    try:
        {"start": start, "save": save, "push": push, "watch": watch}[args.command](args)
    except (Failed, OSError, KeyboardInterrupt) as error:
        return failed + str(error)


if __name__ == "__main__":
    sys.exit(main())
