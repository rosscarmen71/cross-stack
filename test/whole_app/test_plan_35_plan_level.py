"""Plan-level items of plan/plan-35.md: Must-have 6 (How). The plan's other items are covered by a Task's Checks or by
the practice runs (test/cross_execute/plan_35_practice_run.py), as test/plan-35-coverage.md says."""
import os
import re

from test.helpers.base import missing_in_order, run_scoped
from test.helpers.plan_35 import BASELINE, Plan35Check

START = r"^(\s*)(\d+\.|\*|-) "


def indexes_between(lines, first, last):
    """The index of every line from the first line matching `first` up to (not including) the next line matching
    `last`."""
    out, inside = [], False
    for index, line in enumerate(lines):
        if inside and re.search(last, line):
            break
        if not inside and re.search(first, line):
            inside = True
        if inside:
            out.append(index)
    return out


def lines_between(text, first, last):
    """Every line of text from the first line matching `first` up to (not including) the next line matching `last`."""
    out, inside = [], False
    for line in text.splitlines():
        if inside and re.search(last, line):
            break
        if re.search(first, line):
            inside = True
        if inside:
            out.append(line)
    return out


# For each file the plan changes: the lines the plan names (its Current Delta, How and the Sub-plans), as regexes on
# the old line, or ("between", first, last) for a named block. Only these old lines may go or change.
NAMED = {
    "skills/cross-execute/SKILL.md": [
        r"^3\. \*\*Only a Verification Handler changes the Verification Layer\*\*",           # Non-negotiable 3
        r"^2\. Spawn a fresh Verification Handler", r"^3\. Write `plan/plan-<id>/verification-layer-paths\.txt`",
        r"^1\. \*\*Read the state\.\*\*", r"^2\. \*\*Fix the scope\.\*\*",                    # 3.1.1, 3.1.2
        r"^   \* Never an entry that changes the Verification Layer", r"^7\. \*\*Set the order\.\*\*",
        r"^8\. \*\*Write the queue file\*\*", r"^   \* `sub-agent` for everything else", r"^   \| ",
        r"^   `files` is `Road Map`", r"^\* \*\*File lists\.\*\*", r"^\* \*\*Parallel entries\.\*\*",
        ("between", r"^## Handle An Unlabeled Entry", r"^## Principles")],
    "skills/cross-execute/playbooks/handle-task.md": [
        r"^\* \*\*Never write tests\.\*\*", r"^2\. Run `\./new-branch\.md` to create your branch",
        r"^\* the plan branch, and the name of its own branch"],
    "skills/cross-execute/playbooks/handle-verification.md": [
        r"^- \*\*(Baseline|Checks|Failures|Result):\*\*", r"^4\. \*\*The judge\*\*", r"^The only such entry"],
    "skills/cross-execute/playbooks/new-branch.md": [r"^Run by the Execution Sub-agent that creates the Plan Branch"],
    "skills/cross-execute/playbooks/merge.md": [
        r"^Called by", r"^Two entries that run at the same time", r"^2\. \*\*Resolve only when the fix is clear\*\*",
        r"^4\. \*\*Otherwise undo it\.\*\*"],
    "skills/cross-execute/playbooks/bug-fix.md": [r"^5\. Remove the temporary logging"],
    "skills/cross-execute/playbooks/refactoring.md": [r"^1\. Pin the behavior contract first\."],
    "skills/cross-execute/playbooks/feature.md": [],                                      # a step is inserted only
    "skills/cross-verification/SKILL.md": [
        r"^\* \*\*Required:\*\*", r"^\* Know where Checks, Evidence and the verify skill live",
        r"^1\. Apply `principle-decompose-tasks`", r"^1\. The command that runs the whole layer",
        r"^2\. The path to the Coverage Map"],
    "skills/cross-verification/playbooks/from-scratch.md": [r"^3\. Create the one set\.", r"^4\. If step 1 of the skill"],
    "skills/cross-verification/playbooks/from-existing.md": [r"^3\. If a Coverage Map for this plan already exists"],
    "skills/cross-verification/playbooks/one-set.md": [r"^1\. For every Check that `List all` prints"],
    "skills/cross-verification/templates/layer.md": [],
    "agents/hooks/guard-verification-layer.py": [
        ("between", r"^The Verification Layer's paths come from", r"^An entry's file list"),
        ("between", r"^def load_layer", r"^def load_file_list"), r"^    layer, commands = load_layer",
        ("between", r'^    if tool == "Bash":', r"^    if tool in WRITE_TOOLS:")],
    "agents/cross-verification-chef/AGENT.md": [r"^\* \*\*(Building or extending the layer|One change during a run|"
                                                r"Started inside a Task)\*\*"],
    "agents/cross-execute-chef/AGENT.md": [r"^\* \*\*(You coordinate|You are the only writer)"],
    "agents/cross-judge-chef/AGENT.md": [r"\*\*(Pick the Baseline|Run the whole layer|Compare|Run every failing "
                                         r"Check once more|Classify every failure)\.?\*\*"],          # steps 2, 4 to 7
    "agents/cross-execute-sub-chef/AGENT.md": [r"^A hook enforces part of those rules"],
    "agents/cross-runner-chef/AGENT.md": [r"^You never write tests", r"^You are held to the same rules"],
    "docs/plan-files.md": [r"baseline\.md", r"Checks"],
    "README.md": [r"(?i)check|test|builder|verification handler", r"^\| [TVCEP]\d"],
    "docs/picking-a-skill.md": [r"(?i)check|test|builder"],
    "docs/skill-catalogue.md": [r"(?i)check|test|builder"],
    "docs/principles.md": [r"(?i)builders?\b.*tests?|never write"],
    ".claude/skills/verify-cross-skills/SKILL.md": [r"(?i)verification layer|test|check"],
}

