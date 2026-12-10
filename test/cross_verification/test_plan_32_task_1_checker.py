"""Task 32.1: the Coverage Map and Layer File templates, and check-coverage-maps
(plan/plan-32/task-1.md, task-1-demos/01-the-checker.spec.md, demos/02-one-project-over-three-plans.spec.md)."""
import ast
import os
import re
import sys
import unittest

from test.helpers.base import path, read
from test.helpers.plan_32 import CHECKER, LAYER_TEMPLATE, LAYERS, MAP_TEMPLATE, Plan32Check, snapshot


def stdlib_module_names():
    """sys.stdlib_module_names (Python 3.10+). On an older Python, the same set read from where this Python keeps its
    standard library: its built-in modules plus the top-level modules of its stdlib and lib-dynload folders, so a
    package installed in site-packages is still outside it."""
    if hasattr(sys, "stdlib_module_names"):
        return set(sys.stdlib_module_names)
    import pkgutil
    import sysconfig
    stdlib = sysconfig.get_paths()["stdlib"]
    folders = [stdlib, os.path.join(stdlib, "lib-dynload")]
    return set(sys.builtin_module_names) | {m.name for m in pkgutil.iter_modules(folders)}


FIX = "  History is only ever added to: put the old row back and add a new one."
CANCEL_2H = "test/booking/test_cancel.py::test_cancel_up_to_2_hours_before"

# Sample layer -> (commit the sample on the branch, exit code, the problem lines). <base> is the short base commit.
SAMPLES = {
    "booking": (False, 0, []),
    "new-map": (False, 0, []),
    "missing-check": (False, 1, ['✗ Booking: "%s" is listed, but no such Check exists.' % CANCEL_2H]),
    "unlisted-test": (False, 1, ["✗ Booking: test/booking/test_refund.py::test_refund_on_cancel exists, but no map "
                                 "lists it."]),
    "edited-history": (False, 1, ["✗ Login: history row 3 (2026-12-10, test_wrong_password_says_so) was changed "
                                  "since <base>."]),
    "committed-history-edit": (True, 1, ["✗ Login: history row 3 (2026-12-10, test_wrong_password_says_so) was "
                                         "changed since <base>."]),
    "reordered-history": (False, 1, ["✗ Booking: history row 4 (2026-12-12, test_no_other_file_changes) was moved "
                                     "since <base>."]),
    "deleted-history-row": (False, 1, ["✗ Booking: history row 6 (2027-01-20, test_book_a_free_slot) was removed "
                                       "since <base>."]),
    "deleted-without-row": (False, 1, ['✗ Whole app: "test/whole-app/test_flows.py::test_book_then_cancel" was in '
                                       "the Checks table at <base> and is gone, with no removed or last result row."]),
    "missing-column": (False, 1, ['✗ whole-app.md: the Checks table is missing the "Labels" column.']),
    "two-maps-one-check": (False, 1, ["✗ test/whole-app/test_flows.py::test_book_then_cancel is listed in 2 maps: "
                                      "booking.md and whole-app.md."]),
}


