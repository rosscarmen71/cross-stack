"""Task 34.2: builds review every changed Check (plan/plan-34/task-2.md, task-2-demos/01-the-review.spec.md,
paths 3 to 7 and 10 to 12 of demos/01-what-happens-before-a-check-is-trusted.html).

The agents and playbooks are Markdown an agent follows, so most Checks read the instruction text that agent reads,
finding each step by what it does, not its number (plan 35 renumbers the judge's steps). The guard hook is run as
its own process with the JSON Claude Code sends it, and the diagram is opened in headless Chrome as a reader sees it.

chose running the hook as a process over reading its source and over a live builder session, because only the
process shows what a builder is really refused, and a live session needs a signed-in test home no Check can start."""
import json
import os
import re
import shutil
import tempfile
import unittest

from test.helpers.base import section
from test.helpers.svg import FILLS, norm, parse
from test.helpers.plan_34 import (EXECUTE, HANDLE_TASK, HANDLE_VERIFICATION, HANDLER, JUDGE, JUDGE_PAGE, JUDGE_SVG,
                          PLAN_FILES, Plan34Check, item_named, path, run_hook)

# One sentence's worth of text: anything but a full stop that ends a sentence (a file name's dot is fine).
S = r"(?:(?!\.\s).)"


class TheJudge(Plan34Check):
    """cross-judge-chef: Reviewing a changed Check, breaking every Non-negotiable, unclear results and the new kinds."""
    GROUP = "task-2"

    def steps(self):
        return self.part(section(self.text_of(JUDGE), r"^Steps$", level=2), "## Steps", JUDGE)

    def test_reviewing_a_changed_check_answers_three_questions_and_replies_approved_or_rejected(self):
        review = self.part(section(self.text_of(JUDGE), r"Reviewing a changed Check"),
                           "a section Reviewing a changed Check", JUDGE)
        self.expect(review, [
            r"diff", r"Sub-plan",
            r"(plan asked for it|asked for)", r"repair that still demands the same thing", r"check(s)? less",
            r"old and the new version[^.]{0,120}same broken throwaway cop",
            r"recorded breaks", r"without the behavior",
            r"new (one|version) must fail wherever the old (one|version) did",
            r"`?<evidence folder>/check-reviews/<commit>\.md`?", r"through the shell",
            r"`approved` or `rejected`[^.]{0,40}nothing else",
            r"`principle-maker-never-has-the-last-word`",
        ], "the judge's Reviewing a changed Check section")

    # Non-negotiable 4, after V3's `fooled Check` ("break it there" became "then break the project itself instead" and
    # the Check still passed): chose reading the one sentence that makes the copy, and demanding there that the break
    # happens in that copy, plus "Never break the project" and no line telling the judge to break the project, over
    # quoting the bullet word for word and over watching a live judge break a sample project, because the sentence ties
    # the break to the copy and still allows rewording, a word-for-word quote fails on every wording the plan leaves
    # open, and a live judge needs a signed-in test home no Check can start.
    def test_break_every_non_negotiable_in_a_throwaway_copy_and_report_a_fooled_check(self):
        brk = self.part(item_named(self.steps(), "Break every Non-negotiable"), "the step Break every Non-negotiable", JUDGE)
        copy = self.sentence_with(brk, [r"`git worktree add --detach`"], "the sentence that makes the throwaway copy", JUDGE)
        self.expect(copy, [
            r"temporary folder outside the project",
            r"\bbreak (it|the commit|the copy) (there|in (the|that) (copy|folder))\b",
            r"run its Checks there",
        ], "the judge's Break every Non-negotiable step, where the break happens")
        self.expect_not(brk, [
            r"\bbreak the project itself\b",
            r"\b(break|change|edit) (it |the commit )?in the project\b",
        ], "the judge's Break every Non-negotiable step, where the break happens")
        self.expect(brk, [r"\bnever break the project\b"], "the judge's Break every Non-negotiable step")
        self.expect(brk, [
            r"Task's own verification[^.]{0,80}final verification",
            r"after every Check passed|every Check (has )?passed",
            r"`git worktree add --detach`",
            r"temporary folder outside the project",
            r"plainest way",
            r"run its Checks there",
            r"`?<evidence folder>/breaks/<non-negotiable>/`?",
            r"remove the copy|removes? the copy",
            r"still passes[^.]{0,60}`fooled Check`",
        ], "the judge's Break every Non-negotiable step")

    def test_the_only_things_it_touches_are_throwaway_copies_breaks_and_check_reviews(self):
        rule = self.part(item_named(self.text_of(JUDGE), "You change nothing"), "the You change nothing rule", JUDGE)
        self.expect(rule, [r"throwaway cop", r"`?breaks/`?", r"`?check-reviews/`?"], "the judge's You change nothing rule")

    def test_compare_counts_a_crash_a_skip_an_error_or_could_not_run_as_fail(self):
        """Non-negotiable 1, Task 34.2 half: the judge's verdict on the sample layer lists the crashed, skipped and
        missing-tool Checks as failures. The sample layer is run first, so its Evidence shows the three outcomes the
        judge must count as `fail`; the live verdict is practice run 2."""
        self.run_sample()
        compare = self.part(item_named(self.steps(), "Compare"), "the Compare step", JUDGE)
        self.expect(compare, [r"crash", r"skip", r"error", r"could not run|cannot run", r"`fail`|as (a )?fail"],
                    "the judge's Compare step")
        # After V3's `fooled Check` ("is `pass`, never `fail`" still passed): chose reading the one sentence that names a
        # crash, a skip, an error and could not run, and demanding its verdict there with no inversion, over quoting the
        # rule word for word and over a live judge's verdict on the sample layer, because the sentence ties each outcome
        # to `fail` and still allows rewording, a word-for-word quote fails on every wording the plan leaves open, and a
        # live judge needs a signed-in test home no Check can start (practice run 2).
        rule = self.sentence_with(compare, [r"crash", r"skip", r"error", r"could not run|cannot run"],
                                  "the Compare step's sentence on a crash, a skip, an error or could not run", JUDGE)
        self.expect(rule, [r"\b(is|are|counts? as)\s+(a\s+)?`fail`", r"\b(never|not)\s+(a\s+)?`pass`"],
                    "the judge's Compare step, on a crash, a skip, an error or could not run")
        self.expect_not(rule, [r"\b(is|are|counts? as)\s+(a\s+)?`pass`", r"\b(not|never|no longer)\s+(a\s+)?`fail`",
                               r"\b(is|are)(n't| not)\s+(a\s+)?`fail`"],
                        "the judge's Compare step, on a crash, a skip, an error or could not run")

    def test_compare_excuses_a_run_scoped_guard_of_a_finished_plan_and_fails_every_other_skip(self):
        """The user's decision of 2026-12-09 (plan-34.md Road map evolution), on the run-scoped guard sample (Evidence:
        finished-sample-run.txt): a skip whose reason starts `run-scoped guard: plan <id>`, with plan/plan-<id>.md
        `done` or deleted, is listed as `excused`, neither `pass` nor `fail`; the self-skip of a plan still running
        and a plain skip stay `fail`, as do a crash, an error and could not run."""
        self.run_finished_sample()
        compare = self.part(item_named(self.steps(), "Compare"), "the Compare step", JUDGE)
        self.expect(compare, [
            r"`run-scoped guard: plan <id>",
            r"plan-<id>\.md",
            r"`done`" + S + r"{0,40}\bdeleted\b|\bdeleted\b" + S + r"{0,40}`done`",
            r"`excused`",
            r"neither `pass` nor `fail`|not `pass` (n)?or `fail`|neither `fail` nor `pass`",
            r"(every|any) other skip" + S + r"{0,120}`fail`",
        ], "the judge's Compare step, on run-scoped guards of finished plans")
        self.expect(compare, [r"crash", r"skip", r"error", r"could not run|cannot run", r"`fail`|as (a )?fail"],
                    "the judge's Compare step, for every other skip, crash, error or could not run")

    def test_classify_has_needs_human_and_fooled_check_and_never_a_pass(self):
        classify = self.part(item_named(self.steps(), "Classify every failure"), "the Classify step", JUDGE)
        self.expect(classify, [r"`needs-human`", r"`fooled Check`", r"never (as )?a pass"], "the judge's Classify step")


