"""Whole-run proof of Task 39.1 (plan/plan-39/task-1.md, Final Verification items 3 and 4).

    python3 test/cross_verification/plan_39_whole_run.py [<project root>] [--no-checker]

Runs the project's whole layer twice, one after the other: first plainly, `python3 -m unittest discover -s test -t .`,
then through the Layer File's `Run all` (only its `python3 test/record_run.py` part with --no-checker, for sample
projects that have no check-coverage-maps). It passes (exit 0) only when the second run:
* ran exactly the Checks unittest collects, one Run Record entry each, in the order collected;
* gave every Check the result of the plain run (FAIL -> fail or needs-human; ERROR -> could-not-run as a crash, a
  missing tool, a timeout or a failed class or module fixture; the rest -> pass, or could-not-run as a skip, as
  many as the plain run skipped, or fail for each unexpected success), with the same unittest summary and exit code;
* left test/evidence/run-record.json and exactly one new copy in its runs/ folder, holding the same record;
* left `git status --porcelain` as it was just before it ran.

It is not a `test_*.py` file, so discovery never collects it: a Check that ran this project's whole layer from inside
that layer would start itself again without end. It refuses to run inside a run it started (exit 2). The judge runs it
by hand, in the background, on the project root; it takes as long as two whole runs. Evidence goes to
test/evidence/cross-verification/plan_39_whole_run/ (a sample's to a sample-<folder>/ under it).
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
RUN_ALL = "python3 test/record_run.py && skills/cross-verification/tools/check-coverage-maps test"
GUARD = "PLAN_39_WHOLE_RUN_ROOT"
LIST = ("import unittest as u; l = u.TestLoader(); w = lambda s: [x for t in s for x in (w(t) if isinstance(t, "
        "u.TestSuite) else [t])]; [print(type(t).__module__ + '.' + type(t).__qualname__ + '|' + t._testMethodName) "
        "for t in w(l.discover('test', top_level_dir='.'))]")


def layer_value(text, key):
    hit = re.search(r"^\*\*%s:\*\* *`?([^`\n]+?)`?\s*$" % re.escape(key), text, re.M)
    return hit.group(1).strip() if hit else None


def run(command, cwd, env, shell=False):
    proc = subprocess.run(command, cwd=cwd, env=env, shell=shell, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, stdin=subprocess.DEVNULL)
    return proc.returncode, proc.stdout


def summary(output):
    """unittest's summary lines, without the time it took."""
    return [re.sub(r" in [\d.]+s$", "", l) for l in output.splitlines() if re.match(r"^(Ran \d+ tests? in|OK\b|FAILED\b)", l)]


def counts(output):
    hit = None
    for hit in re.finditer(r"^(?:OK|FAILED)(?: \((.*)\))?$", output, re.M):
        pass
    found = {}
    if hit and hit.group(1):
        for part in hit.group(1).split(", "):
            key, _, value = part.partition("=")
            found[key] = int(value)
    return found


