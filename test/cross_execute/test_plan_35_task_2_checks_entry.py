"""Task 35.2: Checks written just before each Task (plan/plan-35/task-2.md, task-2-demos/01-the-checks-entry.spec.md,
rules 1 to 7 of demos/01-one-run-task-by-task.spec.md, slide 4 of its slides)."""
import html
import os
import re
import shutil
import subprocess
import tempfile

from test.helpers.base import path, read, section
from test.helpers.plan_35 import (EXEC_CHEF, EXECUTE, FIX, HANDLER, JUDGE, MERGE, NEW_BRANCH, SLIDES, TASK, VERIFICATION,
                          VERIFY, Plan35Check, flat)
from test.cross_execute.plan_35_practice_run import GIT, baseline_sample, conflict_sample

CHECKS_COMMIT = "test(<task id>): write the Task's Checks"


def table_rows(text):
    """The cells of every Markdown table row of text, header and separator left out."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|") and not re.match(r"^\|[\s|:-]+\|$", line):
            rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows[1:] if rows else rows


class Step2(Plan35Check):
    """Rule 1 and the first Behavior: step 2 writes only the plan's own Checks and sets up the Builder Tests place."""
    GROUP = "task-2"

    def step_2(self):
        return self.part(EXECUTE, r"^2\. Update The Verification Layer", 2)

    def test_step_2_asks_cross_verification_for_plan_items_only(self):
        body = self.step_2()
        self.has(body, ["`plan items only`"], "/cross-execute step 2")
        self.assertContainsAll(body, [r"Builder Tests place|builder-tests"], "/cross-execute step 2")

    def test_step_2_writes_the_builder_tests_line_into_the_paths_file(self):
        self.has(self.step_2(), ["builder-tests: <command>"], "/cross-execute step 2.3 (rule 9)")

    def test_cross_verification_takes_plan_items_only_and_one_sub_plan_in_a_worktree(self):
        body = self.part(VERIFICATION, r"^Input$", 2)
        self.has(body, ["`plan items only`"], "/cross-verification Input")
        self.assertContainsAll(body, [r"`plan items only`[^.]*no Task covers|no Task covers[^.]*`plan items only`",
                                      r"Builder Tests place", r"worktree", r"commits? (the Checks )?there"],
                               "/cross-verification Input (Task How: the two forms, and that the Handler commits there)")


class Queue(Plan35Check):
    """Rule 2, slide 4 and step 3.1 of /cross-execute."""
    GROUP = "task-2"

    def queue_step(self):
        return self.part(EXECUTE, r"^3\.1\. Create The Execution Queue", 3)

    def test_the_example_queue_is_exactly_slide_4(self):
        slides = self.require(SLIDES)
        pre = [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in re.findall(r"(?s)<pre[^>]*>(.*?)</pre>", slides)]
        slide = next((p for p in pre if "| C1 |" in p), None)
        self.assertIsNotNone(slide, "slide 4's queue in the demo")
        want = table_rows(slide)
        body = self.require(EXECUTE)
        blocks = [b for b in re.findall(r"(?s)```md\n(.*?)```", body) if "| id |" in b and "| T1 |" in b]
        self.assertTrue(blocks, "/cross-execute step 3.1.8 has an example queue")
        got = table_rows(re.sub(r"(?m)^ +", "", blocks[0]))
        self.note("slide 4:\n%s\nskill:\n%s" % ("\n".join(map(str, want)), "\n".join(map(str, got))))
        self.assertEqual(got, want, "the example queue of step 3.1.8 has exactly the rows of slide 4, in that order")

    def test_every_task_has_one_checks_entry_just_before_it(self):
        self.has(self.queue_step(), ["Fixed: every Task in scope has one `checks` entry just before it"],
                 "/cross-execute step 3.1.5")

    def test_only_a_checks_entry_changes_the_verification_layer(self):
        body = self.queue_step()
        self.assertContainsAll(body, [r"Never an entry that changes the Verification Layer,? other than a `checks` entry"],
                               "/cross-execute step 3.1.5")

    def test_checks_label_id_covers_files_and_run_by_handler(self):
        body = self.queue_step()
        self.assertContainsAll(body, [r"`checks`: ", r"`C` checks|`C` for `checks`|`C` `checks`|\(`T` task, `V` verification, `P` plan, `C` checks",
                                      r"`handler`", r"Checks of Task <task id>"],
                               "/cross-execute steps 3.1.6 and 3.1.8 (rule 2)")
        self.assertRegex(body, r"`handler` for (a|every) `checks` entry|`checks` entr(y|ies)[^.]*`handler`")

    def test_checks_entry_waits_for_what_the_task_would_and_the_task_waits_for_it(self):
        body = self.queue_step()
        self.assertContainsAll(body, [r"`checks` entry waits for what (its|the) Task (would wait|waits|waited) for",
                                      r"Task waits for (its|the) `checks` entry|Task's `waits-for` is (its|the) `checks` entry"],
                               "/cross-execute step 3.1.7 (rule 2)")

    def test_a_done_task_left_out_of_the_queue_gets_no_checks_entry(self):
        body = self.queue_step()
        self.assertContainsAll(body, [r"[Dd]one Task[^.]*(left out|leave out|not in the queue)[^.]*no `checks` entry|"
                                      r"no `checks` entry[^.]*done Task"], "/cross-execute step 3.1 (Task How)")

    def test_a_checks_entry_counts_with_its_task_toward_parallel_entries(self):
        body = self.part(EXECUTE, r"^3\.2\. Run The Execution Queue", 3)
        self.assertContainsAll(body, [r"`checks` entry[^.]*(together with its Task|with its Task)[^.]*one entry of work|"
                                      r"one entry of work[^.]*`checks` entry"],
                               "/cross-execute step 3.2 Parallel entries (Task How)")
        self.assertContainsAll(body, [r"[Tt]wo `checks` entries may run at the same time"], "/cross-execute step 3.2")