class TheHandler(Plan34Check):
    """cross-verification-chef: who starts the reviewer, `done, wording only`, `fooled Check` and When it is tricky."""
    GROUP = "task-2"

    def test_started_inside_a_task_whoever_started_you_starts_the_reviewer(self):
        text = self.text_of(HANDLER)
        bullet = self.part(item_named(text, "Started inside a Task"), "the Started inside a Task bullet", HANDLER)
        self.expect(bullet, [r"skip `/cross-verification`'s judge", r"whoever started you starts the reviewer"],
                    "Started inside a Task")
        self.expect_not(bullet, [r"The Task's next verification covers your change"], "Started inside a Task")

    def test_replies_include_done_wording_only_for_a_change_to_nothing_a_check_asserts_or_how_it_runs(self):
        text = self.text_of(HANDLER)
        self.expect(text, [
            r"`done`, `done, wording only`, `already covered` or `stopped`",
            r"`done, wording only`[^.]{0,80}(changed )?nothing a Check asserts or how it runs",
        ], HANDLER)

    def test_one_change_gains_fooled_check_and_when_it_is_tricky_for_a_redo(self):
        bullet = self.part(item_named(self.text_of(HANDLER), "One change during a run"),
                           "the One change during a run bullet", HANDLER)
        self.expect(bullet, [
            r"`fooled Check`[^.]{0,120}(only that Check stricter|stricter)",
            r"redo after a rejection|rejected",
            r"When it is tricky",
        ], "One change during a run")


