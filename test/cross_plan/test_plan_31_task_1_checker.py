"""Task 31.1: tools/plan-waits, the template's list and `queued` status, and the rules file
(plan/plan-31/task-1.md, task-1-demos/01-checker.spec.md, demos/03-tricky-cases.spec.md)."""
import json
import os
import re
import subprocess
import sys
import unittest

from test.helpers.base import PROJECT, baseline, missing_in_order, run_scoped, section
from test.helpers.plan_31 import CASES, RULES, TEMPLATE, TOOL, Plan31Check, Project


class TrickyCases(Plan31Check):
    """One test per row of demo 03's Examples."""
    GROUP = "task-1"

    def test_row_01_needed_plan_done_on_origins_main_nothing_in_the_way(self):
        out, code = self.checker("01-done-in-main", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertIn("Nothing stands in the way of plan 31.", out)

    def test_row_02_done_in_the_folder_but_approved_on_main_is_not_done(self):
        out, code = self.checker("02-done-not-merged", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("needs plan 28: not done in main", out)

    def test_row_03_chain_names_its_front(self):
        out, code = self.checker("03-chain", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("needs plan 30: not done in main", out)
        self.assertIn("Front of the chain: plan 29", out)

    def test_row_04_two_fronts_are_named_in_id_order(self):
        out, code = self.checker("04-two-fronts", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Fronts: plan 28, plan 29", out)

    def test_row_05_in_progress_plan_sharing_a_file_stands_in_the_way(self):
        out, code = self.checker("05-in-progress-shares", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Shares `skills/cross-plan/SKILL.md` with plan 29, being built", out)

    def test_row_06_open_pr_from_the_plan_branch_counts_as_being_built(self):
        out, code = self.checker("06-open-pr-shares", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Shares `skills/cross-plan/SKILL.md` with plan 29, being built (open PR from cross/plan-29)", out)

    def test_row_07_paused_plan_sharing_a_file_is_reported_but_does_not_stand_in_the_way(self):
        out, code = self.checker("07-paused-shares", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertIn("Paused plan 29 shares `skills/cross-plan/SKILL.md`", out)

    def test_row_08_approved_plan_with_no_pr_is_not_reported(self):
        out, code = self.checker("08-approved-shares", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertNotIn("plan 29", out)

    def test_row_09_folder_and_a_file_inside_it_overlap(self):
        out, code = self.checker("09-overlap-folder", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("`skills/cross-plan/SKILL.md` and `skills/cross-plan/`", out)

    def test_row_10_glob_and_a_path_it_could_match_overlap(self):
        out, code = self.checker("10-overlap-glob", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("`test/plan_31/x.py` and `test/plan_*/`", out)

    def test_row_11_similar_names_do_not_overlap(self):
        out, code = self.checker("11-no-overlap", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Shares", out)

    def test_row_12_no_depends_on_section_is_no_list(self):
        out, code = self.checker("12-no-list", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("no list", out)

    def test_row_13_dropped_needed_plan_with_no_answer(self):
        out, code = self.checker("13-dropped", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("needs plan 19 (Old reports), which was dropped, with no answer", out)

    def test_row_14_loop_is_printed_as_a_cycle(self):
        out, code = self.checker("14-loop", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Loop 31 → 32 → 31", out)


class Behaviors(Plan31Check):
    GROUP = "task-1"

    def test_answered_drop_is_skipped(self):
        out, code = self.checker("17-answered-drop", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertNotIn("dropped", out)

    def test_tasks_compares_the_picked_task_and_the_unfinished_tasks_it_depends_on_only(self):
        out, code = self.checker("16-tasks", "check", "31", "--tasks", "31.2")
        self.assertEqual(code, 1, out)
        self.assertIn("Shares `a.txt` with plan 29", out)
        out, code = self.checker("16-tasks", "check", "31", "--tasks", "31.3")
        self.assertEqual(code, 0, out)
        self.assertNotIn("a.txt", out)

    def test_reminders_names_a_queued_plan_whose_wait_is_over(self):
        out, code = self.checker("15-queued-wait-over", "reminders")
        self.assertIn("Plan `31` can start now: plan 28 is in main.", out)
        self.assertEqual(code, 1, out)

    def test_reminders_names_an_unanswered_drop(self):
        out, _ = self.checker("13-dropped", "reminders")
        self.assertIn("Plan 31 needs plan 19 (Old reports), which was dropped, with no answer", out)

    def test_reminders_with_nothing_queued_prints_nothing(self):
        out, code = self.checker("01-done-in-main", "reminders")
        self.assertEqual((out, code), ("", 0))

    def test_queued_plan_still_waiting_is_not_reminded(self):
        out, code = self.checker("18-queued-still-waiting", "reminders")
        self.assertEqual((out, code), ("", 0))

    def test_json_gives_the_same_facts_and_exit_code(self):
        out, code = self.checker("03-chain", "check", "31", "--json")
        data = json.loads(out)
        self.assertEqual((code, data["exit"], data["stands_in_way"]), (1, 1, True))
        self.assertEqual([f["kind"] for f in data["findings"]], ["needs", "front"])
        self.assertEqual(data["findings"][1]["plans"], [29])
        out, code = self.checker("15-queued-wait-over", "reminders", "--json")
        self.assertEqual(json.loads(out)["findings"][0]["kind"], "can start")

    def test_no_remote_reads_the_local_main_and_says_so_in_one_line(self):
        out, code = self.checker("01-done-in-main", "check", "31", origin=False)
        self.assertIn("Could not reach origin: read the local `main`.", out)
        self.assertEqual(code, 0, out)

    def test_without_a_working_gh_it_says_so_and_goes_by_status(self):
        out, code = self.checker("06-open-pr-shares", "check", "31", gh_fails=True)
        self.assertIn("Could not check open PRs", out)
        self.assertEqual(code, 0, out)

    def test_order_follows_the_tree_drop_then_needs(self):
        out, _ = self.checker("13-dropped", "check", "31")
        self.assertNotIn("not done in main", out)

    def test_this_project_today(self):
        proc = subprocess.run([sys.executable, TOOL, "check", "31"], cwd=PROJECT, capture_output=True, text=True,
                              timeout=120)
        self.note(proc.stdout + proc.stderr)
        self.assertNotIn("no list", proc.stdout)
        status = re.search(r"\*\*Status:\*\* *(\S+)", open(os.path.join(PROJECT, "plan", "plan-28.md")).read())
        if "needs plan" in proc.stdout or status.group(1) != "done":
            self.assertIn("needs plan 28: not done in main", proc.stdout)

    def test_no_such_plan_exits_2(self):
        out, code = self.checker("01-done-in-main", "check", "99")
        self.assertEqual(code, 2)
        self.assertIn("No plan 99 in plan/", out)

    def test_must_have_3_no_command_changes_a_file_or_a_ref_other_than_origins(self):
        for case in sorted(os.listdir(CASES)):
            for args in (["check", "31"], ["check", "31", "--json"], ["reminders"], ["reminders", "--json"]):
                project = Project(case)
                try:
                    before = project.state()
                    project.run(*args)
                    after = project.state()
                finally:
                    project.close()
                self.note("%s %s: %d files, %d refs, unchanged: %s"
                          % (case, " ".join(args), len(before[0]), len(before[1]), before == after))
                self.assertEqual(before, after, "%s: plan-waits %s changed the project" % (case, " ".join(args)))

    def test_standard_library_only(self):
        source = open(TOOL, encoding="utf-8").read()
        imports = set(re.findall(r"^(?:from|import) +(\w+)", source, re.M))
        self.note(sorted(imports))
        self.assertLessEqual(imports, {"argparse", "json", "re", "subprocess", "sys", "dataclasses", "pathlib",
                                       "typing"})
        self.assertTrue(source.startswith("#!/usr/bin/env python3\n\"\"\""))
        self.assertTrue(os.access(TOOL, os.X_OK))


class TemplateAndRules(Plan31Check):
    GROUP = "task-1"

    def test_template_has_the_list_above_goal_with_its_note(self):
        text = self.require(TEMPLATE)
        self.assertLess(text.index("**Status:**"), text.index("## Depends-on Plans"))
        self.assertLess(text.index("## Depends-on Plans"), text.index("## Goal"))
        body = section(text, r"^Depends-on Plans$", level=2)
        self.note(body)
        self.assertIn("- plan <id> (<title>): <why it is needed>", body)
        self.assertIn("`- none`", body)
        self.assertIn("never go on it", body)

    def test_template_has_queued_between_approved_and_in_progress(self):
        lines = self.require(TEMPLATE).splitlines()
        i = next(n for n, l in enumerate(lines) if l.startswith("* `approved`"))
        self.assertTrue(lines[i + 1].startswith("* `queued`: the user asked to run it, and it has to wait"), lines[i + 1])
        self.assertTrue(lines[i + 2].startswith("* `in progress`"))

    @run_scoped
    def test_template_old_lines_stay_word_for_word_in_order(self):
        old = baseline("31", TEMPLATE).splitlines()
        new = self.require(TEMPLATE).splitlines()
        self.assertEqual(missing_in_order(old, new), [])
        self.assertEqual(section(baseline("31", TEMPLATE), r"^Context$", 2), section("\n".join(new), r"^Context$", 2))

    def test_rules_file_has_the_six_sections_each_with_what_to_say_and_what_changes(self):
        text = self.require(RULES)
        heads = re.findall(r"^## (.+)$", text, re.M)
        self.note(heads)
        self.assertEqual(heads, ["Running the checker", "Run too early", "Queued", "A plan being built shares a file",
                                 "A paused plan shares a file", "A needed plan was dropped", "The reminder"])
        for head in heads[1:]:
            body = section(text, r"^%s$" % re.escape(head), 2)
            self.assertRegex(body, r"\*\*When:\*\*", head)
            self.assertRegex(body, r"\*\*(Say|Do):\*\*", head)
        for head in ("Run too early", "A needed plan was dropped"):
            choices = re.findall(r"^\d\. \*\*(.+?)\*\*(.*)$", section(text, r"^%s$" % head, 2), re.M)
            self.assertIn("recommended", choices[0][1], head)
            self.assertFalse(any("recommended" in c[1] for c in choices[1:]), head)

    def test_rules_file_opens_with_the_checker_and_its_exit_codes(self):
        body = section(self.require(RULES), r"^Running the checker$", 2)
        for needle in ("plan-waits check <id>", "plan-waits reminders", "--tasks", "Exit code 0", "1:", "2:"):
            self.assertIn(needle, body)

    def test_rules_file_says_there_is_no_start_anyway_once_in_its_first_rule(self):
        text = self.require(RULES)
        self.assertEqual(len(re.findall(r"start anyway", text, re.I)), 1)
        self.assertIn("There is no start anyway.", section(text, r"^Run too early$", 2))

    def test_struck_line_format_matches_what_the_checker_skips(self):
        text = self.require(RULES)
        self.assertIn("`- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.`", text)
        struck = open(os.path.join(CASES, "17-answered-drop", "plan", "plan-31.md")).read()
        self.assertRegex(struck, r"- ~~plan 19 \(Old reports\)~~: dropped on \d{4}-\d\d-\d\d\. .+\.")


if __name__ == "__main__":
    unittest.main()
