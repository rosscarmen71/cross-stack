"""Task 59.3: check-in's lighter proof (plan/plan-59/task-3.md).

A check-in has no break of its own to catch, so its proof is that the Task's own verification always follows the last
check-in and gets the whole brief with nothing excused: whatever a Sonnet check-in passes, the Task's own
verification looks again at the whole Task. These Checks read the playbook text that says so.

chose reading handle-task.md over a live run, because a live run needs a signed-in chat that starts real agents."""
import re

from test.helpers.base import Check

TASK = "skills/cross-execute/playbooks/handle-task.md"


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class CheckInLighterProof(Check):
    PLAN = "59"
    GROUP = "task-3"

    def wrap_up(self):
        text = self.require(TASK)
        start, end = text.index("### 5. Wrap Up"), text.index("### 6. When You Are Resumed")
        return text[start:end]

    def step(self, start):
        found = [l for l in self.wrap_up().splitlines() if re.match(start, l.strip())]
        self.assertEqual(len(found), 1, "the Wrap Up needs exactly one line starting %r" % start)
        return flat(found[0])

    def test_the_tasks_own_verification_is_a_step_of_the_wrap_up_every_task_reaches(self):
        step = self.step(r"2\. \*\*Run the Task's own verification\*\*")
        self.assertContainsAll(step, [r"its `with` verification entry",
                                      r"covers every `final verification` item of the Sub-plan",
                                      r"every Actionable Item is executed"], TASK)

    def test_nothing_is_excused_but_old_problems_the_plan_does_not_need(self):
        step = self.step(r"2\. \*\*Run the Task's own verification\*\*")
        self.assertContainsAll(step, [r"nothing is excused except old problems the plan doesn't need",
                                      r"so every other failure is a `problem`"], TASK)

    def test_its_judge_gets_the_whole_brief_in_every_round(self):
        step = self.step(r"2\. \*\*Run the Task's own verification\*\*")
        self.assertContainsAll(step, [r"Its judge gets the whole brief of \"Run A Verification\", in every round"], TASK)

    def test_it_follows_every_fix_and_so_follows_the_last_check_in(self):
        step = self.step(r"2\. \*\*Run the Task's own verification\*\*")
        self.assertContainsAll(step, [r"After every fix, start again at step 5\.1"], TASK)

    def test_it_runs_after_taking_in_the_plan_branch_and_before_the_pr(self):
        text = self.wrap_up()
        order = [text.index(s) for s in ("1. **Take in the Plan Branch.**", "2. **Run the Task's own verification**",
                                         "3. **Open the Task's PR")]
        self.assertEqual(order, sorted(order), "Wrap Up steps 1, 2 and 3 are out of order")

    def test_no_passing_check_in_lets_the_wrap_up_skip_it(self):
        text = flat(self.wrap_up())
        for excuse in (r"skip the Task's own verification", r"instead of the Task's own verification",
                       r"already verified", r"if a check-in passed"):
            self.assertNotRegex(text, re.compile(excuse, re.I), "the Wrap Up must not say %r" % excuse)