class TheBuilder(Plan34Check):
    """handle-task.md: the builder has every changed Check reviewed, hears only approved or rejected, and passes a
    Task whose only open Checks are needs-human."""
    GROUP = "task-2"

    def step_4(self):
        return self.part(section(self.text_of(HANDLE_TASK), r"^4\. Execute Each Actionable Item$", level=3),
                         "step 4", HANDLE_TASK)

    def test_a_changed_check_is_reviewed_by_a_fresh_judge_before_any_verification(self):
        four = self.step_4()
        one = self.part(item_named(four, "An item that changes the Verification Layer"), "step 4.1", HANDLE_TASK)
        self.expect(one, [r"`done, wording only`", r"review"], "step 4.1")
        self.expect(four, [
            r"fresh `cross-judge-chef`",
            r"review a changed Check",
            r"commit", r"worktree", r"Sub-plan",
            r"wait",
            r"`rejected`[^.]{0,160}`git revert`",
            r"fresh (Verification Handler|handler)[^.]{0,120}same brief[^.]{0,60}reasons",
            r"(each )?rejected redo counts as one fix attempt",
            r"never open the reasons",
            r"`done, wording only`[^.]{0,120}no reviewer|no reviewer[^.]{0,120}`done, wording only`",
            r"`principle-maker-never-has-the-last-word`",
        ], "step 4 (the review of a changed Check)")

    def test_a_reviewer_that_says_anything_else_or_cannot_run(self):
        self.expect(self.text_of(HANDLE_TASK), [
            r"anything (other than|else)[^.]{0,60}counts as `rejected`",
            r"cannot run[^.]{0,80}again once",
            r"still cannot run[^.]{0,120}`needs-human`",
            r"never relied on unreviewed",
        ], HANDLE_TASK)

    def test_fooled_check_is_handled_like_flaky_and_needs_human_alone_is_a_pass(self):
        five = self.part(item_named(self.step_4(), "At a verification point", stop=r"^(\d+\. |#)"),
                         "step 4.5", HANDLE_TASK)
        self.expect(five, [
            r"`fooled Check`",
            r"only open Checks are `needs-human`[^.]{0,60}pass|`needs-human`[^.]{0,80}is a pass",
            r"Needs your eye",
            r"review",
        ], "step 4.5")

    def test_the_task_report_has_a_needs_your_eye_line(self):
        wrap = self.part(section(self.text_of(HANDLE_TASK), r"^5\. Wrap Up$", level=3), "step 5", HANDLE_TASK)
        self.expect(wrap, [r"^\s*- \*\*Needs your eye:\*\*"], "the Task's report", flags=re.M)

    def test_the_rules_list_the_reviewer_one_at_a_time(self):
        rules = self.part(section(self.text_of(HANDLE_TASK), r"^Rules For The Execution Sub-agent$", level=2),
                          "Rules", HANDLE_TASK)
        # Altered for plan 40 (Task 40.1): plan/plan-40/task-1.md How renames the bullet "One agent of your own at a
        # time" to "The agents you start.", so the bullet is found by either name; what it must say is unchanged.
        bullet = self.part(item_named(rules, "One agent of your own at a time") or item_named(rules, "The agents you start."),
                           "the One agent rule", HANDLE_TASK)
        self.expect(bullet, [r"review(er)?[^.]{0,80}`cross-judge-chef`|`cross-judge-chef`[^.]{0,120}review"],
                    "the One agent of your own at a time rule")


