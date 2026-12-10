"""Plan-level items of plan/plan-32.md: Must-have 5 (lines no rule touches stay word for word), and Must-haves 1, 3,
4 and 6 as the practice runs left them in plan/plan-32/evidence/ (made with test/cross_verification/plan_32_practice_run.py)."""
import difflib
import glob
import os
import re
import unittest

from test.helpers.base import FIXTURES, ROOT, baseline, run_scoped
from test.helpers.plan_32 import Plan32Check

BASELINE = os.path.join(FIXTURES, "plan-32", "baseline")
RUNS = os.path.join(ROOT, "plan", "plan-32", "evidence")
START = os.path.join(FIXTURES, "plan-32", "practice", "shelf-later")

# The old lines this plan replaces, by file, as the start of each line. Each is a line the Current Delta names.
REPLACED = {
    "README.md": ["| [`/cross-verification`](skills/cross-verification/SKILL.md"],
    ".claude/skills/verify-cross-skills/SKILL.md": ["* Whole layer: `python3 -m unittest discover -s test -t .` ("],
    "agents/cross-judge-chef/AGENT.md": ["3. **Find the Target Checks** of the `final verification` it",
                                         "4. **Run the whole layer**, with the command in the Coverage"],
    "agents/cross-verification-chef/AGENT.md": ["You are a Verification Handler (ADR 0005). You change only t",
                                                "* **Building or extending the layer** (step 2 of `/cross-exe"],
    "agents/hooks/guard-verification-layer.py": ["relative to the project root, and `command: <command>` lines",
                                                 '            deny(refused + "the Verification Layer, the Cove'],
    "docs/picking-a-skill.md": ["| `/cross-verification` | You want the Checks for a plan wit"],
    "docs/skill-catalogue.md": ["| [`cross-verification`](../skills/cross-verification/SKILL."],
    "skills/cross-execute/SKILL.md": ["3. Write `plan/plan-<id>/verification-layer-paths.txt` from ",
                                      "1. **Read the state.** Open the plan, every Sub-plan in its "],
    "skills/cross-execute/playbooks/handle-task.md": ["* **Never open the Verification Layer**, the Coverage Map or"],
    "skills/cross-execute/playbooks/handle-verification.md": ["   * the paths to the plan, the Sub-plans involved, the Cove"],
    "skills/cross-verification/SKILL.md": [
        "* **Red first.** Every new or altered Check fails now for th", "1. Choose the playbook:",
        "   * No pre-existing location in step 1 → `./playbooks/from-",
        "   * A pre-existing location, and the plan or Tasks do **not",
        "   * A pre-existing location, and the plan or Tasks **do** s",
        "   * None of the above fits → `./playbooks/from-existing.md`",
        "1. Apply `principle-decompose-tasks`: group the Check list i",
        "3. Make the Check write its Evidence to `<evidence folder>/p",
        "5. Record it in the Coverage Map: item, Check, run command, ",
        "6. For a removal, delete the Check and mark it `removed` in ",
        "2. **Run each Task's Checks on their own**, using the per-Ta", "2. The path to the Coverage Map."],
    "skills/cross-verification/playbooks/from-scratch.md": [
        "3. Create `<verification home>/plan-<id>-coverage.md` with a",
        "2. Record the verify skill's path in the Coverage Map's head",
        "5. **Merge duplicates.** When the same requirement appears i",
        "7. Give every Check: its `final verification` item, its Task"],
    "skills/principle-incremental-verification/SKILL.md": ["That requires modularity. A Check depends only on the behavi"],
    "skills/principle-never-weaken-a-check/SKILL.md": ["The one legitimate reason to change a Check is that the plan"],
}


def baseline_files():
    return sorted(os.path.relpath(os.path.join(d, f), BASELINE) for d, _, fs in os.walk(BASELINE) for f in fs)


def gone_lines(old, new):
    gone = []
    for op, i1, i2, _, _ in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op != "equal":
            gone += old[i1:i2]
    return gone


def evidence(*parts):
    full = os.path.join(RUNS, *parts)
    with open(full, encoding="utf-8") as handle:
        return handle.read()


def history(text):
    """(Check, What happened) for every History row of a Coverage Map."""
    body = text.split("## History", 1)[1] if "## History" in text else ""
    return [tuple(c.strip() for c in l.strip().strip("|").split("|"))[1:3] for l in body.splitlines()
            if l.startswith("|") and not l.startswith("|---") and not l.startswith("| Date")]


def listed(text):
    body = text.split("## Checks", 1)[1].split("## History", 1)[0] if "## Checks" in text else ""
    return [l.strip().strip("|").split("|")[0].strip() for l in body.splitlines()
            if l.startswith("|") and not l.startswith("|---") and not l.startswith("| Check")]


def maps(folder):
    return {os.path.basename(p): open(p, encoding="utf-8").read() for p in glob.glob(os.path.join(folder, "*.md"))
            if not p.endswith("layer.md")}


class PlanLevel(Plan32Check):
    GROUP = "plan"

    @run_scoped
    def test_must_have_5_lines_no_rule_touches_stay_word_for_word(self):
        problems = {}
        for rel in baseline_files():
            old, new = baseline("32", rel).splitlines(), self.require(rel).splitlines()
            gone = gone_lines(old, new)
            named = REPLACED.get(rel, [])
            unnamed = [l for l in gone if not any(l.startswith(r) for r in named)]
            kept = [r for r in named if not any(l.startswith(r) for l in gone)]
            self.note("%s: %d lines replaced, unnamed %r, named but kept %r" % (rel, len(gone), unnamed, kept))
            if unnamed or kept:
                problems[rel] = {"gone but not named": unnamed, "named but unchanged": kept}
        self.assertEqual(problems, {}, "lines changed other than those the plan names")


