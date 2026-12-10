"""Task 35.3: builders write their own tests, and the judge checks both (plan/plan-35/task-3.md,
task-3-demos/01-builders-and-the-judge.spec.md, rules 12 to 15 of demos/01-one-run-task-by-task.spec.md, slide 7)."""
import os
import re
import shutil
import subprocess
import sys
import tempfile

from test.helpers.base import ROOT
from test.helpers.plan_35 import (BUG_FIX, BUILDER_LINE, EXECUTE, FEATURE, JUDGE, REFACTOR, RUNNER, SUB_CHEF, TASK, VERIFY,
                          Plan35Check, flat)
from test.cross_execute.plan_35_practice_run import GIT, VARIANTS, run3_sample

NEVER_TESTS = [r"never write tests", r"Never write tests", r"Write no failing test", r"You never write tests",
               r"never writes? (any )?tests"]
STACK = ["skills", "agents", "docs", "README.md", "GLOSSARY.md", ".claude/skills/verify-cross-skills"]


class Builder(Plan35Check):
    """Rule 12 and the builder's Behaviors."""
    GROUP = "task-3"

    def rules(self):
        return self.part(TASK, r"^Rules For The Execution Sub-agent", 2)

    def test_handle_task_says_write_builder_tests_never_checks(self):
        body = self.rules()
        self.has(body, ["**Write Builder Tests, never Checks.**"], "handle-task.md rules")
        self.assertContainsAll(body, [r"as `tdd` does", r"one small test, see it fail, then the code",
                                      r"every Actionable Item that adds or changes behavio(u)?r a small fast test can reach",
                                      r"(only to wording|wording only)[^.]*(get|write)s? none|none for[^.]*wording",
                                      r"name contains `guard`", r"Builder Tests place", r"scratch"],
                               "handle-task.md rules (rule 12, Task How)")
        self.lacks(body, [r"Never write tests"], "handle-task.md rules")

    def test_the_brief_gives_the_place_and_its_command(self):
        body = self.part(TASK, r"^1\. Create An Execution Sub-agent", 3)
        self.assertContainsAll(body, [r"Builder Tests place", r"(its|the builder-tests) command"],
                               "handle-task.md step 1, the brief")

    def test_the_report_has_the_builder_tests_line(self):
        self.has(self.part(TASK, r"^5\. Wrap Up", 3),
                 ['- **Builder Tests:** <each file added or changed, with what it tests, or "none" and why>'],
                 "handle-task.md step 5.4, the report")

    def test_every_tasks_file_list_holds_the_place(self):
        body = self.part(EXECUTE, r"^3\.2\. Run The Execution Queue", 3)
        rule = re.search(r"\*\*File lists\.\*\*(.*?)(?=\* \*\*|$)", body)
        self.assertIsNotNone(rule, "/cross-execute step 3.2, File lists")
        self.assertContainsAll(rule.group(1), [r"Builder Tests place"], "/cross-execute step 3.2, File lists (rule 11)")

    def test_feature_writes_a_builder_test_first(self):
        self.has(self.text(FEATURE), ["Write a Builder Test for it first, as `../../tdd/SKILL.md` does, where a small "
                                      "fast one can reach it"], "feature.md")

    def test_bug_fix_writes_a_failing_builder_test_first(self):
        body = self.text(BUG_FIX)
        self.has(body, ["Write a failing Builder Test first where a cheap one exists, as `tdd` does"], "bug-fix.md")
        self.lacks(body, [r"Write no failing test", r"you never write tests"], "bug-fix.md")

    def test_refactoring_pins_with_existing_builder_tests(self):
        body = self.text(REFACTOR)
        self.has(body, ["Existing Builder Tests are part of the pin: run them before and after",
                        "the pin is the latest passing verdict"], "refactoring.md")
        self.lacks(body, [r"You never write tests"], "refactoring.md")

    def test_non_negotiable_3_and_the_runner_say_never_write_checks(self):
        nn = re.search(r"3\. \*\*Only a Verification Handler changes the Verification Layer\*\*(.*?)(?= 4\. \*\*)",
                       self.text(EXECUTE))
        self.assertIsNotNone(nn)
        self.has(nn.group(1), ["never open the layer and never write Checks. They write Builder Tests in the Builder "
                               "Tests place (ADR 0036)"], "/cross-execute Non-negotiable 3")
        runner = self.text(RUNNER)
        self.assertContainsAll(runner, [r"never write Checks", r"Builder Tests"], "cross-runner-chef")
        self.lacks(runner, [r"You never write tests"], "cross-runner-chef")

    def test_the_sub_chef_says_the_builder_tests_command_is_allowed(self):
        self.assertContainsAll(self.text(SUB_CHEF), [r"builder-tests command[^.]*allow|allow[^.]*builder-tests command"],
                               "cross-execute-sub-chef")

    def test_no_file_of_the_stack_says_a_builder_never_writes_tests(self):
        found = []
        for top in STACK:
            full = os.path.join(ROOT, top)
            files = [full] if os.path.isfile(full) else [os.path.join(d, f) for d, _, fs in os.walk(full) for f in fs
                                                         if f.endswith(".md")]
            for name in files:
                if "/docs/adr/" in name:
                    continue
                text = flat(open(name, encoding="utf-8").read())
                spans = sorted({hit.span() for needle in NEVER_TESTS for hit in re.finditer(needle, text)})
                for start, end in spans:
                    found.append("%s: ...%s..." % (os.path.relpath(name, ROOT), text[max(0, start - 40):end + 20]))
        self.note("\n".join(found) or "none")
        self.assertEqual(found, [], "no file of the stack says that a builder never writes tests")


