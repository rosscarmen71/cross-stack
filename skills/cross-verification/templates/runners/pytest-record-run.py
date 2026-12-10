"""pytest plugin that runs a one-set Verification Layer as pytest always does and leaves a Run Record.

    python3 -m pytest -p record_run <the project's own pytest arguments>        (with this file's folder on PYTHONPATH)

Copied unchanged into a project as <verification home>/record_run.py. It only listens: it never changes which Checks
run, how they run or what they print, and pytest's own exit code stays pytest's. After the run it writes
<evidence folder>/run-record.json and a copy in <evidence folder>/runs/, in the format of cross-verification's
templates/run-record.md, and prints the last line `Run Record: <path>`.

Options, as environment variables so the project's own command line stays as it is:
    RUN_RECORD_TWICE=1     run every Check a second time, in reverse order; a result that changes is `untrusted`
                           (also `--record-twice`)
    RUN_RECORD_REVERSE=1   collect in reverse order, for a caller that makes the two runs itself
    RUN_RECORD_PATH=<file> write the record there only, for a caller that reads it (check-move does)
Python 3.9 standard library plus pytest.
"""

import glob
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from datetime import datetime
from fnmatch import fnmatch
from pathlib import Path

import pytest
from _pytest.runner import runtestprotocol

START = Path(__file__).resolve().parent
_top = subprocess.run(["git", "-C", str(START), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
ROOT = Path(_top.stdout.strip()) if _top.returncode == 0 and _top.stdout.strip() else START.parent
LABEL = re.compile(r"plan (\d+) · (\d+(?:\.\d+)*)")
WORDS = {"pass": "passed", "fail": "failed", "could-not-run": "could not run", "needs-human": "needed your eye"}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def git(*args, binary=False):
    proc = subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True, text=not binary)
    return proc.stdout if proc.returncode == 0 else None


def evidence_folder():
    layer = START / "coverage" / "layer.md"
    if layer.is_file():
        for line in layer.read_text(encoding="utf-8").splitlines():
            hit = re.fullmatch(r"\*\*Evidence:\*\*\s*`?([^`]+?)`?\s*", line.strip())
            if hit:
                return ROOT / hit.group(1)
    return START / "evidence"


def table_rows(text, heading):
    rows, columns, inside = [], None, False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == heading
            columns = None
        elif inside and line.startswith("|"):
            cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
            if columns is None:
                columns = cells
            elif not set("".join(cells)) <= set("-: "):
                rows.append(dict(zip(columns, cells)))
    return rows


def map_rows():
    """Each Check's row in a Coverage Map, by Check id."""
    rows = {}
    for path in sorted((START / "coverage").glob("*.md")):
        if path.name != "layer.md":
            for row in table_rows(path.read_text(encoding="utf-8"), "## Checks"):
                rows.setdefault(row.get("Check", ""), row)
    return rows


def labels(row):
    return [part.strip() for part in row.get("Labels", "").split(";") if part.strip()]


def task_files(row):
    """The File scope paths of the Check's Task, or None when it has no Task the Road Map names."""
    label = next((LABEL.fullmatch(l) for l in labels(row) if LABEL.fullmatch(l)), None)
    plan = ROOT / "plan" / ("plan-%s.md" % label.group(1)) if label else None
    if not plan or not plan.is_file():
        return None
    scope = None
    for line in plan.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells[0] == "id":
            scope = cells.index("File scope") if "File scope" in cells else None
        elif line.startswith("|") and cells[0] == label.group(2) and scope is not None:
            entries = [e.replace("`", "").strip() for e in cells[scope].split("<br>")]
            return [e for e in entries if e and " " not in e and ("/" in e or "." in e)]
    return None


def changed_since(commit):
    """Every file changed since the commit, committed or not, or None when the commit is unknown."""
    if git("cat-file", "-e", commit + "^{commit}") is None:
        return None
    diff = git("diff", "--name-only", commit) or ""
    new = git("ls-files", "--others", "--exclude-standard") or ""
    return [p for p in (diff + new).splitlines() if p]


def touches(changed, files):
    if files is None:
        return bool(changed)
    return any(p == f or (f.endswith("/") and p.startswith(f)) or fnmatch(p, f) for p in changed for f in files)


def said_yes(check, row):
    """The date of the user's yes that still holds for this needs-human Check, else None."""
    yeses = []
    for path in sorted(glob.glob(str(ROOT / "plan" / "*" / "verdicts" / "needs-human.md"))):
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            rest = line.replace(check, " ") if check in line else None
            date = re.search(r"\b\d{4}-\d{2}-\d{2}\b", rest or "")
            commit = re.search(r"\b[0-9a-f]{7,40}\b", rest or "")
            if rest and re.search(r"\byes\b", rest, re.I) and date and commit:
                yeses.append((date.group(0), commit.group(0)))
    for date, commit in sorted(yeses, reverse=True):
        changed = changed_since(commit)
        if changed is not None and not touches(changed, task_files(row)):
            return date
    return None


def picture_folder(message):
    for word in message.split():
        path = Path(word.strip("`'\"()[]<>,;:"))
        path = path if path.is_absolute() else ROOT / path
        if path.is_file() and ROOT in path.resolve().parents:
            return path.resolve().parent.relative_to(ROOT).as_posix() + "/"
    return None


def fingerprint():
    """SHA-256 of the sorted `git ls-files -s` lines, then each path `git status` lists with its bytes."""
    staged = git("ls-files", "-s")
    status = git("status", "--porcelain", "-z", "--untracked-files=all")
    top = git("rev-parse", "--show-toplevel")
    if staged is None or status is None or top is None:
        return [], ""
    changed, fields = [], status.split("\0")
    i = 0
    while i < len(fields):
        if fields[i]:
            changed.append(fields[i][3:])
            i += 2 if set(fields[i][:2]) & set("RC") else 1
        else:
            i += 1
    changed.sort()
    digest = hashlib.sha256()
    for line in sorted(staged.splitlines()):
        digest.update((line + "\n").encode("utf-8"))
    for path in changed:
        digest.update((path + "\n").encode("utf-8"))
        full = Path(top.strip()) / path
        if full.is_file():
            digest.update(full.read_bytes())
    return changed, digest.hexdigest()


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(dir=str(path.parent), prefix=".run-record-", suffix=".tmp")
    with os.fdopen(handle, "w", encoding="utf-8") as out:
        out.write(data)
    os.replace(temp, str(path))


def ignore(evidence):
    evidence.mkdir(parents=True, exist_ok=True)
    if not (evidence / ".gitignore").exists():
        probe = subprocess.run(["git", "check-ignore", "-q", str(evidence / "run-record.json")], cwd=str(ROOT))
        if probe.returncode == 1:
            (evidence / ".gitignore").write_text("*\n", encoding="utf-8")


class State:
    def __init__(self):
        self.order = []
        self.runs = [{}, {}]
        self.timing = {}
        self.docs = {}
        self.phase = 0
        self.started = None
        self.clock = None


STATE = State()


def check_id(nodeid):
    """The Check as the Coverage Map writes it: the file relative to the project root, then pytest's own `::` path."""
    path, sep, rest = nodeid.partition("::")
    full = Path(path) if os.path.isabs(path) else None
    if full is None:
        return nodeid
    try:
        return os.path.relpath(str(full), str(ROOT)).replace(os.sep, "/") + sep + rest
    except ValueError:
        return nodeid


def item_id(item):
    return check_id(str(item.path) + "::" + item.nodeid.partition("::")[2]) if "::" in item.nodeid else check_id(str(item.path))


def own_message(exc):
    text = str(getattr(exc, "msg", None) or exc)
    return text.split(" : ", 1)[1] if " : " in text else text


def from_subprocess(tb):
    while tb is not None:
        if os.path.basename(tb.tb_frame.f_code.co_filename) == "subprocess.py":
            return True
        tb = tb.tb_next
    return False


def skip_outcome(reason):
    tool = re.fullmatch(r"could not run: (.+?) not found", reason)
    if tool:
        return "could-not-run", "missing tool: %s" % tool.group(1), ""
    return "could-not-run", "skipped: %s" % reason, ""


def error_outcome(excinfo, where):
    exc = excinfo.value
    if isinstance(exc, FileNotFoundError) and from_subprocess(excinfo.tb) and exc.filename and "/" not in str(exc.filename):
        return "could-not-run", "missing tool: %s" % exc.filename, ""
    detail = exc.filename if isinstance(exc, OSError) and getattr(exc, "filename", None) else str(exc)
    detail = str(detail).strip().splitlines()[0] if str(detail).strip() else ""
    return "could-not-run", "crashed: %s: %s%s" % (type(exc).__name__, detail, " in " + where if where != "call" else ""), ""


def failure_outcome(exc):
    message = own_message(exc)
    if message.startswith("needs-human:"):
        return "needs-human", "", message
    return "fail", "", message[:300]


def classify(call, rep):
    """(result, reason, message) this report settles, or None when it settles nothing yet."""
    if hasattr(rep, "wasxfail"):
        if rep.skipped:
            return ("pass", "", "")
        if rep.passed and call.when == "call":
            return ("fail", "", "passed but was marked as expected to fail")
        return None
    if rep.skipped:
        exc = call.excinfo.value if call.excinfo else None
        return skip_outcome(str(getattr(exc, "msg", "") or "").strip())
    if rep.failed:
        exc = call.excinfo.value
        if call.when == "call" and isinstance(exc, (AssertionError, pytest.fail.Exception)):
            return failure_outcome(exc)
        return error_outcome(call.excinfo, call.when)
    if rep.passed and call.when == "call":
        return ("pass", "", "")
    return None


def pytest_addoption(parser):
    parser.addoption("--record-twice", action="store_true", default=False,
                     help="run every Check twice, the second time in reverse order, for the Run Record")


def pytest_configure(config):
    STATE.started = datetime.now().astimezone()
    STATE.clock = time.monotonic()
    STATE.twice = config.getoption("--record-twice") or bool(os.environ.get("RUN_RECORD_TWICE"))


def pytest_collection_modifyitems(config, items):
    if os.environ.get("RUN_RECORD_REVERSE"):
        items.reverse()
    for item in items:
        cid = item_id(item)
        STATE.order.append(cid)
        STATE.docs[cid] = getattr(getattr(item, "obj", None), "__doc__", None) or ""


def pytest_collectreport(report):
    if report.failed:
        cid = check_id(str(ROOT / report.nodeid)) if report.nodeid else "collection"
        STATE.order.append(cid)
        detail = str(report.longrepr).strip().splitlines()[-1] if str(report.longrepr).strip() else "collection failed"
        STATE.runs[0][cid] = ("could-not-run", "crashed: " + detail, "")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    cid = item_id(item)
    seen = STATE.runs[STATE.phase]
    if call.when == "call":
        STATE.timing[cid] = (datetime.now().astimezone().isoformat(timespec="seconds"), round(call.duration, 3))
    found = classify(call, rep)
    if found is None:
        return
    if rep.failed or cid not in seen:
        seen[cid] = found


@pytest.hookimpl(hookwrapper=True)
def pytest_runtestloop(session):
    yield
    if STATE.twice and session.items and not session.shouldstop:
        STATE.phase = 1
        for item in reversed(session.items):
            runtestprotocol(item, nextitem=None, log=False)


def fixture_outcome(first):
    return first or ("could-not-run", "crashed: never ran", "")


def describe(doc):
    found = {}
    for line in doc.splitlines():
        line = line.strip()
        for key in ("Catches", "Misses"):
            if line.startswith(key + ":") and key not in found:
                found[key] = line[len(key) + 1:].strip()
    return found.get("Catches", ""), found.get("Misses", "")


def entry(cid, outcome, commit, rows):
    result, reason, message = outcome
    row = rows.get(cid, {})
    evidence = row.get("Evidence", "")
    if result == "needs-human":
        evidence = picture_folder(message) or evidence
        date = said_yes(cid, row)
        if date:
            result, reason = "pass", "you said yes on %s" % date
    ran_at, seconds = STATE.timing.get(cid, (now(), 0.0))
    catches, misses = describe(STATE.docs.get(cid, ""))
    return {"id": cid, "result": result, "reason": reason, "message": message, "evidence": evidence,
            "seconds": seconds, "ran_at": ran_at, "commit": commit, "catches": catches, "misses": misses}


def pytest_sessionfinish(session, exitstatus):
    started_at = STATE.started
    started = started_at.isoformat(timespec="seconds")
    commit = (git("rev-parse", "HEAD") or "").strip()
    changed, digest = fingerprint() if commit else ([], "")
    rows = map_rows()
    checks = []
    for cid in dict.fromkeys(STATE.order):
        first = fixture_outcome(STATE.runs[0].get(cid))
        if STATE.twice and cid in STATE.runs[1] and STATE.runs[1][cid][0] != first[0]:
            first = ("untrusted", "%s, then %s" % (WORDS.get(first[0], first[0]), WORDS.get(STATE.runs[1][cid][0], "failed")), "")
        checks.append(entry(cid, first, commit, rows))
    record = {"format": 1, "project": ROOT.name, "commit": commit, "files": {"changed": changed, "fingerprint": digest},
              "started": started, "finished": now(), "whole_run": started,
              "command": "python3 -m pytest " + " ".join(session.config.invocation_params.args), "checks": checks}
    text = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    target = os.environ.get("RUN_RECORD_PATH")
    if target:
        write_atomic(Path(target), text)
        record_path = Path(target)
    else:
        evidence = evidence_folder()
        record_path = evidence / "run-record.json"
        ignore(evidence)
        write_atomic(record_path, text)
        stamp = started_at.strftime("%Y%m%d-%H%M%S") + ("-" + commit[:7] if commit else "")
        write_atomic(evidence / "runs" / (stamp + ".json"), text)
    print("\nRun Record: %s" % os.path.relpath(str(record_path), str(ROOT)))
