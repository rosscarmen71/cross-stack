"""Task 35.1: Builder Tests have a home (plan/plan-35/task-1.md, task-1-demos/01-the-place-and-the-hook.spec.md,
rules 8 to 11 of demos/01-one-run-task-by-task.spec.md, slide 6 of its slides)."""
import json
import os
import re
import shutil
import subprocess
import tempfile

from test.helpers.base import path
from test.helpers.plan_35 import (BASELINE, CHECKER, FIX, FROM_EXISTING, FROM_SCRATCH, HOOK, LAYER_TEMPLATE, ONE_SET,
                          VERIFICATION, HookProject, Plan35Check, flat)

LAYOUTS = ("old-layout", "one-set")
BUILDERS = ("builder", "runner")
RUN = "python3 -m pytest builder-tests -q"
ONLY_JUDGE = "only a judge runs Checks"


class Hook(Plan35Check):
    """Each sample call of the Task spec, in both layouts, for a builder and a runner (Must-have 1)."""
    GROUP = "task-1"

    def each(self):
        for layout in LAYOUTS:
            project = HookProject(self, layout)
            for who in BUILDERS:
                yield layout, who, project

    def test_builder_may_run_the_builder_tests_command(self):
        for layout, who, project in self.each():
            for command in (RUN, RUN + " -k times"):
                with self.subTest(layout=layout, who=who, command=command):
                    code, err = project.call(who, "Bash", command=command)
                    self.assertEqual(code, 0, "rule 11: %s may run `%s` (%s): %s" % (who, command, layout, err))

    def test_builder_tests_command_naming_a_check_folder_is_refused_as_part_of_the_layer(self):
        for layout, who, project in self.each():
            with self.subTest(layout=layout, who=who):
                code, err = project.call(who, "Bash", command="python3 -m pytest builder-tests test/booking -q")
                self.assertEqual(code, 2, "a Check folder named in a builder-tests command is refused")
                self.assertIn("test/booking", err, "the refusal says `test/booking` is part of the layer")
                self.assertIn("Verification Layer", err)

    def test_guard_check_commands_stay_refused(self):
        for layout, who, project in self.each():
            for command in ("python3 -m pytest", "python3 -m pytest -q"):
                with self.subTest(layout=layout, who=who, command=command):
                    code, err = project.call(who, "Bash", command=command)
                    self.assertEqual(code, 2)
                    self.assertIn(ONLY_JUDGE, err)

    def test_guard_a_check_command_chained_after_the_builder_tests_command_is_refused(self):
        """Must-have 1: every run of a Check command is refused, also behind the builder-tests command, and a bare
        layer folder (`test`, or `.`, which holds it) named after it is refused too."""
        for layout, who, project in self.each():
            for command in (RUN + " && python3 -m pytest", RUN + "; python3 -m pytest -q", RUN + " test", RUN + " ."):
                with self.subTest(layout=layout, who=who, command=command):
                    self.assertEqual(project.call(who, "Bash", command=command)[0], 2)

    def test_guard_reads_searches_and_writes_of_checks_stay_refused(self):
        for layout, who, project in self.each():
            with self.subTest(layout=layout, who=who):
                self.assertEqual(project.call(who, "Read", file_path="test/booking/test_times.py")[0], 2)
                self.assertEqual(project.call(who, "Grep", pattern="def test", path="test", output_mode="content")[0], 2)
                code, err = project.call(who, "Write", file_path="test/booking/test_mine.py", content="x")
                self.assertEqual(code, 2)
                self.assertIn("only a Verification Handler changes the Verification Layer", err)
                self.assertEqual(project.call(who, "Write", file_path="builder-tests/../test/booking/x.py",
                                              content="x")[0], 2)

    def test_guard_a_layer_path_inside_the_builder_tests_place_is_still_refused(self):
        """Rule 11: a path in the layer is always refused, even inside the Builder Tests place (a glob place such as
        `**/*_test.go` that also matches the Checks in `test/`)."""
        project = HookProject(self, "glob-place")
        for who in BUILDERS:
            with self.subTest(who=who):
                self.assertEqual(project.call(who, "Read", file_path="test/booking/closed_test.go")[0], 2)
                self.assertEqual(project.call(who, "Write", file_path="test/booking/closed_test.go", content="x")[0], 2)
                self.assertEqual(project.call(who, "Edit", file_path="test/booking/closed_test.go", old_string="a",
                                              new_string="b")[0], 2)
                self.assertEqual(project.call(who, "Glob", pattern="test/**/*_test.go")[0], 2)
                self.assertEqual(project.call(who, "Bash", command="go test ./booking/... ./test/booking")[0], 2)
                self.assertEqual(project.call(who, "Write", file_path="booking/booking_test.go", content="x")[0], 0)

    def test_guard_builder_may_write_read_and_search_its_builder_tests(self):
        """Rule 11: the place is on every Task's file list, so a write there is allowed; it is outside the layer."""
        for layout, who, project in self.each():
            with self.subTest(layout=layout, who=who):
                self.assertEqual(project.call(who, "Write", file_path="builder-tests/test_booking.py", content="x")[0], 0)
                self.assertEqual(project.call(who, "Read", file_path="builder-tests/test_booking.py")[0], 0)
                self.assertEqual(project.call(who, "Grep", pattern="def test", path="builder-tests",
                                              output_mode="content")[0], 0)

    def test_execution_agent_never_runs_the_builder_tests_command(self):
        """Task How: for the Execution Agent a builder-tests command counts as a `command:` line, so it is refused,
        also where no `command:` line happens to contain it."""
        for layout in LAYOUTS + ("old-layout-unittest",):
            project = HookProject(self, layout)
            with self.subTest(layout=layout):
                code, err = project.call("Execution Agent", "Bash", command=RUN)
                self.assertEqual(code, 2, "the Execution Agent never runs tests (%s)" % layout)
                self.assertIn(ONLY_JUDGE, err)

    def test_guard_without_a_builder_tests_line_every_answer_is_exactly_as_today(self):
        """Spec: a paths file with no `builder-tests:` line gives every answer exactly as today, compared with the
        hook as it was before the build (test/fixtures/plan-35/baseline/)."""
        before = os.path.join(BASELINE, HOOK)
        calls = [("Bash", {"command": c}) for c in (RUN, RUN + " -k times", "python3 -m pytest", "python3 -m pytest -q",
                                                   "python3 -m pytest builder-tests test/booking -q", "ls builder-tests")]
        calls += [("Read", {"file_path": "test/booking/test_times.py"}), ("Read", {"file_path": "builder-tests/t.py"}),
                  ("Grep", {"pattern": "x", "path": "test", "output_mode": "content"}),
                  ("Glob", {"pattern": "test/booking/*.py"}),
                  ("Write", {"file_path": "builder-tests/test_booking.py", "content": "x"}),
                  ("Write", {"file_path": "test/booking/test_mine.py", "content": "x"}),
                  ("Write", {"file_path": "booking.py", "content": "x"}), ("Write", {"file_path": "other.py", "content": "x"})]
        now, then = HookProject(self, "no-builder-tests"), HookProject(self, "no-builder-tests", hook=before)
        for who in ("builder", "runner", "Execution Agent"):
            for tool, tool_input in calls:
                with self.subTest(who=who, tool=tool, call=tool_input):
                    self.assertEqual(now.call(who, tool, **dict(tool_input)), then.call(who, tool, **dict(tool_input)))


