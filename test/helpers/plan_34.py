"""Checks of plan/plan-34.md (Tests you can trust).

The skills and agents this plan changes are Markdown an agent follows, so most Checks read the instruction text an
agent reads, through the file a person opens (a skill's SKILL.md, a playbook, an agent definition, a guide). The
pieces with a runtime are reached from outside, as a user or an agent meets them: the guard hook is run as its own
process with the JSON Claude Code sends it, the diagram is opened in headless Chrome, and the sample layer of
Non-negotiable 1 is run with its own runner in a scratch copy. The live behavior (an agent following the skills) is
proven by the practice runs, which need a signed-in test home (see test/plan-34-coverage.md).

Every failure message says what was expected and what was found."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from test.helpers.base import FIXTURES, ROOT, Check, baseline, path, read, run_scoped, section

SKILL = "skills/cross-verification/SKILL.md"
SCRATCH = "skills/cross-verification/playbooks/from-scratch.md"
EXISTING = "skills/cross-verification/playbooks/from-existing.md"
NEVER_WEAKEN = "skills/principle-never-weaken-a-check/SKILL.md"
CATALOGUE = "docs/skill-catalogue.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
HANDLER = "agents/cross-verification-chef/AGENT.md"
HANDLE_TASK = "skills/cross-execute/playbooks/handle-task.md"
HANDLE_VERIFICATION = "skills/cross-execute/playbooks/handle-verification.md"
EXECUTE = "skills/cross-execute/SKILL.md"
PLAN_FILES = "docs/plan-files.md"
JUDGE_PAGE = "docs/judge-decision.md"
JUDGE_SVG = "docs/images/judge-decision.svg"
HOOK = "agents/hooks/guard-verification-layer.py"

TASK_1_FILES = [SKILL, SCRATCH, EXISTING, NEVER_WEAKEN, CATALOGUE]
TASK_2_FILES = [JUDGE, HANDLER, HANDLE_TASK, HANDLE_VERIFICATION, EXECUTE, PLAN_FILES, JUDGE_PAGE, JUDGE_SVG, HOOK]
SAMPLE = os.path.join(FIXTURES, "plan-34", "layers", "unclear")
FINISHED_SAMPLE = os.path.join(FIXTURES, "plan-34", "layers", "finished")
SAMPLE_RUN = [sys.executable, "-m", "unittest", "discover", "-s", "test", "-t", ".", "-p", "check_*.py", "-v"]


def clip(text, limit=400):
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= limit else text[:limit] + " …"


def numbered_item(block, number):
    """The text of the top-level numbered item `<number>. ` of a block, with its indented lines, or None."""
    lines = (block or "").splitlines()
    out, inside = [], False
    for line in lines:
        if re.match(r"^\d+\. ", line):
            if inside:
                break
            inside = line.startswith("%d. " % number)
        elif inside and re.match(r"^#", line):
            break
        if inside:
            out.append(line)
    return "\n".join(out) if out else None


def item_named(block, bold, stop=r"^(\d+\. |\* \*\*|#)"):
    """The numbered item or bullet whose text starts with `**<bold>`, up to the next item, bullet or heading."""
    lines = (block or "").splitlines()
    out = []
    for line in lines:
        if out and re.match(stop, line):
            break
        if not out and re.match(r"^\s*(\d+\.|\*)\s+\*\*" + re.escape(bold), line, re.I):
            out.append(line)
        elif out:
            out.append(line)
    return "\n".join(out) if out else None


def numbers_dropped(line):
    """A line with its leading list number taken out, so an item renumbered by an allowed insertion still matches."""
    return re.sub(r"^(\s*)\d+\.\s", r"\1#. ", line)


def kept_in_order(old_lines, new_lines):
    """Lines of old_lines not found, in order, in new_lines (a renumbered list item counts as found)."""
    new = [numbers_dropped(l) for l in new_lines]
    j, missing = 0, []
    for line in old_lines:
        want = numbers_dropped(line)
        k = j
        while k < len(new) and new[k] != want:
            k += 1
        if k == len(new):
            missing.append(line)
        else:
            j = k + 1
    return missing


class Plan34Check(Check):
    PLAN = "34"

    def text_of(self, rel):
        """The text of a project file; the Check fails, saying what it expected and found, when it is missing."""
        text = read(rel)
        if text is None or not text.strip():
            self.note("MISSING OR EMPTY: %s" % rel)
            self.fail("expected %s to exist with text, found %s" % (rel, "no file" if text is None else "an empty file"))
        return text

    def part(self, found, what, rel):
        if found is None:
            self.note("NOT FOUND: %s in %s" % (what, rel))
            self.fail("expected %s in %s, found no such part" % (what, rel))
        self.note("--- %s in %s ---\n%s" % (what, rel, found))
        return found

    def expect(self, text, needles, where, flags=re.I | re.S):
        """Every regex in needles is found in text; the failure names each missing one and what the text says."""
        absent = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % (needle, ("found: %r" % clip(hit.group(0), 160)) if hit else "NOT FOUND"))
            if not hit:
                absent.append(needle)
        if absent:
            self.fail("expected %s to say: %s; found: %r" % (where, " | ".join(absent), clip(text)))

    def expect_not(self, text, needles, where, flags=re.I | re.S):
        present = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % ("must be gone: " + needle, ("STILL THERE: %r" % clip(hit.group(0), 160)) if hit else "gone"))
            if hit:
                present.append(hit.group(0))
        if present:
            self.fail("expected %s no longer to say: %s; found it still there" % (where, " | ".join(map(repr, present))))

    def sentence_with(self, text, needles, what, rel, flags=re.I | re.S):
        """The first sentence of text in which every regex in needles is found, so a rule's subject and its verdict are
        read together; the Check fails, saying what it expected and found, when no sentence holds them all."""
        for sentence in re.split(r"(?<=[.!?])\s+", text or ""):
            if all(re.search(n, sentence, flags) for n in needles):
                self.note("--- %s in %s ---\n%s" % (what, rel, sentence))
                return sentence
        self.note("NOT FOUND: %s in %s (one sentence naming %s)" % (what, rel, " + ".join(needles)))
        self.fail("expected %s in %s: one sentence naming %s, found no such sentence in %r"
                  % (what, rel, " and ".join(needles), clip(text)))

    # The sample layer of Non-negotiable 1, run as its own project with its own runner.
    def run_sample(self):
        """Run the sample layer in a scratch copy; returns {check name: runner outcome line}, after saving the output."""
        root = tempfile.mkdtemp(prefix="cross-check-plan-34-")
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(SAMPLE, root, dirs_exist_ok=True)
        proc = subprocess.run(SAMPLE_RUN, cwd=root, capture_output=True, text=True, timeout=120)
        out = proc.stdout + proc.stderr
        self.save("sample-run.txt", "$ %s\n%s\nexit %d\n" % (" ".join(SAMPLE_RUN[2:]), out, proc.returncode))
        outcomes = {}
        for name, outcome in re.findall(r"^(test_\w+) \([^)]*\)(?:\n[^\n]*?)? \.\.\. (.+)$", out, re.M):
            outcomes[name] = outcome.strip()
        self.note("sample outcomes: %r" % outcomes)
        want = {"test_prints_hello_sam": r"^ok$", "test_reads_the_name_from_the_command_line": r"^ERROR$",
                "test_logs_each_greeting_with_its_time": r"^skipped 'not written yet'$",
                "test_greeting_passes_the_linter": r"^skipped 'could not run: cross-sample-greeting-linter not found'$",
                "test_greeting_feels_friendly": r"^FAIL$"}
        wrong = {k: outcomes.get(k) for k, v in want.items() if not re.match(v, outcomes.get(k) or "")}
        if wrong:
            self.fail("expected the sample layer to give one pass, one crash, one skip, one missing tool and one "
                      "needs-human, found %r" % wrong)
        return outcomes

    # The sample layer of run-scoped guards (the user's decision of 2026-12-09, plan-34.md Road map evolution).
    def run_finished_sample(self):
        """Run the run-scoped guard sample in a scratch copy and return {check name: runner outcome line}. Fails unless
        the runner shows the exact skip reasons the rule recognizes, `run_scoped` in test/helpers/base.py gives that
        same reason, and the plain skip keeps its own reason."""
        reason = real_run_scoped_reason("999999")
        self.note("test/helpers/base.py run_scoped, for a deleted plan 999999, skips with: %r" % reason)
        if not re.match(r"^run-scoped guard: plan 999999\b", reason or ""):
            self.fail("expected run_scoped in test/helpers/base.py to skip with a reason starting "
                      "'run-scoped guard: plan 999999', found %r" % reason)
        root = tempfile.mkdtemp(prefix="cross-check-plan-34-finished-")
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(FINISHED_SAMPLE, root, dirs_exist_ok=True)
        proc = subprocess.run(SAMPLE_RUN, cwd=root, capture_output=True, text=True, timeout=120)
        out = proc.stdout + proc.stderr
        self.save("finished-sample-run.txt", "$ %s\n%s\nexit %d\n" % (" ".join(SAMPLE_RUN[2:]), out, proc.returncode))
        outcomes = {}
        for name, outcome in re.findall(r"^(test_\w+) \([^)]*\)(?:\n[^\n]*?)? \.\.\. (.+)$", out, re.M):
            outcomes[name] = outcome.strip()
        self.note("finished sample outcomes: %r" % outcomes)
        same = lambda plan: r"^skipped %s$" % re.escape(repr(reason.replace("999999", plan)))
        want = {"test_guard_of_a_done_plan": same("1"), "test_guard_of_a_deleted_plan": same("3"),
                "test_guard_of_a_running_plan": r"^ok$",
                "test_guard_that_skips_itself_while_its_plan_runs": same("2"),
                "test_logs_each_greeting_with_its_time": r"^skipped 'not written yet'$"}
        wrong = {k: outcomes.get(k) for k, v in want.items() if not re.match(v, outcomes.get(k) or "")}
        if wrong:
            self.fail("expected the run-scoped guard sample to give the guards of done plan 1 and deleted plan 3 "
                      "and the self-skip of running plan 2 run_scoped's reason, the guard of plan 2 a pass and the "
                      "plain skip 'not written yet', found %r" % wrong)
        self.note("by the rule: excused = test_guard_of_a_done_plan (plan 1 done), test_guard_of_a_deleted_plan "
                  "(plan 3 deleted); still a failure = test_guard_that_skips_itself_while_its_plan_runs (plan 2 "
                  "approved), test_logs_each_greeting_with_its_time (no run-scoped reason)")
        return outcomes


def real_run_scoped_reason(plan_id):
    """The skip reason `run_scoped` in test/helpers/base.py gives a guard of plan_id (a plan with no file here)."""
    class Probe(unittest.TestCase):
        PLAN = plan_id

        @run_scoped
        def test_probe(self):
            pass

    result = unittest.TestResult()
    Probe("test_probe").run(result)
    return result.skipped[0][1] if result.skipped else None


def run_hook(agent, payload):
    """(exit code, stderr) of the guard hook run as Claude Code runs it, as its own process with JSON on stdin."""
    proc = subprocess.run([sys.executable, path(HOOK), agent], input=json.dumps(payload),
                          capture_output=True, text=True, timeout=30)
    return proc.returncode, proc.stderr
