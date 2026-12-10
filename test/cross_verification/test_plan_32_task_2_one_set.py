"""Task 32.2: /cross-verification keeps one set (plan/plan-32/task-2.md, task-2-demos/01-the-new-steps.spec.md,
paths 1 to 7 of demos/01-what-happens-to-a-check.html).

The skill is Markdown an agent follows, so these Checks read the instruction text an agent reads. The live behavior
is proven by practice runs 1 and 2 (test_plan_level.py reads their recorded results)."""
import re
import unittest

from test.helpers.base import section
from test.helpers.plan_32 import Plan32Check

SKILL = "skills/cross-verification/SKILL.md"
SCRATCH = "skills/cross-verification/playbooks/from-scratch.md"
EXISTING = "skills/cross-verification/playbooks/from-existing.md"
ONE_SET = "skills/cross-verification/playbooks/one-set.md"
AGENT = "agents/cross-verification-chef/AGENT.md"
INCREMENTAL = "skills/principle-incremental-verification/SKILL.md"
NEVER_WEAKEN = "skills/principle-never-weaken-a-check/SKILL.md"


class LayoutTest(Plan32Check):
    GROUP = "task-2"

    def test_step_1_tells_the_four_layouts_apart(self):
        step = section(self.require(SKILL), r"^1\. Identify The Verification Layer$", level=2)
        self.assertIsNotNone(step)
        self.assertContainsAll(step, [
            r"`coverage/layer\.md` means the project uses the \*\*one set\*\*",
            r"`plan-<id>-coverage\.md` files and no Layer File mean it is \*\*filed by plan\*\*",
            r"Both mean it is \*\*half moved\*\*: stop before writing anything, name the Layer File and every "
            r"`plan-<id>-coverage\.md`, and tell the user the project is half moved",
            r"Neither means it gets the one set from scratch",
        ], "step 1", flags=0)

    def test_step_3_picks_the_playbook_by_the_layout(self):
        step = section(self.require(SKILL), r"^3\. Run A Playbook$", level=2)
        self.assertContainsAll(step, [
            r"One set → `\./playbooks/one-set\.md`",
            r"Filed by plan → `\./playbooks/from-existing\.md`, exactly as before",
            r"Neither → `\./playbooks/from-scratch\.md`, which builds the one set",
        ], "step 3", flags=0)
        self.assertNotIn("A pre-existing location, and the plan or Tasks **do** say to start from scratch", step,
                         "an old project is never sent to from scratch, so it is never half moved")

    def test_from_existing_first_line_says_it_is_for_old_projects(self):
        first = self.require(EXISTING).splitlines()[0]
        self.assertEqual(first, "Only for a project filed by plan. A one-set project uses `./one-set.md`.")

    def test_output_shows_the_one_set_and_keeps_the_old_layout(self):
        output = section(self.require(SKILL), r"^Output$", level=2)
        self.assertContainsAll(output, [r"coverage/", r"layer\.md .*the Layer File", r"<area>\.md .*one Coverage Map per Area",
                                        r"<area>/<check>/", r"In a project filed by plan:",
                                        r"plan-<id>-coverage\.md"], "Output", flags=0)


class FromScratch(Plan32Check):
    GROUP = "task-2"

    def test_writes_the_layer_file_one_map_per_area_and_area_folders(self):
        text = self.require(SCRATCH)
        self.assertContainsAll(text, [
            r"Write `<verification home>/coverage/layer\.md` from `\.\./templates/layer\.md`",
            r"`Run all` ending with `<path to cross-verification>/tools/check-coverage-maps <verification home>`",
            r"add a small script for it in the project's own framework",
            r"the parts in the project's `Design` when it has one, otherwise what a user would call the parts, as few "
            r"as make sense",
            r"one `<verification home>/coverage/<area>\.md` per Area from `\.\./templates/coverage-map\.md`",
            r"The Checks go in `<verification home>/<area>/`",
            r"Evidence location is `<evidence folder>/<area>/<check>/`",
        ], SCRATCH, flags=0)

    def test_existing_tests_are_sorted_in_unchanged_as_by_hand(self):
        self.assertRegex(self.require(SCRATCH), r"found tests the project already had, list each one, unchanged, .*"
                                                r"with the label `by hand` and a `sorted in` history row")

    def test_old_per_plan_map_stays_reachable_for_from_existing(self):
        text = self.require(SCRATCH)
        self.assertIn("Only when `./from-existing.md` sends you here for a project filed by plan, create instead "
                      "`<verification home>/plan-<id>-coverage.md`", text)
        self.assertIn("`<evidence folder>/plan-<id>/<task-n or plan>/<check>/`", text)


