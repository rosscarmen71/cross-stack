"""Plan-level items of plan/plan-34.md that no single Task owns: Non-negotiable 5, lines no rule here touches stay
word for word, against the copies in test/fixtures/plan-34/baseline/ taken before the build (commit 859bbbe).

The lines the plan names are the ones its Current Delta and How name (Sub-plans 34.1 and 34.2), found by what they
say rather than by line number, since plan 32 and plan 35 move them. A list item renumbered because an allowed item
was inserted before it still counts as kept; any other change to an unnamed line does not."""
import re
import unittest

from test.helpers.base import baseline, read, run_scoped
from test.helpers.plan_33_edits import undo_plan_33
from test.helpers.plan_34 import (CATALOGUE, EXECUTE, EXISTING, HANDLE_TASK, HANDLE_VERIFICATION, HANDLER, HOOK, JUDGE,
                          JUDGE_PAGE, NEVER_WEAKEN, PLAN_FILES, SCRATCH, SKILL, Plan34Check, kept_in_order)


def heading_span(lines, heading, level):
    """(first, end) line indices of the body under the first heading of this level matching heading."""
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m and len(m.group(1)) == level and re.search(heading, m.group(2)):
            for j in range(i + 1, len(lines)):
                n = re.match(r"^(#{1,6})\s", lines[j])
                if n and len(n.group(1)) <= level:
                    return i + 1, j
            return i + 1, len(lines)
    raise AssertionError("expected the heading %r in the baseline, found none" % heading)


def item_span(lines, span, start_regex):
    """Indices of the top-level item (numbered or `* ` bullet) in span whose first line matches start_regex, with
    its indented and continuation lines."""
    first, end = span
    for i in range(first, end):
        if re.search(start_regex, lines[i]):
            j = i + 1
            while j < end and lines[j].strip() and not re.match(r"^(\d+\. |\* |#|```)", lines[j]):
                j += 1
            return set(range(i, j))
    raise AssertionError("expected an item matching %r in the baseline, found none" % start_regex)


def item_head_span(lines, span, start_regex):
    """Only the first line of an item, for items whose sub-bullets are named one by one."""
    first, end = span
    for i in range(first, end):
        if re.search(start_regex, lines[i]):
            return {i}
    raise AssertionError("expected a line matching %r in the baseline, found none" % start_regex)


def whole(span):
    return set(range(*span))


