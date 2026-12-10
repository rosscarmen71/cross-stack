"""Task 32.3: builds and judges read the one set (plan/plan-32/task-3.md, task-3-demos/01-builds-and-judges.spec.md,
paths 8 to 12 of demos/01-what-happens-to-a-check.html)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from test.helpers.base import path, section
from test.helpers.plan_32 import Plan32Check

EXECUTE = "skills/cross-execute/SKILL.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
SHIPPING = "skills/cross-execute/playbooks/shipping.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
HOOK = "agents/hooks/guard-verification-layer.py"
ONE_SET = "skills/cross-verification/playbooks/one-set.md"
WORKTREE = "cross-plan-9-task-1"


class Hook(Plan32Check):
    """The hook blocks a builder from a one-set layer once /cross-execute lists it in verification-layer-paths.txt."""
    GROUP = "task-3"

    def setUp(self):
        super().setUp()
        self.project = tempfile.mkdtemp(prefix="cross-check-plan-32-hook-")
        self.addCleanup(shutil.rmtree, self.project, True)
        plan = os.path.join(self.project, "plan", "plan-9")
        os.makedirs(os.path.join(plan, "file-scopes"))
        with open(os.path.join(plan, "verification-layer-paths.txt"), "w") as handle:
            handle.write("test/coverage/\ntest/booking/\ntest/whole-app/\ntest/test_returns.py\ntest/evidence/\n"
                         "command: python3 -m unittest discover -s test -t .\n")
        with open(os.path.join(plan, "file-scopes", WORKTREE + ".txt"), "w") as handle:
            handle.write("booking.py\n")
        self.worktree = os.path.join(self.project, ".cross-worktrees", WORKTREE)
        os.makedirs(self.worktree)
        with open(os.path.join(self.worktree, ".git"), "w") as handle:
            handle.write("gitdir: elsewhere\n")

    def hook(self, tool, rel):
        payload = {"tool_name": tool, "tool_input": {"file_path": os.path.join(self.worktree, rel), "content": "x"},
                   "cwd": self.worktree}
        result = subprocess.run([sys.executable, path(HOOK), "cross-execute-sub-chef"], input=json.dumps(payload),
                                capture_output=True, text=True)
        self.note("%s %s -> %d %s" % (tool, rel, result.returncode, result.stderr.strip()))
        return result.returncode

    def test_builder_is_refused_coverage_area_folders_and_listed_checks(self):
        for rel in ("test/coverage/layer.md", "test/coverage/booking.md", "test/booking/test_booking.py",
                    "test/whole-app/test_flows.py", "test/test_returns.py"):
            for tool in ("Read", "Edit"):
                with self.subTest(tool=tool, rel=rel):
                    self.assertEqual(self.hook(tool, rel), 2)

    def test_builder_may_still_edit_its_own_files(self):
        self.assertEqual(self.hook("Edit", "booking.py"), 0)

    def test_refusal_names_the_coverage_maps(self):
        payload = {"tool_name": "Read", "tool_input": {"file_path": os.path.join(self.worktree, "test/coverage/x.md")},
                   "cwd": self.worktree}
        result = subprocess.run([sys.executable, path(HOOK), "cross-execute-sub-chef"], input=json.dumps(payload),
                                capture_output=True, text=True)
        self.assertIn("its Coverage Maps", result.stderr)


class Execute(Plan32Check):
    GROUP = "task-3"

    def test_layer_paths_file_lists_the_one_set_and_task_commands(self):
        self.assertIn("In a one-set project (its verification home has `coverage/layer.md`), list `coverage/`, every "
                      "Area folder and every Check file that the Layer File's `List all` reports outside them",
                      self.require(EXECUTE))
        self.assertIn("for every command that `check-coverage-maps <verification home> --task <task id>` prints for "
                      "each Task", self.require(EXECUTE))

    def test_reads_task_checks_through_the_checker(self):
        self.assertIn("in a one-set project, each Task's Checks are what `check-coverage-maps <verification home> "
                      "--task <task id>` prints", self.require(EXECUTE))

    def test_path_9_run_only_checks_deleted_on_the_plan_branch_before_the_pr(self):
        text = self.require(EXECUTE)
        self.assertRegex(text, r"Fixed, in a one-set project: between that verification and the entry that ships the "
                               r"run, one unlabeled entry run by a fresh Verification Handler .*in the Plan Branch's "
                               r"worktree.*\*\*When A Plan Finishes\*\*\. Each `run-only · plan <id>` Check is deleted "
                               r"with a `last result` row in the plan's PR, so it never reaches main")
        self.assertIn("When A Plan Finishes", self.require(SHIPPING))
        finishes = section(self.require(ONE_SET), r"^When A Plan Finishes$")
        self.assertRegex(finishes, r"on the Plan Branch, before the plan's final PR into main")
        self.assertRegex(finishes, r"add a `last result` history row to its Area's map.*with the result")

    def test_paths_10_and_11_dropped_plan_asks_keep_or_take_out_with_a_recommendation(self):
        self.assertRegex(self.require(EXECUTE),
                         r"Discarded, in a one-set project, with Tasks of the plan in main: read .*\*\*When A Plan Is "
                         r"Dropped\*\*, ask the user whether to keep the plan's work in main or take it out, "
                         r"recommending keep unless they said the work is unwanted, and pass the answer")
        dropped = section(self.require(ONE_SET), r"^When A Plan Is Dropped$")
        self.assertRegex(dropped, r"\*\*Keep\.\*\* Each Check of the plan's Tasks in main stays with its labels and "
                                  r"gets a `kept after drop` history row")
        self.assertRegex(dropped, r"\*\*Take out\.\*\* Each Check of that work is deleted, with its row, and gets a "
                                  r"`removed` history row .*in the same change that takes the work out")
        self.assertRegex(dropped, r"\*\*Tasks not in main\.\*\* Their Checks are deleted on the plan's branch.*never "
                                  r"reach main")

    def test_path_12_paused_plan_changes_nothing_and_asks_nothing(self):
        self.assertIn("A paused plan changes nothing and asks nothing.", self.require(EXECUTE))
        self.assertIn("A paused plan changes nothing: no Check is removed, nothing is asked, and no history row is "
                      "added.", self.require(ONE_SET))

    def test_builders_never_open_the_one_set(self):
        self.assertIn("the Coverage Map (in a one-set project, `coverage/` and every Area folder)", self.require(TASK))
        self.assertIn("in a one-set project, `coverage/`, which holds the Layer File", self.require(VERIFY))


class Judge(Plan32Check):
    GROUP = "task-3"

    def test_judge_finds_target_checks_with_task_and_runs_run_all(self):
        text = self.require(JUDGE)
        self.assertIn("a Task's Target Checks are what `check-coverage-maps <verification home> --task <task id>` "
                      "prints", text)
        self.assertIn("or the Layer File's `Run all` in a one-set project. It ends with `check-coverage-maps`, and a "
                      "failing checker is a failing Check.", text)

    def test_old_projects_still_use_the_plans_map(self):
        text = self.require(JUDGE)
        self.assertIn("3. **Find the Target Checks** of the `final verification` items or Tasks the brief lists, in "
                      "the Coverage Map.", text)
        self.assertIn("4. **Run the whole layer**, with the command in the Coverage Map,", text)


class Guides(Plan32Check):
    GROUP = "task-3"

    def test_every_guide_names_the_one_set(self):
        expected = {
            "docs/plan-files.md": ["│   ├── coverage/", "The Checks are **one set**",
                                   "filed by plan with one `plan-<id>-coverage.md` per plan, keeps that layout"],
            "README.md": ["one set of Checks grouped by Area, with a **Coverage Map** per Area"],
            "docs/picking-a-skill.md": ["a Coverage Map per Area of the project"],
            "docs/skill-catalogue.md": ["It keeps one set of Checks grouped by Area"],
            # Plan 33 moves this project into the one set: the verify skill names test/coverage/, not per-plan maps.
            ".claude/skills/verify-cross-skills/SKILL.md": ["`test/coverage/"],
        }
        for rel, needles in expected.items():
            text = self.require(rel)
            for needle in needles:
                with self.subTest(rel=rel, needle=needle):
                    self.assertIn(needle, text)
        self.assertNotIn("plan-7-coverage.md", self.require("docs/plan-files.md"))


if __name__ == "__main__":
    unittest.main()
