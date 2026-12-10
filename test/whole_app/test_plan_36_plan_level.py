"""Plan-level items of plan/plan-36.md that no Task covers and that can be proven without a practice run:

* How, Must-have 6: lines no rule here touches stay word for word.
* Permissions: "No other old Check may be loosened", for the old Checks outside every file scope of the Road Map.

Both compare the project with copies taken before the build (commit 84e0d15) in test/fixtures/plan-36/, so both are
run-scoped guards: they go quiet once plan 36 is `done`. The plan's other items are covered by a Task's Checks or
need the practice runs, as test/plan-36-coverage.md says."""
import hashlib
import os
import re

from test.helpers.base import ROOT, run_scoped
from test.helpers.plan_36 import BASELINE, BASELINE_COMMIT, FIX, Plan36Check

NEVER = r"(?!)"                 # the end of a named block that runs to the end of the file
PR_WORDS = r"(?i)pull request|\bPRs?\b|merg|hands-o"


# For each changed file of the Road Map's file scopes: the lines plan 36 names (its Current Delta and How, and the
# Current Delta and How of Sub-plans 36.1 to 36.3), as regexes on the old line, or ("between", first, last) for a
# named block, from the line matching `first` up to (not including) the next line matching `last`. Only these old
# lines may go or change. New files (templates/pr.md, .gitattributes) have no old lines. Adding lines is always allowed.
NAMED = {
    "skills/cross-execute/playbooks/opening-a-pr.md": [
        r"^Invoked by `\./shipping\.md`",                         # 36.2 How: opened in both modes; 36.1 How
        r"^Title: `type\(scope\): subject`",                      # Current Delta: today's title and six parts
        r"^The PR goes into the branch the plan branch started from\.",   # 36.1 How: gh pr create/edit, never draft
    ],
    "skills/cross-execute/playbooks/handle-verification.md": [
        r"^   1\. Spawn a fresh Execution Sub-agent with `\./handle-task\.md`, the verdict",   # 36.2: fix PR (step 6.1)
    ],                                                            # the Verdict Format only gains a block (36.1)
    "agents/cross-judge-chef/AGENT.md": [
        r"^11\. \*\*Reply\*\*",                                   # 36.1 How out of scope: only filling the new block
    ],
    "skills/cross-execute/SKILL.md": [
        r"^2\. Spawn a fresh Verification Handler \(`cross-verification-chef`\) to run",   # 36.2: step 2's brief, rule 20
        r"^   Ask for `plan items only`",
        r"^   \* If the plan's `New Words And Decisions` section is not empty",            # 36.3: the stopgap bullet
        r"^\* \*\*Verified before merged\.\*\*",                  # 36.2: "with hands-on ... stays; a sentence says"
        r"^\* \*\*One writer\.\*\*",                              # 36.2: step 3.2 "One writer" adds prs/
        r"^   \* the PR link, and whether it was merged",         # 36.2: the report lists every Task's PR
        r"^   \* Commit the plan and Sub-plan files and `plan/plan-<id>/verdicts/`",       # rule 7: prs/ with verdicts/
    ],                                                            # the `## Needs human` format only gains a line
    "skills/cross-execute/playbooks/handle-task.md": [
        r"^\* \*\*Write Builder Tests, never Checks\.\*\*",       # How: the description lives in the scratch folder
        r"^\* \*\*One agent of your own at a time\.\*\*",         # How: the PR Review is the one judge it may run
        ("between", r"^3\. \*\*Merge, or open a PR\*\*", r"^### 6\. "),                   # step 5.3 and its report
        ("between", r"^### 7\. When You Are Started For A Task's PR", NEVER),            # step 7
    ],
    "skills/cross-execute/playbooks/new-branch.md": [r"^4\. \*\*Push it\*\*"],
    "skills/cross-execute/playbooks/task-decompose.md": [r"^The list is a working tool\."],   # Changing The List
    "agents/cross-execute-chef/AGENT.md": [r"^\| Task merge approval \|"],
    "agents/cross-execute-sub-chef/AGENT.md": [r"^The only agents you may start are one judge"],
    "agents/cross-verification-chef/AGENT.md": [r"^\* \*\*Building or extending the layer\*\*"],   # rule 20
    "skills/cross-execute/playbooks/shipping.md": [r"^1\. \*\*Open one PR\*\*"],
    "skills/cross-execute/playbooks/merge.md": [],               # only gains "Record Numbers"
    # The guides change "only where they describe PRs" (36.3 How): any old line about PRs, merging or the modes.
    "docs/plan-files.md": [PR_WORDS],
    "docs/execution-settings.md": [PR_WORDS],
    "docs/when-it-asks-you.md": [PR_WORDS, ("between", r"^## Hands-off and hands-on", r"^## ")],
    "README.md": [PR_WORDS],
}

