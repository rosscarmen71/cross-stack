"""Task 58.1: the final check is marked (plan/plan-58/task-1.md, task-1-demos/01-behavior.spec.md).

The judge's instructions, the verification playbook and the verification skill are Markdown an agent reads, so these
tests read that text."""
import re
import unittest

from test.helpers.base import read
from test.helpers.plan_36 import flat

JUDGE = "agents/cross-judge-chef/AGENT.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
SKILL = "skills/cross-verification/SKILL.md"
VARIABLE = "CROSS_VERIFICATION_RUN"


def text(rel):
    body = read(rel)
    assert body is not None, rel + " is missing"
    return flat(body)


def sentence_with(body, needle):
    for part in re.split(r"(?<=\.) ", body):
        if needle in part:
            return part
    return ""


class JudgeSetsTheVariable(unittest.TestCase):
    def test_the_judge_names_the_variable_in_the_run_all_step(self):
        step = re.search(r"\*\*Run the whole layer\*\*(.*?)\* \*\*Layer Snapshot", text(JUDGE))
        self.assertIsNotNone(step, "judge step 4 not found")
        self.assertIn(VARIABLE, step.group(1))
        self.assertIn("environment", step.group(1))

    def test_the_judge_maps_each_kind_to_its_value(self):
        sentence = sentence_with(text(JUDGE), VARIABLE)
        for expected in ("`check-in` for a check-in or fix round", "`task` for a Task's own verification",
                         "`final` for the final verification"):
            self.assertIn(expected, sentence)

    def test_the_judge_sets_it_for_every_layer_run_it_starts(self):
        self.assertRegex(sentence_with(text(JUDGE), VARIABLE), r"every other layer run you start")


class BriefNamesItsKind(unittest.TestCase):
    def test_the_brief_names_the_kind_in_one_word(self):
        brief = re.search(r"\*\*Brief it with facts and paths only\*\*(.*?)\*\*At a check-in or fix round\*\*", text(VERIFY))
        self.assertIsNotNone(brief, "handle-verification step 3 not found")
        body = brief.group(1)
        for value in ("check-in", "task", "final"):
            self.assertIn("`%s`" % value, body)
        self.assertIn(VARIABLE, body)

    def test_the_kinds_match_the_judge(self):
        body = text(VERIFY)
        self.assertRegex(body, r"`check-in` for a verification point inside a Task before its own verification and each fix round")
        self.assertRegex(body, r"`task` for a Task's own verification")
        self.assertRegex(body, r"`final` for the final verification")


class SkillDocumentsIt(unittest.TestCase):
    def setUp(self):
        found = re.search(r"\*\*The kind of run\.\*\*(.*?)## 2\.", text(SKILL))
        self.assertIsNotNone(found, "cross-verification step 1.7 kind-of-run bullet not found")
        self.body = found.group(1)

    def test_it_names_the_variable_and_its_three_values(self):
        self.assertIn(VARIABLE, self.body)
        for value in ("check-in", "task", "final"):
            self.assertIn("`%s`" % value, self.body)

    def test_a_check_may_read_it_and_a_project_may_ignore_it(self):
        self.assertRegex(self.body, r"A Check may read it")
        self.assertRegex(self.body, r"A project may ignore it")

    def test_a_run_started_by_hand_behaves_as_before(self):
        self.assertRegex(self.body, r"started by hand has no variable set and behaves as before")


if __name__ == "__main__":
    unittest.main()