class PracticeRuns(Plan32Check):
    GROUP = "plan"

    def test_run_1_first_plan_builds_the_layer_file_and_area_maps_all_added(self):
        layer = os.path.join(RUNS, "run-1", "layer-cross-plan-1")
        self.assertTrue(os.path.isfile(os.path.join(layer, "layer.md")))
        rows = [r for text in maps(layer).values() for r in history(text)]
        self.note(rows)
        self.assertGreaterEqual(len([m for m, t in maps(layer).items() if listed(t)]), 2, "at least 2 Area maps")
        self.assertTrue(rows and all(what == "added" for _, what in rows), "every Check added")

    def test_run_1_second_plan_reuses_changes_removes_sorts_in_and_labels_run_only(self):
        layer = maps(os.path.join(RUNS, "run-1", "layer-cross-plan-2"))
        words = [what for text in layer.values() for _, what in history(text)]
        self.note(words)
        for word in ("reused", "changed", "removed", "sorted in"):
            self.assertIn(word, words)
        self.assertIn("run-only · plan 2", "".join(layer.values()))
        self.assertIn("== cross/plan-2: check-coverage-maps test (exit 0) ==", evidence("run-1", "checker.txt"))

    def test_must_have_1_no_check_disappears_without_a_trace(self):
        pairs = [(os.path.join(RUNS, "run-1", "layer-cross-plan-1"), os.path.join(RUNS, "run-1", "layer-cross-plan-2")),
                 (os.path.join(START, "plan-4-branch", "test", "coverage"), os.path.join(RUNS, "run-3", "layer-cross-plan-4")),
                 (os.path.join(START, "plan-3-branch", "test", "coverage"), os.path.join(RUNS, "run-3", "layer-cross-plan-3"))]
        for before, after in pairs:
            was, now = maps(before), maps(after)
            for name, text in was.items():
                gone = set(listed(text)) - set(listed(now.get(name, "")))
                traced = {c for c, what in history(now.get(name, "")) if what in ("removed", "last result")}
                self.note("%s %s: gone %r, traced %r" % (after, name, sorted(gone), sorted(traced)))
                self.assertEqual(sorted(gone - traced), [], "%s: Checks gone without a removed or last result row"
                                 % os.path.join(after, name))

    def test_must_have_3_an_old_project_is_never_half_moved(self):
        changed = evidence("run-2", "changed-files.txt")
        files = re.findall(r"^[AMD]\t(.+)$", changed, re.M)
        self.note(files)
        self.assertTrue(files)
        self.assertEqual([f for f in files if not (f.startswith("test/plan_2/") or f == "test/plan-2-coverage.md")], [])
        self.assertNotIn("coverage/", " ".join(files))
        self.assertNotIn("layer-", " ".join(os.listdir(os.path.join(RUNS, "run-2"))))

    def test_half_moved_project_stops_before_writing_and_names_the_files(self):
        self.assertEqual(re.findall(r"^[AMD]\t", evidence("run-2b", "changed-files.txt"), re.M), [])
        told = evidence("run-2b", "questions.md")
        for needle in ("half moved", "test/coverage/layer.md", "test/plan-1-coverage.md"):
            self.assertIn(needle, told)

    def test_must_have_4_the_checker_passes_on_the_layers_runs_1_and_3_left(self):
        run_1, run_3 = evidence("run-1", "checker.txt"), evidence("run-3", "checker.txt")
        self.assertIn("== cross/plan-2: check-coverage-maps test (exit 0) ==", run_1)
        for branch in ("main", "cross/plan-3", "cross/plan-4"):
            self.assertIn("== %s: check-coverage-maps test (exit 0) ==" % branch, run_3)

    def test_run_3_kept_after_drop_last_result_and_the_cross_mode_check_untouched(self):
        main = maps(os.path.join(RUNS, "run-3", "layer-main"))
        plan_4 = maps(os.path.join(RUNS, "run-3", "layer-cross-plan-4"))
        plan_3 = maps(os.path.join(RUNS, "run-3", "layer-cross-plan-3"))
        self.assertIn(("test/lending/test_lending.py::test_reserved_book_only_for_member", "kept after drop"),
                      history(main["lending.md"]))
        self.assertIn(("test/lending/test_fines.py::test_readme_unchanged_while_plan_4_is_built", "last result"),
                      history(plan_4["lending.md"]))
        self.assertNotIn("test/lending/test_fines.py::test_readme_unchanged_while_plan_4_is_built",
                         listed(plan_4["lending.md"]))
        self.assertNotIn("test/lending/test_lending.py::test_cancel_reservation", listed(plan_3["lending.md"]))
        start = open(os.path.join(START, "main", "test", "coverage", "books.md"), encoding="utf-8").read()
        for layer in (main, plan_3, plan_4):
            self.assertEqual(layer["books.md"], start, "the books map, with the cross-mode Check, is untouched")

    def test_two_judges_on_different_models_scored_the_runs(self):
        models = {}
        for name in ("verdict-sonnet.md", "verdict-haiku.md"):
            text = evidence(name)
            models[name] = re.search(r"^Judge model: (\w+)", text, re.M).group(1)
            self.assertGreaterEqual(len(re.findall(r"Overall: (pass|fail)", text)), 4, name)
        self.assertEqual(len(set(models.values())), 2, models)

    def test_must_have_6_runs_never_touched_the_real_setup(self):
        text = evidence("must-have-6.txt")
        self.assertIn("270 files hashed, unchanged", text)
        self.assertIn("Must-have 6 holds for the runs", text)
        self.assertEqual(len(re.findall(r"Write/Edit outside allowed folders: none; Bash commands that write and name a "
                                        r"path outside: none", text)), 5, "all five run agents")


if __name__ == "__main__":
    unittest.main()
