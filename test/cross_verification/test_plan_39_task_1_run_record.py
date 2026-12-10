"""Task 39.1: every run leaves a Run Record (plan/plan-39/task-1.md; plan/plan-39/demos/05-the-run-record.spec.md;
plan/plan-39/task-1-demos/01-one-run-of-each-kind.spec.md; names, outcome table and exit codes from
plan/plan-39/run/contract.md).

Every Check here runs twice: once on the reference runner in the skill (ReferenceRunner) and once on this project's
copy, test/record_run.py (ProjectRunner). Each runs the runner as a person does, in a throwaway copy of a sample
project from test/fixtures/plan-39/ (test/helpers/plan_39.py says how).
"""
import ast
import datetime
import json
import os
import re
import shutil
import subprocess
import tempfile
import time

from test.helpers.base import ROOT, path
from test.helpers.plan_39 import (CALENDAR, EACH_KIND, ENTRY_FIELDS, ISO, PICTURE_FOLDER, PROJECT_RUNNER, REFERENCE,
                                  RESULTS, TOP_FIELDS, Plan39Check, commit_all, git, load_json, plain_env,
                                  scratch_root, stdlib_names)

BOOKS, CANCEL, OLD_GUARD, PRICES, SLOT_CLOCK, WAITS, _, PDF = EACH_KIND
EDGE = "test/edge/test_edge.py::Outcomes."
LONG = "expected the receipt to read " + "abcdefghij" * 40 + ", found it empty"
WHOLE_RUN_PROOF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan_39_whole_run.py")

# The entry each Check of the sample must leave (task-1 spec Examples), beside the fields every entry has.
EACH_KIND_EXPECTED = {
    BOOKS: dict(result="pass", reason="", message="",
                catches="a free slot that cannot be booked, or is booked for someone else.",
                misses="two people booking the same slot at the same moment.",
                evidence="test/evidence/booking/test_books_a_free_slot/"),
    CANCEL: dict(result="fail", reason="", message="expected cancel allowed at 2h, found refused", catches="",
                 misses=""),
    OLD_GUARD: dict(result="could-not-run", reason="skipped: run-scoped guard of plan 1", message=""),
    PRICES: dict(result="could-not-run", reason="crashed: FileNotFoundError: prices.csv", message=""),
    SLOT_CLOCK: dict(result="untrusted", reason="passed, then failed", message=""),
    WAITS: dict(result="could-not-run", reason="timed out: over 2 seconds", message=""),
    CALENDAR: dict(result="needs-human", reason="", evidence=PICTURE_FOLDER),
    PDF: dict(result="could-not-run", reason="missing tool: wkhtmltopdf", message=""),
}

YES = """# Needs-human answers

| Check | Answer | Date | Commit |
|---|---|---|---|
| %s | yes | 2026-12-20 | %s |
"""


def last_line(output):
    lines = [l for l in output.splitlines() if l.strip()]
    return lines[-1] if lines else ""


def summary_lines(output):
    return [l for l in output.splitlines() if re.match(r"^(Ran \d+ tests? in|OK\b|FAILED\b)", l)]