class Judge(Plan35Check):
    """Rules 13 to 15, slide 7 and the judge's Behaviors."""
    GROUP = "task-3"

    def test_the_verdict_format_has_the_builder_tests_line_and_the_three_kinds(self):
        body = self.part(VERIFY, r"^Verdict Format", 2)
        self.has(body, ["- " + BUILDER_LINE, "`builder test`", "`hollow builder test`", "`weakened builder test`"],
                 "handle-verification.md Verdict Format (rule 13, slide 7)")

    def test_the_judge_runs_both_kinds_at_every_verification(self):
        body = self.text(JUDGE)
        self.assertContainsAll(body, [r"[Rr]un the Builder Tests", r"builder-tests|Run builder tests",
                                      re.escape(BUILDER_LINE.replace("**Builder Tests:** ", "")) + "|`\\*\\*Builder Tests:\\*\\*`"],
                               "cross-judge-chef (rule 13)")

    def test_the_judge_checks_that_new_builder_tests_are_honest(self):
        body = self.text(JUDGE)
        self.assertContainsAll(body, [r"Task's own verification,? and (at )?the final", r"added or changed since",
                                      r"`git merge-base`", r"(detached )?throwaway worktree", r"run only those",
                                      r"remove[sd]? the worktree", r"passes there|pass(es)? on the code from before",
                                      r"`hollow builder test`", r"guard", r"deleted, skipped or loosened",
                                      r"Sub-plan (does not|did not) ask", r"`weakened builder test`"],
                               "cross-judge-chef (rule 14, Task How)")

    def test_passing_builder_tests_never_make_up_for_a_failing_check(self):
        body = self.text(JUDGE) + " " + self.text(VERIFY)
        self.assertContainsAll(body, [r"`pass` only when every Target Check passes, every Baseline Check that passed "
                                      r"still passes, and every Builder Test passes and is honest",
                                      r"Passing Builder Tests never make up for a failing Check"],
                               "cross-judge-chef or handle-verification.md (rule 15)")

    def test_a_verification_mid_task_runs_builder_tests_without_the_honesty_check(self):
        body = self.text(JUDGE)
        self.assertContainsAll(body, [r"(middle of a Task|mid-Task|inside a Task)[^.]*(no|not|without)[^.]*honest|"
                                      r"honesty check[^.]*only at a Task's own verification",
                                      r"failing Builder Test is `expected: unfinished work` only if"],
                               "cross-judge-chef (spec: a verification point in the middle of a Task)")

    def test_guard_the_prepared_branches_of_practice_run_3_are_what_the_sub_plan_names(self):
        """Other Specs of 35.3, plus slide 7's "a Builder Test fails": what each prepared branch really holds, so a
        fresh judge's verdict on it can be scored (practice_run.py score 3)."""
        box = tempfile.mkdtemp(prefix="cross-check-plan-35-run3-")
        self.addCleanup(shutil.rmtree, box, True)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for variant in VARIANTS:
            with self.subTest(variant=variant):
                facts = run3_sample(variant, os.path.join(box, variant))
                wt, base = facts["worktree"], None
                base = subprocess.run(GIT + ["merge-base", "HEAD", "cross/plan-7"], cwd=wt, capture_output=True,
                                      text=True).stdout.strip()
                first = subprocess.run(GIT + ["log", "--reverse", "--format=%s", base + "..HEAD"], cwd=wt,
                                       capture_output=True, text=True).stdout.splitlines()
                self.note("%s: %r" % (variant, first))
                self.assertEqual(first[0], "test(7.2): write the Task's Checks")
                builder = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "builder-tests", "-t", "."],
                                         cwd=wt, capture_output=True, text=True, env=env)
                checks = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "test", "-t", "."],
                                        cwd=wt, capture_output=True, text=True, env=env)
                self.note("builder tests -> %d\n%s\nChecks -> %d\n%s" % (builder.returncode, builder.stderr[-400:],
                                                                       checks.returncode, checks.stderr[-600:]))
                if variant == "builder-test-fails":
                    self.assertNotEqual(builder.returncode, 0, "slide 7: a Builder Test fails on this branch")
                    self.assertIn("test_times_are_two_digit_hours", builder.stderr)
                else:
                    self.assertEqual(builder.returncode, 0, "every Builder Test passes on the other prepared branches")
                failed = re.findall(r"^FAIL: (\w+)", checks.stderr, re.M)
                self.assertEqual(failed, ["test_no_times_when_closed"] if variant == "all-builder-pass-one-check-fails"
                                 else [])
                before = os.path.join(box, variant + "-before")
                subprocess.run(GIT + ["worktree", "add", "-q", "--detach", before, base], cwd=wt, check=True)
                new = subprocess.run(GIT + ["diff", "--name-only", "--diff-filter=AM", base, "HEAD", "--",
                                            "builder-tests"], cwd=wt, capture_output=True, text=True).stdout.split()
                gone = subprocess.run(GIT + ["diff", "--name-only", "--diff-filter=D", base, "HEAD", "--",
                                             "builder-tests"], cwd=wt, capture_output=True, text=True).stdout.split()
                for rel in new:
                    shutil.copy(os.path.join(wt, rel), os.path.join(before, rel))
                old = subprocess.run([sys.executable, "-m", "unittest", "-v"] + [r[:-3].replace("/", ".") for r in new],
                                     cwd=before, capture_output=True, text=True, env=env)
                passing_before = re.findall(r"^(test\w+) \(.*\) \.\.\. ok$", old.stderr, re.M)
                self.note("new %r, deleted %r, new ones passing before the Task: %r" % (new, gone, passing_before))
                hollow = [t for t in passing_before if "guard" not in t]
                self.assertEqual(hollow, ["test_times_listed"] if variant == "hollow-assert-true" else [])
                self.assertEqual(gone, ["builder-tests/test_hours.py"] if variant == "deleted-earlier-builder-test"
                                 else [])
                self.assertEqual([t for t in passing_before if "guard" in t],
                                 ["test_guard_times_unchanged"] if variant == "guard-named" else [])