class Recording(Plan35Check):
    """Rules 8 to 10 and the spec's Behaviors, in the text /cross-verification follows."""
    GROUP = "task-1"

    def step_1(self):
        return self.part(VERIFICATION, r"^1\. Identify The Verification Layer", 2)

    def test_layer_template_has_the_two_lines_after_evidence(self):
        """Changed for plan 39 (plan/plan-39.md Permissions; task-1.md Final Verification 5): the bold lines may be
        followed by plan 39's `## Areas` table, which test_plan_39_task_1_tables_and_skill checks; the two lines are
        still the last bold lines."""
        lines = [l for l in self.require(LAYER_TEMPLATE).splitlines() if l.strip()]
        self.note("\n".join(lines))
        if "## Areas" in lines:
            lines = lines[:lines.index("## Areas")]
        keys = [re.match(r"\*\*([^*]+):\*\*", l).group(1) for l in lines[1:] if re.match(r"\*\*([^*]+):\*\*", l)]
        self.assertEqual(keys, ["Framework", "Run all", "List all", "Verify skill", "Evidence", "Builder tests",
                                "Run builder tests"])
        self.assertRegex(lines[-2], r"^\*\*Builder tests:\*\* <folder or glob>$")
        self.assertRegex(lines[-1], r"^\*\*Run builder tests:\*\* `?<command>`?$")

    def test_checker_still_passes_a_layer_file_with_the_two_lines(self):
        """Task 35.1 Final Verification: plan 32's check-coverage-maps still passes on a Layer File with them."""
        root = tempfile.mkdtemp(prefix="cross-check-plan-35-layer-")
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(os.path.join(FIX, "projects", "python-one-set"), root, dirs_exist_ok=True)
        layer = os.path.join(root, "test", "coverage", "layer.md")
        text = open(layer).read().replace("&& CHECKER test", "&& check-coverage-maps test")
        text += "**Builder tests:** builder-tests/\n**Run builder tests:** `python3 -m unittest discover -s builder-tests -t .`\n"
        open(layer, "w").write(text)
        self.save("layer.md", text)
        proc = subprocess.run([path(CHECKER), "test"], cwd=root, capture_output=True, text=True)
        out = proc.stdout + proc.stderr
        self.note("$ check-coverage-maps test\n%s\nexit %d" % (out, proc.returncode))
        self.save("output.txt", out)
        self.assertEqual(proc.returncode, 0, out)
        self.assertRegex(out, r"✓ 1 Areas?, 1 Checks?, maps match")

    def test_step_1_picks_the_place_by_rule_8(self):
        body = self.step_1()
        self.has(body, ["Builder Tests place", "`<project root>/builder-tests/`"], "/cross-verification step 1")
        self.assertContainsAll(body, [r"next to (its|the) code", r"outside the (Verification )?Layer",
                                      r"own test framework", r"newest `?plan-<id>-coverage\.md`?"],
                               "/cross-verification step 1 (rule 8)")

    def test_step_1_writes_the_two_lines_by_rule_9(self):
        body = self.step_1()
        self.has(body, ["**Builder tests:**", "**Run builder tests:**"], "/cross-verification step 1")
        self.assertContainsAll(body, [r"Layer File", r"plan-<id>-coverage\.md"], "/cross-verification step 1")

    def test_step_1_runs_the_command_and_confirms_no_check_ran(self):
        body = self.step_1()
        self.assertContainsAll(body, [r"[Rr]un the (builder-tests )?command", r"no Check ran|runs no Check|no Check runs",
                                      r"narrow the command, never the Checks"], "/cross-verification step 1 (rule 10)")

    def test_a_recorded_place_is_never_changed_or_moved(self):
        body = self.step_1()
        self.assertContainsAll(body, [r"already (names|records|has) one", r"never moves? it|never moved|changes? neither line"],
                               "/cross-verification step 1 (spec: a place already recorded changes neither line)")

    def test_summary_returns_the_builder_tests_command(self):
        body = self.part(VERIFICATION, r"^7\. Return", 2)
        self.has(body, ["builder-tests:"], "/cross-verification step 7 (the summary lists the builder-tests command)")

    def test_one_set_sorting_skips_the_place_and_list_all_prints_no_builder_test(self):
        sort = self.part(ONE_SET, r"^2\. Sort Tests No Map Lists", 3)
        self.assertContainsAll(sort, [r"Builder Tests place", r"skip|never sorted in|not sorted in"],
                               "one-set.md step 2 (rule 9: a test in that place is never sorted in as `by hand`)")
        scratch = flat(self.require(FROM_SCRATCH))
        self.assertContainsAll(scratch, [r"`List all`[^.]*never prints a Builder Test|never prints a Builder Test"],
                               "from-scratch.md, where it writes `List all` (rule 9)")

    def test_from_scratch_and_from_existing_record_the_place(self):
        scratch = self.part(FROM_SCRATCH, r"^1\. Set Up The Layer", 3)
        self.has(scratch, ["**Builder tests:**", "**Run builder tests:**"], "from-scratch.md step 1")
        existing = flat(self.require(FROM_EXISTING))
        self.assertContainsAll(existing, [r"Builder Tests place|\*\*Builder tests:\*\*",
                                          r"most recent (Coverage )?[Mm]ap that has them|newest `plan-<id>-coverage\.md`"],
                               "from-existing.md (the old layout reads the lines from the most recent map that has them)")


