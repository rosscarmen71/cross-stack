"""Task 36.2: every Task opens its own PR (plan/plan-36/task-2.md, task-2-demos/01-one-pr-per-task.spec.md, rules 1,
2, 4 to 7, 9, 12, 20, 21 of demos/01-prs-you-can-review.spec.md, and the builder's side of rules 13 to 15).

The playbooks and agents are Markdown an agent reads, so these Checks read that text, finding each step by its heading
or its first words and each rule by what it says. The practice runs (Must-haves 1, 2 and 4) need a live signed-in
session and cross-pr-sandbox; test/plan-36-coverage.md lists them uncovered, needs-human.

chose reading the text over a live run and over a fixed copy of the expected playbooks, because a live run needs a
signed-in session no Check can start, and a fixed copy fails on every wording the Sub-plan leaves open."""
import os
import re

from test.helpers.base import ROOT, read, run_scoped
from test.plan_36 import flat
from test.plan_36.test_task_1_template_and_review import Task1Check

TASK = "skills/cross-execute/playbooks/handle-task.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
NEW_BRANCH = "skills/cross-execute/playbooks/new-branch.md"
DECOMPOSE = "skills/cross-execute/playbooks/task-decompose.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
SKILL = "skills/cross-execute/SKILL.md"
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
SUB_CHEF = "agents/cross-execute-sub-chef/AGENT.md"
HANDLER = "agents/cross-verification-chef/AGENT.md"
REVIEW = r"PR Review|review(s|ing)? (of )?(a|the|its|your) PR"


def section(text, heading_regex):
    """The text under the first Markdown heading matching heading_regex, up to the next heading of the same or a
    higher level; None when missing."""
    lines, out, level = (text or "").splitlines(), None, None
    for line in lines:
        m = re.match(r"^(#{1,6}) (.*)$", line)
        if out is not None and m and len(m.group(1)) <= level:
            break
        if out is not None:
            out.append(line)
        elif m and re.search(heading_regex, m.group(2), re.I):
            out, level = [], len(m.group(1))
    return None if out is None else "\n".join(out)


def first_line(text, regex):
    return next((l for l in (text or "").splitlines() if re.search(regex, l)), None)


class Task2Check(Task1Check):
    GROUP = "task-2"

    def sect(self, rel, heading_regex):
        found = section(self.text_of(rel), heading_regex)
        if found is None:
            self.fail("expected a heading matching %r in %s, found none" % (heading_regex, rel))
        self.note("--- %s in %s ---\n%s" % (heading_regex, rel, found))
        return found

    def line(self, rel, regex):
        found = first_line(self.text_of(rel), regex)
        if found is None:
            self.fail("expected a line matching %r in %s, found none" % (regex, rel))
        self.note("--- line %r in %s ---\n%s" % (regex, rel, found))
        return found

    def before(self, text, first, then, where):
        a, b = re.search(first, text, re.I | re.S), re.search(then, text, re.I | re.S)
        self.note("%r at %s, %r at %s" % (first, a and a.start(), then, b and b.start()))
        if not (a and b and a.start() < b.start()):
            self.fail("expected %s to say %r before %r, found %s" % (
                where, first, then, "the first at %s and the second at %s" % (a and a.start(), b and b.start())))


