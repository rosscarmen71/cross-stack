"""Plan-level items of plan/plan-40.md that no Task covers and that can be proven without a practice run:

* How, Must-have 8: lines no rule here touches stay word for word, in each changed file of every Road Map file scope.
* Permissions: "No other old Check may be loosened", for the old Checks outside every file scope of the Road Map.
* How, "New words, waiting in this plan until it is merged": the words entry writes Handover, Suspicion, the wider
  Helper and the decision record on builders' helpers (no Task's file scope holds GLOSSARY.md or docs/adr/).

The first two compare the project with copies taken before the build (commit 7c112aa) in test/fixtures/plan-40/, so both are
run-scoped guards: they go quiet once plan 40 is `done`. The plan's other items are covered by a Task's Checks or
need the practice runs, as test/plan-40-coverage.md says.

Must-have 8, how lines are held: chose a longest-common-subsequence match of the old lines the plan does not name
(plan 36's form) over a plain diff of the whole file and over checking only that each Task's named lines changed,
because the first reports every line a named block shifts and the second lets an unnamed line be reworded unseen.
Three kinds of named line, each found by its place in the old file, never by its text, so a line elsewhere with the
same text stays held: NAMED lines may change or go, and a named block's new version keeps no held line; GROWS lines
are where the plan says a place "gains one sentence", so the old line must still be there word for word but may gain
text around it; everything else is held word for word and in order. The two drawings are one line of SVG each, so they are held by their text labels."""
import collections
import hashlib
import html
import os
import re

from test.helpers.base import ROOT, run_scoped
from test.plan_40 import BASELINE, BASELINE_COMMIT, FIX, Plan40Check

PRINCIPLE_BULLET = r"^\* \*\*`principle-"     # a step's principle is named on its Principles line (How, first bullet)

# For each changed file of the Road Map's file scopes: the old lines plan 40 names (its Current Delta and How, and the
# Current Delta and How of Sub-plans 40.1 to 40.4), as regexes on the old line, or ("between", first, last) for a
# named block, from the line matching `first` up to (not including) the next line matching `last`. Only these old
# lines may go or change. Adding lines is always allowed.
NAMED = {
    "agents/cross-runner-chef/AGENT.md": [
        r"^description: An agent that an Execution Sub-agent starts for one",      # How: a new description
        r"^An Execution Sub-agent of one run of `/cross-execute` started you for one",   # L18: what its brief may ask
        r"^You never open the layer and never write Checks",                      # L22: adds "a part too big"
    ],
    "agents/cross-execute-sub-chef/AGENT.md": [r"^The only agents you may start are one judge"],   # L22
    "agents/cross-verification-chef/AGENT.md": [],                                # only gains the Helpers bullet
    "agents/cross-execute-chef/AGENT.md": [r"^\| Parallel entries \|"],           # L33/34 adds "its helpers"
    "agents/cross-judge-chef/AGENT.md": [
        r"^\* \*\*You change nothing\*\*",                                        # L17 adds beyond/
    ],                                                                            # the hunt is a new step
    "agents/hooks/guard-verification-layer.py": [
        r"^cross-runner-chef\s+an agent an Execution Sub-agent starts",           # the docstring's runner lines
        r"^\s+Same rules as cross-execute-sub-chef\. Claude Code does not apply",
        r"^\s+an agent's hook to the agents it starts, so these carry their own\.",
        ("between", r"^def load_file_list\(", r"^def on_file_list\("),            # one rule in load_file_list
    ],
    "skills/cross-execute/SKILL.md": [
        r"^4\. Hand over to the Execution Agent\.",                               # step 1.4: opening line, handover
        r"^\* \*\*Parallel entries\.\*\*",                                        # step 3.2: helpers do not count
    ],
    "skills/cross-execute/playbooks/handle-task.md": [
        r"^\* \*\*One agent of your own at a time\.\*\*",                         # Rules: "The agents you start."
        r"^   - \*\*Entries:\*\* T<n>:",                                          # step 5.4: T<n>: handover
    ],
    "skills/cross-execute/playbooks/feature.md": [
        r"^\*\*You own the design\. Plan, review, verify\.\*\*",                  # L8
        r"^5\. Write the code yourself",                                          # L17/18
    ],
    "skills/cross-execute/playbooks/bug-fix.md": [
        r"^\*\*You own this task\. Plan, review, verify\.\*\*",                   # L8
        r"^3\. Plan the fix\.",                                                   # L14 "Make the fix yourself"
    ],
    "skills/cross-execute/playbooks/refactoring.md": [
        r"^5\. Move in small behavior-preserving steps",                          # L16 "the mechanical edits yourself"
    ],
    "skills/cross-execute/playbooks/handle-verification.md": [
        r"^- \*\*Failures:\*\* <one block each",                                  # the kinds cheat, fails at its job
    ],                                                                            # the two verdict lines are added
    "skills/cross-execute/playbooks/shipping.md": [],
    "skills/cross-execute/templates/pr.md": [r"Bad news"],                        # the `## Bad news` rows and block
    "README.md": [
        r"^\| An `arena` or `interrogate` agent a Sub-agent starts",              # the "Who does what" row
        r"cross-runner-chef/\s+arena and interrogate agents",                     # the folder line
        r"^- Claude Code does not apply a sub-agent's hook",                      # the Status line
    ],
    "docs/architecture.md": [r"^\| \*\*Runner\*\*"],                              # the Runner row becomes Helper
    "docs/images/build.py": [
        ("between", r"^def agents\(\):", r"^def journey\(\):"),                   # helpers under the Sub-agent
        ("between", r"^def verdict\(\):", r"^def branches\(\):"),                 # cheat, fails at its job
    ],
    "docs/task-life-cycle.md": [],
    "docs/plan-files.md": [r"^- \*\*Failures:\*\* one block each"],               # the verdict example's kinds
    "docs/judge-decision.md": [],
    "docs/when-it-asks-you.md": [],
}