class Samples(Plan35Check):
    GROUP = "task-1"

    def test_guard_every_sample_project_the_sub_plan_names_exists(self):
        """Other Specs: next-to-code, python-old-layout, python-one-set, go-next-to-code, each with the place the
        spec's table gives. The live run of /cross-verification on them is practice_run.py `place` (plan level)."""
        want = {"next-to-code": "src/**/*.test.ts", "python-old-layout": "builder-tests/",
                "python-one-set": "builder-tests/", "go-next-to-code": "**/*_test.go"}
        for name, place in want.items():
            with self.subTest(sample=name):
                expected = json.load(open(os.path.join(FIX, "projects", name, "expected.json")))
                self.note("%s: %r" % (name, expected))
                self.assertEqual(expected["place"], place)
                for rel in expected["builder_tests"] + expected["checks"] + ["plan/plan-1.md", "plan/plan-1/task-1.md"]:
                    self.assertTrue(os.path.isfile(os.path.join(FIX, "projects", name, rel)), rel)
        one_set = os.path.join(FIX, "projects", "python-one-set")
        proc = subprocess.run(["python3", "test/list_checks.py"], cwd=one_set, capture_output=True, text=True,
                              env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        self.note(proc.stdout + proc.stderr)
        self.assertEqual(proc.stdout.split(), ["test/booking/test_slots.py::test_one_slot_per_opening_hour"])
