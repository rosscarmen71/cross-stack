"""Plan-level items of plan/plan-38.md that no Task covers and that can be proven without a practice run:

* How, Must-have 8: lines no rule here touches stay word for word (the files of the Road Map's file scopes, and any
  other file the build changes).
* Permissions: "No other old Check may be loosened", for the old Checks outside every file scope of the Road Map.
* Final Verification, Done when 6: the four guides say in plain words what the user does and sees around a merge, and
  no longer tell them to approve in the chat or delete branches.

The first three compare the project with copies taken before the build (commit 7c112aa) in test/fixtures/plan-38/, so
they are run-scoped guards: they go quiet once plan 38 is `done`. The plan's other items are covered by a Task's Checks
or need the practice runs, as test/plan-38-coverage.md says."""
import hashlib
import os
import re
import subprocess

from test.helpers.base import PROJECT, ROOT, read, run_scoped
from test.plan_38 import BASELINE, BASELINE_COMMIT, FIX, Plan38Check, flat

NEVER = r"(?!)"                 # the end of a named block that runs to the end of the file
OLD_SETTINGS = r"merge approval"                                      # `Task merge approval`, `Plan merge approval`
# The guides change "only the part ... that describes what it changes" (How, Guides): any old line about PRs, merging,
# the modes, approving the run's result, the uncommitted-changes question (rule 7), or deleting a branch. Approving a
# plan or a demo, and deleting or removing anything else, are not this plan's.
GUIDE_WORDS = (r"(?i)pull request|\bPRs?\b|merg|hands-o|uncommitted|stash|delet\w*[^|]{0,40}\bbranch|\bbranch[^|]{0,40}"
               r"\bdelet|approv\w* (the|this) (result|run)\b|whether you approve|\bapprove, merge|\(approving\)|"
               r"until you approve|did(n't| not) approve the result")

