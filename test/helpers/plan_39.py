"""Shared pieces of plan 39's Checks (plan/plan-39.md; the names come from plan/plan-39/run/contract.md).

A runner is run as a person runs it: its file is copied to `test/record_run.py` in a throwaway copy of a sample
project from test/fixtures/plan-39/, the copy is made a git repo with one commit, and `python3 test/record_run.py`
runs there as its own process. PATH holds this Python as `python3`, then /usr/bin and /bin only, so a tool such as
`wkhtmltopdf` is really missing; PYTHONDONTWRITEBYTECODE and every GIT_ variable are removed, so the runner's own
choices are what is tested. Each Check that runs one names which runner it holds to the contract: the reference
runner in the skill, or this project's copy, `test/record_run.py`.
"""
import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

from test.helpers.base import EVIDENCE, FIXTURES, ROOT, Check, area_of, ensure_evidence_folder, path, read

PLAN = "39"
FIX = os.path.join(FIXTURES, "plan-39")
REFERENCE = "skills/cross-verification/templates/runners/unittest-record-run.py"
PROJECT_RUNNER = "test/record_run.py"
RECORD_TEMPLATE = "skills/cross-verification/templates/run-record.md"
MAP_TEMPLATE = "skills/cross-verification/templates/coverage-map.md"
LAYER_TEMPLATE = "skills/cross-verification/templates/layer.md"
CHECKER = "skills/cross-verification/tools/check-coverage-maps"
SKILL = "skills/cross-verification/SKILL.md"
FROM_SCRATCH = "skills/cross-verification/playbooks/from-scratch.md"
ONE_SET = "skills/cross-verification/playbooks/one-set.md"
FROM_EXISTING = "skills/cross-verification/playbooks/from-existing.md"
RUN_ALL = "python3 test/record_run.py && skills/cross-verification/tools/check-coverage-maps test"

TOP_FIELDS = {"format", "project", "commit", "files", "started", "finished", "whole_run", "command", "checks"}
ENTRY_FIELDS = {"id", "result", "reason", "message", "evidence", "seconds", "ran_at", "commit", "catches", "misses"}
RESULTS = {"pass", "fail", "could-not-run", "untrusted", "needs-human"}
ISO = r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d$"

GIT = ["git", "-c", "user.name=plan39-check", "-c", "user.email=plan39@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false"]

EACH_KIND = [
    "test/booking/test_booking.py::Booking.test_books_a_free_slot",
    "test/booking/test_booking.py::Booking.test_cancel_up_to_2_hours_before",
    "test/booking/test_booking.py::Booking.test_old_guard",
    "test/booking/test_booking.py::Booking.test_reads_the_price_list",
    "test/booking/test_booking.py::Booking.test_slot_clock",
    "test/booking/test_booking.py::Booking.test_waits_forever",
    "test/views/test_views.py::Views.test_calendar_looks_right",
    "test/views/test_views.py::Views.test_pdf_export",
]
CALENDAR = EACH_KIND[6]
PICTURE_FOLDER = "test/evidence/views/test_calendar_looks_right/shots/"

_SCRATCH = []


def scratch_root():
    """One temporary folder per process for project copies that several Checks share, removed at exit."""
    if not _SCRATCH:
        _SCRATCH.append(tempfile.mkdtemp(prefix="cross-check-plan-39-"))
        atexit.register(shutil.rmtree, _SCRATCH[0], True)
    return _SCRATCH[0]


def plain_env(extra=None):
    """The environment a runner gets: this Python first on PATH as `python3`, then /usr/bin:/bin."""
    bin_dir = os.path.join(scratch_root(), "bin")
    if not os.path.isdir(bin_dir):
        os.makedirs(bin_dir)
        os.symlink(sys.executable, os.path.join(bin_dir, "python3"))
    env = {k: v for k, v in os.environ.items()
           if not k.startswith("GIT_") and k not in ("PYTHONDONTWRITEBYTECODE", "CROSS_CHECK_ROOT", "PYTHONPATH")}
    env["PATH"] = os.pathsep.join([bin_dir, "/usr/bin", "/bin"])
    env.update(extra or {})
    return env


def git(cwd, *args, check=True):
    return subprocess.run(GIT + list(args), cwd=cwd, check=check, capture_output=True, text=True,
                          env=plain_env()).stdout


def commit_all(root, message):
    git(root, "add", "-A")
    git(root, "commit", "-qm", message)
    return git(root, "rev-parse", "HEAD").strip()


def load_json(full):
    with open(full, encoding="utf-8") as handle:
        return json.load(handle)


def entries(record):
    return {e.get("id"): e for e in record.get("checks", [])}