# Places where the plan says a step or paragraph "gains one sentence" (or a principle): the old line stays word for
# word inside a line of the new file, which may add text before or after it.
GROWS = {
    "agents/cross-judge-chef/AGENT.md": [
        r"^1\. \*\*Read\*\* the description file",                                # Reviewing A PR: reads the verdict
        r"^4\. \*\*Reply\*\* with only",                                          # ... and `missing suspicion: <line>`
    ],
    "skills/cross-execute/SKILL.md": [
        r"^3\. \*\*Record every report\.\*\*",                                    # step 3.2 item 3: on `handover`
        PRINCIPLE_BULLET,
    ],
    "skills/cross-execute/playbooks/handle-task.md": [
        r"^   \* \*\*Pass\*\*, or \*\*pass with expected failures\*\*",          # step 4.5: "Running out of room"
    ],
    "skills/cross-execute/playbooks/shipping.md": [r"^   2\. \*\*Write the tour\*\*"],   # gather every Suspicions
    "docs/task-life-cycle.md": [r"^An \*\*Actionable Item\*\*"],                  # one sentence after paragraph 1
    "docs/judge-decision.md": [r"^Each verification point gets", r"^A `fooled Check` still passed"],
    "docs/when-it-asks-you.md": [r"^You receive the final report"],              # one sentence by the final report
}

# Places where the plan adds an item after the last one of a list ("gains one bullet"): only the old last item's final
# full stop may become a semicolon, as the list's other items end, and only when a new item of the same list follows
# it at once; every other character of it stays held.
ENDS = {
    "skills/cross-execute/SKILL.md": [r"^   \* the PR link, and whether it was merged"],   # step 4.4 gains a bullet
}

# Files where the plan may insert numbered steps: a step's number may change, its words may not. In the judge, only in
# `## Steps`, where Task 40.3 inserts "Look beyond the Checks"; its other sections keep their numbers. None: the whole file.
RENUMBERED = {"skills/cross-execute/playbooks/handle-task.md": None,
              "agents/cross-judge-chef/AGENT.md": (r"^## Steps$", r"^## ")}

# The two drawings, each one line of SVG, held by their text labels: the labels the plan names may go or change.
DRAWINGS = {
    "docs/images/agents.svg": ["Runner", "one arena attempt"],                    # the Runner becomes a helper
    "docs/images/judge-decision.svg": ["problem", "in the code"],                 # the kinds join the problem box
}

# The Road Map's file scopes in the Verification Layer: old Checks there may change only to allow this plan's lines.
LAYER_SCOPES = ("test/hooks/", "test/plan_1/", "test/plan_2/", "test/plan_3/", "test/plan_32/", "test/plan_34/",
                "test/plan_35/", "test/plan_36/", "test/plan_40/", "test/plan-40-coverage.md",
                "test/fixtures/plan-40/")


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


