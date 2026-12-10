"""Task 25.3 (plan/plan-25/task-3.md): an agent that plans or builds, or /cross-critique, follows the playbook
itself and gets one answer back."""
import re

from test.helpers.base import Check
from test.helpers.plan_25 import AGENT, flat, h2


class OneAnswer(Check):
    PLAN = "25"
    GROUP = "task-3"

    def test_the_agent_follows_it_itself_and_nothing_is_saved(self):
        """Task 25.3 Goal: the asking agent reads and follows the playbook, no page is made and nothing is saved."""
        intro = flat(self.require(AGENT).split("## ", 1)[0])
        self.note(intro)
        self.assertContainsAll(intro, [r"follows it itself", r"one answer back", r"Nothing is saved and no page is made"],
                               "when-an-agent-asks.md")

    def test_what_the_plan_decides_is_followed_and_small_choices_are_not_asked(self):
        """Demo 03: when the plan already decides it, or nothing else depends on it, it does not design."""
        check = flat(h2(self.require(AGENT), r"^1\. Check") or "")
        self.note(check)
        self.assertContainsAll(check, [r"plan already decides it", r"\"Follow the plan\"",
                                       r"Nothing else depends on the choice", r"not a design question"], "step 1")

    def test_the_answer_is_one_choice_one_line_why_and_the_sketch(self):
        """Task 25.3 How: one answer, one line why, the code-level sketch, and whether it changes what was approved."""
        answer = h2(self.require(AGENT), r"^4\. Answer") or ""
        self.note(answer)
        block = re.search(r"```\n(.*?)```", answer, re.S)
        self.assertIsNotNone(block, "step 4 has no answer form")
        fields = [l.split(":", 1)[0].strip() for l in block.group(1).splitlines() if re.match(r"^\S[^:]*:", l)]
        self.note("fields: %r" % fields)
        self.assertEqual(fields, ["Answer", "Why", "Sketch", "Changes what the user approved"])
        self.assertRegex(flat(answer), r"(?i)Name the choice in your plan or your report")

    def test_architect_is_used_for_thinking_only_or_it_designs_twice_itself(self):
        """NN6: several designers through architect's Phase A and B, never a worktree, never architect's Phase C,
        D or E; with no agents it designs twice itself."""
        design = flat(h2(self.require(AGENT), r"Design Twice") or "")
        self.note(design)
        self.assertContainsAll(design, [r"only its Phase A and Phase B with several designers", r"never a git worktree",
                                        r"Never architect's Phase C going straight on, its Phase D or Phase E",
                                        r"cannot start agents, design it twice yourself", r"really different shape",
                                        r"principle-use-helpers-on-purpose"], "step 3")


class Flag(Check):
    PLAN = "25"
    GROUP = "task-3"

    def test_an_answer_that_changes_what_was_approved_waits_for_the_user(self):
        """Plan Why: the user is asked only if they would get something different from what they approved, and is
        asked then. Neither mode builds the change before their yes, and hands-off builds the closest approved choice."""
        flag = flat(h2(self.require(AGENT), r"^5\. Flag") or "")
        self.note(flag)
        self.assertContainsAll(flag, [r"changes what the user approved, the user is asked",
                                      r"waits for their yes", r"Never narrow or widen an approved",
                                      r"Hands-on: ask right away", r"Hands-off: build the choice closest to what they approved",
                                      r"first thing in the report"], "step 5")
        self.assertNotRegex(flag, r"(?i)hands-off: go ahead", "hands-off still goes ahead with the changed scope")


class CritiqueAsks(Check):
    PLAN = "25"
    GROUP = "task-3"

    def test_critique_gets_whether_it_is_really_a_problem_and_one_better_way(self):
        """Final Verification: /cross-critique gets whether it is really a problem and, if so, one better way."""
        crit = h2(self.require(AGENT), r"When `/cross-critique` Asks") or ""
        self.note(crit)
        self.assertRegex(crit, r"Really a problem: <yes \| no>")
        self.assertRegex(crit, r"One better way: <one way, not a whole design; only on yes>")
        self.assertRegex(flat(crit), r"On \"no\", no ticket is made")