# For each file of the Road Map's file scopes that existed before the build: the lines plan 38 names (its Current
# Delta and How, and the Current Delta and How of Sub-plans 38.1 to 38.4), as regexes on the old line, or
# ("between", first, last) for a named block, from the line matching `first` up to (not including) the next line
# matching `last`. Only these old lines may go or change. The line numbers the plan gives predate plans 31 and 36, so
# each line is found by what it says. New files (guard-main.py, tools/pr-watch, pr-events.md) have no old lines.
# Adding lines is always allowed.
NAMED = {
    "agents/cross-execute-chef/AGENT.md": [
        OLD_SETTINGS,                                             # How, The mode: one `Mode` row in place of two
        r"^\| Branching strategy \|",                             # 38.1 How: "from the latest main on GitHub"
        r"^\* \*\*You are the only writer\*\*",                   # 38.2 How: its list of files gains pr-events.md
    ],                                                            # the frontmatter `hooks` only gain a command
    "agents/cross-execute-sub-chef/AGENT.md": [],                 # gains a hook command (38.1) and a line (38.3)
    "agents/cross-runner-chef/AGENT.md": [],                      # gains a hook command (38.1)
    "skills/cross-execute/SKILL.md": [
        OLD_SETTINGS,                                             # 38.1: L144, L161, L202, L218 (157, 178, 240 now)
        r"^5\. \*\*One writer\.\*\*",                             # How, The log: non-negotiable 5 gains pr-events.md
        r"^0\. \*\*Reminders first\.\*\*",                        # How, The watcher: the catch-up comes first
        r"^2\. Identify and explicitly confirmed",                # 38.1: step 1.2's `git status` question (rule 7)
        r"^4\. Hand over to the Execution Agent\.",               # 38.2: `continue`; it names steps 4.5 and 4.6
        r"^\* \*\*One writer\.\*\*",                              # How, The log: step 3.2 "One writer"
        r"^\* \*\*Statuses\.\*\*",                                # How, The queue: `in review`
        r"^1\. \*\*Start what is ready\.\*\*",                    # 38.3: the start rule of `in review`
        ("between", r"^4\. \*\*Handle a question for the user\.\*\*", r"^5\. \*\*Handle a problem\.\*\*"),  # 3.2.4:
                                                                  # 38.2, and 38.4's "drop it" and "build it differently"
        r"^\* The user knows exactly what the run did and did not do, and has approved it or not",   # step 4's goal
        r"^   \* the PR link, and whether it was merged",         # 38.1: step 4.4's report ends with rule 6's line
        ("between", r"^5\. \*\*Ask for approval\.\*\*", r"^## Handle An Unlabeled Entry"),          # steps 4.5, 4.6
    ],
    "skills/cross-execute/playbooks/shipping.md": [
        r"^1\. \*\*Open one PR\*\*",                              # How, Done in the Plan PR: step 1 first commits
        ("between", r"^2\. \*\*Act on `Plan merge approval`", r"^3\. \*\*Leave the rest in place"),  # step 2
        r"^3\. \*\*Leave the rest in place\.\*\*",                # 38.2 Current Delta: kept "until its PR is merged"
        r"^4\. \*\*Report\*\* the PR link and whether it was merged",   # the Plan PR is never merged by the run
    ],
    "skills/cross-execute/playbooks/new-branch.md": [
        r"^1\. \*\*Check the folder\.\*\*",                       # How, From main: step 1 becomes the notice
        r"^2\. \*\*Create it\*\* in its own worktree, from the branch the user is on",   # step 2: from origin
        r"^5\. \*\*Report\*\* the Plan Branch",                   # rule 7: without a remote, the report says so
        r"^1\. \*\*Create it\*\* from the tip of the Plan Branch",   # 38.3: from the needed Task's branch
    ],
    "skills/cross-execute/playbooks/handle-task.md": [
        OLD_SETTINGS,                                             # 38.1: L31, L79-81, L102-108 (32, 89, 123 now)
        r"^2\. Run `\./new-branch\.md` to create your branch from the tip of the plan branch",   # 38.3: stacked
        r"^   \* `hands-off`: move the Plan Branch to your verified commit",   # 38.1 (L79-81) and rule 12
        r"^   \* `hands-on`: the PR is open\.",                   # 38.3: reports `in review` instead
        r"^   - \*\*Entries:\*\*",
        r"^   \*\*A split Task\*\*",                                # How, The mode: its `hands-on` becomes `Hands-on`                                # 38.3: the report's statuses gain `in review`
        ("between", r"^### 7\. When You Are Started For A Task's PR", NEVER),   # 38.1 L102-108 and 38.3 step 7
    ],
    "skills/cross-execute/playbooks/handle-verification.md": [
        OLD_SETTINGS,                                             # 38.1: L53 and L59 (67 and 84 now)
        r"^2\. \*\*Close the merged entries\.\*\*",               # How, Merged with any button; rule 14
    ],
    "skills/cross-execute/playbooks/opening-a-pr.md": [
        OLD_SETTINGS,                                             # 38.1: L4
        r"^The PR goes into the branch the plan branch started from\.",   # 38.3: a stacked PR goes into its branch
    ],
    "skills/cross-execute/playbooks/merge.md": [
        ("between", r"^## After A Merge", NEVER),                 # How, Merged with any button; 38.2 L24-26
    ],                                                            # gains "While The Plan PR Waits" (38.3)
    "skills/cross-execute/templates/pr.md": [],                   # How, The template: "Everything else in it stays"
    # README: the third `ln -sf` line, one sentence on the second hook (38.1), tools/pr-watch in the tools (38.2).
    "README.md": [
        r"^These limits are enforced by a hook",
        r"^\*\*Agents and the hooks\*\*",
        r"^The hooks only work in Claude Code",
    ],
    # The guides: the parts the Current Delta names by line, found by heading, plus any old line about merging.
    "docs/execution-settings.md": [
        GUIDE_WORDS, ("between", r"^\| \| `hands-off` \| `hands-on` \|", r"^\s*$"),   # 38.1: L15-18, the modes table
    ],
    "docs/when-it-asks-you.md": [
        GUIDE_WORDS,
        ("between", r"^### When a Task's pull request waits for you", r"^#{2,3} "),   # 38.3: L53-59
        ("between", r"^## After the run", r"^## "),               # 38.1: L61-66 (approval in the chat)
        ("between", r"^## Hands-off and hands-on", r"^No setting lets a run"),   # 38.1: L68-85
    ],
    "docs/workflow.md": [
        GUIDE_WORDS,
        ("between", r"^## Part 3: approve and merge", r"^## "),   # 38.1: L94-113
    ],
    "docs/branches.md": [GUIDE_WORDS],                            # 38.2: one paragraph on when branches go
    "docs/task-life-cycle.md": [GUIDE_WORDS],                     # 38.3: gains the `in review` step
    # build.py: the drawings the Sub-plans name, and any line that shows "approve" or the old settings (How, Guides).
    "docs/images/build.py": [
        r"(?i)merge approval|hands-o",                            # the old setting in `task_life`
        ("between", r"^def journey\(", r"^def "),
        ("between", r"^def plan_status\(", r"^def "),
        ("between", r"^def asks_when\(", r"^def "),
        ("between", r"^def task_pr\(", r"^def "),
    ],
}