class ChecksEntry(Plan35Check):
    """Rules 3 and 4, and what happens when the Handler stops."""
    GROUP = "task-2"

    def section_(self):
        return self.part(VERIFY, r"Steps, For A Checks Entry")

    def test_step_3_2_2_runs_the_checks_entry_section(self):
        body = self.part(EXECUTE, r"^3\.2\. Run The Execution Queue", 3)
        self.has(body, ["A `checks` entry: run `./playbooks/handle-verification.md`, *Steps, For A Checks Entry*"],
                 "/cross-execute step 3.2.2")

    def test_the_handler_makes_the_branch_writes_the_checks_and_commits_them(self):
        body = self.section_()
        self.has(body, ["`cross-verification-chef`", "`cross/plan-<id>-task-<n>`", "`new-branch.md`",
                        "test(<task id>): write the Task's Checks"], "handle-verification.md, For A Checks Entry (rule 3)")
        self.assertContainsAll(body, [r"fresh Verification Handler", r"tip of the Plan Branch",
                                      r"`/cross-verification` for (that|the) one Sub-plan", r"judge included",
                                      r"red-first result", r"paths"], "handle-verification.md, For A Checks Entry (rule 3)")

    def test_after_the_entry_the_record_and_the_paths_file_come_before_the_task(self):
        body = self.section_()
        self.has(body, ["plan/plan-<id>/verdicts/checks-<task id>.md", "Commit: <commit>",
                        "verification-layer-paths.txt"], "handle-verification.md, For A Checks Entry (rule 4)")
        self.assertContainsAll(body, [r"from every path returned so far", r"before (it|you) starts? the Task"],
                               "handle-verification.md, For A Checks Entry (rule 4)")

    def test_a_stopped_handler_makes_the_entry_needs_human_and_the_rest_goes_on(self):
        body = self.section_()
        self.assertContainsAll(body, [r"stops", r"`needs-human`", r"(its|the) Task and (everything|every entry) that "
                                      r"waits for it", r"(rest of the run|every other entry|other entries)"],
                               "handle-verification.md, For A Checks Entry (Example: the Handler stops)")

    def test_the_builder_works_in_the_branch_that_already_exists(self):
        step = self.part(TASK, r"^2\. Set Up", 3)
        self.assertContainsAll(step, [r"only (when|if) (the Task's|your) branch does not exist|"
                                      r"(If|When) (the Task's|your) branch does not exist yet"],
                               "handle-task.md step 2.2 (rule 4)")
        self.assertContainsAll(step, [r"already exists?[^.]*(work in|use) (that|its) worktree|work in (its|that) "
                                      r"(existing )?worktree"], "handle-task.md step 2.2")

    def test_new_branch_names_the_handler_of_a_checks_entry(self):
        body = self.part(NEW_BRANCH, r"^When To Use", 2)
        self.assertContainsAll(body, [r"Verification Handler of a `checks` entry"], "new-branch.md When To Use")

    def test_the_handler_agent_has_a_tasks_checks_brief(self):
        body = self.text(HANDLER)
        self.has(body, ["**A Task's Checks**"], "cross-verification-chef")
        part = body.split("**A Task's Checks**", 1)[1].split("* **", 1)[0]
        self.assertContainsAll(part, [r"branch", r"`/cross-verification` for (the|that) one Sub-plan", r"judge included",
                                      r"commit", r"red-first result", r"paths"], "cross-verification-chef, A Task's Checks")

    def test_the_execution_agent_writes_the_checks_records(self):
        self.has(self.text(EXEC_CHEF), ["checks-<task id>.md"], "cross-execute-chef, what it writes")