def named_lines(rel, lines):
    """Indices of the baseline lines of rel that plan 34 names, so may change."""
    if rel == SKILL:
        five, six = heading_span(lines, r"^5\. Update", 2), heading_span(lines, r"^6\. Prove", 2)
        principles = heading_span(lines, r"^Principles$", 2)
        return (whole(heading_span(lines, r"^Non-Negotiables$", 2)) | whole(heading_span(lines, r"^3\. Run A Playbook", 2))
                | item_span(lines, five, r"^2\. ") | item_span(lines, six, r"^1\. ") | item_span(lines, six, r"^3\. ")
                | item_span(lines, six, r"^4\. ")
                | {i for i in range(*principles) if lines[i].startswith("* **`principle-")})
    if rel == SCRATCH:
        three = heading_span(lines, r"^3\. List Every Check", 3)
        out = {i for i in range(*three) if lines[i].strip() == "STEPS:"}
        for n in range(1, 8):
            out |= item_span(lines, three, r"^%d\. " % n)
        return out
    if rel == EXISTING:
        return item_span(lines, heading_span(lines, r"^4\. Match", 3), r"^5\. ")
    if rel == NEVER_WEAKEN:
        return {i for i, l in enumerate(lines) if l.startswith("description:")
                or l.startswith("The one legitimate reason to change a Check")}
    if rel == CATALOGUE:
        return {i for i, l in enumerate(lines) if l.startswith("| `principle-never-weaken-a-check` |")}
    if rel == JUDGE:
        steps = heading_span(lines, r"^Steps$", 2)
        return (item_span(lines, (0, len(lines)), r"^\* \*\*You change nothing\*\*")
                | item_span(lines, steps, r"^\d+\. \*\*Compare\.\*\*")
                | item_span(lines, steps, r"^\d+\. \*\*Classify every failure\.\*\*"))
    if rel == HANDLER:
        everything = (0, len(lines))
        return (item_span(lines, everything, r"^\* \*\*One change during a run\*\*")
                | item_span(lines, everything, r"^\* \*\*Started inside a Task\*\*"))
    if rel == HANDLE_TASK:
        rules = heading_span(lines, r"^Rules For The Execution Sub-agent$", 2)
        four = heading_span(lines, r"^4\. Execute Each Actionable Item$", 3)
        wrap = heading_span(lines, r"^5\. Wrap Up$", 3)
        five_item = item_head_span(lines, four, r"^5\. \*\*At a verification point\.\*\*")
        bullets = {i for i in range(min(five_item) + 1, four[1])
                   if lines[i].startswith("   * **")}
        # Altered for plan 40 (Task 40.2): plan 40's Permissions allow the line plan/plan-40/task-2.md changes here
        # that this guard holds, step 5.4's `Entries` line (it allows `T<n>: handover`), found by its place in step 5's
        # report, and nothing else. Step 4.5's pass bullet is already named above; step 8 is only added.
        entries = item_head_span(lines, wrap, r"^   - \*\*Entries:\*\* T<n>:")
        return (item_span(lines, rules, r"^\* \*\*One agent of your own at a time\.\*\*")
                | item_span(lines, four, r"^1\. \*\*An item that changes the Verification Layer\.\*\*")
                | five_item | bullets | item_span(lines, wrap, r"^2\. \*\*Run the Task's own verification\*\*")
                | entries)
    if rel == HANDLE_VERIFICATION:
        steps = heading_span(lines, r"^Steps, For A Verification Entry Run By A Judge$", 2)
        return (whole(heading_span(lines, r"^Verdict Format$", 2))
                | item_span(lines, steps, r"^3\. \*\*Pass:\*\*") | item_span(lines, steps, r"^5\. \*\*A Check is flaky"))
    if rel == EXECUTE:
        # Altered for plan 40 (Task 40.1): plan 40's Permissions allow the line plan/plan-40/task-1.md replaces, the
        # Parallel entries rule of step 3.2 (it adds "its helpers"), and nothing else.
        # Altered for plan 40 (Task 40.2): plan 40's Permissions allow the two lines plan/plan-40/task-2.md changes,
        # step 1.4 (the main agent on a `handover` report) and step 3.2 item 3 (on `handover`), each by its place in
        # its own step, and nothing else.
        handover = (item_head_span(lines, heading_span(lines, r"^1\. Identify The Plan or Task$", 2),
                                   r"^4\. Hand over to the Execution Agent\.")
                    | item_head_span(lines, heading_span(lines, r"^3\.2\. Run The Execution Queue$", 3),
                                     r"^3\. \*\*Record every report\.\*\*"))
        return {i for i, l in enumerate(lines) if l.startswith("   * A Check is wrong:")
                or l.startswith("* **Parallel entries.**")} | handover
    if rel == PLAN_FILES:
        return whole(heading_span(lines, r"^Reading a verdict$", 2))
    if rel == JUDGE_PAGE:
        return set(range(len(lines)))
    if rel == HOOK:
        # Altered for plan 40 (Task 40.1): plan 40's Permissions allow the lines plan/plan-40/task-1.md replaces, the
        # docstring's three cross-runner-chef lines and `load_file_list` (one rule added), and nothing else.
        runner = {i for i, l in enumerate(lines) if re.match(r"^cross-runner-chef\s+an agent an Execution Sub-agent "
                                                             r"starts", l)}
        runner |= {i + k for i in runner for k in (1, 2)}
        start = next(i for i, l in enumerate(lines) if l.startswith("def load_file_list("))
        end = next(i for i, l in enumerate(lines) if l.startswith("def on_file_list("))
        return runner | set(range(start, end))
    raise AssertionError("no named lines for %s" % rel)


class WordForWord(Plan34Check):
    """Non-negotiable 5 · Lines no rule here touches stay word for word."""
    GROUP = "plan"

    FILES = [SKILL, SCRATCH, EXISTING, NEVER_WEAKEN, CATALOGUE, JUDGE, HANDLER, HANDLE_TASK, HANDLE_VERIFICATION,
             EXECUTE, PLAN_FILES, JUDGE_PAGE, HOOK]

    @run_scoped
    def test_guard_every_line_no_rule_names_is_kept_in_order(self):
        """Altered for plan 33 (plan/plan-33.md, road map evolution 2026-12-10, decision 1: "Update them."): plan 33's
        edits to the files (test/helpers/plan_33_edits.py) are undone in the new text first; every other line counts."""
        problems = {}
        for rel in self.FILES:
            old = baseline("34", rel).splitlines()
            named = named_lines(rel, old)
            protected = [l for i, l in enumerate(old) if i not in named and l.strip()]
            new = undo_plan_33(rel, read(rel) or "").splitlines()
            missing = kept_in_order(protected, new)
            self.note("%s: %d lines protected, %d named, missing %r" % (rel, len(protected), len(named), missing))
            if missing:
                problems[rel] = missing
        self.save("named-lines.txt", "\n\n".join(
            "%s\n%s" % (rel, "\n".join("  " + baseline("34", rel).splitlines()[i]
                                       for i in sorted(named_lines(rel, baseline("34", rel).splitlines()))))
            for rel in self.FILES))
        self.assertEqual(problems, {}, "expected every line the plan does not name kept word for word and in order, "
                                       "found these changed or gone: %r" % problems)


if __name__ == "__main__":
    unittest.main()