class OneSetPlaybook(Plan32Check):
    GROUP = "task-2"

    def test_has_the_five_steps_and_the_two_sections(self):
        headings = re.findall(r"^### (.+)$", self.require(ONE_SET), re.M)
        self.note(headings)
        self.assertEqual(headings, ["1. Read The Layer", "2. Sort Tests No Map Lists", "3. List Every Check",
                                    "4. Match Against The Maps", "5. Return", "When A Plan Finishes",
                                    "When A Plan Is Dropped"])

    def test_step_1_reads_the_layer_file_and_runs_the_checker(self):
        step = section(self.require(ONE_SET), r"^1\. Read The Layer$")
        self.assertContainsAll(step, [r"Read the Layer File", r"tools/check-coverage-maps <verification home>"],
                               "step 1", flags=0)

    # Paths 1 to 7 of demo 01, each as the rule an agent reads.
    def test_path_1_new_check_in_its_area_labelled_and_added(self):
        self.assertRegex(section(self.require(ONE_SET), r"^4\. "),
                         r"\*\*Asks for something new\.\*\* No Check proves it\..*a new Check in its Area's folder, "
                         r"its row labelled `plan <id> · <task id>`, and an `added` history row")

    def test_path_2_reused_check_gets_the_label_and_no_copy(self):
        self.assertRegex(section(self.require(ONE_SET), r"^4\. "),
                         r"\*\*Asks for what a Check already proves\.\*\*.*Write no new Check: add the plan's label "
                         r"to the existing row, and a `reused` history row")

    def test_path_3_changed_only_from_what_changes_from_before(self):
        self.assertRegex(section(self.require(ONE_SET), r"^4\. "),
                         r"\*\*Changes it, and a line of What Changes From Before says so\.\*\*.*edit the Check in "
                         r"place to demand the new behavior, which makes it fail now, and add a `changed` history row "
                         r"naming the plan and the line")

    def test_path_4_removed_keeps_every_old_history_row(self):
        self.assertRegex(section(self.require(ONE_SET), r"^4\. "),
                         r"\*\*No longer needs it, and a line of What Changes From Before says so\.\*\*.*delete the "
                         r"Check, its file or test, and its row, and add a `removed` history row with the plan and the "
                         r"reason\. Every old history row stays")

    def test_path_5_missed_impact_and_the_rest_goes_on(self):
        step = section(self.require(ONE_SET), r"^4\. ")
        self.assertRegex(step, r"\*\*Would change it or make it wrong, with no line of What Changes From Before\.\*\* "
                               r"Leave the Check as it is and put it on the list as a \*\*Missed Impact\*\*.*for the "
                               r"user to decide\. A `final verification` item alone is not enough\. Go on with every "
                               r"other Check")
        self.assertIn("every Missed Impact", section(self.require(ONE_SET), r"^5\. Return$"))
        self.assertIn("every Missed Impact", section(self.require(SKILL), r"^7\. Return$", level=2))

    def test_path_6_repaired_without_asking(self):
        self.assertRegex(section(self.require(ONE_SET), r"^4\. "),
                         r"\*\*Broken, but still demands the same thing\.\*\* Repair it without asking, so that it "
                         r"demands exactly what it did, and add a `repaired` history row")

    def test_path_7_unlisted_test_sorted_in_unchanged_as_by_hand(self):
        self.assertRegex(section(self.require(ONE_SET), r"^2\. Sort Tests No Map Lists$"),
                         r"For every Check that `List all` prints and no map lists, add a row to the map of the Area "
                         r"whose Checks it tests most closely, or `whole-app`, with the label `by hand`, and a "
                         r"`sorted in` history row\. Never change the test itself")

    def test_rules_history_only_added_labels_and_skill_labels_kept(self):
        text = self.require(ONE_SET)
        self.assertContainsAll(text, [
            r"Every change to a map adds one row at the bottom of its `History`, and no history row is ever edited, "
            r"moved or removed",
            r"`added`, `reused`, `changed`, `repaired`, `removed`, `sorted in`, `moved in` .*, `kept after drop` or "
            r"`last result`",
            r"`<skill> · <date>` for a Check a skill made without a plan \(with the PR link in `Why` when there is one\)",
            r"`run-only · plan <id>` for a Check that only matters while that plan is built",
            r"separated by `; `",
            r"A label you find is kept as it is",
        ], ONE_SET, flags=0)

    def test_never_changed_only_because_it_fails(self):
        self.assertIn("Never change or delete a Check only because it fails, is slow or is inconvenient.",
                      self.require(ONE_SET))