class HandleTask(Task2Check):
    """handle-task.md: spec 1, 3, 4, 5, 6; rules 1, 4, 5, 9, 21 and the builder's side of 13 to 15."""

    def test_every_task_opens_its_pr_after_the_pr_review_then_hands_off_merges_ff_only_and_pushes(self):
        wrap = flat(self.sect(TASK, r"Wrap Up"))
        where = "the Wrap Up step of %s (spec 1, rule 1)" % TASK
        self.expect(wrap, [REVIEW, r"opening-a-pr\.md", r"--ff-only",
                           r"push[^.]{0,80}Plan Branch|Plan Branch[^.]{0,40}push",
                           r"review the PR at <link>"], where)
        self.before(wrap, REVIEW, r"--ff-only", where)
        self.before(wrap, r"opening-a-pr\.md", r"--ff-only", where)

    def test_the_description_is_written_in_the_scratch_folder_and_the_report_names_the_pr(self):
        wrap = self.sect(TASK, r"Wrap Up")
        self.expect(flat(wrap), [r"description[^.]{0,160}scratch folder|scratch folder[^.]{0,160}description"],
                    "the Wrap Up step of %s (How: the description lives in the scratch folder, never committed)" % TASK)
        report = "\n".join(b for b in re.findall(r"```md\n(.*?)```", wrap, re.S) if "**Goal:**" in b)
        self.expect(report, [r"^\s*- \*\*PR:\*\*", r"^\s*- \*\*PR description:\*\*"],
                    "the report block of %s (How: the report gains PR and PR description)" % TASK, re.M)

    def test_the_builder_makes_before_and_after_and_copies_the_judges_tests_part(self):
        text = flat(self.text_of(TASK))
        self.expect(text, [
            r"screenshot", r"before[^.]{0,160}after",
            r"quoted block|real run'?s output",
            r"detach",                                          # the before, on the Plan Branch tip, in a throwaway
            r"cross/plan-<id>-pictures", r"--orphan",
            r"Tests in plain words[^.]{0,200}word for word|word for word[^.]{0,200}Tests in plain words",
        ], "%s (the builder's side of rules 13 to 15)" % TASK)

    def test_after_changes_asked_for_in_a_pr_the_review_runs_again_before_pushing(self):
        step = self.line(TASK, r"Comments that ask for changes")
        self.expect(flat(step), [r"(%s)[^.].*push" % REVIEW],
                    "the `Comments that ask for changes` step of %s (How: step 7 runs the PR Review again before "
                    "pushing)" % TASK)

    def test_a_stuck_task_and_a_plan_or_unlabeled_entry_open_no_pr(self):
        text = flat(self.text_of(TASK))
        self.expect(text, [
            r"stuck[^.]{0,160}\b(no|never)\b[^.]{0,40}\bPR\b|\b(no|never)\b[^.]{0,20}\bPR\b[^.]{0,160}stuck",
            r"\*\*Picture:\*\*",
            r"`plan` entr[^.]{0,200}\b(no|never)\b[^.]{0,40}\bPR\b|\b(no|never)\b[^.]{0,20}\bPR\b[^.]{0,200}`plan` entr",
            r"unlabeled[^.]{0,200}\b(no|never)\b[^.]{0,40}\bPR\b|\b(no|never)\b[^.]{0,20}\bPR\b[^.]{0,200}unlabeled",
        ], "%s (spec 4 and 5, rules 4 and 5)" % TASK)

    def test_a_split_task_runs_the_wrap_up_for_part_a_then_part_b(self):
        self.before(flat(self.text_of(TASK)), r"part `?a`?", r"part `?b`?", "%s (How: step 5 runs for part a, then "
                    "for part b; rule 21)" % TASK)

    def test_opening_a_pr_is_used_for_a_task_in_both_modes(self):
        when = flat(self.sect(OPENING, r"When To Use"))
        self.expect(when, [r"handle-task\.md"], "`## When To Use` of %s" % OPENING)
        self.expect_not(when, [r"handle-task\.md`? step 5\.3 with `?Task merge approval`? set to `?hands-on"],
                        "`## When To Use` of %s (rule 1: a Task PR in both modes)" % OPENING)


class OtherPlaybooks(Task2Check):
    """handle-verification.md (rule 12, spec 4), new-branch.md (rule 2, spec 2), task-decompose.md (rule 21, spec 6)."""

    def test_a_fix_branch_of_the_final_verification_opens_a_fix_pr_before_it_merges(self):
        step = flat(self.line(VERIFY, r"cross/plan-<id>-fix-<attempt>"))
        where = "the fix-loop step of %s that names `cross/plan-<id>-fix-<attempt>` (rule 12, spec 4)" % VERIFY
        self.expect(step, [r"fix PR"], where)
        self.before(step, r"fix PR", r"merges? as `?hands-off", where)

    def test_the_plan_branch_is_pushed_whenever_there_is_a_remote(self):
        steps = flat(self.sect(NEW_BRANCH, r"For The Plan Branch"))
        where = "\"Steps, For The Plan Branch\" of %s (rule 2, spec 2)" % NEW_BRANCH
        self.expect(steps, [r"git push -u origin cross/plan-<id>", r"remote"], where)
        self.expect_not(steps, [r"only with `?Task merge approval`?"], where)

    def test_changing_the_list_splits_a_task_that_is_two_things(self):
        text = flat(self.sect(DECOMPOSE, r"Changing The List"))
        self.expect(text, [
            r"needs-human", r"approved",
            r"part `?a`?", r"part `?b`?", r"<task id>a", r"<task id>b",
            r"cross/plan-<id>-task-<n>b", r"part `?a`?'?s branch",
            r"expected: unfinished work",
            r"## Not included",
            r"road map evolution",
        ], "\"Changing The List\" of %s (rule 21, spec 6)" % DECOMPOSE)