class RunnerChecks:
    """The Checks both runners must pass. Mixed into ReferenceRunner and ProjectRunner below."""

    def each_kind(self):
        return self.shared_run("each-kind", "--twice", "--limit", "2")

    def edge_cases(self):
        return self.shared_run("edge-cases")

    def write_yes(self, root, commit):
        folder = os.path.join(root, "plan", "plan-1", "verdicts")
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "needs-human.md"), "w") as handle:
            handle.write(YES % (CALENDAR, commit[:7]))

    def append(self, root, rel, text):
        with open(os.path.join(root, rel), "a") as handle:
            handle.write(text)

    def test_standard_library_only(self):
        """Catches: a runner that imports a package a project may not have installed.
        Misses: a package loaded by importlib at run time."""
        tree = ast.parse(self.runner_text())
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and not n.level}
        outside = sorted(names - stdlib_names())
        self.note("imports: %r" % sorted(names))
        self.assertEqual(outside, [], "expected only the standard library, found %r" % outside)

    # -------------------------------------------------------------- task-1 spec: one run of each kind

    def test_twice_run_leaves_the_eight_entries_in_collected_order_and_one_copy(self):
        """Catches: a runner that drops, repeats or reorders Checks, keeps no copy in runs/, or leaves a temporary
        file behind instead of renaming it.
        Misses: whether the copy is written before or after the latest file."""
        root, proc, record = self.each_kind()
        ids = [e.get("id") for e in record.get("checks", [])]
        self.assertEqual(ids, EACH_KIND, "expected the eight Checks in the order unittest collects them, found %r" % ids)
        runs = os.path.join(root, "test", "evidence", "runs")
        copies = sorted(os.listdir(runs)) if os.path.isdir(runs) else []
        self.note("runs/: %r" % copies)
        self.assertEqual(len(copies), 1, "expected one copy in test/evidence/runs/, found %r" % copies)
        stamp = datetime.datetime.fromisoformat(record["started"]).strftime("%Y%m%d-%H%M%S")
        self.assertEqual(copies[0], "%s-%s.json" % (stamp, record["commit"][:7]),
                         "expected the copy to be named <started>-<short commit>.json")
        self.assertEqual(load_json(os.path.join(runs, copies[0])), record, "expected the copy to hold the same record")
        left = sorted(set(os.listdir(os.path.join(root, "test", "evidence")))
                      - {"run-record.json", "runs", ".gitignore", "booking", "views"})
        self.assertEqual(left, [], "expected no other file in test/evidence/ (such as a temporary file), found %r" % left)

    def test_passing_check_is_pass_with_its_catches_and_misses(self):
        """Catches: a passing Check recorded as anything but pass, or its Catches and Misses lines lost or left
        with their label or spaces.
        Misses: a docstring that spreads Catches over two lines."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, BOOKS), **EACH_KIND_EXPECTED[BOOKS])

    def test_failing_assertion_is_fail_with_its_own_message(self):
        """Catches: a failed assertion recorded with unittest's prefix ("False is not true : ...") or a reason, or
        catches and misses invented for a docstring without those lines.
        Misses: messages in other languages than English."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, CANCEL), **EACH_KIND_EXPECTED[CANCEL])

    def test_crash_is_could_not_run_with_what_crashed(self):
        """Catches: a crash recorded as fail or pass, or without its exception type and the missing file's name.
        Misses: the traceback, which the Run Record never holds."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, PRICES), **EACH_KIND_EXPECTED[PRICES])

    def test_skip_is_could_not_run_with_the_skip_reason(self):
        """Catches: a skipped Check counted as a pass or recorded without the skip's own words.
        Misses: a skip decorator on a whole class."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, OLD_GUARD), **EACH_KIND_EXPECTED[OLD_GUARD])

    def test_missing_tool_is_could_not_run_naming_the_tool(self):
        """Catches: a Check whose tool is not installed recorded as a crash, a failure or a pass.
        Misses: a tool that is installed but broken."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, PDF), **EACH_KIND_EXPECTED[PDF])

    def test_check_that_changes_its_result_in_a_twice_run_is_untrusted(self):
        """Catches: a --twice run that keeps only one of two different results, or names them in the wrong order.
        Misses: a Check that changes its result only on a third run."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, SLOT_CLOCK), **EACH_KIND_EXPECTED[SLOT_CLOCK])

    def test_needs_human_check_without_a_yes_waits_for_your_eye(self):
        """Catches: a needs-human Check recorded as a failure or a pass, or pointing at its map cell instead of the
        folder of the picture it saved.
        Misses: whether the picture shows the right thing."""
        _, _, record = self.each_kind()
        entry = self.entry(record, CALENDAR)
        self.expect_entry(entry, **EACH_KIND_EXPECTED[CALENDAR])
        self.assertTrue(str(entry.get("message", "")).startswith("needs-human:"),
                        "expected the message to be the Check's own needs-human line, found %r" % entry.get("message"))

    def test_check_over_the_limit_is_could_not_run_timed_out(self):
        """Catches: a runner without a time limit, or one that records a Check stopped at the limit as a failure.
        Misses: a Check that hangs in C code where a signal cannot reach it."""
        _, _, record = self.each_kind()
        self.expect_entry(self.entry(record, WAITS), **EACH_KIND_EXPECTED[WAITS])

    def test_every_entry_has_every_field_and_nothing_from_the_maps(self):
        """Catches: an entry missing a field, an Area, requirement or label copied in from a Coverage Map, a result
        outside the five words, or times and seconds in another form.
        Misses: whether each seconds value is the real time the Check took."""
        _, _, record = self.each_kind()
        self.assertEqual(set(record), TOP_FIELDS, "expected exactly the top-level fields of demo 05, found %r"
                         % sorted(record))
        problems = []
        for entry in record.get("checks", []):
            if set(entry) != ENTRY_FIELDS:
                problems.append("%s: fields %r" % (entry.get("id"), sorted(entry)))
                continue
            if entry["result"] not in RESULTS:
                problems.append("%s: result %r" % (entry["id"], entry["result"]))
            if entry["result"] in ("pass", "fail") and entry["reason"] != "":
                problems.append("%s: a %s with reason %r" % (entry["id"], entry["result"], entry["reason"]))
            seconds = entry["seconds"]
            if isinstance(seconds, bool) or not isinstance(seconds, (int, float)) or round(seconds, 3) != seconds:
                problems.append("%s: seconds %r" % (entry["id"], seconds))
            if not re.match(ISO, str(entry["ran_at"])):
                problems.append("%s: ran_at %r" % (entry["id"], entry["ran_at"]))
            if entry["commit"] != record.get("commit"):
                problems.append("%s: commit %r" % (entry["id"], entry["commit"]))
            for key in ("reason", "message", "evidence", "catches", "misses"):
                if not isinstance(entry[key], str):
                    problems.append("%s: %s is %r, not text" % (entry["id"], key, entry[key]))
        self.assertEqual(problems, [], "expected every entry to have exactly demo 05's fields, found: %s"
                         % "; ".join(problems))

    def test_top_level_fields_say_what_ran_where_and_when(self):
        """Catches: a record without the project, the full commit, the files at the start, ISO times with a zone,
        the whole run's time or the command line.
        Misses: a clock that is wrong on the machine."""
        root, _, record = self.each_kind()
        head = git(root, "rev-parse", "HEAD").strip()
        problems = []
        expected = {"format": 1, "project": os.path.basename(root), "commit": head,
                    "command": "python3 test/record_run.py --twice --limit 2"}
        problems += ["%s: expected %r, found %r" % (k, v, record.get(k)) for k, v in expected.items()
                     if record.get(k) != v]
        files = record.get("files")
        if not (isinstance(files, dict) and set(files) == {"changed", "fingerprint"} and files["changed"] == []
                and re.fullmatch(r"[0-9a-f]{64}", str(files.get("fingerprint")))):
            problems.append("files: expected {changed: [], fingerprint: <64 hex characters>}, found %r" % files)
        for key in ("started", "finished"):
            if not re.match(ISO, str(record.get(key))):
                problems.append("%s: expected ISO 8601 to the second with a zone, found %r" % (key, record.get(key)))
        if not problems and record["finished"] < record["started"]:
            problems.append("finished %r is before started %r" % (record["finished"], record["started"]))
        if record.get("whole_run") != record.get("started"):
            problems.append("whole_run: expected the started of this whole run, %r, found %r"
                            % (record.get("started"), record.get("whole_run")))
        self.assertEqual(problems, [], "; ".join(problems))

    def test_git_status_prints_nothing_after_a_run(self):
        """Catches: a Run Record, a copy, a temporary file or a bytecode file that git would see, or an Evidence
        folder left without its .gitignore.
        Misses: files a Check itself writes outside the Evidence folder."""
        root, _, _ = self.each_kind()
        status = git(root, "status", "--porcelain", "--untracked-files=all")
        self.save("git-status.txt", status)
        self.assertEqual(status, "", "expected git status --porcelain to print nothing, found:\n%s" % status)
        ignore = os.path.join(root, "test", "evidence", ".gitignore")
        self.assertTrue(os.path.isfile(ignore), "expected the runner to write test/evidence/.gitignore")
        with open(ignore) as handle:
            self.assertIn("*", handle.read().split(), "expected test/evidence/.gitignore to hold *")

    def test_only_the_passing_check_counts_as_passed(self):
        """Catches: a skip, a crash, a missing tool, a timeout, a flaky or a needs-human Check recorded as pass.
        Misses: a Check that passes when it should not, which only its own assertions can catch."""
        _, _, record = self.each_kind()
        passed = [e["id"] for e in record["checks"] if e.get("result") == "pass"]
        self.assertEqual(passed, [BOOKS], "expected only %s to be pass, found %r" % (BOOKS, passed))

    def test_without_twice_the_flaky_check_is_pass_or_fail_never_untrusted(self):
        """Catches: a runner that marks a Check untrusted without running it twice, or changes other entries
        without --twice.
        Misses: nothing about the second run, which this run does not make."""
        root = self.project("each-kind")
        proc = self.run_runner(root, "--limit", "2")
        record = self.record(root)
        self.assertIn(self.entry(record, SLOT_CLOCK).get("result"), ("pass", "fail"))
        for check_id, expected in EACH_KIND_EXPECTED.items():
            if check_id != SLOT_CLOCK:
                self.expect_entry(self.entry(record, check_id), **expected)
        self.assertNotRegex(proc.stdout, r"untrusted")

    def test_task_run_changes_only_that_task_s_entries(self):
        """Catches: a --task run that reruns other Checks, drops their entries, stamps them with the new commit or
        time, or moves whole_run.
        Misses: a Task whose label is written in another form than `plan <p> · <id>`."""
        root = self.project("each-kind")
        self.run_runner(root, "--limit", "2", label="whole")
        before = self.record(root, label="record-whole")
        time.sleep(1.2)
        self.append(root, "README.md", "\nA line added after the whole run.\n")
        second = commit_all(root, "edit the README")
        proc = self.run_runner(root, "--task", "1.2", "--limit", "2", label="task")
        after = self.record(root, label="record-task")
        self.assertIn("Ran 2 tests", proc.stdout, "expected unittest to run only the two Checks of Task 1.2")
        self.assertEqual([e["id"] for e in after["checks"]], [e["id"] for e in before["checks"]],
                         "expected the same entries in the same order")
        changed = {CANCEL, PRICES}
        old = {e["id"]: e for e in before["checks"]}
        problems = []
        for entry in after["checks"]:
            if entry["id"] in changed:
                if entry["ran_at"] == old[entry["id"]]["ran_at"]:
                    problems.append("%s kept its ran_at" % entry["id"])
                if entry["commit"] != second:
                    problems.append("%s: commit %r, expected the new commit %r" % (entry["id"], entry["commit"], second))
            elif entry != old[entry["id"]]:
                problems.append("%s changed: %r -> %r" % (entry["id"], old[entry["id"]], entry))
        if after.get("whole_run") != before.get("whole_run"):
            problems.append("whole_run moved from %r to %r" % (before.get("whole_run"), after.get("whole_run")))
        self.assertEqual(problems, [], "; ".join(problems))
        copies = os.listdir(os.path.join(root, "test", "evidence", "runs"))
        self.assertEqual(len(copies), 2, "expected a copy per run in runs/, found %r" % copies)

    # -------------------------------------------------------------- the needs-human yes

    def test_a_yes_on_an_unchanged_task_makes_the_check_pass(self):
        """Catches: a yes that is ignored, or that a change outside the Check's Task voids.
        Misses: a yes written in another table shape than the line the contract names."""
        root = self.project("each-kind")
        self.write_yes(root, git(root, "rev-parse", "HEAD").strip())
        commit_all(root, "record the yes")
        self.run_runner(root, "--limit", "2", label="with-yes")
        self.expect_entry(self.entry(self.record(root, label="record-yes"), CALENDAR), result="pass",
                          reason="you said yes on 2026-12-20")
        self.append(root, "README.md", "\nAn edit outside Task 1.3.\n")
        self.run_runner(root, "--limit", "2", label="readme-edited")
        self.expect_entry(self.entry(self.record(root, label="record-readme"), CALENDAR), result="pass",
                          reason="you said yes on 2026-12-20")

    def test_a_yes_is_void_once_a_file_of_the_task_changes(self):
        """Catches: a yes kept after the Task's files changed, committed or not.
        Misses: a Task whose File scope names a folder rather than files."""
        root = self.project("each-kind")
        self.write_yes(root, git(root, "rev-parse", "HEAD").strip())
        commit_all(root, "record the yes")
        self.append(root, "src/views/calendar.html", "<p>Week 52</p>\n")
        self.run_runner(root, "--limit", "2", label="uncommitted")
        self.expect_entry(self.entry(self.record(root, label="record-uncommitted"), CALENDAR), result="needs-human",
                          reason="")
        commit_all(root, "change the week view")
        self.run_runner(root, "--limit", "2", label="committed")
        self.expect_entry(self.entry(self.record(root, label="record-committed"), CALENDAR), result="needs-human",
                          reason="")

    def test_with_a_yes_only_the_passing_and_the_approved_check_pass(self):
        """Catches: Non-negotiable 1 broken in the file: anything but the passing Check and the approved
        needs-human Check recorded as pass.
        Misses: how the page draws these results (Task 39.2)."""
        root = self.project("each-kind")
        self.write_yes(root, git(root, "rev-parse", "HEAD").strip())
        commit_all(root, "record the yes")
        self.run_runner(root, "--twice", "--limit", "2")
        record = self.record(root)
        passed = sorted(e["id"] for e in record["checks"] if e.get("result") == "pass")
        self.assertEqual(passed, sorted([BOOKS, CALENDAR]), "expected only %s and %s to be pass, found %r"
                         % (BOOKS, CALENDAR, passed))

    # -------------------------------------------------------------- the run itself

    def test_prints_unittest_s_output_then_the_run_record_line(self):
        """Catches: a runner that hides unittest's own output or does not say where the Run Record is.
        Misses: the colours or verbosity a terminal might add."""
        root = self.project("exit-codes")
        proc = self.run_runner(root)
        self.assertIn("Ran 4 tests", proc.stdout)
        self.assertIn("OK (skipped=1, expected failures=1)", proc.stdout)
        self.assertEqual(last_line(proc.stdout), "Run Record: test/evidence/run-record.json")
        _, each, _ = self.each_kind()
        self.assertIn("FAIL: test_cancel_up_to_2_hours_before (test.booking.test_booking.Booking)", each.stdout)
        self.assertEqual(last_line(each.stdout), "Run Record: test/evidence/run-record.json")

    def test_exit_code_follows_unittest(self):
        """Catches: a runner that exits 0 when a Check failed, exits 1 when unittest would succeed, or ignores the
        second run of --twice.
        Misses: exit codes of the checker after it, which the Layer File's && decides."""
        proc = self.run_runner(self.project("exit-codes"), label="once")
        self.assertEqual(proc.returncode, 0, "expected exit 0 when unittest succeeds (a skip and an expected failure "
                                             "included), found %d" % proc.returncode)
        proc = self.run_runner(self.project("exit-codes"), "--twice", label="twice")
        self.assertEqual(proc.returncode, 1, "expected exit 1 when the second run of --twice fails, found %d"
                         % proc.returncode)
        _, each, _ = self.each_kind()
        self.assertEqual(each.returncode, 1, "expected exit 1 when a Check fails, found %d" % each.returncode)

    def test_evidence_folder_comes_from_the_layer_file(self):
        """Catches: a runner that always writes test/evidence/, or leaves a new Evidence folder seen by git.
        Misses: an Evidence line written without its trailing slash."""
        root = self.project("exit-codes")
        layer = os.path.join(root, "test", "coverage", "layer.md")
        with open(layer) as handle:
            text = handle.read()
        with open(layer, "w") as handle:
            handle.write(text.replace("**Evidence:** test/evidence/", "**Evidence:** test/results/"))
        commit_all(root, "move the Evidence folder")
        proc = self.run_runner(root, label="results")
        self.record(root, evidence="test/results")
        self.assertFalse(os.path.exists(os.path.join(root, "test", "evidence", "run-record.json")),
                         "expected no test/evidence/run-record.json when the Layer File names test/results/")
        self.assertEqual(last_line(proc.stdout), "Run Record: test/results/run-record.json")
        status = git(root, "status", "--porcelain", "--untracked-files=all")
        self.save("git-status.txt", status)
        # The sample's own Check still writes under test/evidence/ok/; only the runner's files are judged here.
        seen = [l for l in status.splitlines() if not l.startswith("?? test/evidence/ok/")]
        self.assertEqual(seen, [], "expected git to see none of the runner's files, found:\n%s" % status)

        root = self.project("exit-codes")
        layer = os.path.join(root, "test", "coverage", "layer.md")
        with open(layer) as handle:
            lines = [l for l in handle.read().splitlines() if not l.startswith("**Evidence:**")]
        with open(layer, "w") as handle:
            handle.write("\n".join(lines) + "\n")
        commit_all(root, "no Evidence line")
        self.run_runner(root, label="no-evidence-line")
        self.record(root, evidence="test/evidence", label="record-default")

    def test_runs_from_any_folder_and_writes_only_in_its_own_project(self):
        """Catches: a runner that discovers or writes relative to the folder it was started from, so a judge in
        another worktree would read the wrong record.
        Misses: a project whose runner sits deeper than one folder below its root."""
        root = self.project("exit-codes")
        elsewhere = tempfile.mkdtemp(prefix="elsewhere-", dir=scratch_root())
        proc = self.run_runner(root, cwd=elsewhere, script=os.path.join(root, "test", "record_run.py"))
        record = self.record(root)
        self.assertEqual(len(record.get("checks", [])), 4, "expected the four Checks of the project the runner is in")
        self.assertEqual(os.listdir(elsewhere), [], "expected nothing written where it was started, found %r"
                         % os.listdir(elsewhere))
        self.assertEqual(last_line(proc.stdout), "Run Record: test/evidence/run-record.json")

    def test_outside_git_it_still_writes_a_record(self):
        """Catches: a runner that crashes or writes nothing outside a git repo.
        Misses: a repo with no commit yet."""
        root = self.project("exit-codes", git_repo=False)
        probe = subprocess.run(["git", "rev-parse", "--git-dir"], cwd=root, capture_output=True, text=True,
                               env=plain_env())
        self.assertNotEqual(probe.returncode, 0, "expected the scratch copy to be outside any git repo")
        self.run_runner(root)
        record = self.record(root)
        self.assertEqual(record.get("commit"), "")
        self.assertEqual(record.get("files"), {"changed": [], "fingerprint": ""})
        self.assertEqual(len(record.get("checks", [])), 4)
        self.assertEqual({e.get("commit") for e in record["checks"]}, {""})

    def test_fingerprint_follows_every_change_since_the_commit(self):
        """Catches: a fingerprint that ignores an uncommitted edit, its bytes, a new file or a commit, or that the
        runner's own ignored files change; and a run that rewrites an old record when nothing ran.
        Misses: whether show-layer computes the same value (Task 39.2)."""
        root = self.project("exit-codes")
        prints = []

        def run(label):
            self.run_runner(root, label=label)
            record = self.record(root, label="record-" + label)
            prints.append((label, record["files"]))
            return record["files"]

        clean = run("clean")
        self.assertEqual(run("clean-again"), clean, "expected the same files and fingerprint with nothing changed")
        latest = os.path.join(root, "test", "evidence", "run-record.json")
        with open(latest, "rb") as handle:
            before = handle.read()
        self.append(root, "README.md", "\nOne more line.\n")
        with open(latest, "rb") as handle:
            self.assertEqual(handle.read(), before, "expected an edit after a run to leave the Run Record alone")
        edited = run("readme-edited")
        self.append(root, "README.md", "And another.\n")
        edited_again = run("readme-edited-again")
        with open(os.path.join(root, "notes.txt"), "w") as handle:
            handle.write("a new file\n")
        with_new = run("new-file")
        git(root, "checkout", "--", "README.md")
        os.remove(os.path.join(root, "notes.txt"))
        restored = run("restored")
        self.append(root, "README.md", "\nCommitted.\n")
        commit_all(root, "a commit")
        committed = run("committed")
        self.note(json.dumps(prints, indent=1))
        self.assertEqual(edited["changed"], ["README.md"])
        self.assertNotEqual(edited["fingerprint"], clean["fingerprint"], "an uncommitted edit must change it")
        self.assertNotEqual(edited_again["fingerprint"], edited["fingerprint"], "the edited bytes must count")
        self.assertIn("notes.txt", with_new["changed"])
        self.assertNotEqual(with_new["fingerprint"], edited_again["fingerprint"], "a new file must count")
        self.assertEqual(restored, clean, "expected the clean fingerprint back once the edits are undone")
        self.assertEqual(committed["changed"], [])
        self.assertNotEqual(committed["fingerprint"], clean["fingerprint"], "a commit must change it")

    # -------------------------------------------------------------- the contract's outcome table

    def test_assertion_message_keeps_only_the_check_s_own_words(self):
        """Catches: a failure message kept with unittest's "1 != 2 : " prefix, or a file the Check names lost.
        Misses: a Check that puts " : " in its own words, whose message is cut at the first one."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_assert_equal_with_a_message"), result="fail", reason="",
                          message="expected one seat, found two")
        self.expect_entry(self.entry(record, EDGE + "test_file_named_in_a_failure"), result="fail", reason="",
                          message="plan/plan-3/task-3-demos/01-cross-plan-revision-loop.html does not exist")

    def test_message_is_cut_at_300_characters(self):
        """Catches: a long message kept whole or cut at another length.
        Misses: nothing about where a sentence breaks."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_long_message"), result="fail", message=LONG[:300])

    def test_expected_and_unexpected_successes(self):
        """Catches: an expected failure recorded as a failure, or an unexpected success counted as passed.
        Misses: nothing else; these are the two outcomes unittest has for expectedFailure."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_expected_failure"), result="pass", reason="", message="")
        self.expect_entry(self.entry(record, EDGE + "test_unexpected_success"), result="fail", reason="",
                          message="passed but was marked as expected to fail")

    def test_skip_naming_a_missing_tool_is_missing_tool(self):
        """Catches: a skip that says a tool is missing recorded as a plain skip.
        Misses: skips that name a tool in other words."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_skipped_for_a_missing_tool"), result="could-not-run",
                          reason="missing tool: pandoc", message="")

    def test_errors_are_crashed_with_their_type_and_detail(self):
        """Catches: a crash without its exception type, a KeyError without its key, or a script run by its path
        mistaken for a missing tool.
        Misses: chained exceptions, of which only the last is named."""
        _, _, record = self.edge_cases()
        for name, reason in (("test_key_error", "crashed: KeyError: 'h1'"),
                             ("test_value_error", "crashed: ValueError: bad price: -3"),
                             ("test_script_by_its_path", "crashed: FileNotFoundError: ./tools/missing-script.sh")):
            with self.subTest(check=name):
                self.expect_entry(self.entry(record, EDGE + name), result="could-not-run", reason=reason, message="")

    def test_fixture_failures_make_their_checks_could_not_run(self):
        """Catches: Checks that never ran because setUpClass or setUpModule failed, left out of the record or
        recorded as passed.
        Misses: a failing tearDownClass after every Check passed."""
        _, _, record = self.edge_cases()
        self.assertEqual(len(record.get("checks", [])), 14, "expected one entry for each of the 14 Checks collected")
        for check_id, reason in (
                ("test/edge/test_edge.py::BrokenFixture.test_first", "crashed: RuntimeError: no database in setUpClass"),
                ("test/edge/test_edge.py::BrokenFixture.test_second", "crashed: RuntimeError: no database in setUpClass"),
                ("test/edge/test_module_fixture.py::Served.test_page", "crashed: RuntimeError: no server in setUpModule")):
            with self.subTest(check=check_id):
                self.expect_entry(self.entry(record, check_id), result="could-not-run", reason=reason)

    def test_failing_subtest_fails_the_check_with_the_first_message(self):
        """Catches: one entry per subtest instead of per Check, or the last failing subtest's message kept.
        Misses: subtests that pass, which leave no trace."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_subtests"), result="fail",
                          message="expected row 2 to add up, found it did not")

    def test_catches_and_misses_come_only_from_the_method_and_evidence_from_the_map(self):
        """Catches: Catches and Misses taken from the class docstring, or an Evidence folder invented for a Check
        no map lists.
        Misses: a map cell that names a folder that does not exist."""
        _, _, record = self.edge_cases()
        self.expect_entry(self.entry(record, EDGE + "test_catches_only_on_the_class"), result="pass", catches="",
                          misses="", evidence="")
        self.expect_entry(self.entry(record, EDGE + "test_assert_equal_with_a_message"),
                          evidence="test/evidence/edge/test_assert_equal_with_a_message/")

    def test_recording_never_changes_how_checks_run(self):
        """Catches: a runner that changes what unittest runs, counts or reports, or its exit code.
        Misses: a Check that behaves differently when it is timed."""
        root, proc, _ = self.edge_cases()
        plain_root = tempfile.mkdtemp(prefix="plain-", dir=scratch_root())
        shutil.copytree(os.path.join(root, "test"), os.path.join(plain_root, "test"),
                        ignore=shutil.ignore_patterns("evidence", "record_run.py"))
        plain = subprocess.run(["python3", "-m", "unittest", "discover", "-s", "test", "-t", "."], cwd=plain_root,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120,
                               env=plain_env({"PYTHONDONTWRITEBYTECODE": "1"}))
        self.save("plain-output.txt", plain.stdout)
        strip = lambda lines: [re.sub(r" in [\d.]+s$", "", l) for l in lines]
        self.assertEqual(strip(summary_lines(proc.stdout)), strip(summary_lines(plain.stdout)),
                         "expected the runner to print unittest's own summary, the same as a plain run")
        self.assertEqual(proc.returncode, plain.returncode, "expected the plain run's exit code")

    def test_whole_run_proof_agrees_on_a_sample(self):
        """Catches: a runner whose record disagrees with a plain unittest run of the same project, checked by the
        same proof the judge runs on this project.
        Misses: Checks of this project that only misbehave in the full run."""
        root = self.project("edge-cases")
        env = plain_env()
        env.pop("PLAN_39_WHOLE_RUN_ROOT", None)
        proc = subprocess.run(["python3", WHOLE_RUN_PROOF, root, "--no-checker"], cwd=root,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300, env=env)
        self.save("proof-output.txt", proc.stdout)
        self.assertEqual(proc.returncode, 0, "expected the whole-run proof to agree, found:\n%s" % proc.stdout[-3000:])


class ReferenceRunner(RunnerChecks, Plan39Check):
    """The reference runner, skills/cross-verification/templates/runners/unittest-record-run.py."""
    RUNNER = REFERENCE
    SUFFIX = "-reference"


class ProjectRunner(RunnerChecks, Plan39Check):
    """This project's runner, test/record_run.py."""
    RUNNER = PROJECT_RUNNER
    SUFFIX = "-project"