# Altered for plan 40 (Task 40.1): plan 40's Permissions let this guard allow the old lines that plan/plan-40/task-1.md
# (Current Delta and How) replaces, and nothing else, so it holds every other line as before. Found by what they say,
# except ("place", first, last): a block allowed by its place in the file, never by its text, so a line elsewhere with
# the same text as one of the block's lines stays held, and a held line cannot hide inside the block's new version.
PLAN_40_TASK_1 = {
    "README.md": [r"^\| An `arena` or `interrogate` agent a Sub-agent starts",           # the "Who does what" row
                  r"cross-runner-chef/\s+arena and interrogate agents"],                # the folder line
    "agents/cross-execute-chef/AGENT.md": [r"^\| Parallel entries \|"],                 # adds "its helpers"
    "agents/cross-runner-chef/AGENT.md": [r"^description: An agent that an Execution Sub-agent starts for one",
                                          r"^An Execution Sub-agent of one run of `/cross-execute` started you for one"],
    "agents/cross-execute-sub-chef/AGENT.md": [r"^The only agents you may start are one judge"],
    "agents/hooks/guard-verification-layer.py": [
        r"^cross-runner-chef\s+an agent an Execution Sub-agent starts",                 # the docstring's runner lines
        r"^\s+Same rules as cross-execute-sub-chef\. Claude Code does not apply",
        r"^\s+an agent's hook to the agents it starts, so these carry their own\.",
        ("place", r"^def load_file_list\(", r"^def on_file_list\(")],                    # one rule in load_file_list
    "skills/cross-execute/SKILL.md": [r"^\* \*\*Parallel entries\.\*\*"],
    "skills/cross-execute/playbooks/handle-task.md": [r"^\* \*\*One agent of your own at a time\.\*\*"],
    "skills/cross-execute/playbooks/feature.md": [r"^\*\*You own the design\. Plan, review, verify\.\*\*",
                                                  r"^(<n>|\d+)\. Write the code yourself"],
    "skills/cross-execute/playbooks/bug-fix.md": [r"^\*\*You own this task\. Plan, review, verify\.\*\*",
                                                  r"^3\. Plan the fix\."],
    "skills/cross-execute/playbooks/refactoring.md": [r"^5\. Move in small behavior-preserving steps"],
}
for _rel, _rules in PLAN_40_TASK_1.items():
    NAMED[_rel] = NAMED[_rel] + _rules