class SkillAndAgents(Task2Check):
    """skills/cross-execute/SKILL.md and the three agents: rules 1, 5, 7, 9, 20."""

    def test_skill_says_every_task_opens_a_pr_saves_prs_and_draws_the_stuck_task(self):
        text = self.text_of(SKILL)
        verified = flat(self.line(SKILL, r"\*\*Verified before merged\.\*\*"))
        self.expect(verified, [r"With `Task merge approval` set to `hands-on`, the user merges the Task's PR instead",
                               r"\b(every|each) Task\b[^.]*\bPR\b[^.]*\b(both|either|whatever)\b"],
                    "the `Verified before merged` line of %s (How: the hands-on sentence stays; every Task opens a "
                    "PR in both modes)" % SKILL)
        writers = "\n".join(l for l in text.splitlines() if "**One writer.**" in l)   # step 3.2's, or the one it cites
        self.note("--- One writer lines ---\n%s" % writers)
        self.expect(flat(writers), [r"plan/plan-<id>/prs/"], "the `One writer` lines of %s (rule 7)" % SKILL)
        self.expect(flat(text), [r"pr-<task id>\.md"], "%s (rule 9: the PR Review's verdict is saved)" % SKILL)
        record = next((b for b in re.findall(r"```md\n(.*?)```", text, re.S) if "What it needs from the user" in b), "")
        self.expect(record, [r"^- \*\*Picture:\*\*"], "the `## Needs human` record format of %s (rule 5)" % SKILL, re.M)
        report = flat(self.line(SKILL, r"every Task's PR"))
        self.expect_not(report, [r"hands-on"], "the wrap-up report line of %s that lists every Task's PR (How: L202 "
                        "lists every Task's PR, in both modes)" % SKILL)
        self.expect(flat(self.line(SKILL, r"Commit the plan and Sub-plan files")), [r"prs/"],
                    "the wrap-up commit line of %s (rule 7: prs/ is committed with verdicts/)" % SKILL)
        step2 = flat(section_between(text, r"^2\. Spawn a fresh Verification Handler", r"^3\. "))
        self.expect(step2, [r"gitattributes|linguist-generated|fold"],
                    "step 2's brief to the Verification Handler in %s (rule 20)" % SKILL)

    def test_agents_open_every_task_pr_run_the_pr_review_and_fold_test_code(self):
        row = flat(self.line(EXEC_CHEF, r"^\| Task merge approval \|"))
        self.expect(row, [r"opens the Task's PR and merges it right away"],
                    "the `Task merge approval` row of %s" % EXEC_CHEF)
        self.expect_not(row, [r"with no PR"], "the `Task merge approval` row of %s" % EXEC_CHEF)
        self.expect(flat(self.line(SUB_CHEF, r"only agents you may start")), [REVIEW],
                    "the line of %s that lists the agents it may start" % SUB_CHEF)
        self.expect(flat(self.text_of(HANDLER)), [
            r"\.gitattributes", r"linguist-generated", r"Builder Tests",
            r"(only )?if (it is |they are )?missing",
            r"(never|no other)[^.]{0,40}(other )?line",
            r"chore\(<plan id>\): fold test code in PRs", r"Plan Branch",
        ], "%s (rule 20, spec 7)" % HANDLER)


def section_between(text, first, last):
    lines = (text or "").splitlines()
    start = next((i for i, l in enumerate(lines) if re.search(first, l)), None)
    if start is None:
        return ""
    end = next((i for i in range(start + 1, len(lines)) if re.search(last, lines[i])), len(lines))
    return "\n".join(lines[start:end])


class GitAttributes(Task2Check):
    """Permissions: `.gitattributes` may gain the two fold lines of rule 20, and nothing else in it may change. This
    project has no `.gitattributes` before the build, so every line in it must be one of the two fold lines."""

    @run_scoped
    def test_guard_this_projects_gitattributes_holds_only_the_fold_lines(self):
        text = read(".gitattributes")
        self.note("project root: %s; .gitattributes: %s" % (ROOT, "absent" if text is None else "\n" + text))
        if text is None:
            return
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        allowed = {"test/** linguist-generated", "builder-tests/** linguist-generated"}
        other = [l for l in lines if l not in allowed]
        twice = [l for l in set(lines) if lines.count(l) > 1]
        self.assertEqual((other, twice), ([], []), "expected .gitattributes to hold only `test/** linguist-generated` "
                         "and `builder-tests/** linguist-generated`, each once, found other lines %s and repeated "
                         "lines %s" % (other, twice))
