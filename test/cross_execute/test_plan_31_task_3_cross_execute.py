"""Task 31.3: /cross-execute checks the other plans before it builds (plan/plan-31/task-3.md,
task-3-demos/01-cross-execute-chats, demos/01-running-a-plan)."""
import glob
import os
import re
import unittest

from test.helpers.base import PROJECT, added_lines, baseline, missing_in_order, run_scoped, section
from test.helpers.plan_35_edits import undo_plan_35
from test.helpers.plan_31 import SKILLS, WORKFLOW, Plan31Check

SKILL = SKILLS["cross-execute"]


class CrossExecute(Plan31Check):
    GROUP = "task-3"

    def without_plan_35(self, rel):
        """Altered for plan 35 (plan/plan-35.md Permissions: "Old Checks that freeze the text of a skill ... this plan
        changes (in ... the Checks of plans 31 and 32) may be changed to allow this plan's lines"): the file with plan
        35's edits (test/helpers/plan_35_edits.py) undone, block by block. Used by Must-have 4 and the new-lines
        Check only."""
        return undo_plan_35(rel, self.require(rel))

    def added(self, rel):
        return [l for l in added_lines(baseline("31", rel).splitlines(), self.without_plan_35(rel).splitlines())
                if l.strip()]

    @run_scoped
    def test_must_have_4_every_old_line_kept_in_order(self):
        for rel in (SKILL, WORKFLOW):
            old, new = baseline("31", rel).splitlines(), self.without_plan_35(rel).splitlines()
            self.note("%s added:\n%s" % (rel, "\n".join(self.added(rel))))
            self.assertEqual(missing_in_order(old, new), [], rel)
            self.assertEqual([l for l in old if l.startswith("#")], [l for l in new if l.startswith("#")], rel)

    # Altered for plan 38 (Task 38.2): "Step 1 gains, first and before plan 31's `plan-waits reminders`,
    # `tools/pr-watch check --all` and handling its events" (plan/plan-38.md How; Must-have 8 lets the numbers move).
    # chose "everything before the reminders is nothing or one catch-up line made only of allowed clauses (run
    # pr-watch, hand or handle its events, where and when)" over "every sentence or clause mentions pr-watch or events"
    # (passes "handle its events and start the Execution Agent with them") and "a list of forbidden actions" (passes
    # any action not on the list) because only a closed list of clauses fails on every other action before the reminders.
    def test_step_1_runs_reminders_first_and_puts_them_in_the_first_message(self):
        body = section(self.require(SKILL), r"^1\. Identify The Plan or Task$", 2)
        steps = body.split("STEPS:", 1)[1].strip()
        label = "**Reminders first.**"
        self.assertIn(label, steps, "expected step 1 to hold %s, found none" % label)
        before, after = steps.split(label, 1)
        reminders = label + after.splitlines()[0]
        self.note(before + reminders)
        if before != "0. ":
            # Only one catch-up may come first, on one line: its own step 0 with the reminders as step 1, or opening
            # step 0 with the reminders after it on the same line or on step 0's next, indented line.
            catch_up = re.fullmatch(r"0\. ([^\n]*?)(?:\n1\. | |\n   )", before)
            self.assertTrue(catch_up, "expected only a catch-up step before the reminders, found %r" % before)
            self.assert_only_the_catch_up(catch_up.group(1))
        for needle in ("Before step 0's table", "tools/plan-waits reminders", "first message",
                       "`../cross-plan/plans-that-wait.md`"):
            self.assertIn(needle, reminders)

    def assert_only_the_catch_up(self, text):
        """The catch-up runs `tools/pr-watch check --all` and hands or handles its events, and does nothing else:
        each of its clauses must be one of the few that say that, or where and when."""
        codes = re.findall(r"`[^`]*`", text)
        plain = re.sub(r"`[^`]*`", "CODE", re.sub(r"^\*\*[^*]+\*\*\s*", "", text.strip()))
        allowed = {
            "run": r"(?:then )?(?:first )?runs? CODE(?: from the project root)?",
            "events": r"(?:then )?(?:hand|handle|pass|give)s? (?:over )?(?:its|the|their) events(?: over)?"
                      r"(?: to the execution agent)?(?: as CODE says)?",
            "where": r"from the project root|where CODE is this skill's folder|before anything else|first",
        }
        seen, code = set(), iter(codes)
        for clause in re.split(r"[.;,](?:\s+|$)|\s+(?:and|then)\s+(?=\S)", plain):
            clause = clause.strip()
            if not clause:
                continue
            kind = next((k for k, rx in allowed.items() if re.fullmatch(rx, clause, re.I)), None)
            self.assertIsNotNone(kind, "expected the catch-up to only run pr-watch and hand over its events, "
                                       "found %r" % clause)
            for _ in range(clause.count("CODE")):
                held = next(code)
                if kind == "run":
                    self.assertIn("tools/pr-watch check --all", held)
                if kind == "events":
                    self.assertIn("pr-events.md", held)
            seen.add(kind)
        self.assertEqual({"run", "events"} - seen, set(), "expected the catch-up to run `tools/pr-watch check "
                                                          "--all` and handle its events, found %r" % text)

    def test_step_1_checks_the_plan_after_the_id_is_confirmed_and_hands_over_only_on_exit_0(self):
        lines = section(self.require(SKILL), r"^1\. Identify The Plan or Task$", 2).splitlines()
        confirm = next(i for i, l in enumerate(lines) if l.startswith("2. Identify and explicitly confirmed"))
        check = lines[confirm + 1]
        self.note(check)
        self.assertTrue(lines[confirm + 2].startswith("3. Update the state"))
        for needle in ("tools/plan-waits check <id>", "`--tasks`", "added because they depend on them",
                       "no list", "once the user confirms it", "`../cross-plan/plans-that-wait.md`",
                       "only when the check exits 0", "the needed plan the user chose to build first"):
            self.assertIn(needle, check)

    @run_scoped
    def test_non_negotiable_8_gains_exactly_the_three_allowed_changes(self):
        lines = self.require(SKILL).splitlines()
        eight = next(i for i, l in enumerate(lines) if l.startswith("8. **Never change what the plan asks for.**"))
        self.assertIn(lines[eight], baseline("31", SKILL).splitlines())
        extra = lines[eight + 1]
        self.note(extra)
        self.assertIn("three changes", extra)
        for needle in ("`Depends-on Plans` list", "the user confirmed", "setting `queued`",
                       "another plan's `road map evolution` when it gives up its turn"):
            self.assertIn(needle, extra)

    def test_needs_human_record_names_another_plan_being_built_that_holds_the_file(self):
        text = self.require(SKILL)
        line = next(l for l in text.splitlines() if l.startswith("When a record is about a file outside"))
        self.note(line)
        for needle in ("every other plan being built", "names that plan",
                       "only once that plan is done", "keeps building"):
            self.assertIn(needle, line)
        self.assertLess(text.index("- **What it needs from the user:**"), text.index(line))

    def test_dropping_the_plan_during_a_run_asks_about_every_plan_that_needed_it(self):
        lines = self.require(SKILL).splitlines()
        stop = next(i for i, l in enumerate(lines) if l.startswith("   * Stop the run:"))
        drop = lines[stop + 1]
        self.note(drop)
        for needle in ("Drop the plan", "`discarded`", "A needed plan was dropped", "every unfinished plan that lists it"):
            self.assertIn(needle, drop)

    @run_scoped
    def test_new_lines_point_to_the_rules_and_copy_none_of_them(self):
        for line in self.added(SKILL):
            self.assertIn("plans-that-wait.md", line)
            for copied in ("Move the missing part", "~~plan", "can start now", "Build the needed one first"):
                self.assertNotIn(copied, line)

    def test_done_when_4_no_skill_offers_start_anyway(self):
        offenders = []
        for full in glob.glob(os.path.join(PROJECT, "skills", "**", "*.md"), recursive=True):
            for hit in re.finditer(r"(?i)[^\n]*start anyway[^\n]*", open(full, encoding="utf-8").read()):
                if re.sub(r"(?i)there is no start anyway", "", hit.group(0)).lower().find("start anyway") >= 0:
                    offenders.append((os.path.relpath(full, PROJECT), hit.group(0)))
        self.note(offenders)
        self.assertEqual(offenders, [])
        self.assertNotRegex(self.require(SKILL), r"(?i)start anyway")

    def test_workflow_has_the_three_rows(self):
        body = section(self.require(WORKFLOW), r"^Coming back to a plan$", 2)
        rows = [l for l in body.splitlines() if l.startswith("| ")][2:]
        self.note("\n".join(rows))
        needs = next(r for r in rows if "isn't in main" in r)
        for needle in ("build that one first or not now", "There is no start anyway", "`queued`", "reminded"):
            self.assertIn(needle, needs)
        shares = next(r for r in rows if "shares a file" in r)
        for needle in ("being built", "`queued`", "`paused`", "gives up its turn"):
            self.assertIn(needle, shares)
        dropped = next(r for r in rows if "was dropped" in r)
        for needle in ("work without it", "move the missing part", "drop plan 7 too", "not built until you answer"):
            self.assertIn(needle, dropped)