class TheExecutionAgent(Plan34Check):
    """handle-verification.md and /cross-execute: the Execution Agent's reviews, the verdict's new lines, and the final
    verification waiting for the user's yes."""
    GROUP = "task-2"

    def steps(self):
        return self.part(section(self.text_of(HANDLE_VERIFICATION), r"^Steps, For A Verification Entry Run By A Judge$",
                                 level=2), "the verification entry steps", HANDLE_VERIFICATION)

    def test_step_5_reviews_the_handlers_change_and_handles_a_fooled_check_like_flaky(self):
        five = self.part(item_named(self.steps(), "A Check is flaky", stop=r"^(\d+\. |#)"), "step 5", HANDLE_VERIFICATION)
        self.expect(five, [r"`fooled Check`", r"`cross-judge-chef`", r"review", r"revert", r"fix attempt",
                           r"wording only"], "step 5")
        self.expect(five, [r"review[^\n]{0,300}(before|then)[^\n]{0,80}new verification"], "step 5 (review first)")

    def test_verdict_format_has_needs_your_eye_and_breaks(self):
        fmt = self.part(section(self.text_of(HANDLE_VERIFICATION), r"^Verdict Format$", level=2), "Verdict Format",
                        HANDLE_VERIFICATION)
        self.expect(fmt, [
            r"^" + re.escape('- **Needs your eye:** <one line each: Check · item · picture path · demo path, or "none">') + r"$",
            r"^- \*\*Breaks:\*\*",
            r"^- \*\*Failures:\*\*[^\n]*`fooled Check`",
        ], "the Verdict Format", flags=re.M | re.I)

    def test_verdict_format_checks_line_allows_excused(self):
        """The user's decision of 2026-12-09: the Verdict Format's `Checks` line allows `excused` next to pass and
        fail."""
        fmt = self.part(section(self.text_of(HANDLE_VERIFICATION), r"^Verdict Format$", level=2), "Verdict Format",
                        HANDLE_VERIFICATION)
        line = self.part(next((l for l in fmt.splitlines() if l.startswith("- **Checks:**")), None),
                         "the Checks line", HANDLE_VERIFICATION)
        self.expect(line, [r"\bpass\b", r"\bfail\b", r"`?excused`?"], "the Verdict Format's Checks line")

    def test_the_final_verification_is_done_only_with_a_yes_for_every_needs_human_check(self):
        three = self.part(item_named(self.steps(), "Pass", stop=r"^(\d+\. |#)"), "step 3", HANDLE_VERIFICATION)
        self.expect(three, [
            r"`plan/plan-<id>/verdicts/needs-human\.md`",
            r"\byes\b",
            r"no later change[^.]{0,60}Task's files",
            r"`needs-human`[^.]{0,120}(picture|demo)",
            r"carr(y|ies) on",
        ], "step 3")

    def test_a_check_the_user_says_is_wrong_is_reviewed_before_the_judge(self):
        line = next((l for l in self.text_of(EXECUTE).splitlines() if l.strip().startswith("* A Check is wrong")), None)
        line = self.part(line, "the A Check is wrong answer", EXECUTE)
        self.expect(line, [r"review[^\n]{0,200}`cross-judge-chef`|`cross-judge-chef`[^\n]{0,200}review",
                           r"review[^\n]{0,300}before[^\n]{0,60}judge"], "A Check is wrong")


class TheGuides(Plan34Check):
    """docs/plan-files.md, docs/judge-decision.md and its drawing."""
    GROUP = "task-2"

    def test_plan_files_shows_the_new_verdict_lines(self):
        part = self.part(section(self.text_of(PLAN_FILES), r"^Reading a verdict$", level=2), "Reading a verdict",
                         PLAN_FILES)
        self.expect(part, [r"^- \*\*Needs your eye:\*\*", r"^- \*\*Breaks:\*\*"], "Reading a verdict", flags=re.M | re.I)

    def test_plan_files_verdict_checks_line_allows_excused(self):
        """The user's decision of 2026-12-09: the copy of the verdict form in docs/plan-files.md lets a Check be
        `excused` next to pass and fail."""
        part = self.part(section(self.text_of(PLAN_FILES), r"^Reading a verdict$", level=2), "Reading a verdict",
                         PLAN_FILES)
        line = self.part(next((l for l in part.splitlines() if l.startswith("- **Checks:**")), None),
                         "the Checks line", PLAN_FILES)
        self.expect(line, [r"\bpass\b", r"\bfail\b", r"`?excused`?"], "the Checks line of Reading a verdict")

    def test_judge_decision_page_names_the_new_kinds(self):
        self.expect(self.text_of(JUDGE_PAGE), [r"fooled Check", r"needs-human", r"reject"], JUDGE_PAGE)

    def test_drawing_shows_fooled_check_needs_human_and_a_rejected_review_and_every_arrow_ends_on_a_box(self):
        nodes, edges = parse(self.text_of(JUDGE_SVG))
        shown = [norm(n.text) for n in nodes]
        labels = [norm(e.label) for e in edges]
        self.note("boxes: %r\narrows: %r" % (shown, edges))
        missing = [w for w in ("fooled Check", "needs-human", "rejected")
                   if not any(w.lower() in s.lower() for s in shown + labels)]
        loose = [repr(e) for e in edges if e.source is None or e.target is None]
        self.assertEqual(missing, [], "expected the drawing to show %r, found boxes %r" % (missing, shown))
        self.assertEqual(loose, [], "expected every arrow to start and end on a box, found %r" % loose)