class SkillSteps(Plan32Check):
    GROUP = "task-2"

    def test_guard_bullet_labels_run_only_and_keeps_run_scoped_for_old_projects(self):
        bullet = next(l for l in self.require(SKILL).splitlines() if l.startswith("* **Red first.**"))
        self.assertIn("is labelled `run-only · plan <id>` in a one-set project and deleted when its plan finishes",
                      bullet)
        self.assertIn("In a project filed by plan it is marked run-scoped, so it goes quiet once its plan is `done`.",
                      bullet)

    def test_step_4_batches_by_area_and_keeps_task_checks_runnable(self):
        self.assertRegex(section(self.require(SKILL), r"^4\. Create The Execution Plan$", level=2),
                         r"In a one-set project, normally one per Area, with every Check labelled with its Task so "
                         r"that `check-coverage-maps --task` still runs each Task's Checks on their own")

    def test_step_5_records_rows_and_history_and_area_evidence(self):
        step = section(self.require(SKILL), r"^5\. Update The Verification Layer$", level=2)
        self.assertContainsAll(step, [
            r"`<evidence folder>/<area>/<check>/` in a one-set project",
            r"its row in its Area's Coverage Map .*and one history row at the bottom of that map for each change",
            r"Never edit an old history row",
            r"delete its row and add a `removed` history row with the plan and its What Changes From Before line",
        ], "step 5", flags=0)

    def test_step_6_a_failing_checker_is_a_failing_layer(self):
        self.assertRegex(section(self.require(SKILL), r"^6\. Prove Red And Judge$", level=2),
                         r"`Run all`, which ends with `check-coverage-maps`, so a failing checker is a failing layer; "
                         r"a Task's commands are what `check-coverage-maps <verification home> --task <task id>` prints")

    def test_step_7_returns_every_changed_map(self):
        self.assertIn("In a one-set project, the path to every Coverage Map it changed, and to the Layer File.",
                      section(self.require(SKILL), r"^7\. Return$", level=2))


class AgentAndPrinciples(Plan32Check):
    GROUP = "task-2"

    def test_handler_knows_the_one_set_and_the_two_sections(self):
        text = self.require(AGENT)
        self.assertContainsAll(text, [
            r"in a one-set project, the Layer File and every Area's Coverage Map",
            r"list `coverage/`, every Area folder and every Check that `List all` reports outside them",
            r"\*\*When A Plan Finishes\*\* or \*\*When A Plan Is Dropped\*\*",
        ], AGENT, flags=0)

    def test_incremental_verification_names_task_labels(self):
        self.assertIn("label each Check with its Task instead, so `check-coverage-maps --task` prints that group's "
                      "run commands", self.require(INCREMENTAL))

    def test_never_weaken_names_what_changes_from_before_and_repairs(self):
        text = self.require(NEVER_WEAKEN)
        self.assertIn("only a line of the plan's What Changes From Before justifies it, and the change is recorded as "
                      "a `changed` history row", text)
        self.assertIn("recorded as `repaired`", text)


if __name__ == "__main__":
    unittest.main()