class Demo01Paths(Plan31Check):
    """The paths of demo 01 that the checker decides, in the tree's order."""
    GROUP = "task-3"

    def test_path_dropped_needed_plan_stops_first(self):
        out, code = self.checker("13-dropped", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("which was dropped, with no answer", out.splitlines()[0])

    def test_path_older_plan_without_a_list_stops(self):
        out, code = self.checker("12-no-list", "check", "31")
        self.assertEqual(code, 1, out)

    def test_path_needed_plan_not_in_main_names_the_front_to_build_first(self):
        out, code = self.checker("03-chain", "check", "31")
        self.assertEqual(code, 1, out)
        self.assertIn("Front of the chain: plan 29", out)
        out, code = self.checker("03-chain", "check", "29")
        self.assertEqual(code, 0, out)

    def test_path_plan_being_built_shares_a_file_stops(self):
        out, code = self.checker("05-in-progress-shares", "check", "31")
        self.assertEqual(code, 1, out)

    def test_path_paused_plan_shares_a_file_and_the_plan_starts(self):
        out, code = self.checker("07-paused-shares", "check", "31")
        self.assertEqual(code, 0, out)
        self.assertIn("Paused plan 29", out)

    def test_path_free_start_even_when_an_approved_plan_shares_files(self):
        out, code = self.checker("08-approved-shares", "check", "31")
        self.assertEqual(code, 0, out)

    def test_reminder_after_not_now(self):
        out, _ = self.checker("15-queued-wait-over", "reminders")
        self.assertEqual(out.splitlines()[0], "Plan `31` can start now: plan 28 is in main.")


if __name__ == "__main__":
    unittest.main()