def lost_in_order(held, new):
    """The lines of `held`, each a (line, grows) pair, that are not kept, in order, in `new`, using a longest common
    subsequence. A held line that grows is kept by a new line that holds it whole. A line of `new` that is None (inside
    a named block of the new file) keeps no held line. An empty result means every held line is still there."""
    def same(old, j):
        line = new[j]
        if line is None:
            return False
        if old[1] == "ends":
            item = re.match(r"^(\s*[*-] )", old[0])
            after = new[j + 1] if j + 1 < len(new) else None
            return old[0] == line or (old[0].endswith(".") and line == old[0][:-1] + ";" and item is not None
                                      and after is not None and after.startswith(item.group(1)))
        return old[0] == line or (old[1] and old[0].strip() in line)

    rows, cols = len(held), len(new)
    best = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            best[i][j] = (best[i + 1][j + 1] + 1 if same(held[i], j)
                          else max(best[i + 1][j], best[i][j + 1]))
    lost, i, j = [], 0, 0
    while i < rows:
        if j < cols and same(held[i], j) and best[i][j] == best[i + 1][j + 1] + 1:
            i, j = i + 1, j + 1
        elif j < cols and best[i][j + 1] >= best[i + 1][j]:
            j += 1
        else:
            lost.append(held[i][0])
            i += 1
    return lost


def numberless(line):
    return re.sub(r"^(\s*)\d+\. ", r"\1<n>. ", line)


def renumbered(lines, span):
    """`lines` with each step number set aside, in the whole file (`span` None) or only from the line matching
    `span[0]` up to the next line matching `span[1]`."""
    inside = set(range(len(lines))) if span is None else set(indexes_between(lines, span[0], span[1]))
    return [numberless(l) if i in inside else l for i, l in enumerate(lines)]


def labels(svg):
    """The text labels of a drawing, in plain text, counted."""
    found = re.findall(r"<text\b[^>]*>(.*?)</text>", svg, re.S)
    return collections.Counter(html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in found)