class Plan39Check(Check):
    PLAN = PLAN
    GROUP = "task-1"
    RUNNER = None          # REFERENCE or PROJECT_RUNNER, for a class that runs a runner
    SUFFIX = ""            # keeps the Evidence of the two runner classes apart

    def setUp(self):
        ensure_evidence_folder()
        area = area_of(type(self)) or "plan-39"
        self.evidence_dir = os.path.join(EVIDENCE, area, self._testMethodName + self.SUFFIX)
        if os.path.isdir(self.evidence_dir):
            shutil.rmtree(self.evidence_dir)
        os.makedirs(self.evidence_dir)
        self._log = open(os.path.join(self.evidence_dir, "log.txt"), "w", encoding="utf-8")
        self.note("check: %s.%s" % (type(self).__name__, self._testMethodName))
        self.note("project root read: %s" % ROOT)
        if self.RUNNER:
            self.note("runner: %s" % self.RUNNER)

    # ------------------------------------------------------------------ sample projects

    def runner_text(self):
        full = path(self.RUNNER)
        if not os.path.isfile(full):
            self.fail("expected the runner %s, found no such file" % self.RUNNER)
        with open(full, "rb") as handle:
            return handle.read()

    def project(self, sample, git_repo=True, keep=False):
        """A copy of test/fixtures/plan-39/<sample> with the runner as test/record_run.py, committed once."""
        data = self.runner_text()
        root = tempfile.mkdtemp(prefix="%s-" % sample, dir=scratch_root())
        if not keep:
            self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(os.path.join(FIX, sample), root, dirs_exist_ok=True)
        with open(os.path.join(root, "test", "record_run.py"), "wb") as handle:
            handle.write(data)
        if git_repo:
            git(root, "init", "-q")
            commit_all(root, "sample " + sample)
        return root

    def run_runner(self, root, *args, cwd=None, script="test/record_run.py", timeout=180, label="run"):
        """Runs `python3 <script> <args>` from cwd (the project copy by default). Returns the finished process, whose
        stdout holds stdout and stderr in the order they were written."""
        cwd = cwd or root
        command = ["python3", script] + list(args)
        started = time.time()
        proc = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                              timeout=timeout, env=plain_env(), stdin=subprocess.DEVNULL)
        self.note("$ (cd %s && %s)   exit %d, %.1fs" % (cwd, " ".join(command), proc.returncode,
                                                        time.time() - started))
        self.save("%s-output.txt" % label, proc.stdout)
        return proc

    def record(self, root, evidence="test/evidence", label="record"):
        """The Run Record the run left, saved as Evidence; the Check fails when there is none."""
        full = os.path.join(root, evidence, "run-record.json")
        if not os.path.isfile(full):
            listing = sorted(os.listdir(os.path.join(root, evidence))) if os.path.isdir(os.path.join(root, evidence)) else []
            self.fail("expected %s/run-record.json after the run, found none (the folder holds %r)"
                      % (evidence, listing))
        with open(full, encoding="utf-8") as handle:
            text = handle.read()
        self.save("%s.json" % label, text)
        try:
            return json.loads(text)
        except ValueError as error:
            self.fail("expected %s/run-record.json to be JSON, found %s" % (evidence, error))

    def entry(self, record, check_id):
        found = [e for e in record.get("checks", []) if e.get("id") == check_id]
        self.assertEqual(len(found), 1, "expected one entry for %s, found %d (ids: %r)"
                         % (check_id, len(found), [e.get("id") for e in record.get("checks", [])]))
        return found[0]

    def expect_entry(self, entry, **expected):
        problems = ["%s: expected %r, found %r" % (k, v, entry.get(k)) for k, v in expected.items()
                    if entry.get(k) != v]
        self.note("entry %s\n%s" % (entry.get("id"), json.dumps(entry, indent=2, ensure_ascii=False)))
        self.assertEqual(problems, [], "%s: %s" % (entry.get("id"), "; ".join(problems)))

    _shared = {}

    def shared_run(self, sample, *args):
        """One run of the runner on a fresh copy of sample, shared by every Check of this class that asks for the
        same sample and arguments. Returns (root, process, record)."""
        key = (type(self).__name__, self.RUNNER, sample, args)
        if key not in self._shared:
            root = self.project(sample, keep=True)
            proc = self.run_runner(root, *args, label="shared-run")
            self._shared[key] = (root, proc)
        root, proc = self._shared[key]
        self.save("shared-run-output.txt", proc.stdout)
        return root, proc, self.record(root)


def stdlib_names():
    if hasattr(sys, "stdlib_module_names"):
        return set(sys.stdlib_module_names)
    import pkgutil
    import sysconfig
    stdlib = sysconfig.get_paths()["stdlib"]
    return set(sys.builtin_module_names) | {m.name for m in pkgutil.iter_modules([stdlib, os.path.join(stdlib, "lib-dynload")])}


def table(text, heading):
    """(header cells, rows as dicts) of the first table under `## <heading>`, or (None, [])."""
    lines = (text or "").splitlines()
    start = next((i for i, l in enumerate(lines) if re.match(r"^##\s+%s\s*$" % re.escape(heading), l)), None)
    if start is None:
        return None, []
    header, rows = None, []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        if not line.startswith("|"):
            if header is not None and rows:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
        elif set("".join(cells)) <= set("-: "):
            continue
        else:
            rows.append(dict(zip(header, cells)))
    return header, rows


def layer_value(text, key):
    hit = re.search(r"^\*\*%s:\*\* *`([^`]+)`" % re.escape(key), text or "", re.M)
    return hit.group(1) if hit else None
