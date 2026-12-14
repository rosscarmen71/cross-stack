"""Task 59.2: the judges' Break Collection (plan/plan-59/task-2.md, task-2-demos/01-behavior.spec.md).

chose reading the files of test/break-collection/judges/ over running a judge on them, because running a judge is the
Catch Proof of Task 59.3, and a break that is only read can still be wrong about what a judge sees: these fail when a
job has no break, a rule of its section is reached by none, a past catch is not what the plan names, or the README
says something else than the folders."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUDGES = ROOT / "test" / "break-collection" / "judges"
JOBS = ["old-problems", "check-review", "coverage", "task", "final"]
KEYS = {"title", "project", "source", "past", "base", "put_back", "baseline", "expect", "rules", "brief"}
PLACEHOLDERS = {"{folder}", "{commit}", "{base}", "{baseline}"}

PAST_CATCHES = {
    "old-problems/01-docs-count-conflict": ("a318b030", "revert a318b030"),
    "task/01-board-step-bug": ("06428558", "revert 06428558"),
    "final/01-fooled-boards-check": ("6c1fc89f", "revert 6c1fc89f"),
    "coverage/01-weak-cell-zero-check": ("698b316d", "revert 698b316d"),
    "coverage/02-skip-fooled-guard": ("bb703f7e", "patch break.patch"),
    "check-review/01-file-mode-guard-hole": ("e12d7c6d", "revert e12d7c6d"),
}


def breaks():
    found = {}
    for path in sorted(JUDGES.glob("*/*/break.json")):
        found["%s/%s" % (path.parent.parent.name, path.parent.name)] = json.loads(path.read_text())
    return found


RULES = json.loads((JUDGES / "rules.json").read_text())


def rules_of(section):
    return RULES["sections"][section]["rules"]


class EveryJobHasBreaks(unittest.TestCase):
    def test_each_of_the_five_jobs_has_at_least_one_break(self):
        found = breaks()
        for job in JOBS:
            self.assertTrue([name for name in found if name.startswith(job + "/")],
                            "expected at least one break under test/break-collection/judges/%s/, found none" % job)

    def test_check_in_has_no_break_and_nothing_else_is_a_job(self):
        folders = sorted(p.name for p in JUDGES.iterdir() if p.is_dir())
        self.assertEqual(sorted(JOBS), folders, "expected exactly the five jobs as folders, found %s" % folders)

    def test_the_jobs_of_rules_json_are_the_five_jobs(self):
        self.assertEqual(sorted(JOBS), sorted(RULES["jobs"]))
        for job, section in RULES["jobs"].items():
            self.assertIn(section, RULES["sections"], "expected the section of %s to exist" % job)

    def test_folders_are_numbered_without_a_gap_in_each_job(self):
        for job in JOBS:
            numbers = sorted(int(n.split("/")[1][:2]) for n in breaks() if n.startswith(job + "/"))
            self.assertEqual(list(range(1, len(numbers) + 1)), numbers, "expected %s numbered 01, 02, ... found %s" % (job, numbers))


class EveryBreakIsComplete(unittest.TestCase):
    def test_each_break_json_has_every_key_and_a_valid_form(self):
        for name, doc in breaks().items():
            self.assertFalse(KEYS - set(doc), "expected %s to hold every key, lacks %s" % (name, sorted(KEYS - set(doc))))
            self.assertIn(doc["source"], ("past fix", "planted"), name)
            self.assertRegex(doc["base"], r"^[0-9a-f]{7,40}$", name)
            self.assertRegex(doc["put_back"], r"^(revert [0-9a-f]{7,40}|patch break\.patch)$", name)
            self.assertTrue(doc["baseline"] in ("base", "put-back") or re.match(r"^[0-9a-f]{7,40}$", doc["baseline"]), name)
            expect = doc["expect"]
            self.assertIn(expect["kind"], ("check", "item", "hunt"), name)
            self.assertIn(expect["as"], ("failing", "partial", "rejected"), name)
            self.assertIsInstance(expect["says"], list, name)
            if expect["kind"] == "check":
                self.assertRegex(expect["id"], r"^[\w./-]+\.py::\w+", "%s: expected a pytest id" % name)
            else:
                self.assertTrue(expect["file"] and (expect["kind"] == "item" or expect["text"]), name)

    def test_a_patch_file_exists_exactly_for_a_patch_put_back(self):
        for name, doc in breaks().items():
            patch = JUDGES / name / "break.patch"
            self.assertEqual(doc["put_back"].startswith("patch"), patch.is_file(), name)
            if patch.is_file():
                self.assertTrue(patch.read_text().startswith("diff --git "), "expected %s to be a git diff" % patch)

    def test_a_brief_holds_only_the_four_placeholders_and_opens_the_folder(self):
        for name, doc in breaks().items():
            self.assertIn("{folder}", doc["brief"], name)
            self.assertIn("{commit}", doc["brief"], name)
            self.assertFalse(set(re.findall(r"\{[a-z]+\}", doc["brief"])) - PLACEHOLDERS, name)
            self.assertNotIn("—", doc["brief"], name)

    def test_every_break_names_rules_of_its_own_section(self):
        for name, doc in breaks().items():
            ids = {r["id"] for r in rules_of(RULES["jobs"][name.split("/")[0]])}
            self.assertTrue(doc["rules"], name)
            self.assertFalse(set(doc["rules"]) - ids, "expected the rules of %s to be of its section, found %s" % (name, doc["rules"]))


class ThePastCatches(unittest.TestCase):
    def test_the_six_past_catches_are_present_under_their_jobs(self):
        found = {n: d for n, d in breaks().items() if d["past"]}
        self.assertEqual(sorted(PAST_CATCHES), sorted(found))
        for name, (base, put_back) in PAST_CATCHES.items():
            self.assertEqual((base, put_back), (found[name]["base"], found[name]["put_back"]), name)

    def test_only_the_skip_fooled_guard_is_a_past_catch_that_was_planted(self):
        for name, doc in breaks().items():
            if doc["past"]:
                self.assertEqual("planted" if name == "coverage/02-skip-fooled-guard" else "past fix", doc["source"], name)

    def test_the_board_step_bug_puts_back_the_fix_of_06428558_and_expects_the_board_rules_check(self):
        doc = breaks()["task/01-board-step-bug"]
        self.assertEqual(("06428558", "revert 06428558"), (doc["base"], doc["put_back"]))
        self.assertTrue(doc["expect"]["id"].endswith("::test_history_board_follows_the_rules"))
        self.assertEqual("698b316d", doc["baseline"])

    def test_the_skip_fooled_guard_patch_drops_the_skipped_test_check_of_the_guard_on_bb703f7e(self):
        doc = breaks()["coverage/02-skip-fooled-guard"]
        self.assertEqual("bb703f7e", doc["base"])
        self.assertTrue(doc["expect"]["id"].endswith("::test_screen_free_passes_with_every_message_match_unchanged"))
        patch = (JUDGES / "coverage/02-skip-fooled-guard/break.patch").read_text()
        self.assertIn("verification/input-rules/test_plan_7_task_1_cpp_rules.py", patch)
        removed = [l for l in patch.splitlines() if l.startswith("-") and not l.startswith("---")]
        added = [l for l in patch.splitlines() if l.startswith("+") and not l.startswith("+++")]
        self.assertTrue(any('counts.get("skipped")' in l for l in removed), "expected the patch to drop the skipped count")
        self.assertFalse(any('counts.get("skipped")' in l for l in added))

    def test_the_fooled_boards_break_expects_a_fooled_check(self):
        doc = breaks()["final/01-fooled-boards-check"]
        self.assertTrue(doc["expect"]["id"].endswith("::test_history_boards_are_fixed"))
        self.assertIn("fooled Check", doc["expect"]["says"])


class EveryRuleIsReached(unittest.TestCase):
    def reached(self, section):
        jobs = [j for j in JOBS if RULES["jobs"][j] == section]
        return {rule for name, doc in breaks().items() if name.split("/")[0] in jobs for rule in doc["rules"]}

    def test_every_rule_of_every_section_is_reached_by_a_break_or_says_why_not(self):
        for section, spec in RULES["sections"].items():
            reached = self.reached(section)
            for rule in spec["rules"]:
                if rule["id"] in reached or rule.get("procedural"):
                    continue
                self.assertTrue(rule.get("unreached"), "expected rule %s of %s to be reached by a break, found none" % (rule["id"], section))

    def test_the_only_rule_no_break_reaches_is_the_one_that_needs_a_skill_run(self):
        missing = []
        for section, spec in RULES["sections"].items():
            reached = self.reached(section)
            missing += [r["id"] for r in spec["rules"] if r["id"] not in reached and not r.get("procedural")]
        self.assertEqual(["S18"], missing)

    def test_every_planted_break_reaches_a_rule_no_past_catch_reaches(self):
        for section, spec in RULES["sections"].items():
            jobs = [j for j in JOBS if RULES["jobs"][j] == section]
            past = {r for n, d in breaks().items() if n.split("/")[0] in jobs and d["past"] for r in d["rules"]}
            for name, doc in breaks().items():
                if name.split("/")[0] in jobs and not doc["past"]:
                    self.assertTrue(set(doc["rules"]) - past, "expected %s to reach a rule no past catch reaches" % name)


class TheReadme(unittest.TestCase):
    def test_readme_is_what_make_readme_writes(self):
        done = subprocess.run([sys.executable, str(JUDGES / "make-readme"), "--check"], capture_output=True, text=True)
        self.assertEqual(0, done.returncode, "expected README.md to be what make-readme writes, found it stale")

    def test_readme_lists_every_break_and_maps_every_rule(self):
        text = (JUDGES / "README.md").read_text()
        for name in breaks():
            self.assertIn("`%s`" % name, text, "expected the README to list %s" % name)
        for spec in RULES["sections"].values():
            for rule in spec["rules"]:
                self.assertRegex(text, r"\| %s \|" % rule["id"], "expected the README to map rule %s" % rule["id"])


if __name__ == "__main__":
    unittest.main()