# Altered for plan 40 (Task 40.1): plan 40's Permissions let this guard allow the old lines that plan/plan-40/task-1.md
# (Current Delta and How) replaces, and nothing else, so it holds every other line as before. Found by what they say.
PLAN_40_TASK_1 = {
    "README.md": [r"^\| An `arena` or `interrogate` agent a Sub-agent starts",           # the "Who does what" row
                  r"cross-runner-chef/\s+arena and interrogate agents",                 # the folder line
                  r"^- Claude Code does not apply a sub-agent's hook"],                 # the Status line
    "agents/cross-execute-chef/AGENT.md": [r"^\| Parallel entries \|"],                 # adds "its helpers"
    "skills/cross-execute/SKILL.md": [r"^\* \*\*Parallel entries\.\*\*"],               # step 3.2 adds "its helpers"
}
for _rel, _rules in PLAN_40_TASK_1.items():
    NAMED[_rel] = NAMED[_rel] + _rules

# Altered for plan 40 (Task 40.2): plan 40's Permissions let this guard allow the old lines plan/plan-40/task-2.md
# changes that it holds, and nothing else. Each is the one old line at the place its regex first matches, set aside by
# that place, never by its text, so a line elsewhere with the same text stays held: step 4.5's pass bullet ("Running
# out of room."), step 1.4 (the main agent on a `handover` report) and step 3.2 item 3 (on `handover`). Step 5.4's
# `Entries` line is already inside a named block above.
PLAN_40_TASK_2 = {
    "skills/cross-execute/playbooks/handle-task.md": [r"^   \* \*\*Pass\*\*, or \*\*pass with expected failures\*\*"],
    "skills/cross-execute/SKILL.md": [r"^4\. Hand over to the Execution Agent\.", r"^3\. \*\*Record every report\.\*\*"],
}

# Altered for plan 40 (Task 40.3): plan 40's Permissions let this guard allow the old lines plan/plan-40/task-3.md
# changes that it holds, and nothing else, each the one old line at the place its regex first matches, never by its
# text: the judge's "You change nothing" bullet (adds `<evidence folder>/beyond/`), and the `Failures` line of the
# Verdict Format and of the verdict example in docs/plan-files.md (the kinds `cheat` and `fails at its job`). The judge's
# new step "Look beyond the Checks" is inserted in its `## Steps`, so step numbers are set aside there and only there.
PLAN_40_TASK_3 = {
    "agents/cross-judge-chef/AGENT.md": [r"^\* \*\*You change nothing\*\*"],
    "skills/cross-execute/playbooks/handle-verification.md": [r"^- \*\*Failures:\*\* <one block each"],
    "docs/plan-files.md": [r"^- \*\*Failures:\*\* one block each"],
}
RENUMBERED_IN = {"agents/cross-judge-chef/AGENT.md": (r"^## Steps$", r"^## ")}