class PlanLevel(Plan40Check):
    GROUP = "plan"

    def matches(self, rel, old, rules, unknown):
        """The indexes in `old` of the lines `rules` name. A named line is held by its place in the old file, so a
        line elsewhere with the same text stays held."""
        hits = set()
        for rule in rules:
            found = (indexes_between(old, rule[1], rule[2]) if isinstance(rule, tuple)
                     else [i for i, l in enumerate(old) if re.search(rule, l)])
            if not found:
                unknown.append("%s: %r" % (rel, rule))
            hits |= set(found)
        return hits

    @run_scoped
    def test_guard_lines_no_rule_touches_stay_word_for_word_in_order(self):
        """Must-have 8: every line of each changed file before the build is still there after it, in the same order,
        except the lines this plan names. The 'before' is test/fixtures/plan-40/baseline/ (commit 7c112aa)."""
        problems, unknown, listing = {}, [], []
        for rel in sorted(set(NAMED) | set(GROWS)):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old = handle.read().splitlines()
            allowed = self.matches(rel, old, NAMED.get(rel, []), unknown)
            grows = self.matches(rel, old, GROWS.get(rel, []), unknown) - allowed
            ends = self.matches(rel, old, ENDS.get(rel, []), unknown) - allowed - grows
            listing.append("## %s\nmay change or go:\n%s\nmay only gain text:\n%s\nmay only end with a semicolon:\n%s\n" % (
                rel, "\n".join("%d: %s" % (i + 1, old[i]) for i in sorted(allowed)) or "(none)",
                "\n".join("%d: %s" % (i + 1, old[i]) for i in sorted(grows)) or "(none)",
                "\n".join("%d: %s" % (i + 1, old[i]) for i in sorted(ends)) or "(none)"))
            new = self.require(rel).splitlines()
            if rel in RENUMBERED:
                old, new = renumbered(old, RENUMBERED[rel]), renumbered(new, RENUMBERED[rel])
            # A named block may be rewritten, but a held line cannot hide inside its new version: a line removed from
            # outside the block is not kept by a line of the same text inside it.
            blocks = {i for rule in NAMED.get(rel, []) if isinstance(rule, tuple)
                      for i in indexes_between(new, rule[1], rule[2])}
            new = [None if i in blocks else l for i, l in enumerate(new)]
            held = [(l, "ends" if i in ends else i in grows) for i, l in enumerate(old) if l.strip() and i not in allowed]
            unnamed = lost_in_order(held, new)
            self.note("%s: %d old lines held, %d of them gone, changed or out of order%s" % (
                rel, len(held), len(unnamed), "".join("\n    " + l for l in unnamed)))
            if unnamed:
                problems[rel] = unnamed
        for rel, named in sorted(DRAWINGS.items()):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old = labels(handle.read())
            new = labels(self.require(rel))
            missing_named = [n for n in named if n not in old]
            if missing_named:
                unknown.append("%s: labels %r" % (rel, missing_named))
            lost = old - new
            for name in named:
                lost.pop(name, None)
            listing.append("## %s\nlabels that may change or go:\n%s\n" % (rel, "\n".join(named)))
            self.note("%s: %d old labels held, %d of them gone or changed%s" % (
                rel, sum(old.values()) - sum(old[n] for n in named), sum(lost.values()),
                "".join("\n    %r" % l for l in sorted(lost.elements()))))
            if lost:
                problems[rel] = sorted(lost.elements())
        self.save("named-lines.txt", "Old lines plan 40 names:\n\n" + "\n".join(listing))
        self.assertEqual(unknown, [], "expected every named line to be in the baseline, found none for: %s"
                         % "; ".join(unknown))
        self.assertEqual(problems, {}, "expected every line the plan does not name to stay word for word and in "
                                       "order, found these changed or removed: %r" % problems)

    def test_words_entry_writes_the_new_words_and_the_helpers_record(self):
        """How, "New words, waiting in this plan until it is merged": GLOSSARY.md gains **Handover** and
        **Suspicion**, **Helper** names the agent types that carry a starter's blocks, and docs/adr/ holds the record
        "A builder's helpers are `cross-runner-chef` agents in their own worktrees". The words entry of /cross-execute
        step 3.1 writes them on the Plan Branch before the final verification."""
        glossary = self.require("GLOSSARY.md")
        entries = dict(re.findall(r"(?m)^\*\*([^*\n]+)\*\*:\n((?:.+\n?)+)", glossary))
        wanted = {
            "Handover": [r"fresh agent", r"(check|verification)[^.]{0,60}pass|pass(ed|ing)? (check|verification)",
                         r"\bdone\b", r"\bleft\b", r"\btried\b"],
            "Suspicion": [r"Not proven", r"Bad news", r"prov(e|en)", r"never[^.]{0,40}(failure|ticket)"],
            "Helper": [r"cross-runner-chef", r"cross-verification-chef"],
        }
        absent = []
        for word, needles in wanted.items():
            body = entries.get(word)
            self.note("## %s\n%s" % (word, body if body is not None else "NOT IN GLOSSARY.md"))
            if body is None:
                absent.append("%s: no entry" % word)
                continue
            for needle in needles:
                hit = re.search(needle, body, re.I)
                self.note("  %-60s %s" % (needle, "found" if hit else "NOT FOUND"))
                if not hit:
                    absent.append("%s: %s" % (word, needle))
        titles = []
        folder = os.path.join(ROOT, "docs", "adr")
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if name.endswith(".md"):
                with open(os.path.join(folder, name), encoding="utf-8") as handle:
                    title = re.search(r"(?m)^# (.+)$", handle.read())
                titles.append((name, title.group(1) if title else ""))
        record = [n for n, t in titles if re.search(r"helper", t, re.I) and re.search(r"cross-runner-chef", t)
                  and re.search(r"worktree", t, re.I)]
        self.note("decision records whose title names helpers, cross-runner-chef and worktrees: %r" % record)
        if not record:
            absent.append("docs/adr/: no record titled like \"A builder's helpers are `cross-runner-chef` agents in "
                          "their own worktrees\"")
        self.assertEqual(absent, [], "expected the plan's new words and decision record in GLOSSARY.md and "
                                     "docs/adr/, found these missing: %s" % "; ".join(absent))

    @run_scoped
    def test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged(self):
        """Permissions: "No other old Check may be loosened." Every committed file under test/ outside
        the Road Map's file scopes (test/helpers/, the other plans' Checks, fixtures and Coverage Maps) is byte for
        byte what it was at commit 7c112aa, as test/fixtures/plan-40/old-layer.sha256 records."""
        changed, gone, count = [], [], 0
        with open(os.path.join(FIX, "old-layer.sha256"), encoding="utf-8") as handle:
            for line in handle:
                if not line.strip() or line.startswith("#"):
                    continue
                digest, rel = line.rstrip("\n").split("  ", 1)
                if rel.startswith(LAYER_SCOPES):
                    self.fail("old-layer.sha256 lists %s, which is inside a file scope of plan 40" % rel)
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
        self.assertEqual((changed, gone), ([], []), "expected every old layer file outside plan 40's file scopes "
                         "unchanged since %s, found changed %r and deleted %r" % (BASELINE_COMMIT, changed, gone))