class Templates(Plan32Check):
    GROUP = "task-1"

    def test_coverage_map_template_has_exactly_the_fixed_shape(self):
        """Changed for plan 39 (plan/plan-39.md Permissions; task-1.md Final Verification 5): plan 39's `## Not tested`
        table may stand between the Checks table and History, exactly as plan/plan-39/run/contract.md writes it.
        Every other line is held exactly as before."""
        lines = [l for l in self.require(MAP_TEMPLATE).splitlines() if l.strip()]
        self.note("\n".join(lines))
        if "## Not tested" in lines:
            at = lines.index("## Not tested")
            self.assertEqual(at, 7, "the Not tested table stands right after the Checks table")
            self.assertEqual(lines[7:10], ["## Not tested", "| Requires today | Why not | Labels |", "|---|---|---|"])
            self.assertEqual(lines[10], "| <what was approved, in one line> | <why no Check covers it, in plain words> | "
                                        "<labels, as in Checks> |")
            lines = lines[:7] + lines[11:]
        self.assertEqual(lines[:4], ["# Coverage Map: <Area name>", "**Area:** <one line: what part of the project "
                                     "this is>", "**Run:** `<command that runs every Check of this Area>`",
                                     "## Checks"])
        self.assertEqual(lines[4:6], ["| Check | Requires today | Run | Evidence | Labels |", "|---|---|---|---|---|"])
        self.assertTrue(lines[6].startswith("| <path>::<test name> |"), "one placeholder Checks row")
        self.assertEqual(lines[7:10], ["## History", "| Date | Check | What happened | By | Why |",
                                       "|---|---|---|---|---|"])
        self.assertEqual(len(lines), 11, "a title, Area, Run, Checks table and History table, nothing else")
        for word in ("added", "reused", "changed", "repaired", "removed", "sorted in", "moved in", "kept after drop",
                     "last result"):
            self.assertIn(word, lines[10], "the History placeholder names every What happened word")

    def test_layer_template_has_exactly_the_fixed_shape(self):
        """Altered for plan 35 (plan/plan-35.md Permissions; plan/plan-35/task-1.md Final Verification): the template
        may end with plan 35's two lines, `**Builder tests:**` and `**Run builder tests:**`, after `**Evidence:**`.
        Every other line is held exactly as before; test/plan_35 checks the two lines themselves.
        Changed for plan 39 (plan/plan-39.md Permissions): the bold lines may be followed by plan 39's `## Areas`
        table, exactly as plan/plan-39/run/contract.md writes it."""
        lines = [l for l in self.require(LAYER_TEMPLATE).splitlines() if l.strip()]
        self.note("\n".join(lines))
        if "## Areas" in lines:
            at = lines.index("## Areas")
            self.assertEqual(lines[at:], ["## Areas", "| Area | What it is | Uses |", "|---|---|---|",
                                          "| <the Coverage Map's file name without .md> | <one plain line> | <other "
                                          "Areas, comma separated, each `<area>: <a few words>`, or `—` for none> |"],
                             "only plan 39's Areas table may follow the bold lines")
            lines = lines[:at]
        keys = [re.match(r"\*\*([^*]+):\*\*", l).group(1) for l in lines[1:]]
        self.assertIn(keys, (["Framework", "Run all", "List all", "Verify skill", "Evidence"],
                             ["Framework", "Run all", "List all", "Verify skill", "Evidence", "Builder tests",
                              "Run builder tests"]))
        self.assertRegex(lines[2], r"check-coverage-maps <verification home>`$", "Run all ends with the checker")


class Checker(Plan32Check):
    GROUP = "task-1"

    def test_every_sample_layer_gives_its_exit_code_and_problem_lines(self):
        for sample, (commit, code, expected) in SAMPLES.items():
            with self.subTest(sample=sample):
                root = self.project(sample, commit=commit)
                exit_code, out = self.checker(root)
                base = re.search(r"since (\w+)\.|at (\w+) and", out)
                base = (base.group(1) or base.group(2)) if base else ""
                self.assertEqual(exit_code, code, "%s: exit code\n%s" % (sample, out))
                self.assertEqual(self.problems(out), [e.replace("<base>", base) for e in expected], sample)
                if expected and "history row" in expected[0]:
                    self.assertIn(FIX, out.splitlines(), "%s: says how to fix history" % sample)

    def test_passing_layers_print_one_line_with_areas_and_checks(self):
        for sample, line in (("booking", "✓ 3 Areas, 8 Checks, maps match"),
                             ("new-map", "✓ 4 Areas, 9 Checks, maps match")):
            with self.subTest(sample=sample):
                exit_code, out = self.checker(self.project(sample))
                self.assertEqual((exit_code, out.strip()), (0, line))

    def test_every_problem_is_listed_in_one_run(self):
        root = self.project("booking")
        with open(os.path.join(root, "checks.txt"), "a") as handle:
            handle.write("test/booking/test_refund.py::test_refund_on_cancel\n")
        login = os.path.join(root, "test", "coverage", "login.md")
        text = open(login).read().replace('"A wrong password says so"', '"edited"')
        open(login, "w").write(text)
        exit_code, out = self.checker(root)
        self.assertEqual(exit_code, 1)
        self.assertEqual(len(self.problems(out)), 2, out)
        self.assertIn("2 problems. The layer does not pass until they are fixed.", out)

    def test_history_only_added_to_passes(self):
        root = self.project("booking")
        login = os.path.join(root, "test", "coverage", "login.md")
        with open(login, "a") as handle:
            handle.write("| 2027-02-01 | test/login/test_login.py::test_wrong_password_says_so | changed | plan 4 · 4.2 "
                         "| What Changes: three wrong passwords lock the account |\n")
        exit_code, out = self.checker(root)
        self.assertEqual((exit_code, out.strip()), (0, "✓ 3 Areas, 8 Checks, maps match"))

    def test_outside_git_the_history_rule_passes_with_a_note(self):
        exit_code, out = self.checker(self.project("edited-history", git=False))
        self.assertEqual(exit_code, 0, out)
        self.assertRegex(out, r"Note: .* not in git, so the rule that history is only added to was not checked\.")

    def test_base_option_names_the_commit_compared_with(self):
        root = self.project("edited-history")
        exit_code, out = self.checker(root, "--base", "main")
        self.assertEqual(exit_code, 1)
        self.assertIn("was changed since main.", out)

    def test_it_never_writes_a_file(self):
        for sample in SAMPLES:
            with self.subTest(sample=sample):
                root = self.project(sample, commit=SAMPLES[sample][0])
                before = snapshot(root)
                for args in ((), ("--plan", "1"), ("--task", "3.2"), ("--check", CANCEL_2H)):
                    self.checker(root, *args)
                self.assertEqual(snapshot(root), before, "%s: files written or changed" % sample)

    def test_standard_library_only(self):
        tree = ast.parse(self.require(CHECKER))
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        self.note(sorted(names))
        self.assertEqual(sorted(names - stdlib_module_names()), [], "imports outside the standard library")
        self.assertTrue(self.require(CHECKER).startswith("#!/usr/bin/env python3\n"))
        self.assertTrue(os.access(path(CHECKER), os.X_OK), "the checker is executable")