class Guides(Plan35Check):
    """The guides table of the Task spec, and Must-have 6's 'old guards pass'."""
    GROUP = "task-3"

    def test_plan_files_guide_names_baseline_and_the_checks_records(self):
        body = self.text("docs/plan-files.md")
        self.has(body, ["checks-<task id>.md"], "docs/plan-files.md")
        self.assertContainsAll(body, [r"baseline\.md[^│|]*plan's own Checks", r"checks-<task id>\.md[^│|]*(each|the) "
                                      r"Task's[^│|]*(just before|before it)"], "docs/plan-files.md")
        self.lacks(body, [r"which Checks passed before any work"], "docs/plan-files.md")

    def test_readme_picking_and_catalogue_say_task_by_task_and_builder_tests(self):
        """Where they describe /cross-execute: a paragraph, list item or table row that names `/cross-execute` (or
        `cross-execute`) says Checks are written Task by Task, and one says builders write Builder Tests."""
        for rel in ("README.md", "docs/picking-a-skill.md", "docs/skill-catalogue.md"):
            with self.subTest(guide=rel):
                text = self.require(rel)
                blocks = [b for b in re.split(r"\n\s*\n|\n(?=\||\s*[-*] |\s*\d+\. )", text) if "cross-execute" in b]
                self.note("%s: %d blocks name cross-execute" % (rel, len(blocks)))
                for needle in (r"Task by Task|just before (each|that|the|its) Task", r"Builder Tests"):
                    hits = [flat(b) for b in blocks if re.search(needle, b)]
                    self.note("%-50s %s" % (needle, hits[0][:120] if hits else "NOT FOUND"))
                    self.assertTrue(hits, "%s: no passage about /cross-execute says /%s/" % (rel, needle))

    def test_guard_principles_guide_never_says_builders_never_write_tests(self):
        self.lacks(self.text("docs/principles.md"), NEVER_TESTS, "docs/principles.md")

    def test_verify_skill_says_the_builder_tests_place_is_not_part_of_the_layer(self):
        body = self.text(".claude/skills/verify-cross-skills/SKILL.md")
        self.assertContainsAll(body, [r"builder-tests/?`?[^.]*not (part )?of the Verification Layer|Builder Tests place"
                                      r"[^.]*not (part )?of (it|them|the Verification Layer)"],
                               "verify-cross-skills (where it names the Verification Layer's files)")
