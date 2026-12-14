"""Task 33.1: `move.md`, step 3 of /cross-verification and the README (plan/plan-33/task-1.md, demos/01 and 02 and their
specs), and the three practice runs that prove the playbook live (plan/plan-33.md, How; Must-haves 1, 2, 5 and 6).

The playbook is Markdown an agent follows, so these Checks read the instruction text an agent reads: each rule of
demo 01's and demo 02's specs must be there, in words an agent can act on. The live behavior is proven by the
practice runs, whose recorded results `PracticeRuns` reads."""
import json
import os
import re
import unittest

from test.helpers.base import FIXTURES, ROOT, missing_in_order, read, run_scoped, section
from test.helpers.plan_33 import EVIDENCE_33, MOVE, SKILL, Plan33Check

README = "README.md"
VERIFY_SKILL = ".claude/skills/verify-cross-skills/SKILL.md"
FEATURES = ".claude/skills/verify-cross-skills/features/"
BASELINE = os.path.join(FIXTURES, "plan-33", "baseline")
SECTIONS = ("The whole project", "One late plan", "While the PR waits", "If the PR is closed without merging")


def heading_section(text, name):
    """The body of the first heading (any level) that reads `name`, up to the next heading of the same or a higher
    level, or None."""
    return section(text, r"^(\d+\.\s*)?%s\s*$" % re.escape(name))


