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
from test.helpers.plan_36 import flat
from test.cross_execute.test_plan_36_task_1_template_and_review import Task1Check

TASK = "skills/cross-execute/playbooks/handle-task.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
NEW_BRANCH = "skills/cross-execute/playbooks/new-branch.md"
DECOMPOSE = "skills/cross-execute/playbooks/task-decompose.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
SKILL = "skills/cross-execute/SKILL.md"
EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
SUB_CHEF = "agents/cross-execute-sub-chef/AGENT.md"
HANDLER = "agents/cross-verification-chef/AGENT.md"
ASKED = (r"\bif (the )?(user|they|you|asked|requested|wanted|needed)|\bwhen (asked|requested|the user|they|you)|"
         r"\bshould the user|\bon (the user'?s )?request|\bon the user'?s|\bopt[- ]?in\b|\boptional|\bunless\b|"
         r"\bwith the user'?s (consent|approval|permission)|\bask the user\b|"
         r"\buser (asks|wants|agrees|approves|says|chooses|requests)|\bat the user'?s")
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
        raw = self.sect(TASK, r"Wrap Up")
        wrap = flat(raw)
        where = "the Wrap Up step of %s (spec 1 and 3, rules 1 and 9)" % TASK
        self.expect(wrap, [r"opening-a-pr\.md", r"--ff-only", r"review the PR at <link>",
                           r"exactly the commit the (judge|verdict) passed"], where)
        # "review the PR at <link>" is the hands-on report, not the PR Review: take it out before looking for the review
        own = re.sub(r"review the PR at <link>", "", wrap)
        self.expect(own, [REVIEW], where + ", a PR Review besides the hands-on \"review the PR at <link>\"")
        self.before(own, REVIEW, r"opening-a-pr\.md", where)
        # the PR opens only after the review says `ok`, not whatever it said
        self.expect(own, [r"open the PR[^.]{0,80}only after (the review says |it says )?`?ok`?"], where + " (rule 1: only after `ok`)")
        self.before(own, r"opening-a-pr\.md", r"--ff-only", where)
        # hands-off pushes the Plan Branch after its fast-forward, on the --ff-only line itself, so GitHub shows the
        # PR as merged; the hands-on "push your branch ... into the Plan Branch" does not count
        ff = flat(self.line(TASK, r"--ff-only"))
        after = ff[ff.index("--ff-only"):]
        self.expect(after, [r"push[^.]{0,80}Plan Branch|Plan Branch[^.]{0,40}push"],
                    where + ", the hands-off line after `--ff-only` (spec 1: hands-off pushes the Plan Branch)")
        # step 5.3 opens the Task PR in both modes: one sentence names the mode-free opening, and the line neither
        # names a mode to restrict it nor puts a condition on it
        step = flat(self.line(TASK, r"Open the Task's PR, then merge or wait"))
        where53 = "step 5.3 of %s (spec 1: every Task that works opens its PR, in both modes)" % TASK
        mode = r"(both|either|each|every|whichever|whatever|any) modes?"
        self.expect(step, [mode + r"[^.]{0,120}Task PR|Task PR[^.]{0,120}" + mode], where53)
        self.expect_not(step, [r"hands-(on|off)", r"\bonly\b", ASKED], where53)

    def test_the_description_is_written_in_the_scratch_folder_and_the_report_names_the_pr(self):
        wrap = self.sect(TASK, r"Wrap Up")
        where = "the Wrap Up step of %s (How: the description lives in the scratch folder, never committed)" % TASK
        scratch = r"description[^.]{0,160}scratch folder|scratch folder[^.]{0,160}description"
        self.expect(flat(wrap), [scratch], where)
        # written before opening-a-pr.md, which opens nothing without a remote, so the description exists either way
        self.before(flat(wrap), scratch, r"opening-a-pr\.md", where + " (spec 8, rule 6: written with or without a "
                    "remote)")
        report = "\n".join(b for b in re.findall(r"```md\n(.*?)```", wrap, re.S) if "**Goal:**" in b)
        self.expect(report, [r"^\s*- \*\*PR:\*\*[^\n]*ready locally", r"^\s*- \*\*PR description:\*\*"],
                    "the report block of %s (How: the report gains PR, with \"ready locally\" without a remote, and "
                    "PR description)" % TASK, re.M)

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
        # one sentence that names step 5 (or the Wrap Up) and runs it for part a, then for part b
        self.expect(flat(self.text_of(TASK)), [
            r"(step 5|Wrap Up)[^.]{0,160}part `?a`?[^.]{0,120}part `?b`?"
            r"|part `?a`?[^.]{0,120}part `?b`?[^.]{0,160}(step 5|Wrap Up)"],
            "%s (How: step 5 runs once for part a and once for part b; rule 21)" % TASK)

    def test_opening_a_pr_is_used_for_a_task_in_both_modes(self):
        when = flat(self.sect(OPENING, r"When To Use"))
        where = "`## When To Use` of %s (rule 1: a Task PR in both modes)" % OPENING
        self.expect(when, [r"handle-task\.md"], where)
        self.expect_not(when, [r"handle-task\.md`? step 5\.3 with `?Task merge approval`? set to `?hands-on",
                               r"only[^.]{0,60}`?hands-on|`?hands-on`?[^.]{0,20}\bonly\b"], where)

    def test_guard_opening_a_pr_opens_only_after_ok_and_nothing_without_a_remote(self):
        # spec 3 and 8, rule 6: the gate every Task PR now goes through; already true, and must stay true
        text = flat(self.text_of(OPENING))
        self.expect(text, [
            r"(open|opening)[^.]{0,60}\bPR\b[^.]{0,40}only after `?ok`?",
            r"no remote[^.]{0,80}(open nothing|no PR|never open)",
        ], "%s (spec 3: no `ok`, no PR; spec 8: no remote, no PR)" % OPENING)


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
        self.expect_not(steps, [r"only (with|if|when)[^.]{0,60}(`?Task merge approval`?|`?hands-on)"], where)

    def test_changing_the_list_splits_a_task_that_is_two_things(self):
        text = flat(self.sect(DECOMPOSE, r"Changing The List"))
        self.expect(text, [
            r"what the user gets[^.]{0,160}needs-human|needs-human[^.]{0,160}what the user gets", r"approved",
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
        # plan 38 (Task 38.1, How "The mode"): `Task merge approval` became `Mode`, `hands-on` became `Hands-on`
        self.expect(verified, [r"With `Mode` set to `Hands-on`, the user merges the Task's PR instead",
                               r"\b(every|each) Task\b[^.]*\bPR\b[^.]*\b(both|either|whatever)\b"],
                    "the `Verified before merged` line of %s (How: the hands-on sentence stays; every Task opens a "
                    "PR in both modes)" % SKILL)
        writers = "\n".join(l for l in text.splitlines() if "**One writer.**" in l)   # step 3.2's, or the one it cites
        self.note("--- One writer lines ---\n%s" % writers)
        self.expect(flat(writers), [r"plan/plan-<id>/prs/"], "the `One writer` lines of %s (rule 7)" % SKILL)
        # the Execution Agent copies each description in and replaces it when the PR's description changes
        both = flat(text + "\n" + self.text_of(TASK))
        where = ("%s or %s (How and rule 7: the description is copied to plan/plan-<id>/prs/<task id>.md and "
                 "replaced when it changes)" % (SKILL, TASK))
        self.expect(both, [r"plan/plan-<id>/prs/<task id>\.md"], where)
        no_ext = re.sub(r"\.md\b", "", both)   # so a sentence is not cut at the dot of a file name
        self.expect(no_ext, [r"prs/[^.]{0,200}(replac|overwrit)|(replac|overwrit)[^.]{0,200}prs/"], where)
        self.expect(flat(text), [r"pr-<task id>\.md"], "%s (rule 9: the PR Review's verdict is saved)" % SKILL)
        record = next((b for b in re.findall(r"```md\n(.*?)```", text, re.S) if "What it needs from the user" in b), "")
        self.expect(record, [r"^- \*\*Picture:\*\*"], "the `## Needs human` record format of %s (rule 5)" % SKILL, re.M)
        report = flat(self.line(SKILL, r"every Task's PR"))
        self.expect_not(report, [r"hands-on"], "the wrap-up report line of %s that lists every Task's PR (How: L202 "
                        "lists every Task's PR, in both modes)" % SKILL)
        # plan 38 (Task 38.1, rule 6): the wrap-up commit moves from SKILL.md step 4.6 into shipping.md's done commit
        ship = "skills/cross-execute/playbooks/shipping.md"
        commits = [l for rel in (SKILL, ship) for l in self.text_of(rel).splitlines()
                   if re.search(r"\bcommit", l, re.I) and "verdicts/" in l]
        self.note("--- commit lines with verdicts/ in %s and %s ---\n%s" % (SKILL, ship, "\n".join(commits)))
        if not commits:
            self.fail("expected a line of %s or %s that commits verdicts/, found none" % (SKILL, ship))
        self.expect(flat("\n".join(commits)), [r"prs/"],
                    "the wrap-up commit line of %s or %s (rule 7: prs/ is committed with verdicts/)" % (SKILL, ship))
        step2 = flat(section_between(text, r"^2\. Spawn a fresh Verification Handler", r"^3\. "))
        self.expect(step2, [r"gitattributes|linguist-generated|fold"],
                    "step 2's brief to the Verification Handler in %s (rule 20)" % SKILL)

    def test_agents_open_every_task_pr_run_the_pr_review_and_fold_test_code(self):
        # plan 38 (Task 38.1, rule 1): the `Mode` row replaces `Task merge approval`; its `Hands-off` still opens
        # each Task PR and merges it for the user, never with no PR
        row = flat(self.line(EXEC_CHEF, r"^\| Mode \|"))
        self.expect(row, [r"`Hands-off` \(each Task PR[^)]*merged for the user"], "the `Mode` row of %s" % EXEC_CHEF)
        self.expect_not(row, [r"with no PR"], "the `Mode` row of %s" % EXEC_CHEF)
        # Altered for plan 40 (Task 40.1): plan/plan-40/task-1.md How turns "The only agents you may start are" into
        # "The agents you may start are", so the line is found by either; it must still name the PR Review.
        self.expect(flat(self.line(SUB_CHEF, r"(only )?agents you may start")), [REVIEW],
                    "the line of %s that lists the agents it may start" % SUB_CHEF)
        self.expect(flat(self.text_of(HANDLER)), [
            r"\.gitattributes", r"linguist-generated", r"Builder Tests",
            r"`<pattern> linguist-generated` for the verification home[^.]{0,20} and one for the Builder Tests Place",
            r"(only )?if (it is |they are )?missing",
            r"(never|no other)[^.]{0,40}(other )?line",
            r"chore\(<plan id>\): fold test code in PRs", r"Plan Branch",
        ], "%s (rule 20, spec 7)" % HANDLER)
        # the fold is not conditional on the user asking, in the agent file or in step 2 of the skill: "only if it
        # is missing" and "already there" are about the lines, not the user, so they are taken out first
        def unconditional(text):
            return re.sub(r"(only )?if (it is |they are |the line is )?missing|unless[^.,;]{0,40}already there", "", text)
        agent_fold = flat(self.line(HANDLER, r"\*\*Fold test code in PRs\.\*\*"))
        self.expect_not(unconditional(agent_fold), [ASKED, r"\bonly if\b"], "the fold paragraph of %s (rule 20: "
                        "the fold happens without the user asking)" % HANDLER)
        skill_fold = flat(self.line(SKILL, r"fold test code in PRs"))
        self.expect(skill_fold, [r"\b(ask|have|tell|brief)\b[^.]{0,30}\bfold test code"],
                    "the fold line of step 2 of %s (rule 20: it asks the Verification Handler to fold)" % SKILL)
        self.expect_not(unconditional(skill_fold), [ASKED, r"\bonly if\b"], "the fold line of step 2 of %s "
                        "(rule 20: no condition on the user asking)" % SKILL)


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