class ProofScript(Plan39Check):
    """The whole-run proof can tell a runner that drops a Check from one that does not."""

    def test_whole_run_proof_fails_when_a_runner_drops_a_check(self):
        """Catches: a proof that passes whatever the runner records.
        Misses: a runner that drops a Check only in this project's own run."""
        root = tempfile.mkdtemp(prefix="drop-", dir=scratch_root())
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(os.path.join(ROOT, "test", "fixtures", "plan-39", "edge-cases"), root, dirs_exist_ok=True)
        with open(os.path.join(root, "test", "record_run.py"), "w") as handle:
            handle.write(DROPPING_RUNNER)
        git(root, "init", "-q")
        commit_all(root, "sample")
        env = plain_env()
        env.pop("PLAN_39_WHOLE_RUN_ROOT", None)
        proc = subprocess.run(["python3", WHOLE_RUN_PROOF, root, "--no-checker"], cwd=root,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300, env=env)
        self.save("proof-output.txt", proc.stdout)
        self.assertEqual(proc.returncode, 1, "expected the proof to fail, found exit %d:\n%s"
                         % (proc.returncode, proc.stdout[-3000:]))
        self.assertIn("test/edge/test_edge.py::Outcomes.test_value_error", proc.stdout,
                      "expected the proof to name the dropped Check")


# A runner that runs unittest as usual and then leaves one Check out of its record.
DROPPING_RUNNER = r'''
import json, os, sys, unittest
sys.dont_write_bytecode = True
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
suite = unittest.TestLoader().discover("test", top_level_dir=".")
flat = lambda s: [x for t in s for x in (flat(t) if isinstance(t, unittest.TestSuite) else [t])]
tests = flat(suite)
result = unittest.TextTestRunner().run(suite)
ids = [type(t).__module__.replace(".", "/") + ".py::" + type(t).__qualname__ + "." + t._testMethodName for t in tests]
os.makedirs("test/evidence", exist_ok=True)
with open("test/evidence/.gitignore", "w") as handle:
    handle.write("*\n")
checks = [{"id": i, "result": "pass", "reason": "", "message": "", "evidence": "", "seconds": 0, "ran_at": "",
           "commit": "", "catches": "", "misses": ""} for i in ids if not i.endswith("test_value_error")]
with open("test/evidence/run-record.json", "w") as handle:
    json.dump({"format": 1, "checks": checks}, handle)
print("Run Record: test/evidence/run-record.json")
sys.exit(0 if result.wasSuccessful() else 1)
'''