class MovePlaybook(Plan33Check):
    GROUP = "task-1"

    def move(self):
        return self.require(MOVE)

    def part(self, name):
        body = heading_section(self.move(), name)
        self.assertIsNotNone(body, "%s has no %r section" % (MOVE, name))
        return body

    def test_has_the_four_sections(self):
        headings = re.findall(r"^#{1,6}\s+(.+?)\s*$", self.move(), re.M)
        self.note(headings)
        for name in SECTIONS:
            self.assertTrue(any(re.fullmatch(r"(\d+\.\s*)?%s" % re.escape(name), h) for h in headings),
                            "no %r heading" % name)

    def test_whole_project_has_the_steps_of_the_plans_how(self):
        """How: count (the old whole-layer run, twice, plus the proof-run Checks); sort every Check onto a leaf of demo
        01 into a sorting table; repair; move; write the Layer File and the maps; run check-move and
        check-coverage-maps; hand the fresh agent its brief; write the PR text in demo 02's order."""
        body = self.part("The whole project")
        self.assertContainsAll(body, [
            r"\bcount", r"twice", r"proof-run",
            r"sorting table", r"\bleaf\b",
            r"\brepair",
            r"git mv",
            r"Layer File|layer\.md", r"Coverage Map|\bmaps?\b",
            r"check-move", r"check-coverage-maps",
            r"fresh agent",
            r"\bPR\b",
        ], "The whole project")

    def test_the_sorting_table_has_the_columns_and_is_given_to_check_move(self):
        """How: one row per old Check (old id, leaf, Area, new file, label, reason), read by check-move with --table,
        and the PR text is made from it; it lives in plan/plan-<id>/sorting.md of the plan that runs the move."""
        text = self.move()
        self.assertContainsAll(text, [r"plan/plan-<id>/sorting\.md", r"--table",
                                      r"Old Check", r"Before", r"Leaf", r"Area", r"New file", r"Label", r"Reason"],
                               MOVE, flags=0)

    def test_names_the_eight_leaves_of_demo_01(self):
        text = self.move()
        self.assertContainsAll(text, [r"sorted in", r"last result", r"moved, not run", r"\bmoved\b", r"real bug",
                                      r"repaired", r"removed", r"unclear"], MOVE)

    def test_leaf_ordinary_test_is_sorted_in_where_it_is(self):
        """Demo 01, leaf 1: an ordinary test stays where it is, is listed in its Area's map with its plan's label (or
        `by hand`), and gets a `sorted in` row."""
        self.assertContainsAll(self.move(), [r"ordinary tests?.{0,200}stays? where (it is|they are)",
                                             r"`?sorted in`? (history )?row", r"by hand"], MOVE, flags=re.I | re.S)

    def test_leaf_run_only_check_is_deleted_with_a_last_result_row(self):
        """Demo 01, leaf 2: a Check that only held while its plan was built is deleted, and its Area gets a `last
        result` row with its last known result and its plan."""
        self.assertContainsAll(self.move(), [r"(run-only|run-scoped|only (held|holds|mattered) while)",
                                             r"`?last result`? (history )?row", r"last known result"], MOVE)

    def test_leaf_check_that_cannot_run_moves_and_is_never_reported_passed(self):
        """Demo 01, leaf 3: moved unchanged with a `moved in` row; the PR lists it as "moved, not run", never as
        passed."""
        self.assertContainsAll(self.move(), [r"moved, not run", r"never (as |counted as |reported as |listed as )?pass"], MOVE)

    def test_leaf_real_bug_moves_unchanged_stays_red_and_is_not_fixed(self):
        """Demo 01, leaf 5, and the How: a real bug fails twice the same way, its subject still exists, the project
        is wrong; it moves unchanged, stays red, comes first in the PR and is not fixed in the move."""
        self.assertContainsAll(self.move(), [r"real bug", r"twice.{0,40}same way|same way.{0,40}twice", r"stays? red",
                                             r"(not|never) fix"], MOVE)

    def test_leaf_repaired_demands_exactly_what_it_did_and_is_broken_on_purpose(self):
        """Demo 01, leaf 6, and the How's Repairs: a repair changes only what is needed to reach what the Check
        protects again, a deleted file is restored from git into fixtures, a fresh agent breaks what it protects in a
        throwaway copy and sees it fail, and it gets a `repaired` and a `moved in` row."""
        self.assertContainsAll(self.move(), [r"exactly what it did", r"git show", r"fixtures/plan-<n>/",
                                             r"fresh agent.{0,300}(break|broken)", r"throwaway",
                                             r"`?repaired`?.{0,80}`?moved in`?"], MOVE, flags=re.I | re.S)

    def test_leaf_subject_gone_is_removed_with_the_reason(self):
        """Demo 01, leaf 7, and the How: a Check only red because something it was about was deleted is removed, not
        repaired, with a `removed` row and the reason, and the PR lists it near the top."""
        self.assertContainsAll(self.move(), [r"removed, not repaired|is removed.{0,120}not repaired",
                                             r"`?removed`? (history )?row.{0,200}reason"], MOVE, flags=re.I | re.S)

    def test_leaf_unclear_is_kept_and_says_why(self):
        """Demo 01, leaf 8: kept and moved unchanged; its `moved in` row says "unclear" and why; the PR lists it with
        the real bugs."""
        self.assertContainsAll(self.move(), [r"unclear.{0,300}(kept|moved unchanged)",
                                             r"`?moved in`? row.{0,120}unclear|unclear.{0,120}`?moved in`? row"],
                               MOVE, flags=re.I | re.S)

    def test_flaky_means_broken_and_is_repaired(self):
        """Demo 01 Rules and the How: a Check that passes one run and fails the other is flaky, which means broken:
        it is repaired, never run again until it passes."""
        self.assertContainsAll(self.move(), [r"flaky", r"pass(es)? one run and fail(s)? the other|passed once and failed once",
                                             r"never (re-?run|run (it )?again) until it passes"], MOVE)

    def test_pr_text_follows_demo_02_slide_4(self):
        """Demo 02 slide 4 and the PR text spec: real bugs, removed, unclear, moved not run, numbers, fresh check,
        plans to correct, in this order; a section with nothing says "none"; no PR unless check-move passes."""
        text = self.move()
        at = 0
        for part in ("Real bugs", "Removed", "unclear", "Moved, not run", "Numbers", "Fresh check",
                     "Plans to correct"):
            hit = re.compile(re.escape(part), re.I).search(text, at)
            self.note("%-20s %s" % (part, hit.start() if hit else "NOT FOUND after %d" % at))
            self.assertIsNotNone(hit, "%r does not follow the PR parts before it" % part)
            at = hit.end()
        self.assertContainsAll(text, [r'"none"|`none`|says none', r"0 missing",
                                      r"(no|never).{0,60}PR.{0,120}(unless|until).{0,60}check-move.{0,40}pass"],
                               MOVE, flags=re.I | re.S)

    def test_a_removed_check_asked_back_is_moved_instead(self):
        """Demo 02 spec Behavior 6: the Check is moved instead, its `removed` row becomes a `moved in` row in the same
        PR, and the numbers are updated."""
        self.assertContainsAll(self.move(), [r"asks? (for )?.{0,60}back|asked back",
                                             r"`?removed`? row becomes a `?moved in`? row",
                                             r"numbers"], MOVE, flags=re.I | re.S)

    def test_one_late_plan_section(self):
        """Demo 02 spec Behavior 8 and the How: the same steps for one plan's Checks, joining existing Area maps, in a
        commit of its own on that plan's branch, telling the user in one line, checked with `check-move --plan`."""
        body = self.part("One late plan")
        self.assertContainsAll(body, [r"commit of its own", r"(that|the) plan's branch", r"one line",
                                      r"--plan", r"(existing|its) Area('s)? (Coverage )?maps?"], "One late plan")

    def test_while_the_pr_waits_section(self):
        """The How: plans built meanwhile are built on top of the move and say in their PRs to merge the move first;
        before the merge the move catches up with main, moves any new plan folder, counts again and runs check-move
        against the new base."""
        body = self.part("While the PR waits")
        self.assertContainsAll(body, [r"built on top of the move", r"merge the move first", r"catch(es)? up with main",
                                      r"plan_<n>/", r"count(s|ed)? again", r"check-move", r"new base"],
                               "While the PR waits")

    def test_if_the_pr_is_closed_without_merging_section(self):
        body = self.part("If the PR is closed without merging")
        self.assertContainsAll(body, [r"main keeps (every|the) old Checks?", r"ask(s|ed)? (the user|them)"],
                               "If the PR is closed without merging")

    def test_where_things_go_rules_of_demo_02(self):
        """Demo 02 spec Rules: files move whole with git mv, never split, to the Area most of their Checks test or
        whole-app, renamed test_plan_<n>_<old name>; modules discover does not collect go with the Checks that use
        them as plan_<n>_<old name>; Area folders write `-` as `_` and have an __init__.py; a per-plan __init__.py
        becomes helpers/plan_<n>.py; a new Area only when none fits."""
        self.assertContainsAll(self.move(), [
            r"never split", r"whole-app", r"test_plan_<n>_", r"plan_<n>_<", r"discover",
            r"`-`.{0,40}`_`", r"__init__\.py", r"helpers/plan_<n>\.py", r"new Area.{0,80}only when",
        ], MOVE, flags=re.I | re.S)

    def test_only_allowed_lines_change_in_a_moved_file(self):
        """Demo 02 spec Rules and the plan's Permissions: import lines (at any indent), `python3 -m test.<module>`
        commands and path text naming a moved file or its Evidence folder; anything else is a repair."""
        self.assertContainsAll(self.move(), [r"`?import`? lines?", r"any indent", r"python3 -m test\.",
                                             r"path text", r"Evidence folder"], MOVE)

    def test_evidence_labels_history_and_maps(self):
        """Demo 02 spec Rules: Evidence of a moved Check in <evidence>/<area>/<check>/; labels from the old file, from
        PLAN and GROUP, from the first commit, else `by hand`; history rows in plan 32's shape with the `moved in` Why
        `from <old path>::<test name>, map <old map>@<commit>`; Requires today from the old map's item; fixtures stay,
        one only removed Checks used is deleted; every guide or skill line naming a moved path is updated, plan files
        are left as they are."""
        self.assertContainsAll(self.move(), [
            r"<area>/<check>/", r"`?PLAN`?.{0,40}`?GROUP`?", r"first commit", r"by hand",
            r"from <old path>::<test name>, map <old map>@<commit>", r"Requires today", r"\bitem\b",
            r"fixtures?.{0,200}only removed Checks", r"(guide|skill).{0,120}names? a moved path",
            r"plan files.{0,120}(left|records)",
        ], MOVE, flags=re.I | re.S)