def headers(output, by_dotted, by_class, by_module):
    """Check ids unittest's plain output names under FAIL: and ERROR:, and those of failed class or module fixtures."""
    failed, errored, fixture = set(), set(), {}
    for kind, name, where in re.findall(r"^(FAIL|ERROR): (\w+) \(([\w.]+)\)", output, re.M):
        if name in ("setUpClass", "tearDownClass") and where in by_class:
            for check in by_class[where]:
                fixture[check] = name
            continue
        if name in ("setUpModule", "tearDownModule") and where in by_module:
            for check in by_module[where]:
                fixture[check] = name
            continue
        dotted = where if where.endswith("." + name) else where + "." + name
        check = by_dotted.get(dotted)
        if check is None:
            continue
        (failed if kind == "FAIL" else errored).add(check)
    return failed, errored, fixture


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    no_checker = "--no-checker" in argv
    root = os.path.abspath(args[0] if args else PROJECT)
    if os.environ.get(GUARD) == root:
        print("refused: this proof is already running on %s, and running it again from inside would never end" % root)
        return 2
    evidence = os.path.join(PROJECT, "test", "evidence", "cross-verification", "plan_39_whole_run")
    if root != PROJECT:
        evidence = os.path.join(evidence, "sample-" + os.path.basename(root))
    os.makedirs(evidence, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env[GUARD] = root
    problems, notes = [], []

    def save(name, text):
        with open(os.path.join(evidence, name), "w", encoding="utf-8") as handle:
            handle.write(text)

    layer_path = os.path.join(root, "test", "coverage", "layer.md")
    layer = open(layer_path, encoding="utf-8").read() if os.path.isfile(layer_path) else ""
    run_all = layer_value(layer, "Run all") or ""
    notes.append("Run all: %s" % run_all)
    if root == PROJECT and run_all != RUN_ALL:
        problems.append("expected the Layer File's Run all to be `%s`, found `%s`" % (RUN_ALL, run_all))
    if not run_all.startswith("python3 test/record_run.py"):
        problems.append("expected Run all to start with `python3 test/record_run.py`, found `%s`" % run_all)
    command = "python3 test/record_run.py" if no_checker else run_all
    folder = (layer_value(layer, "Evidence") or "test/evidence/").rstrip("/")
    record_path = os.path.join(root, folder, "run-record.json")
    runs = os.path.join(root, folder, "runs")

    code, listing = run([sys.executable, "-c", LIST], root, env)
    collected, by_dotted, by_class, by_module = [], {}, {}, {}
    for line in listing.splitlines():
        if "|" not in line:
            continue
        qual, name = line.split("|", 1)
        module = qual
        while module and not os.path.isfile(os.path.join(root, module.replace(".", "/") + ".py")):
            module = module.rpartition(".")[0]
        check = "%s.py::%s.%s" % (module.replace(".", "/"), qual[len(module) + 1:], name)
        collected.append(check)
        by_dotted[qual + "." + name] = check
        by_class.setdefault(qual, []).append(check)
        by_module.setdefault(module, []).append(check)
    save("collected.txt", "\n".join(collected) + "\n")
    if code != 0 or not collected:
        problems.append("could not list the Checks unittest collects:\n%s" % listing[-2000:])

    plain_code, plain = run([sys.executable, "-m", "unittest", "discover", "-s", "test", "-t", "."], root, env)
    save("plain-output.txt", plain)

    status = lambda: run(["git", "status", "--porcelain", "--untracked-files=all"], root, env)[1]
    before = status()
    copies_before = set(os.listdir(runs)) if os.path.isdir(runs) else set()
    runner_code, runner = run(command, root, env, shell=True)
    save("runner-output.txt", runner)
    after = status()
    save("git-status.txt", "before:\n%s\nafter:\n%s" % (before, after))
    if after != before:
        problems.append("expected git status --porcelain unchanged by the run, found before:\n%s\nafter:\n%s"
                        % (before, after))

    record = {}
    if not os.path.isfile(record_path):
        problems.append("expected %s/run-record.json after the run, found none" % folder)
    else:
        record = json.load(open(record_path, encoding="utf-8"))
        save("run-record.json", json.dumps(record, indent=1, ensure_ascii=False))
    copies = sorted((set(os.listdir(runs)) if os.path.isdir(runs) else set()) - copies_before)
    if len(copies) != 1:
        problems.append("expected one new copy in %s/runs/, found %r" % (folder, copies))
    elif record and json.load(open(os.path.join(runs, copies[0]), encoding="utf-8")) != record:
        problems.append("expected the copy %s to hold the same record" % copies[0])

    entries = record.get("checks", [])
    ids = [e.get("id") for e in entries]
    if ids != collected:
        missing = [c for c in collected if c not in ids]
        extra = [i for i in ids if i not in collected]
        problems.append("expected one entry per collected Check in the order collected (%d), found %d; missing %r; "
                        "not collected %r" % (len(collected), len(ids), missing[:50], extra[:50]))
    by_id = {e.get("id"): e for e in entries}

    failed, errored, fixture = headers(plain, by_dotted, by_class, by_module)
    plain_counts = counts(plain)
    wrong = []
    for check in collected:
        entry = by_id.get(check)
        if entry is None:
            continue
        result, reason = entry.get("result"), entry.get("reason", "")
        if check in fixture:
            ok = result == "could-not-run" and reason.startswith("crashed:") and reason.endswith(" in " + fixture[check])
        elif check in errored:
            ok = result == "could-not-run" and re.match(r"(crashed|missing tool|timed out):", reason)
        elif check in failed:
            ok = result in ("fail", "needs-human")
        else:
            ok = result == "pass" or (result == "could-not-run" and re.match(r"(skipped|missing tool):", reason)) or (
                result == "fail" and entry.get("message") == "passed but was marked as expected to fail")
        if not ok:
            plain_said = ("ERROR in " + fixture[check]) if check in fixture else (
                "ERROR" if check in errored else "FAIL" if check in failed else "ok, skipped or expected failure")
            wrong.append("%s: plain run %s, record %s %r" % (check, plain_said, result, reason))
    if wrong:
        problems.append("expected every entry to match the plain run, found %d that do not:\n  %s"
                        % (len(wrong), "\n  ".join(wrong[:100])))
    others = [c for c in collected if c not in failed and c not in errored and c not in fixture and c in by_id]
    skipped = [c for c in others if by_id[c].get("result") == "could-not-run"]
    unexpected = [c for c in others if by_id[c].get("result") == "fail"]
    if len(skipped) != plain_counts.get("skipped", 0):
        problems.append("expected %d skipped entries, as the plain run skipped, found %d"
                        % (plain_counts.get("skipped", 0), len(skipped)))
    if len(unexpected) != plain_counts.get("unexpected successes", 0):
        problems.append("expected %d unexpected successes, found %d" % (plain_counts.get("unexpected successes", 0),
                                                                       len(unexpected)))
    if summary(runner) != summary(plain):
        problems.append("expected the runner to print the plain run's summary %r, found %r"
                        % (summary(plain), summary(runner)))
    if (runner_code != 0) != (plain_code != 0):
        problems.append("expected the run to fail exactly when the plain run fails (plain exit %d), found exit %d"
                        % (plain_code, runner_code))

    notes.append("collected %d; plain exit %d, %r; run exit %d" % (len(collected), plain_code, plain_counts, runner_code))
    report = "\n".join(notes + ["", "PROBLEMS:" if problems else "OK: the run with the Run Record agrees with the plain run"]
                       + ["✗ " + p for p in problems]) + "\n"
    save("report.txt", report)
    print(report)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