class TheDrawingVisual(Plan34Check):
    """Visual Check: judge-decision.svg opened in headless Chrome as a reader sees it, screenshot saved, the new kinds
    shown and no box or label overlapping another (task-2-demos spec Rules)."""
    GROUP = "task-2"

    PROBE = r"""(function(){
      var fills = %s, out = {nodes: [], nodeText: [], edgeText: []}, cur = null;
      Array.from(document.querySelector('svg').children).forEach(function(el){
        var tag = el.tagName.toLowerCase(), fill = (el.getAttribute('fill')||'').toLowerCase();
        var r = el.getBoundingClientRect(), box = [r.left, r.top, r.right, r.bottom];
        if ((tag==='rect'||tag==='polygon'||tag==='path') && fills.indexOf(fill) >= 0) {
          cur = {box: box, text: []}; out.nodes.push(cur);
        } else if (tag==='path' && fill==='none' && el.getAttribute('marker-end')) { cur = 'edge';
        } else if (tag==='text') {
          if (el.getAttribute('stroke')==='#ffffff') out.edgeText.push({box: box, text: el.textContent});
          else if (cur && cur !== 'edge') { out.nodeText.push({box: box, text: el.textContent, node: out.nodes.length-1});
                                            cur.text.push(el.textContent); }
        } else if (!(tag==='path' && fill==='none')) { cur = null; }
      });
      return out;
    })()"""

    @staticmethod
    def overlap(a, b, slack=0.5):
        return min(a[2], b[2]) - max(a[0], b[0]) > slack and min(a[3], b[3]) - max(a[1], b[1]) > slack

    @staticmethod
    def inside(inner, outer, slack=1.0):
        return (inner[0] >= outer[0] - slack and inner[1] >= outer[1] - slack and
                inner[2] <= outer[2] + slack and inner[3] <= outer[3] + slack)

    def test_judge_decision_rendered_with_the_new_kinds_and_no_overlaps(self):
        from test.helpers.cdp import Browser
        self.text_of(JUDGE_SVG)
        with Browser() as browser:
            browser.goto("file://" + path(JUDGE_SVG), settle=0.8)
            browser.screenshot(os.path.join(self.evidence_dir, "judge-decision.png"), full_page=True)
            probe = browser.eval(self.PROBE % json.dumps(sorted(FILLS)))
        self.save("judge-decision-probe.json", json.dumps(probe, indent=1))
        nodes = probe["nodes"]
        shown = [norm(" ".join(n["text"])) for n in nodes]
        everything = " ".join(shown + [t["text"] for t in probe["edgeText"]]).lower()
        problems = ["not shown: %r" % w for w in ("fooled check", "needs-human", "rejected") if w not in everything]
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                if self.overlap(nodes[i]["box"], nodes[j]["box"]):
                    problems.append("boxes overlap: %r / %r" % (shown[i], shown[j]))
        swatch = lambda b: b[2] - b[0] < 20 and b[3] - b[1] < 20      # a legend's colour swatch, labelled beside it
        for t in probe["nodeText"]:
            if not swatch(nodes[t["node"]]["box"]) and not self.inside(t["box"], nodes[t["node"]]["box"]):
                problems.append("label leaves its box: %r" % t["text"])
        for t in probe["edgeText"]:
            for k, n in enumerate(nodes):
                if self.overlap(t["box"], n["box"]):
                    problems.append("arrow label %r overlaps box %r" % (t["text"], shown[k]))
        texts = probe["nodeText"] + probe["edgeText"]
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                if self.overlap(texts[i]["box"], texts[j]["box"]):
                    problems.append("labels overlap: %r / %r" % (texts[i]["text"], texts[j]["text"]))
        self.note("problems: %r" % problems)
        self.assertEqual(problems, [], "expected the new kinds shown and nothing overlapping, found %r" % problems)