class Questions(Plan32Check):
    """--plan, --task and --check on `booking`, as slide 6 of demo 02 shows them."""
    GROUP = "task-1"

    def test_plan_1_lists_what_became_of_each_check_and_the_run_only_ones(self):
        exit_code, out = self.checker(self.project("booking"), "--plan", "1")
        lines = [re.sub(r"\s+", " ", l.strip()) for l in out.splitlines()]
        self.assertEqual(exit_code, 0)
        self.assertEqual(lines, [
            "Plan 1 · 4 Checks made, 3 still in the set",
            "Booking test_book_a_free_slot added 2026-12-10, reused by plan 3",
            "Booking test_cancel_up_to_24_hours_before added 2026-12-10, removed 2027-01-20 by plan 3:",
            '"What Changes: 24 hours → 2 hours"',
            "Login test_wrong_password_says_so added 2026-12-10",
            "Whole app test_book_then_cancel added 2026-12-10",
            "Run-only, deleted when it finished:",
            "Booking test_no_other_file_changes last result: passed",
        ])

    def test_task_prints_one_run_command_per_line_and_nothing_else(self):
        exit_code, out = self.checker(self.project("booking"), "--task", "3.2")
        self.assertEqual((exit_code, out),
                         (0, "python3 -m unittest test.booking.test_cancel.CancelTest.test_cancel_up_to_2_hours_before\n"))
        exit_code, out = self.checker(self.project("booking"), "--task", "1.2")
        self.assertEqual(out.splitlines(),
                         ["python3 -m unittest test.booking.test_booking.BookingTest.test_book_a_free_slot"])

    def test_check_prints_area_requirement_labels_and_every_history_row(self):
        exit_code, out = self.checker(self.project("booking"), "--check", CANCEL_2H)
        lines = [re.sub(r"\s+", " ", l.strip()) for l in out.splitlines()]
        self.assertEqual(exit_code, 0)
        self.assertEqual(lines, ["Area: Booking", "Requires today: Cancelling works up to 2 hours before",
                                 "Labels: plan 3 · 3.2", "History:",
                                 "2027-01-20 added plan 3 · 3.2 replaces the 24-hour Check"])

    def test_check_of_a_removed_check_still_shows_its_history(self):
        exit_code, out = self.checker(self.project("booking"), "--check",
                                      "test/booking/test_cancel.py::test_cancel_up_to_24_hours_before")
        self.assertEqual(exit_code, 0)
        self.assertIn("Area: Booking", out)
        self.assertRegex(out, r"2027-01-20\s+removed\s+plan 3 · 3.2")


class Samples(Plan32Check):
    GROUP = "task-1"

    def test_every_sample_the_sub_plan_names_exists(self):
        named = re.findall(r"`([a-z-]+)`", read("plan/plan-32/task-1.md").split("## Other Specs", 1)[1])
        self.assertEqual(sorted(named), sorted(SAMPLES))
        for name in named:
            self.assertTrue(os.path.isfile(os.path.join(LAYERS, name, "test", "coverage", "layer.md")), name)


if __name__ == "__main__":
    unittest.main()
