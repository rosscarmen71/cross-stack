"""Task 59.4: a miss sends the job back (plan/plan-59/task-4.md, task-4-demos/01-behavior.spec.md).

The rule for finding a Judge Miss is Markdown the Execution Agent reads, so these Checks read that text, finding each
rule by what it says. `tools/judge-model miss|misses|close` is pinned by builder-tests/test_judge_model.py.

chose reading the text over a planted run, because a planted run needs a signed-in chat that starts real agents."""
import re

from test.helpers.base import Check

VERIFICATION = "skills/cross-execute/playbooks/handle-verification.md"
SKILL = "skills/cross-execute/SKILL.md"
DOC = "docs/when-it-asks-you.md"


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class JudgeMissRules(Check):
    PLAN = "59"
    GROUP = "task-4"

    def miss_section(self):
        text = self.require(VERIFICATION)
        found = re.search(r"^## A Judge Miss\n(.*?)(?=^## )", text, re.S | re.M)
        self.assertIsNotNone(found, "%s has no `## A Judge Miss` section" % VERIFICATION)
        return flat(found.group(1))

    def test_the_rule_is_for_the_execution_agent_before_the_next_judge_starts(self):
        self.assertContainsAll(self.miss_section(), [
            r"^For the Execution Agent, for every verdict it receives",
            r"fails a Check in a Task's part of the layer, before it starts the next judge"], VERIFICATION)

    def test_the_earlier_pass_is_a_sonnet_verdict_of_the_task_or_a_check_review_or_coverage_verdict(self):
        self.assertContainsAll(self.miss_section(), [
            r"the Task's own verification, or a check-review or coverage verdict that approved the Check",
            r"counts only if its judge ran on Sonnet",
            r"Its commit is X, the commit of its `\*\*Verified:\*\*` line"], VERIFICATION)

    def test_the_check_is_re_run_at_x_and_only_a_failure_there_is_a_miss(self):
        self.assertContainsAll(self.miss_section(), [
            r"Re-run that Check at X\*\*, alone, in a throwaway worktree at X",
            r"A Check that does not exist at X, because it was added after X, is never a miss",
            r"A Check that passes at X is not a miss",
            r"A Check that fails at X is a Judge Miss"], VERIFICATION)

    def test_the_miss_is_recorded_with_the_tool_before_any_other_judge_starts(self):
        self.assertContainsAll(self.miss_section(), [
            r"Record it\*\* before any other judge starts: "
            r"`python3 <skill-dir>/\.\./\.\./tools/judge-model miss <job> --check <Check id> --at <X>`",
            r"`judge-model <job>` prints `opus medium · missed <Check> at <X>` for every run on this computer"],
            VERIFICATION)

    def test_one_judge_miss_ticket_per_job_and_check(self):
        self.assertContainsAll(self.miss_section(), [
            r"Open one `judge miss` ticket\*\* per job and Check",
            r"--label \"judge miss\"",
            r"title is `Judge miss: <job> passed <Check> at <X>`",
            r"open `judge miss` ticket already names that job and Check, make none"], VERIFICATION)

    def test_the_runs_pr_adds_the_missed_state_to_the_judges_break_collection(self):
        self.assertContainsAll(self.miss_section(), [
            r"The run's PR adds a break for it to `test/break-collection/judges/<job>/`",
            r"base commit X and the Check as `expect`"], VERIFICATION)

    def test_a_miss_the_user_reports_is_recorded_the_same_way_with_no_re_run(self):
        self.assertContainsAll(self.miss_section(), [
            r"A miss the user reports \(`docs/when-it-asks-you\.md`\) is recorded the same way, from step 3, with no re-run",
            r"the job they name"], VERIFICATION)

    def test_handling_a_problem_points_at_the_rule(self):
        self.assertContainsAll(flat(self.require(SKILL)), [
            r"read each failed verdict for a Judge Miss first \(`playbooks/handle-verification\.md`, \"A Judge Miss\"\), "
            r"before the next judge starts"], SKILL)

    def test_the_docs_say_how_the_user_reports_a_miss(self):
        text = flat(self.require(DOC))
        self.assertContainsAll(text, [
            r"### When you tell it a judge missed something",
            r"naming which judge and what it missed",
            r"You are not asked anything back",
            r"puts that judge's job back on Opus for every run on this computer"], DOC)