# Files where the plan inserts steps "first" (SKILL.md step 1's catch-up, shipping.md step 1's done commit): a step's
# number may change, its words may not.
RENUMBERED = {"skills/cross-execute/SKILL.md", "skills/cross-execute/playbooks/shipping.md"}
# Files with a drawn tree, where adding an entry after the last one turns its `└──` into `├──`.
TREES = {"README.md"}

# The Road Map's file scopes in the Verification Layer: old Checks there may change only to allow this plan's lines.
LAYER_SCOPES = ("test/plan_31/", "test/plan_36/", "test/plan_38/", "test/plan-38-coverage.md", "test/fixtures/plan-38/")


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


def between_positions(lines, first, last):
    """The positions of lines_between(lines, first, last), so a named line frees only itself, never a copy of it."""
    for start, line in enumerate(lines):
        if re.search(first, line):
            end = start + 1
            while end < len(lines) and not re.search(last, lines[end]):
                end += 1
            return list(range(start, end))
    return []


def lost_in_order(held, new):
    """The lines of `held` that are not kept, in order, in `new`, by a longest common subsequence (plan 36 chose it
    over a greedy match, which lets a shortened block's lines jump past untouched ones). Empty when all are kept."""
    rows, cols = len(held), len(new)
    best = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            best[i][j] = (best[i + 1][j + 1] + 1 if held[i] == new[j]
                          else max(best[i + 1][j], best[i][j + 1]))
    lost, i, j = [], 0, 0
    while i < rows:
        if j < cols and held[i] == new[j]:
            i, j = i + 1, j + 1
        elif j < cols and best[i][j + 1] >= best[i + 1][j]:
            j += 1
        else:
            lost.append(held[i])
            i += 1
    return lost


def numberless(lines):
    return [re.sub(r"^(\s*)\d+\. ", r"\1<n>. ", l) for l in lines]


def treeless(lines):
    return [l.replace("└──", "├──") for l in lines]


def hash_list(name):
    """(sha256, path) pairs of test/fixtures/plan-38/<name>."""
    with open(os.path.join(FIX, name), encoding="utf-8") as handle:
        return [tuple(l.rstrip("\n").split("  ", 1)) for l in handle if l.strip() and not l.startswith("#")]