# Altered for plan 40 (Task 40.4): plan 40's Permissions let this guard allow the one old line plan/plan-40/task-4.md
# changes that it holds, and nothing else, at the place its regex first matches, never by its text: the final-report
# line of docs/when-it-asks-you.md, which only gains one sentence on where suspicions appear, so its old text must stay
# whole inside a line of the new file (as plan 40's own guard holds it), never reworded or deleted. Task 40.4's other
# lines are in files or parts this guard does not hold (the PR template and "Reviewing A PR" are new with plan 36, and
# step 4.4's PR-link bullet and step 1 of shipping.md are already named above).
PLAN_40_TASK_4 = {
    "docs/when-it-asks-you.md": [r"^You receive the final report"],
}


def renumbered_in(lines, span):
    """`lines` with step numbers set aside only from the line matching `span[0]` up to the next matching `span[1]`."""
    out, inside = [], False
    for line in lines:
        if inside and re.search(span[1], line):
            inside = False
        if not inside and re.search(span[0], line):
            inside = True
        out.append(numberless([line])[0] if inside else line)
    return out


def first_index(lines, regex):
    """The index of the first line matching regex, or None."""
    return next((i for i, l in enumerate(lines) if re.search(regex, l)), None)

# Files where the plan may insert numbered steps: a step's number may change, its words may not.
RENUMBERED = {"skills/cross-execute/playbooks/handle-task.md", "skills/cross-execute/playbooks/shipping.md"}

# The Road Map's file scopes in the Verification Layer: old Checks there may change only to allow this plan's lines.
LAYER_SCOPES = ("test/plan_1/", "test/plan_2/", "test/plan_3/", "test/plan_26/", "test/plan_32/", "test/plan_34/",
                "test/plan_35/", "test/plan_36/", "test/plan-36-coverage.md", "test/fixtures/plan-36/")


def lines_between(lines, first, last):
    """Every line from the first line matching `first` up to (not including) the next line matching `last`."""
    out, inside = [], False
    for line in lines:
        if inside and re.search(last, line):
            break
        if not inside and re.search(first, line):
            inside = True
        if inside:
            out.append(line)
    return out


def lost_in_order(held, new, grows=frozenset()):
    """The lines of `held` that are not kept, in order, in `new`, using a longest common subsequence. Chose this over
    the greedy missing_in_order over the whole old file, and over difflib, because the greedy match lets a shortened
    named block's blank lines jump past untouched lines further down and report them gone, and difflib's matcher is
    not a true longest match. A held line whose index is in `grows` (plan 40 Task 4's line that gains a sentence) is
    kept by a new line that holds it whole. An empty result means every held line is still there, in the same order."""
    def same(i, line):
        return held[i] == line or (i in grows and held[i].strip() in line)

    rows, cols = len(held), len(new)
    best = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            best[i][j] = (best[i + 1][j + 1] + 1 if same(i, new[j])
                          else max(best[i + 1][j], best[i][j + 1]))
    lost, i, j = [], 0, 0
    while i < rows:
        if j < cols and same(i, new[j]) and best[i][j] == best[i + 1][j + 1] + 1:
            i, j = i + 1, j + 1
        elif j < cols and best[i][j + 1] >= best[i + 1][j]:
            j += 1
        else:
            lost.append(held[i])
            i += 1
    return lost


def numberless(lines):
    return [re.sub(r"^(\s*)\d+\. ", r"\1<n>. ", l) for l in lines]