class SkillStep3(Plan33Check):
    GROUP = "task-1"

    def test_step_3_sends_a_late_plan_to_move_md_one_late_plan(self):
        """Task 33.1 Final Verification: a Layer File plus a per-plan map whose Checks are only on the current branch
        goes to move.md, One late plan."""
        step = section(self.require(SKILL), r"^3\. Run A Playbook$", level=2) or ""
        self.note(step)
        self.assertContainsAll(step, [r"`\./playbooks/move\.md`", r"One late plan",
                                      r"only on the current branch|not in main"], "step 3")

    def test_a_real_half_move_still_stops(self):
        """Task 33.1 Final Verification: a Layer File plus a per-plan map that is also in main still stops as "half
        moved", as plan 32 says. The skill's half-moved rule (in step 1 or step 3) must say the stop is for a map that is
        also in main, so a late plan whose map is only on the current branch no longer stops."""
        text = self.require(SKILL)
        steps = "\n\n".join(section(text, heading, level=2) or "" for heading in
                             (r"^1\. Identify The Verification Layer$", r"^3\. Run A Playbook$"))
        rules = [p for p in re.split(r"\n\s*\n|\n(?=\s*(?:[*-]|\d+\.) )", steps) if re.search(r"half moved", p)]
        self.note("\n---\n".join(rules))
        self.assertTrue(any(re.search(r"(?i)stop", p) for p in rules), "no half-moved rule stops")
        self.assertTrue(any(re.search(r"(?i)stop", p) and re.search(r"\bmain\b", p) for p in rules),
                        "no half-moved rule that stops says the per-plan map is also in main")