def sha256(full):
    with open(full, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def units(text):
    """The text cut into what a reader takes in at once: each table cell, and each sentence of every other line."""
    out = []
    for line in (text or "").splitlines():
        if line.lstrip().startswith("|"):
            out.append(line.strip())                              # the whole row, read as one line
        for cell in (line.split("|") if line.lstrip().startswith("|") else [line]):
            out += [u.strip() for u in re.split(r"(?<=[.!?])\s+(?=[A-Z`*\"(])", cell) if u.strip()]
    return out


NEGATION = r"\b(no|not|never|nothing|none|nobody)\b|n't\b"


def asserted(pattern, unit):
    """`pattern` is found in `unit` with no negation before it in the same clause (after the last `,`, `:`, `;`, or
    dash), so "There is no question 'do you approve?'" or "You never have to delete a branch" does not count."""
    for hit in re.finditer(pattern, unit, re.I):
        clause = re.split(r"[,:;]|\s[-\u2013\u2014]\s", unit[:hit.start()])[-1]
        if not re.search(NEGATION, clause, re.I):
            return True
    return False


GUIDES = ("docs/execution-settings.md", "docs/when-it-asks-you.md", "docs/workflow.md", "docs/branches.md")
# Merging the Plan PR is the yes (rule 6): said with the merge, never as a separate step in the chat.
MERGE_IS_YES = (r"(?i)\byour yes\b|\bis (your|the) (approval|yes)\b|\bis how you approve|\bapprove (it |the plan |"
                r"the result )?by merging|\bmerging (it|the plan pr|the pull request|the final pull request) "
                r"(is|means|counts as)|\bmerging (it|the plan pr|the pull request) approves|\bto approve, merge\b|"
                r"\b(your )?merge is (your|the) (approval|yes)")


class PlanLevel(Plan38Check):
    GROUP = "plan"

    # ---- How, Must-have 8 ----

    @run_scoped
    def test_guard_lines_no_rule_touches_stay_word_for_word_in_order(self):
        """Must-have 8, for the files of the Road Map's file scopes: every line of each file before the build is still
        there after it, in the same order, except the lines this plan names. The 'before' is
        test/fixtures/plan-38/baseline/ (commit 7c112aa). Blank lines are not held."""
        problems, unknown, listing = {}, [], []
        for rel, named in sorted(NAMED.items()):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old = handle.read().splitlines()
            allowed = set()                                       # positions of the named old lines
            for rule in named:
                hits = (between_positions(old, rule[1], rule[2]) if isinstance(rule, tuple)
                        else [i for i, l in enumerate(old) if re.search(rule, l)])
                if not hits:
                    unknown.append("%s: %r" % (rel, rule))
                allowed |= set(hits)
            listing.append("## %s\n%s\n" % (rel, "\n".join(old[i] for i in sorted(allowed)) or "(none)"))
            new = self.require(rel).splitlines()
            for fold, files in ((numberless, RENUMBERED), (treeless, TREES)):
                if rel in files:
                    old, new = fold(old), fold(new)
            held = [l for i, l in enumerate(old) if l.strip() and i not in allowed]
            unnamed = lost_in_order(held, new)
            self.note("%s: %d old lines held, %d of them gone, changed or out of order%s" % (
                rel, len(held), len(unnamed), "".join("\n    " + l for l in unnamed)))
            if unnamed:
                problems[rel] = unnamed
        self.save("named-lines.txt", "Old lines plan 38 names, which may go or change:\n\n" + "\n".join(listing))
        self.assertEqual(unknown, [], "expected every named line to be in the baseline, found none for: %s"
                         % "; ".join(unknown))
        self.assertEqual(problems, {}, "expected every line the plan does not name to stay word for word and in "
                                       "order, found these changed or removed: %r" % problems)

    @run_scoped
    def test_guard_files_outside_every_file_scope_keep_every_line_in_order(self):
        """Must-have 8, for every other file the build changes: no rule of the plan names a line of a file outside the
        Road Map's file scopes, so every old line of such a file stays word for word and in order, and no such file is
        deleted. test/fixtures/plan-38/other-files.sha256 lists them as committed at 7c112aa (outside plan/, test/,
        .claude/, and GLOSSARY.md, which the words entry changes on purpose; docs/adr/ is held, as the plan adds no
        decision record). The old text of a changed
        file is read from that commit with git."""
        problems, gone, changed, pairs = {}, [], [], hash_list("other-files.sha256")
        for digest, rel in pairs:
            full = os.path.join(ROOT, rel)
            if not os.path.isfile(full):
                gone.append(rel)
                continue
            if sha256(full) == digest:
                continue
            changed.append(rel)
            shown = subprocess.run(["git", "-C", PROJECT, "show", "%s:%s" % (BASELINE_COMMIT, rel)],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if shown.returncode != 0:
                problems[rel] = ["could not read the old file from commit %s: %s" % (
                    BASELINE_COMMIT, shown.stderr.decode("utf-8", "replace").strip())]
                continue
            try:
                old = shown.stdout.decode("utf-8").splitlines()
                with open(full, encoding="utf-8") as handle:
                    new = handle.read().splitlines()
            except UnicodeDecodeError:
                problems[rel] = ["a binary file changed"]
                continue
            lost = lost_in_order([l for l in old if l.strip()], new)
            if lost:
                problems[rel] = lost
        self.note("files outside the file scopes, from commit %s: %d" % (BASELINE_COMMIT, len(pairs)))
        self.note("changed: %d%s" % (len(changed), "".join("\n    " + r for r in changed)))
        self.note("deleted: %d%s" % (len(gone), "".join("\n    " + r for r in gone)))
        for rel, lost in sorted(problems.items()):
            self.note("%s: lines gone, changed or out of order:%s" % (rel, "".join("\n    " + l for l in lost)))
        self.assertGreater(len(pairs), 0, "expected other-files.sha256 to list the files, found none")
        self.assertEqual((problems, gone), ({}, []), "expected every file outside plan 38's file scopes to keep every "
                         "line it had at %s, in order, found lines changed or removed in %r and files deleted %r"
                         % (BASELINE_COMMIT, problems, gone))

    # ---- Permissions ----

    @run_scoped
    def test_guard_old_checks_outside_this_plans_file_scopes_stay_unchanged(self):
        """Permissions: "No other old Check may be loosened." Every committed file under test/ outside the Road Map's
        file scopes (test/helpers/, test/hooks/, the other plans' Checks, fixtures and Coverage Maps) is byte for byte
        what it was at commit 7c112aa, as test/fixtures/plan-38/old-layer.sha256 records."""
        changed, gone, pairs = [], [], hash_list("old-layer.sha256")
        for digest, rel in pairs:
            if rel.startswith(LAYER_SCOPES):
                self.fail("old-layer.sha256 lists %s, which is inside a file scope of plan 38" % rel)
            full = os.path.join(ROOT, rel)
            if not os.path.isfile(full):
                gone.append(rel)
            elif sha256(full) != digest:
                changed.append(rel)
        self.note("old layer files outside the file scopes, from commit %s: %d" % (BASELINE_COMMIT, len(pairs)))
        self.note("changed: %d%s" % (len(changed), "".join("\n    " + r for r in changed)))
        self.note("deleted: %d%s" % (len(gone), "".join("\n    " + r for r in gone)))
        self.assertGreater(len(pairs), 0, "expected old-layer.sha256 to list the old layer files, found none")
        self.assertEqual((changed, gone), ([], []), "expected every old layer file outside plan 38's file scopes "
                         "unchanged since %s, found changed %r and deleted %r" % (BASELINE_COMMIT, changed, gone))

    # ---- Final Verification, Done when 6: the guides ----

    def guide_units(self, rel):
        text = self.require(rel)
        self.save(os.path.basename(rel), text)
        return units(text)

    def assertSomeUnit(self, rel, units_, what, *needles, flags=re.I):
        """Some sentence or table cell of the guide holds every regex of `needles`."""
        hits = [u for u in units_ if all(re.search(n, u, flags) for n in needles)]
        self.note("%s, %s: %s" % (rel, what, ("found: %r" % hits[0]) if hits else "NOT FOUND"))
        return [] if hits else ["%s: %s" % (rel, what)]

    def test_guides_no_longer_ask_you_to_approve_in_the_chat(self):
        """Done when 6 and rule 6: no guide tells the user they are asked whether they approve, or to tell the chat
        whether they approve, or to approve and then merge, since merging the Plan PR is the yes. A sentence that says
        so only to deny it ("There is no question 'do you approve?'") does not count."""
        asks = [r"whether you approve", r"\bdo you approve\b", r"(?<!to )\bapprove,\s*(then\s*)?merge\b",
                r"\b(tell|answer|say to)\s+(claude|the chat|the run)\b(?:(?!merg)[^.|]){0,60}\bapprov",
                r"\basked (if|whether) you approve", r"\basked to approve\b",
                r"\bapprove (the|this|your) (result|run)\b[^.|]{0,40}\bin the chat\b",
                r"\bafter approving the run\b", r"\bdid(n't| not) approve the result\b"]
        found = []
        for rel in GUIDES:
            for u in self.guide_units(rel):
                if any(asserted(ask, u) for ask in asks):
                    found.append("%s: %s" % (rel, u))
        self.note("sentences that ask for approval in the chat: %d%s" % (len(found), "".join("\n    " + f for f in found)))
        self.assertEqual(found, [], "expected no guide to ask you to approve in the chat (merging the Plan PR is "
                                    "your yes), found: %r" % found)

    def test_guard_guides_never_tell_you_to_delete_a_branch(self):
        """Done when 6: no guide tells the user to delete a branch, in words or as a git command to run (the build deletes
        its own, rule 14). True before the build too; it must stay true when the guides gain what the build deletes and
        that the user never has to. Code blocks and tables describe what is run or what happens, so only prose is read
        as an order."""
        git = r"git (branch -[dD]\b|push\b[^`|]{0,40}(--delete\b|\s:\S))"
        orders = [r"\byou\s+(should|must|need to|have to|can|may)\s+(then\s+|also\s+|now\s+)*delete\b[^.|]{0,60}\bbranch",
                  r"^(\d+\.\s*|[-*]\s*)?(\*\*)?(then\s+)?delete\b[^.|]{0,60}\bbranch",
                  r"^(\d+\.\s*|[-*]\s*)?(\*\*)?(then\s+)?(run|type)\b[^.|]{0,20}`?" + git]
        found = []
        for rel in GUIDES:
            text = self.require(rel)
            prose = re.sub(r"(?ms)^```.*?^```[^\n]*$", "", text)     # a code block shows what is run, not an order
            prose = "\n".join(l for l in prose.splitlines() if not l.lstrip().startswith("|"))   # tables describe
            for u in units(prose):
                if any(asserted(o, u) for o in orders):
                    found.append("%s: %s" % (rel, u))
        self.note("sentences that tell you to delete a branch: %d%s" % (len(found), "".join("\n    " + f for f in found)))
        self.assertEqual(found, [], "expected no guide to tell you to delete a branch, found: %r" % found)

    def test_guides_no_longer_tell_you_to_merge_only_with_a_merge_commit(self):
        """Done when 6 and rules 4 and 12: a merge on GitHub with any button (merge, squash or rebase) is the user's yes
        and is handled the same way, so no guide tells the user to merge only with a merge commit or never to squash.
        The chat's own "merge it" uses a merge commit (rule 5); a guide may say so."""
        orders = [r"\bnever (a |use (a )?|with a )?squash", r"\bnot (a |with a )?squash",
                  r"^(\d+\.\s*|[-*]\s*)?(\*\*)?merge (it |them |pull requests |the pull requests? )?with a merge commit",
                  r"\byou (must|should|need to|have to) merge[^.|]{0,40}\bmerge commit"]
        found = []
        for rel in GUIDES:
            for u in self.guide_units(rel):
                if re.search(r"merge it|the chat merges|\bthe chat\b[^.|]{0,40}\bmerg", u, re.I):
                    continue                                      # the chat's own merge (rule 5)
                if any(re.search(o, u, re.I) for o in orders):
                    found.append("%s: %s" % (rel, u))
        self.note("sentences that tell you to merge only with a merge commit: %d%s" % (
            len(found), "".join("\n    " + f for f in found)))
        self.assertEqual(found, [], "expected no guide to tell you to merge only with a merge commit (any button "
                                    "works, rule 12), found: %r" % found)

    def test_execution_settings_guide_shows_mode_and_that_only_you_merge_the_plan_pr(self):
        """Done when 6 (Task 38.1's part, rule 1 and 3): docs/execution-settings.md shows one `Mode` setting, default
        `Hands-on`, other value `Hands-off`, and says that only you merge the Plan PR, in every mode."""
        rel = "docs/execution-settings.md"
        text, u = self.require(rel), self.guide_units(rel)
        absent = []
        row = re.search(r"^\|\s*`?Mode`?\s*\|\s*`?Hands-on`?\s*\|.*$", text, re.M)
        self.note("%s, a `Mode` row with default `Hands-on`: %s" % (rel, ("found: %r" % row.group(0)) if row else "NOT FOUND"))
        if not row:
            absent.append("%s: a `Mode` row with default `Hands-on`" % rel)
        absent += self.assertSomeUnit(rel, u, "the other value, `Hands-off`, spelled as the plan spells it",
                                      r"\bHands-off\b", flags=0)
        absent += self.assertSomeUnit(rel, u, "only you merge the Plan PR, in every mode",
                                      r"plan pr|plan's pull request|final pull request|last pull request", r"merg",
                                      r"only you|you alone|\balways\b|\bnever\b|\bnothing\b|no agent|in (both|every|either|any) modes?|"
                                      r"whatever the mode")
        self.assertEqual(absent, [], "expected the settings guide to say, in plain words: %s; found none of these"
                         % "; ".join(absent))

    def test_workflow_guide_says_merging_the_plan_pr_is_your_yes_and_you_never_report_a_merge(self):
        """Done when 6 (Tasks 38.1 and 38.2's parts, rules 6, 8, 9 and 13): docs/workflow.md says that merging the Plan PR
        is your yes and marks the plan done, that you never have to report a merge, and that the build deletes its
        branches after you merge."""
        rel = "docs/workflow.md"
        u = self.guide_units(rel)
        absent = []
        absent += self.assertSomeUnit(rel, u, "merging the Plan PR is your yes", r"merg", MERGE_IS_YES)
        absent += self.assertSomeUnit(rel, u, "merging it marks the plan done", r"merg", r"\bdone\b")
        absent += self.assertSomeUnit(rel, u, "you never report a merge: the build notices it", r"merg",
                                      r"notic|by itself|on its own|\bsees?\b|without (you )?(saying|telling|reporting)|never (have to |need to )?"
                                      r"(tell|report|say)|no need to (tell|report|say)|(don't|do not) (have to |need to )?"
                                      r"(tell|report|say)")
        absent += self.assertSomeUnit(rel, u, "the build deletes its branches", r"branch",
                                      r"delet|\bgone\b|removed|cleaned|tidied")
        self.assertEqual(absent, [], "expected the workflow guide to say, in plain words: %s; found none of these"
                         % "; ".join(absent))

    def test_when_it_asks_you_guide_says_the_build_keeps_going_acts_on_comments_and_asks_about_closed_prs(self):
        """Done when 6 (Tasks 38.1, 38.3 and 38.4's parts, rules 6, 16, 22 to 24 and 28 to 30): docs/when-it-asks-you.md
        says that merging the Plan PR is your yes, that the build keeps building while a Task's PR waits, that it acts
        on your comments by itself, and that a PR you close without merging leads to a question."""
        rel = "docs/when-it-asks-you.md"
        u = self.guide_units(rel)
        absent = []
        absent += self.assertSomeUnit(rel, u, "merging the Plan PR is your yes", r"merg", MERGE_IS_YES)
        absent += self.assertSomeUnit(rel, u, "the build keeps going while a Task's PR waits",
                                      r"pull request|\bPRs?\b|\bwait", r"\bkeeps?\b|goes on|carries on|continues|go on|"
                                      r"built on top|meanwhile|stands still",
                                      r"\bbuil(d|t)|\bthe run\b")
        absent += self.assertSomeUnit(rel, u, "it acts on your comments by itself", r"comment",
                                      r"notic|by itself|on its own|without (you )?(telling|saying)|\brepl(y|ies)\b|"
                                      r"at once|right away")
        absent += self.assertSomeUnit(rel, u, "a PR closed without merging is a question", r"\bclos",
                                      r"pull request|\bPRs?\b", r"\bask|question|drop|differently")
        self.assertEqual(absent, [], "expected the guide to when it asks you to say, in plain words: %s; found none of "
                                     "these" % "; ".join(absent))

    def test_branches_guide_says_when_the_builds_branches_go(self):
        """Done when 6 (Task 38.2's part, rule 14 and the tree of 01-can-this-branch-go): docs/branches.md says that the
        build deletes its branches once their PRs are merged, keeps the Pictures Branch, and never touches your own
        branches."""
        rel = "docs/branches.md"
        u = self.guide_units(rel)
        absent = []
        absent += self.assertSomeUnit(rel, u, "a branch is deleted once its PR is merged", r"delet|\bgone\b|removed",
                                      r"merg")
        absent += self.assertSomeUnit(rel, u, "the Pictures Branch is kept", r"pictures",
                                      r"\bkept\b|\bkeeps?\b|never|stays")
        absent += self.assertSomeUnit(rel, u, "your own branches are never touched",
                                      r"your own|you made|\byours\b|your branch",
                                      r"never|untouched|not touched|left alone|leaves? (it |them )?alone")
        self.assertEqual(absent, [], "expected the branches guide to say, in plain words: %s; found none of these"
                         % "; ".join(absent))
