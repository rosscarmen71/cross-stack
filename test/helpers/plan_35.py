"""Checks of plan/plan-35.md (Tests one Task at a time: `checks` entries, the Builder Tests place, the hook, the judge).

This project is still filed by plan, so these Checks are filed the old way (plan 35's How). The hook is run as Claude
Code runs it, as its own process with a JSON call on stdin, in a scratch project made from a sample
`verification-layer-paths.txt` and file list of test/fixtures/plan-35/hook/<layout>/. The skills and agents are
Markdown an agent follows, so most Checks read the instruction text an agent reads; what a live run does is proven by
the practice runs (test/cross_execute/plan_35_practice_run.py and the plan-level rows of test/plan-35-coverage.md)."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import FIXTURES, Check, path, section

FIX = os.path.join(FIXTURES, "plan-35")
BASELINE = os.path.join(FIX, "baseline")
HOOK = "agents/hooks/guard-verification-layer.py"
EXECUTE = "skills/cross-execute/SKILL.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
NEW_BRANCH = "skills/cross-execute/playbooks/new-branch.md"
MERGE = "skills/cross-execute/playbooks/merge.md"
BUG_FIX = "skills/cross-execute/playbooks/bug-fix.md"
REFACTOR = "skills/cross-execute/playbooks/refactoring.md"
FEATURE = "skills/cross-execute/playbooks/feature.md"
VERIFICATION = "skills/cross-verification/SKILL.md"
FROM_SCRATCH = "skills/cross-verification/playbooks/from-scratch.md"
FROM_EXISTING = "skills/cross-verification/playbooks/from-existing.md"
ONE_SET = "skills/cross-verification/playbooks/one-set.md"
LAYER_TEMPLATE = "skills/cross-verification/templates/layer.md"
CHECKER = "skills/cross-verification/tools/check-coverage-maps"
HANDLER = "agents/cross-verification-chef/AGENT.md"
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
SUB_CHEF = "agents/cross-execute-sub-chef/AGENT.md"
RUNNER = "agents/cross-runner-chef/AGENT.md"
DEMO_SPEC = "plan/plan-35/demos/01-one-run-task-by-task.spec.md"
SLIDES = "plan/plan-35/demos/01-one-run-task-by-task.slides.html"
BUILDER_LINE = "**Builder Tests:** <command> · <n> passed, <n> failed · <n> new, <n> fail without the work"
WORKTREE = "cross-plan-9-task-1"
AGENTS = {"builder": "cross-execute-sub-chef", "runner": "cross-runner-chef", "Execution Agent": "cross-execute-chef"}


def flat(text):
    """Text with Markdown line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "")


class Plan35Check(Check):
    PLAN = "35"

    def text(self, rel):
        return flat(self.require(rel))

    def part(self, rel, heading, level=None):
        """The body of one heading of a file; the Check fails, naming both, when the heading is missing."""
        body = section(self.require(rel), heading, level)
        if body is None:
            self.note("MISSING heading /%s/ in %s" % (heading, rel))
            self.fail("%s has no heading matching /%s/" % (rel, heading))
        return flat(body)

    def numbered_step(self, body, number):
        """The text of item `number.` of a numbered list in body (up to the next item of the same list)."""
        hit = re.search(r"(?:^|\s)%d\. (.*?)(?=\s\d+\. \*\*|\Z)" % number, body, re.S)
        return hit.group(1) if hit else ""

    def has(self, text, needles, where):
        """Every literal needle is in text (case kept). Records each as Evidence."""
        absent = [n for n in needles if n not in text]
        for n in needles:
            self.note("%-70s %s" % (n[:70], "found" if n in text else "NOT FOUND"))
        self.assertEqual(absent, [], "%s lacks: %s" % (where, " | ".join(absent)))

    def lacks(self, text, needles, where):
        present = [n for n in needles if re.search(n, text, re.I)]
        for n in needles:
            self.note("%-70s %s" % (n[:70], "STILL THERE" if n in present else "gone"))
        self.assertEqual(present, [], "%s still says: %s" % (where, " | ".join(present)))


class HookProject:
    """A scratch project with plan/plan-9/verification-layer-paths.txt and a Task's file list from
    test/fixtures/plan-35/hook/<layout>/, the Plan Branch's worktree and one Task worktree."""

    def __init__(self, check, layout, hook=None):
        self.check = check
        self.hook = hook or path(HOOK)
        self.root = tempfile.mkdtemp(prefix="cross-check-plan-35-hook-")
        check.addCleanup(shutil.rmtree, self.root, True)
        plan = os.path.join(self.root, "plan", "plan-9")
        os.makedirs(os.path.join(plan, "file-scopes"))
        source = os.path.join(FIX, "hook", layout)
        shutil.copy(os.path.join(source, "verification-layer-paths.txt"), plan)
        shutil.copy(os.path.join(source, "file-list.txt"), os.path.join(plan, "file-scopes", WORKTREE + ".txt"))
        self.worktree = os.path.join(self.root, ".cross-worktrees", WORKTREE)
        self.plan_worktree = os.path.join(self.root, ".cross-worktrees", "cross-plan-9")
        for folder in (self.worktree, self.plan_worktree):
            os.makedirs(os.path.join(folder, "builder-tests"))
            os.makedirs(os.path.join(folder, "test", "booking"))
            with open(os.path.join(folder, ".git"), "w") as handle:
                handle.write("gitdir: elsewhere\n")
        check.note("layout %s, paths file:\n%s" % (layout, open(os.path.join(source, "verification-layer-paths.txt")).read()))

    def call(self, who, tool, **tool_input):
        """(exit code, stderr) of the hook for one call by `who` (builder, runner or Execution Agent)."""
        cwd = self.plan_worktree if who == "Execution Agent" else self.worktree
        for key in ("file_path", "path"):
            if key in tool_input and not os.path.isabs(tool_input[key]):
                tool_input[key] = os.path.join(cwd, tool_input[key])
        payload = {"tool_name": tool, "tool_input": tool_input, "cwd": cwd}
        result = subprocess.run([sys.executable, self.hook, AGENTS[who]], input=json.dumps(payload),
                                capture_output=True, text=True)
        shown = {k: (os.path.relpath(v, cwd) if k in ("file_path", "path") else v) for k, v in tool_input.items()}
        self.check.note("%-16s %-5s %-60s -> %d %s" % (who, tool, json.dumps(shown)[:60], result.returncode,
                                                       result.stderr.strip()))
        return result.returncode, result.stderr.strip()
