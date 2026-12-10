#!/usr/bin/env python3
"""Run a one-set Verification Layer with unittest and leave a Run Record.

    python3 <start>/record_run.py [--twice] [--task <task id>] [--limit <seconds>]

Copied unchanged into a project as <start>/record_run.py, where <start> is the folder unittest discovers from and
the project root is its parent. It runs exactly what `python3 -m unittest discover -s <start> -t .` runs, prints
unittest's own output, and then writes <evidence folder>/run-record.json and a copy in <evidence folder>/runs/,
in the format of cross-verification's templates/run-record.md. It only listens to results: no Check runs
differently because of it. Exit 0 when unittest would exit 0, else 1.
RUN_RECORD_PATH=<file> in the environment writes the record there only, for a caller that reads it.
Python 3.9 standard library only.
"""

import argparse
import functools
import glob
import hashlib
import inspect
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime
from fnmatch import fnmatch
from pathlib import Path

START = Path(__file__).resolve().parent
ROOT = START.parent

WORDS = {"pass": "passed", "fail": "failed", "could-not-run": "could not run", "needs-human": "needed your eye"}
LABEL = re.compile(r"plan (\d+) · (\d+(?:\.\d+)*)")


class TimedOut(BaseException):
    """A BaseException, so a Check's own `except Exception` cannot swallow the time limit."""


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def git(*args, binary=False):
    proc = subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True, text=not binary)
    return proc.stdout if proc.returncode == 0 else None


def check_id(test):
    if isinstance(test, unittest.loader._FailedTest):
        return test._testMethodName.replace(".", "/") + ".py"
    cls = type(test)
    return "%s.py::%s.%s" % (cls.__module__.replace(".", "/"), cls.__qualname__, test._testMethodName)


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def describe(test):
    """The Check's Catches: and Misses: docstring lines."""
    doc = inspect.getdoc(getattr(test, test._testMethodName, None)) or ""
    found = {}
    for line in doc.splitlines():
        for key in ("Catches", "Misses"):
            if line.strip().startswith(key + ":") and key not in found:
                found[key] = line.strip()[len(key) + 1:].strip()
    return found.get("Catches", ""), found.get("Misses", "")


def own_message(exc):
    text = str(exc)
    return text.split(" : ", 1)[1] if " : " in text else text


def detail(exc):
    filename = getattr(exc, "filename", None) if isinstance(exc, OSError) else None
    return filename if filename else str(exc)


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


def error_outcome(err, limit):
    kind, exc, tb = err
    if kind is TimedOut:
        return "could-not-run", "timed out: over %g seconds" % limit, ""
    if kind is FileNotFoundError and from_subprocess(tb) and exc.filename and "/" not in str(exc.filename):
        return "could-not-run", "missing tool: %s" % exc.filename, ""
    return "could-not-run", "crashed: %s: %s" % (kind.__name__, detail(exc)), ""


def failure_outcome(err):
    message = own_message(err[1])
    if message.startswith("needs-human:"):
        return "needs-human", "", message
    return "fail", "", message[:300]


class RecordResult(unittest.TextTestResult):
    def __init__(self, *args, limit, **kwargs):
        super().__init__(*args, **kwargs)
        self.limit = limit
        self.outcomes = {}
        self.timing = {}
        self.fixtures = {}

    def startTest(self, test):
        self.timing[check_id(test)] = (now(), time.monotonic())
        signal.setitimer(signal.ITIMER_REAL, self.limit)
        super().startTest(test)

    def stopTest(self, test):
        signal.setitimer(signal.ITIMER_REAL, 0)
        ran_at, began = self.timing[check_id(test)]
        self.timing[check_id(test)] = (ran_at, round(time.monotonic() - began, 3))
        super().stopTest(test)

    def note(self, test, outcome):
        self.outcomes.setdefault(check_id(getattr(test, "test_case", test)), outcome)

    def fixture(self, test, outcome):
        hit = re.fullmatch(r"(setUpClass|setUpModule) \((.+)\)", str(test))
        if hit:
            self.fixtures[hit.group(2)] = outcome + (hit.group(1),)

    def addSuccess(self, test):
        self.note(test, ("pass", "", ""))
        super().addSuccess(test)

    def addExpectedFailure(self, test, err):
        self.note(test, ("pass", "", ""))
        super().addExpectedFailure(test, err)

    def addUnexpectedSuccess(self, test):
        self.note(test, ("fail", "", "passed but was marked as expected to fail"))
        super().addUnexpectedSuccess(test)

    def addFailure(self, test, err):
        self.note(test, failure_outcome(err))
        super().addFailure(test, err)

    def addError(self, test, err):
        if isinstance(test, unittest.suite._ErrorHolder):
            self.fixture(test, error_outcome(err, self.limit))
        elif isinstance(test, unittest.loader._FailedTest):
            self.note(test, ("could-not-run", "crashed: " + str(err[1]).strip().splitlines()[-1], ""))
        else:
            self.note(test, error_outcome(err, self.limit))
        super().addError(test, err)

    def addSkip(self, test, reason):
        if isinstance(test, unittest.suite._ErrorHolder):
            self.fixture(test, skip_outcome(reason))
        else:
            self.note(test, skip_outcome(reason))
        super().addSkip(test, reason)

    def addSubTest(self, test, subtest, err):
        if err is not None:
            failed = issubclass(err[0], test.failureException)
            self.note(test, failure_outcome(err) if failed else error_outcome(err, self.limit))
        super().addSubTest(test, subtest, err)

    def outcome(self, test):
        """(result, reason, message) of one collected Check, a fixture's failure if it never started."""
        found = self.outcomes.get(check_id(test))
        if found:
            return found
        cls = type(test)
        for owner in ("%s.%s" % (cls.__module__, cls.__qualname__), cls.__module__):
            if owner in self.fixtures:
                result, reason, message, where = self.fixtures[owner]
                return result, (reason + " in " + where) if reason.startswith("crashed:") else reason, message
        return "could-not-run", "crashed: never ran", ""


