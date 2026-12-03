"""Run a saved /cross-prototype option the way a person would, from its one-line run command, without touching the
project: the project is copied to a scratch folder first, every file is hashed before and after, and anything the
option writes inside the copy is reported (plan 4, N15). Standard library only.

Used by test/plan_4/test_task_6_sample_run.py; recipe in .claude/skills/verify-cross-skills/features/prototype-options.md.
"""
import hashlib
import os
import re
import shutil
import signal
import subprocess
import tempfile
import time

SKIP_DIRS = {".git", ".cross-worktrees", "__pycache__", "node_modules", "evidence"}
CODE_EXT = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html", ".htm", ".css", ".sh", ".rb", ".go", ".rs",
            ".java", ".swift", ".c", ".h", ".cpp", ".php", ".lua", ".sql", ".svelte", ".vue"}
DATA_EXT = {".json", ".csv", ".tsv", ".txt", ".md", ".yaml", ".yml", ".xml", ".log"}


def project_copy(root):
    """A scratch copy of the project (no .git, worktrees, caches or Evidence). Returns its path."""
    dest = os.path.join(tempfile.mkdtemp(prefix="cross-check-prototype-"), "project")

    def ignore(folder, names):
        return [n for n in names if n in SKIP_DIRS or n == ".DS_Store"]
    shutil.copytree(root, dest, ignore=ignore, symlinks=True)
    return dest


def hashes(root):
    out = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f == ".DS_Store" or f.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            try:
                with open(full, "rb") as handle:
                    out[rel] = hashlib.sha256(handle.read()).hexdigest()
            except OSError:
                out[rel] = None
    return out


def writes(before, after):
    """Files changed, added or removed between two hash maps."""
    return sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))


def is_sample_data(rel):
    """True for sample data: a data file (json, csv, txt, ...) or anything in a folder named like sample/data/fixture."""
    parts = rel.lower().split("/")
    ext = os.path.splitext(rel)[1].lower()
    return ext in DATA_EXT or any(re.match(r"^(sample|samples|data|fixtures?|example-data)$", p) for p in parts[:-1])


def size(option_dir):
    """(non-blank code lines, files, [(file, lines)]) of an option: every file except README.md and sample data
    (plan 4 how Q16). Files that are not text count as files with 0 lines."""
    files, lines = [], 0
    for dirpath, dirnames, filenames in os.walk(option_dir):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in sorted(filenames):
            rel = os.path.relpath(os.path.join(dirpath, f), option_dir).replace(os.sep, "/")
            if f == ".DS_Store" or f.lower() == "readme.md" or is_sample_data(rel):
                continue
            try:
                with open(os.path.join(dirpath, f), encoding="utf-8") as handle:
                    n = sum(1 for l in handle if l.strip())
            except (UnicodeDecodeError, OSError):
                n = 0
            files.append((rel, n))
            lines += n
    return lines, len(files), files


def serve_plan_ports():
    """TCP ports that an already-running serve-plan.py listens on (best effort, via lsof and ps; empty if absent)."""
    try:
        out = subprocess.run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpn"], stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, universal_newlines=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return set()
    ports, pid = set(), None
    for line in out.splitlines():
        if line.startswith("p"):
            pid = line[1:]
        elif line.startswith("n") and pid:
            m = re.search(r":(\d+)$", line)
            if m:
                cmd = subprocess.run(["ps", "-o", "command=", "-p", pid], stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL, universal_newlines=True).stdout
                if "serve-plan.py" in cmd:
                    ports.add(int(m.group(1)))
    return ports


class Run:
    """The outcome of one run command: how it ended, what it printed, the URL or page it offers, what it wrote."""

    def __init__(self, command, cwd):
        self.command, self.cwd = command, cwd
        self.returncode, self.output, self.running, self.urls, self.page = None, "", False, [], None

    @property
    def ok(self):
        return (self.returncode == 0 or self.running) and bool(self.output.strip() or self.page or self.urls)

    def __repr__(self):
        return "Run(%r in %s: rc=%r running=%s urls=%r page=%r, %d chars output)" % (
            self.command, self.cwd, self.returncode, self.running, self.urls, self.page, len(self.output))


def run(command, cwd, env_tmp, wait=15.0, on_running=None):
    """Run `command` in a shell from `cwd`. A command that is still running after `wait` seconds (a server) is kept
    alive while `on_running(run)` is called, then stopped. `open <file>` is never run (it would start the person's own
    browser): its file becomes `run.page`, for the caller to open in headless Chrome."""
    result = Run(command, cwd)
    m = re.match(r"^\s*open\s+(\S+)\s*$", command)
    if m:
        page = os.path.join(cwd, m.group(1).strip("'\""))
        result.page = page if os.path.isfile(page) else None
        result.returncode = 0 if result.page else 1
        result.output = "(not run: `open` hands the page to headless Chrome instead)"
        return result
    env = dict(os.environ, TMPDIR=env_tmp, PYTHONUNBUFFERED="1", BROWSER="true")
    log = tempfile.NamedTemporaryFile(prefix="cross-check-option-", suffix=".log", delete=False)
    proc = subprocess.Popen(command, shell=True, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT,
                            stdin=subprocess.DEVNULL, start_new_session=True)
    deadline = time.time() + wait
    while time.time() < deadline and proc.poll() is None:
        time.sleep(0.25)
    result.returncode = proc.poll()
    result.running = result.returncode is None

    def read_log():
        with open(log.name, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    result.output = read_log()
    found = re.findall(r"https?://(?:127\.0\.0\.1|localhost|0\.0\.0\.0|\[::1?\]|[\w.-]+\.local)(?::\d+)?[^\s'\"<>)]*",
                       result.output)
    # A server that binds every address prints 0.0.0.0 or [::]; a browser reaches it on 127.0.0.1.
    result.urls = [re.sub(r"//(0\.0\.0\.0|\[::\])", "//127.0.0.1", u) for u in found]
    if result.running and not result.urls:
        # "Serving HTTP on :: port 8000" style lines
        m = re.search(r"\bport (\d{2,5})\b", result.output)
        if m:
            result.urls = ["http://127.0.0.1:%s/" % m.group(1)]
    for name in re.findall(r"(\S+\.html?)\b", result.output):
        full = os.path.join(cwd, name)
        if result.page is None and os.path.isfile(full):
            result.page = full
    try:
        if result.running and on_running:
            on_running(result)
    finally:
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait(timeout=5)
            except (OSError, subprocess.SubprocessError):
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except OSError:
                    pass
        result.output = read_log()
        os.unlink(log.name)
    return result