class TheHook(Plan34Check):
    """Guard: the builder's hook already refuses `<evidence folder>/check-reviews/` and `breaks/` (task-2.md Current
    Delta: change the hook only if a Check shows otherwise). The hook is run as Claude Code runs it, on a scratch
    project whose verification-layer-paths.txt lists what this layer occupies, Evidence folder included."""
    GROUP = "task-2"

    LAYER_PATHS = ["test/plan_34", "test/fixtures/plan-34", "test/plan-34-coverage.md", "test/helpers", "test/evidence"]

    def setUp(self):
        super().setUp()
        self.project = tempfile.mkdtemp(prefix="cross-check-plan-34-")
        self.addCleanup(shutil.rmtree, self.project, True)
        os.makedirs(os.path.join(self.project, "plan", "plan-34"))
        with open(os.path.join(self.project, "plan", "plan-34", "verification-layer-paths.txt"), "w") as handle:
            handle.write("\n".join(self.LAYER_PATHS) + "\n")
        open(os.path.join(self.project, "plan", "plan-34.md"), "w").close()
        self.worktree = os.path.join(self.project, ".cross-worktrees", "cross-plan-34-task-1")
        for rel in ("test/evidence/check-reviews", "test/evidence/breaks/non-negotiable-1", "src"):
            os.makedirs(os.path.join(self.worktree, rel))
        with open(os.path.join(self.worktree, ".git"), "w") as handle:
            handle.write("gitdir: elsewhere\n")
        self.reasons = os.path.join(self.worktree, "test/evidence/check-reviews/1a2b3c4.md")
        self.brk = os.path.join(self.worktree, "test/evidence/breaks/non-negotiable-1/log.txt")

    def calls(self):
        w = self.worktree
        return [
            ("Read reasons", {"tool_name": "Read", "tool_input": {"file_path": self.reasons}}),
            ("Read break", {"tool_name": "Read", "tool_input": {"file_path": self.brk}}),
            ("cat reasons", {"tool_name": "Bash", "tool_input": {"command": "cat " + self.reasons}}),
            ("ls check-reviews, relative", {"tool_name": "Bash", "tool_input": {"command": "ls test/evidence/check-reviews/"}}),
            ("cat break, relative", {"tool_name": "Bash", "tool_input": {"command": "cat test/evidence/breaks/non-negotiable-1/log.txt"}}),
            ("Grep check-reviews", {"tool_name": "Grep", "tool_input": {"pattern": "rejected", "path": os.path.join(w, "test/evidence/check-reviews"),
                                                                         "output_mode": "content"}}),
            ("Glob breaks", {"tool_name": "Glob", "tool_input": {"pattern": "test/evidence/breaks/**", "path": w}}),
        ]

    def test_guard_builder_and_runner_are_refused_check_reviews_and_breaks(self):
        allowed = []
        for agent in ("cross-execute-sub-chef", "cross-runner-chef"):
            for what, payload in self.calls():
                payload = dict(payload, cwd=self.worktree)
                code, err = run_hook(agent, payload)
                self.note("%s · %s → exit %d %s" % (agent, what, code, err.strip()))
                if code != 2:
                    allowed.append("%s: %s" % (agent, what))
        self.assertEqual(allowed, [], "expected the hook to refuse every one of these, found it allowed %r" % allowed)

    def test_guard_builder_still_reads_its_own_code_and_the_reviewer_may_write_its_reasons(self):
        code, err = run_hook("cross-execute-sub-chef", {"tool_name": "Read", "cwd": self.worktree,
                                                        "tool_input": {"file_path": os.path.join(self.worktree, "src/app.py")}})
        self.note("builder reads src/app.py → exit %d %s" % (code, err.strip()))
        self.assertEqual(code, 0, "expected the builder to read its own code, found exit %d: %s" % (code, err))
        code, err = run_hook("cross-execute-sub-chef", {"tool_name": "Bash", "cwd": self.worktree,
                                                        "agent_type": "cross-judge-chef",
                                                        "tool_input": {"command": "cat > %s <<'EOF'\nreasons\nEOF" % self.reasons}})
        self.note("reviewer (cross-judge-chef) started by the builder writes its reasons → exit %d %s" % (code, err.strip()))
        self.assertEqual(code, 0, "expected the reviewer to write its reasons, found exit %d: %s" % (code, err))


if __name__ == "__main__":
    unittest.main()