class PlanLevel(Plan36Check):
    GROUP = "plan"

    @run_scoped
    def test_guard_lines_no_rule_touches_stay_word_for_word_in_order(self):
        """Must-have 6: every line of each changed file before the build is still there after it, in the same order,
        except the lines this plan names. The 'before' is test/fixtures/plan-36/baseline/ (commit 84e0d15)."""
        problems, unknown, listing = {}, [], []
        for rel, named in sorted(NAMED.items()):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old = handle.read().splitlines()
            allowed = set()
            for rule in named:
                hits = (lines_between(old, rule[1], rule[2]) if isinstance(rule, tuple)
                        else [l for l in old if re.search(rule, l)])
                if not hits:
                    unknown.append("%s: %r" % (rel, rule))
                allowed |= set(hits)
            listing.append("## %s\n%s\n" % (rel, "\n".join(l for l in old if l in allowed) or "(none)"))
            new = self.require(rel).splitlines()
            at = {first_index(old, r) for r in PLAN_40_TASK_2.get(rel, [])}
            if None in at:
                unknown.append("%s: a line of plan 40 Task 2" % rel)
            at3 = {first_index(old, r) for r in PLAN_40_TASK_3.get(rel, [])}
            if None in at3:
                unknown.append("%s: a line of plan 40 Task 3" % rel)
            at4 = {first_index(old, r) for r in PLAN_40_TASK_4.get(rel, [])}
            if None in at4:
                unknown.append("%s: a line of plan 40 Task 4" % rel)
            at |= at3
            if rel in RENUMBERED_IN:
                allowed = allowed | set(numberless(sorted(allowed)))
                old, new = renumbered_in(old, RENUMBERED_IN[rel]), renumbered_in(new, RENUMBERED_IN[rel])
            if rel in RENUMBERED:
                allowed = set(numberless(sorted(allowed)))
                old, new = numberless(old), numberless(new)
            kept = [i for i, l in enumerate(old) if l.strip() and l not in allowed and i not in at]
            held = [old[i] for i in kept]
            unnamed = lost_in_order(held, new, {n for n, i in enumerate(kept) if i in at4})
            self.note("%s: %d old lines held, %d of them gone, changed or out of order%s" % (
                rel, len(held), len(unnamed), "".join("\n    " + l for l in unnamed)))
            if unnamed:
                problems[rel] = unnamed
        self.save("named-lines.txt", "Old lines plan 36 names, which may go or change:\n\n" + "\n".join(listing))
        self.assertEqual(unknown, [], "expected every named line to be in the baseline, found none for: %s"
                         % "; ".join(unknown))
        self.assertEqual(problems, {}, "expected every line the plan does not name to stay word for word and in "
                                       "order, found these changed or removed: %r" % problems)

    @run_scoped
    def test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged(self):
        """Permissions: "No other old Check may be loosened." Every committed file under test/ outside
        the Road Map's file scopes (test/helpers/, the other plans' Checks, fixtures and Coverage Maps) is byte for
        byte what it was at commit 84e0d15, as test/fixtures/plan-36/old-layer.sha256 records."""
        changed, gone, count = [], [], 0
        with open(os.path.join(FIX, "old-layer.sha256"), encoding="utf-8") as handle:
            for line in handle:
                if not line.strip() or line.startswith("#"):
                    continue
                digest, rel = line.rstrip("\n").split("  ", 1)
                if rel.startswith(LAYER_SCOPES):
                    self.fail("old-layer.sha256 lists %s, which is inside a file scope of plan 36" % rel)
                count += 1
                full = os.path.join(ROOT, rel)
                if not os.path.isfile(full):
                    gone.append(rel)
                    continue
                with open(full, "rb") as f:
                    if hashlib.sha256(f.read()).hexdigest() != digest:
                        changed.append(rel)
        self.note("old layer files outside the file scopes, from commit %s: %d" % (BASELINE_COMMIT, count))
        self.note("changed: %d%s" % (len(changed), "".join("\n    " + r for r in changed)))
        self.note("deleted: %d%s" % (len(gone), "".join("\n    " + r for r in gone)))
        self.assertGreater(count, 0, "expected old-layer.sha256 to list the old layer files, found none")
        self.assertEqual((changed, gone), ([], []), "expected every old layer file outside plan 36's file scopes "
                         "unchanged since %s, found changed %r and deleted %r" % (BASELINE_COMMIT, changed, gone))