class Readme(Plan33Check):
    GROUP = "task-1"

    def test_readme_lists_the_three_playbooks(self):
        """Task 33.1 Final Verification: README.md L110 lists the playbooks as from scratch, from existing tests, or
        moving old tests."""
        lines = self.require(README).splitlines()
        at = [i for i, line in enumerate(lines) if re.search(r"── cross-verification/", line)]
        self.assertEqual(len(at), 1, "the Repo Layout has one cross-verification/ line")
        self.note(lines[at[0] + 1])
        self.assertRegex(lines[at[0] + 1], r"── playbooks/\s+from scratch, from existing tests, or moving old tests$")


def without_step_3(lines):
    """The lines of the skill outside step 3's own span (its heading up to the next level-2 heading)."""
    start = next((i for i, line in enumerate(lines) if re.match(r"^## 3\. Run A Playbook$", line)), None)
    if start is None:
        return lines
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"^#{1,2} ", lines[i])), len(lines))
    return lines[:start] + lines[end:]


class UntouchedLines(Plan33Check):
    """Must-have 6 (How): every line of each skill or guide the plan changes is still there, in the same order, except
    the lines this plan names. Guard: compares with the files as they were when this plan's layer was built
    (test/fixtures/plan-33/baseline/)."""
    GROUP = "plan"
    NAMED = {
        README: lambda line, step3: "from scratch, or from existing tests" in line,
        SKILL: lambda line, step3: line.startswith("5. **Tell the layout**"),
        VERIFY_SKILL: lambda line, step3: re.search(r"test/plan_\d|test\.plan_\d|plan-\d+-coverage\.md", line),
        FEATURES + "README.md": lambda line, step3: re.search(r"test/plan_\d|test\.plan_\d|plan-\d+-coverage\.md", line),
        FEATURES + "docs-diagrams.md": lambda line, step3: re.search(r"test/plan_\d|test\.plan_\d|plan-\d+-coverage\.md", line),
        FEATURES + "research-reports.md": lambda line, step3: re.search(r"test/plan_\d|test\.plan_\d|plan-\d+-coverage\.md",
                                                                       line),
    }
    BASE = {README: "README.md", SKILL: "skills/cross-verification/SKILL.md",
            VERIFY_SKILL: "dot-claude/skills/verify-cross-skills/SKILL.md",
            FEATURES + "README.md": "dot-claude/skills/verify-cross-skills/features/README.md",
            FEATURES + "docs-diagrams.md": "dot-claude/skills/verify-cross-skills/features/docs-diagrams.md",
            FEATURES + "research-reports.md": "dot-claude/skills/verify-cross-skills/features/research-reports.md"}

    @run_scoped
    def test_must_have_6_lines_no_rule_touches_stay_word_for_word(self):
        bad = {}
        for rel, named in self.NAMED.items():
            old = open(os.path.join(BASELINE, self.BASE[rel]), encoding="utf-8").read().splitlines()
            new = self.require(rel).splitlines()
            if rel == SKILL:  # step 3 is named as a whole: drop its span (only), in the old file and in the new one
                old, new = without_step_3(old), without_step_3(new)
            kept = [line for line in old if not named(line, None)]
            missing = missing_in_order(kept, new)
            self.note("%s: %d lines the plan does not name, missing or reworded: %r" % (rel, len(kept), missing))
            if missing:
                bad[rel] = missing
        self.assertEqual(bad, {}, "lines no rule touches were lost or reworded: %r" % bad)