# Altered for plan 40 (Task 40.2): plan 40's Permissions let this guard allow the old lines plan/plan-40/task-2.md
# changes, and nothing else. Each is one line allowed by its place (a ("place", first, "^") block ends at the line after
# its first), never by its text: step 4.5's pass bullet ("Running out of room."), step 5.4's `Entries` line
# (`T<n>: handover`), step 1.4 (the main agent on a `handover` report) and step 3.2 item 3 (on `handover`).
PLAN_40_TASK_2 = {
    "skills/cross-execute/playbooks/handle-task.md": [
        ("place", r"^   \* \*\*Pass\*\*, or \*\*pass with expected failures\*\*", r"^"),
        ("place", r"^   - \*\*Entries:\*\* T<n>:", r"^")],
    "skills/cross-execute/SKILL.md": [
        ("place", r"^4\. Hand over to the Execution Agent\.", r"^"),
        ("place", r"^3\. \*\*Record every report\.\*\*", r"^")],
}
for _rel, _rules in PLAN_40_TASK_2.items():
    NAMED[_rel] = NAMED[_rel] + _rules

# Altered for plan 40 (Task 40.3): plan 40's Permissions let this guard allow the old line plan/plan-40/task-3.md changes
# that it holds, and nothing else: the `Failures` line of the verdict example in docs/plan-files.md (Current Delta: the
# verdict form knows neither `cheat` nor `fails at its job`). One line allowed by its place, never by its text.
PLAN_40_TASK_3 = {
    "docs/plan-files.md": [("place", r"^- \*\*Failures:\*\* one block each", r"^")],
}
for _rel, _rules in PLAN_40_TASK_3.items():
    NAMED[_rel] = NAMED[_rel] + _rules


# Files where the plan inserts numbered steps: a step's number may change, its words may not.
RENUMBERED = {"skills/cross-execute/playbooks/feature.md", "agents/cross-judge-chef/AGENT.md"}


class PlanLevel(Plan35Check):
    GROUP = "plan"

    @run_scoped
    def test_guard_lines_no_rule_touches_stay_word_for_word_in_order(self):
        """Must-have 6: every line of each changed file before the build is still there after it, in the same order,
        except the lines this plan names. The 'before' is test/fixtures/plan-35/baseline/ (commit 58943c3). Where the
        plan inserts steps, step numbers are set aside, so renumbering alone is allowed."""
        problems = {}
        for rel, named in sorted(NAMED.items()):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old_text = handle.read()
            old, new = old_text.splitlines(), self.require(rel).splitlines()
            if rel in RENUMBERED:
                old, new = [re.sub(r"^\d+\. ", "<n>. ", l) for l in old], [re.sub(r"^\d+\. ", "<n>. ", l) for l in new]
            allowed = set()
            for rule in named:
                if isinstance(rule, tuple) and rule[0] == "between":
                    allowed |= set(lines_between(old_text, rule[1], rule[2]))
            # A ("place", ...) block may go or change by its place: its old lines are set aside, and its new lines keep
            # no held line.
            places = [r for r in named if isinstance(r, tuple) and r[0] == "place"]
            old_place = {i for r in places for i in indexes_between(old, r[1], r[2])}
            new_place = {i for r in places for i in indexes_between(new, r[1], r[2])}
            missing_place = [r for r in places if not indexes_between(old, r[1], r[2])]
            self.assertEqual(missing_place, [], "%s: expected each named block in the old file, found none for %r"
                             % (rel, missing_place))
            old = [l for i, l in enumerate(old) if i not in old_place]
            new = [None if i in new_place else l for i, l in enumerate(new)]
            gone = missing_in_order(old, new)
            unnamed = [l for l in gone if l.strip() and l not in allowed
                       and not any(isinstance(r, str) and re.search(r, l) for r in named)]
            self.note("%s: %d old lines gone or changed, %d of them not named by the plan%s" % (
                rel, len(gone), len(unnamed), "".join("\n    " + l for l in unnamed)))
            if unnamed:
                problems[rel] = unnamed
        self.assertEqual(problems, {}, "lines the plan does not name were changed or removed: %r" % problems)