def on_alarm(signum, frame):
    raise TimedOut()


def run_once(tests, limit):
    runner = unittest.TextTestRunner(resultclass=functools.partial(RecordResult, limit=limit))
    result = runner.run(unittest.TestSuite(tests))
    return result, {check_id(t): result.outcome(t) for t in tests}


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


def entry(test, outcome, timing, commit, rows):
    cid = check_id(test)
    result, reason, message = outcome
    row = rows.get(cid, {})
    evidence = row.get("Evidence", "")
    if result == "needs-human":
        evidence = picture_folder(message) or evidence
        date = said_yes(cid, row)
        if date:
            result, reason = "pass", "you said yes on %s" % date
    ran_at, seconds = timing.get(cid, (now(), 0.0))
    catches, misses = ("", "") if isinstance(test, unittest.loader._FailedTest) else describe(test)
    return {"id": cid, "result": result, "reason": reason, "message": message, "evidence": evidence,
            "seconds": seconds, "ran_at": ran_at, "commit": commit, "catches": catches, "misses": misses}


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


def main():
    parser = argparse.ArgumentParser(prog="record_run.py", description="Run the layer and leave a Run Record.")
    parser.add_argument("--twice", action="store_true", help="run again in reverse order; a changed result is untrusted")
    parser.add_argument("--task", help="run only the Checks labelled with this Task, keeping every other entry")
    parser.add_argument("--limit", type=float, default=300, help="seconds each Check may run (default 300)")
    args = parser.parse_args()

    os.chdir(str(ROOT))
    sys.path[0] = str(ROOT)
    sys.dont_write_bytecode = True
    signal.signal(signal.SIGALRM, on_alarm)

    started_at = datetime.now().astimezone()
    started = started_at.isoformat(timespec="seconds")
    commit = (git("rev-parse", "HEAD") or "").strip()
    changed, digest = fingerprint() if commit else ([], "")
    rows = map_rows()
    evidence = evidence_folder()
    record_path = Path(os.environ["RUN_RECORD_PATH"]) if os.environ.get("RUN_RECORD_PATH") else evidence / "run-record.json"
    previous = json.loads(record_path.read_text(encoding="utf-8")) if record_path.is_file() else {}

    tests = list(flatten(unittest.TestLoader().discover(START.name, top_level_dir=".")))
    if args.task:
        wanted = {cid for cid, row in rows.items()
                  if any(LABEL.fullmatch(l) and LABEL.fullmatch(l).group(2) == args.task for l in labels(row))}
        tests = [t for t in tests if check_id(t) in wanted]
        if not tests:
            print("No Check in %s is labelled with Task %s." % (START, args.task), file=sys.stderr)
            return 1

    result, outcomes = run_once(tests, args.limit)
    timing, ok = dict(result.timing), result.wasSuccessful()
    if args.twice:
        again, second = run_once(list(reversed(tests)), args.limit)
        ok = ok and again.wasSuccessful()
        for cid, first in outcomes.items():
            if second[cid][0] != first[0]:
                outcomes[cid] = ("untrusted", "%s, then %s" % (WORDS[first[0]], WORDS[second[cid][0]]), "")

    ran = [entry(t, outcomes[check_id(t)], timing, commit, rows) for t in tests]
    if args.task:
        checks = {e["id"]: e for e in previous.get("checks", [])}
        checks.update({e["id"]: e for e in ran})
        checks = list(checks.values())
        whole_run = previous.get("whole_run", "")
    else:
        checks, whole_run = ran, started
    record = {"format": 1, "project": ROOT.name, "commit": commit, "files": {"changed": changed, "fingerprint": digest},
              "started": started, "finished": now(), "whole_run": whole_run,
              "command": "python3 " + " ".join(sys.argv), "checks": checks}

    text = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    write_atomic(record_path, text)
    if not os.environ.get("RUN_RECORD_PATH"):
        ignore(evidence)
        stamp = started_at.strftime("%Y%m%d-%H%M%S") + ("-" + commit[:7] if commit else "")
        write_atomic(evidence / "runs" / (stamp + ".json"), text)
    print("Run Record: %s" % os.path.relpath(str(record_path), str(ROOT)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