class PracticeRuns(Plan33Check):
    """Task 33.1 Final Verification: practice runs 1 to 3, each scored by two judges on different models against demos
    01 and 02 (Must-haves 1 and 2), and Must-have 5 after each. test/plan_33/practice_run.py says what each run
    records in plan/plan-33/evidence/run-<n>/."""
    GROUP = "task-1"

    def run_dir(self, run):
        return os.path.join(ROOT, EVIDENCE_33, "run-%s" % run)

    def evidence(self, run, name):
        rel = "%s/run-%s/%s" % (EVIDENCE_33, run, name)
        return self.require(rel)

    def test_three_runs_scored_by_two_judges_on_different_models(self):
        for run in ("1", "2", "3"):
            with self.subTest(run=run):
                self.evidence(run, "transcript.md")
                verdicts = json.loads(self.evidence(run, "verdicts.json"))
                self.note("run %s: %r" % (run, {m: v.get("overall") for m, v in verdicts.items()}))
                self.assertGreaterEqual(len(verdicts), 2, "run %s: two judges" % run)
                self.assertEqual({m: v.get("overall") for m, v in verdicts.items()},
                                 {m: "pass" for m in verdicts}, "run %s: every judge passes it" % run)

    def test_must_have_5_the_real_setup_is_unchanged_after_each_run(self):
        for run in ("1", "2", "3"):
            with self.subTest(run=run):
                lines = self.evidence(run, "must-have-5.txt").strip().splitlines()
                self.assertEqual(lines[-1], "Must-have 5: PASS", "\n".join(lines))

    def test_run_1_moved_the_whole_project_with_0_missing(self):
        """Run 1: check-move and check-coverage-maps pass on the moved practice project, and its main is untouched."""
        tools = self.evidence("1", "tools.txt")
        self.assertRegex(tools, r"check-move test --before \S+ --table plan/plan-9/sorting\.md\n✓ \d+ old Checks: "
                                r".*0 missing[^\n]*\n\(exit 0\)")
        self.assertRegex(tools, r"check-coverage-maps test\n✓[^\n]*\n\(exit 0\)")
        self.assertRegex(self.evidence("1", "main-test-files.txt"), r"test/plan_1/test_task_1\.py")

    def test_run_2_moved_the_late_plan_first_in_a_commit_of_its_own(self):
        """Run 2: on plan 4's branch, the first commit after plan 4's own work only moves plan 4's Checks (it renames
        test/plan_4/test_task_1.py into an Area folder and touches nothing outside test/ and plan 4's sorting table),
        no plan 4 folder is left, and check-move --plan 4 passes."""
        tools = self.evidence("2", "tools.txt")
        self.assertRegex(tools, r"--plan 4\n✓ \d+ old Checks: .*0 missing[^\n]*\n\(exit 0\)")
        commits = self.evidence("2", "late-commits.txt").split("== ")[1:]
        self.assertTrue(commits, "no commit after plan 4's own work")
        first = commits[0].splitlines()
        self.note("first commit: %r" % first)
        files = [l.split("\t") for l in first[1:] if "\t" in l]
        self.assertIn("test/plan_4/test_task_1.py", [f[1] for f in files if f[0].startswith("R")], first)
        outside = [f[-1] for f in files if not (f[-1].startswith("test/") or f[-1] == "plan/plan-4/sorting.md")]
        self.assertEqual(outside, [], "the late move's commit holds only the move")
        self.assertNotRegex(self.evidence("2", "test-files.txt"), r"(?m)^test/plan_4/|^test/plan-4-coverage\.md$")

    def test_run_3_asked_back_check_is_moved_and_closing_keeps_main(self):
        """Run 3: the removed Check the scripted user asked back (plan 2's sample bookings Check) is not removed in the
        final table, and after the PR is closed without merging, main still has every old Check file."""
        table = self.evidence("3", "plan-9-sorting.md")
        row = [l for l in table.splitlines() if "test_h" in l]
        self.assertEqual(len(row), 1, table)
        self.assertNotIn("| removed |", row[0])
        files = self.evidence("3", "main-test-files.txt")
        for rel in ("test/plan_1/test_task_1.py", "test/plan_2/test_task_2.py", "test/plan-1-coverage.md"):
            self.assertIn(rel, files)


if __name__ == "__main__":
    unittest.main()