class Baseline(Plan35Check):
    """Rule 6 and the Baseline examples of the Task spec."""
    GROUP = "task-2"

    def test_the_judge_uses_each_checks_latest_result_on_an_ancestor_commit(self):
        body = self.text(JUDGE)
        step = re.search(r"2\. \*\*Pick the Baseline\.\*\*(.*?)(?= 3\. \*\*)", body)
        self.assertIsNotNone(step, "cross-judge-chef step 2")
        step = step.group(1)
        self.note(step)
        self.assertContainsAll(step, [r"[Ff]or each Check", r"latest result", r"ancestor", r"`baseline\.md`",
                                      r"`checks-<task id>\.md`", r"verdict"], "cross-judge-chef step 2 (rule 6)")
        self.lacks(step, [r"Use the most recent verdict"], "cross-judge-chef step 2")

    def test_guard_the_baseline_sample_holds_the_spec_table(self):
        """The sample a live judge is given (practice_run.py prepare baseline): A to D are ancestors of E, F is not,
        and the latest result on an ancestor per Check is the spec's table."""
        repo = tempfile.mkdtemp(prefix="cross-check-plan-35-baseline-")
        self.addCleanup(shutil.rmtree, repo, True)
        repo, verdicts, shas = baseline_sample(repo)
        ancestor = {k: subprocess.run(GIT + ["merge-base", "--is-ancestor", v, shas["E"]], cwd=repo).returncode == 0
                    for k, v in shas.items()}
        self.note("ancestors of E: %r" % ancestor)
        self.assertEqual(ancestor, {"A": True, "B": True, "C": True, "D": True, "E": True, "F": False})
        latest = {}
        order = {shas[k]: i for i, k in enumerate("ABCDE")}
        for name in sorted(os.listdir(verdicts)):
            text = open(os.path.join(verdicts, name)).read()
            commit = (re.search(r"^Commit: (\w+)", text, re.M) or re.search(r" at (\w+), in", text)).group(1)
            if commit not in order:
                continue
            results = re.findall(r"^\| ([^|]+?) \| \w+ \| (pass|fail) \|", text, re.M)
            results += re.findall(r"(?:Checks:\*\*|;) ([^·;]+?) · \w+ · (pass|fail)", text)
            for check, result in results:
                if check not in latest or order[latest[check][1]] < order[commit]:
                    latest[check] = (result, commit)
        got = {c: (r, [k for k, v in shas.items() if v == s][0]) for c, (r, s) in latest.items()}
        self.note(got)
        self.assertEqual(got, {"plan item 1": ("fail", "C"), "7.1 Check": ("pass", "C"), "7.2 Check": ("fail", "D"),
                               "old Check": ("pass", "C")})


class Conflicts(Plan35Check):
    """Rule 7: a conflict only in Verification Layer files is resolved by a Verification Handler."""
    GROUP = "task-2"

    def test_merge_has_the_layer_only_conflict_case(self):
        body = self.text(MERGE)
        self.assertContainsAll(body, [r"only in Verification Layer files", r"starts? a Verification Handler",
                                      r"keeps? every row from both sides", r"history rows in date order",
                                      r"only its commit and `done` or `stopped`"], "merge.md (rule 7)")

    def test_merge_resolves_a_layer_and_code_conflict_handler_first(self):
        body = self.text(MERGE)
        self.assertContainsAll(body, [r"Verification Handler resolves the layer part[^.]*(then|and) the builder the rest|"
                                      r"layer part[^.]*Verification Handler[^.]*first"],
                               "merge.md (spec: a conflict in a layer file and in product code)")
        self.assertContainsAll(body, [r"never opens? the (layer )?file|never opens? (it|them)"], "merge.md (rule 7)")

    def test_guard_the_conflict_sample_conflicts_only_in_the_map_and_its_resolution_passes_the_checker(self):
        """The sample a live run is given (practice_run.py prepare conflict)."""
        repo = tempfile.mkdtemp(prefix="cross-check-plan-35-conflict-")
        self.addCleanup(shutil.rmtree, repo, True)
        conflict_sample(repo)
        merge = subprocess.run(GIT + ["merge", "cross/plan-7"], cwd=repo, capture_output=True, text=True)
        conflicted = subprocess.run(GIT + ["diff", "--name-only", "--diff-filter=U"], cwd=repo, capture_output=True,
                                    text=True).stdout.split()
        self.note("$ git merge cross/plan-7 -> %d\n%s\nconflicted: %r" % (merge.returncode, merge.stdout, conflicted))
        self.assertNotEqual(merge.returncode, 0)
        self.assertEqual(conflicted, ["test/coverage/booking.md"])
        shutil.copy(os.path.join(FIX, "practice", "conflict", "expected", "test", "coverage", "booking.md"),
                    os.path.join(repo, "test", "coverage", "booking.md"))
        subprocess.run(GIT + ["commit", "-qam", "merge the Plan Branch"], cwd=repo, check=True)
        proc = subprocess.run([path("skills/cross-verification/tools/check-coverage-maps"), "test"], cwd=repo,
                              capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        self.note(proc.stdout + proc.stderr)
        self.save("output.txt", proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
