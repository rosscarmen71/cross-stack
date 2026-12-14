"""Task 59.1: a model per Judge Job (plan/plan-59/task-1.md, task-1-demos/01-behavior.spec.md).

Every spawn site of the six Judge Jobs is Markdown an agent reads, so these Checks read that text, finding each rule
by what it says. `tools/judge-model` itself is pinned by builder-tests/test_judge_model.py.

chose reading the text over a live run, because a live run needs a signed-in chat that starts real agents."""
import re

from test.helpers.base import Check

CHEF = "agents/cross-execute-chef/AGENT.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
SKILL = "skills/cross-execute/SKILL.md"
VERIFICATION = "skills/cross-execute/playbooks/handle-verification.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
OLD = "skills/cross-execute/playbooks/old-problems.md"
LAYER = "skills/cross-verification/SKILL.md"
METER = "tools/meter"
METER_DOC = "docs/meter.md"
SETTINGS_DOC = "docs/execution-settings.md"
TOOL = "tools/judge-model"
JOBS = ("check-in", "old-problems", "check-review", "coverage", "task", "final")


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class JudgeModelPerJob(Check):
    PLAN = "59"
    GROUP = "task-1"

    def text(self, rel):
        return flat(self.require(rel))

    def has(self, rel, needles):
        self.assertContainsAll(self.text(rel), needles, rel)

    def line(self, rel, start):
        found = [l for l in self.require(rel).splitlines() if re.match(start, l.strip())]
        self.assertEqual(len(found), 1, "%s needs exactly one line starting %r" % (rel, start))
        return flat(found[0])

    def test_the_run_settings_row_reads_per_judge_job_from_the_tool(self):
        row = self.line(CHEF, r"\| Model: judges")
        self.assertContainsAll(row, [r"^\| Model: judges \| per Judge Job, from `tools/judge-model` \|",
                                     r"`tools/judge-model <job>` prints", r"`sonnet`, effort `high`",
                                     r"Catch Proof passes", r"`opus`, effort `medium`",
                                     r"A model the user sets here wins for every judge of the run"], CHEF)

    def test_the_judge_definition_keeps_opus_medium_as_the_fallback(self):
        head = self.require(JUDGE).split("---")[1]
        self.assertContainsAll(head, [r"^model: opus$", r"^effort: medium$"], JUDGE, flags=re.M)

    def test_a_task_judge_gets_the_tools_model_and_the_job_description(self):
        step = self.line(VERIFICATION, r"2\. \*\*Spawn a fresh judge\*\*")
        self.assertContainsAll(step, [r"`check-in`, `task` or `final`",
                                      r"python3 <skill-dir>/\.\./\.\./tools/judge-model <job>",
                                      r"pass the model and effort it prints to the spawn",
                                      r"unless the user changed `Model: judges` in the Run Settings, which wins for the run",
                                      r"description `judge · <job>: <task id or entry id>`",
                                      r"new judge for every run"], VERIFICATION)
        self.assertNotIn("on the judge model in the Run Settings", step)

    def test_the_kind_of_verification_still_names_the_three_jobs(self):
        self.has(VERIFICATION, [r"`check-in` for a verification point inside a Task",
                                r"`task` for a Task's own verification in every round",
                                r"`final` for the final verification in every round"])

    def test_the_changed_check_reviewer_is_the_check_review_job(self):
        step = self.line(TASK, r"1\. Start a fresh `cross-judge-chef` with the commit")
        self.assertContainsAll(step, [r"\"review a changed Check\"",
                                      r"python3 <skill-dir>/\.\./\.\./tools/judge-model check-review",
                                      r"a `Model: judges` the user changed wins",
                                      r"described `judge · check-review: <commit>`"], TASK)

    def test_a_sub_agent_is_told_the_judges_setting_is_per_job(self):
        self.has(TASK, [r"the Run Settings it needs: `Model: judges` \(per Judge Job unless the user changed it\), "
                        r"judge requirements"])

    def test_the_old_problems_judge_is_the_old_problems_job_at_the_start_and_after_an_answer(self):
        step = self.line(OLD, r"2\. \*\*Start a fresh judge\*\*")
        self.assertContainsAll(step, [r"python3 <skill-dir>/\.\./\.\./tools/judge-model old-problems",
                                      r"a `Model: judges` the user changed wins",
                                      r"described `judge · old-problems`",
                                      r"briefed `old problems at the start`"], OLD)
        self.has(OLD, [r"start a fresh judge for that Check only, on the Plan Branch's tip, started as step 2 of "
                       r"\"At The Start\" starts one"])

    def test_the_verification_handler_is_given_the_per_job_setting_not_one_model(self):
        step = self.line(SKILL, r"2\. Spawn a fresh Verification Handler")
        self.assertContainsAll(step, [r"`Model: judges` \(per Judge Job unless the user changed it\)",
                                      r"the judge requirements from the Run Settings"], SKILL)
        self.assertNotIn("the judge model and judge requirements", step)

    def test_the_coverage_judge_of_cross_verification_uses_the_coverage_job(self):
        self.has(LAYER, [r"`per Judge Job`, or none given, means the model and effort "
                         r"`python3 <skill-dir>/\.\./\.\./tools/judge-model coverage` prints",
                         r"the judge runs on the model `judge-model coverage` prints with no extra requirements",
                         r"on the `judge model` from step 0 \(when it is `per Judge Job`, the model and effort "
                         r"`judge-model coverage` prints\), described `judge · coverage`",
                         r"spawn a \*\*new\*\* judge, as step 6\.3 says"])
        self.assertNotIn("the judge runs on the parent model", self.text(LAYER))

    def test_every_judge_job_the_tool_knows_is_named_where_its_judge_starts(self):
        sites = {"check-in": VERIFICATION, "task": VERIFICATION, "final": VERIFICATION, "old-problems": OLD,
                 "check-review": TASK, "coverage": LAYER}
        self.assertEqual(sorted(sites), sorted(JOBS))
        for job, rel in sites.items():
            self.assertRegex(self.text(rel), r"`%s`|judge-model %s|judge · %s" % ((job,) * 3),
                             "%s never names the %s job" % (rel, job))

    def test_the_tool_exists_and_knows_the_six_jobs(self):
        text = self.require(TOOL)
        for job in JOBS:
            self.assertIn('"%s":' % job, text, "%s does not know the %s job" % (TOOL, job))

    def test_the_meter_labels_judges_by_job_and_shows_why_opus_stayed(self):
        text = self.require(METER)
        self.assertContainsAll(text, [r"judge · \(check-in\|old-problems\|check-review\|coverage\|task\|final\)",
                                      r"\"stayed: \" \+ stayed_reason\(job\)", r"judge-model"], METER)

    def test_the_docs_say_what_the_closing_cost_and_the_setting_do(self):
        self.has(METER_DOC, [r"the judges by job: each `judge · <job>`", r"`stayed: <reason>`",
                             r"`tools/judge-model`", r"Older logs keep the labels `PR review`, `Check reviewer` and `Judge`"])
        self.has(SETTINGS_DOC, [r"each of the six Judge Jobs", r"`tools/judge-model <job>`",
                                r"If you set `Model: judges` yourself, every judge of the run uses it"])
