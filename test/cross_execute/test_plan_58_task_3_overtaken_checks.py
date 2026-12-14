"""Task 58.3: Overtaken Checks get one question (plan/plan-58/task-3.md, task-3-demos/01-behavior.spec.md, demos/02-overtaken-checks.spec.md).

The skills are Markdown an agent reads, so these Checks read that text, finding each rule by what it says. A run with
3 Overtaken Checks and 1 real old bug, and a re-anchored Check turning red on a planted break, need /cross-execute on a
test project and are proven at the plan's Final Verification.

chose reading the text over a live run, because a live run needs a finished plan, a signed-in chat and a user's answer."""
import re

from test.helpers.base import Check

OLD_PROBLEMS = "skills/cross-execute/playbooks/old-problems.md"
SKILL = "skills/cross-execute/SKILL.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
VERIFICATION = "skills/cross-verification/SKILL.md"
ONE_SET = "skills/cross-verification/playbooks/one-set.md"
TICKET = "skills/cross-execute/templates/old-problem-ticket.md"
ASKS = "docs/when-it-asks-you.md"


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class OvertakenChecks(Check):
    PLAN = "58"
    GROUP = "task-3"

    def text(self, rel):
        return flat(self.require(rel))

    def has(self, rel, needles):
        self.assertContainsAll(self.text(rel), needles, rel)

    def test_a_fourth_kind_is_proven_by_the_judge_and_never_assumed(self):
        self.has(OLD_PROBLEMS, [r"`overtaken Check`", r"passes on the parent of the commit and fails on the commit",
                                r"inside a finished \(`done`\) plan's approved scope",
                                r"Without that proof the Check is an old bug, a bad Check or can't run"])
        self.has(JUDGE, [r"`overtaken Check`: the Check demanded something a finished plan's approved change replaced",
                         r"Overtaken only with proof, never assumed",
                         r"passes on the parent and fails on `<c>`",
                         r"that plan's status is `done`", r"A real old bug with no such commit"])

    def test_the_verdict_names_the_check_the_plan_and_the_commit(self):
        self.has(JUDGE, [r"kind: <old bug \| bad Check \| can't run \| overtaken Check>",
                         r"kind: overtaken Check · plan <id> · commit <short id> · proof:"])

    def test_a_check_with_a_by_answer_row_is_never_offered_again(self):
        self.has(JUDGE, [r"Read the Coverage Map history first", r"`by answer <record>` row",
                         r"it is not offered again"])
        self.has(OLD_PROBLEMS, [r"Never twice", r"`by answer <record>` row is not asked about again"])
        self.has(ASKS, [r"never asked about again"])

    def test_the_no_deletion_rule_names_its_one_exception(self):
        self.has(OLD_PROBLEMS, [r"No Check is deleted, skipped, marked as expected to fail, loosened or left out",
                                r"The one exception is the user's answer to the question of \"An overtaken Check\"",
                                r"may re-anchor or remove that Check, and nothing else may"])

    def test_one_non_blocking_record_per_run_lists_every_overtaken_check(self):
        self.has(SKILL, [r"one non-blocking `needs-human` record of kind `overtaken Checks` for the whole run",
                         r"every Overtaken Check the run found, each with its plan, its commit and three answers: "
                         r"re-anchor, remove, keep red",
                         r"Never make one record per Check",
                         r"goes into no `waits-for` and marks no entry `needs-human`, so the plan does not wait",
                         r"Each Check stays Not checked until answered",
                         r"with no answer nothing is re-anchored or removed",
                         r"### Q<k> · overtaken Checks"])
        self.has(OLD_PROBLEMS, [r"One question per run", r"Put it in no `waits-for`",
                                r"No answer, no change", r"a later run asks again"])

    def test_the_old_bug_keeps_its_ticket_path_and_an_overtaken_check_gets_no_ticket(self):
        self.has(OLD_PROBLEMS, [r"A failing old Check without that proof keeps one of the three other kinds"])
        self.has(TICKET, [r"An overtaken Check gets no ticket"])

    def test_the_answer_is_carried_out_by_a_verification_handler(self):
        self.has(SKILL, [r"An answer to an `overtaken Checks` record: for each Check, start a fresh Verification Handler "
                         r"\(`cross-verification-chef`\)",
                         r"The record stands in for a What Changes From Before line",
                         r"deletes the Check on `remove`", r"to demand today's approved state on `re-anchor`",
                         r"only records the answer on `keep red`",
                         r"history row that reads `by answer <record>`",
                         r"Never carry out an answer the record does not hold"])

    def test_remove_and_keep_red_write_a_history_row_naming_the_answer(self):
        self.has(VERIFICATION, [r"answer to an Overtaken Check question \(`remove`\) stands in for the What Changes "
                                r"From Before line", r"`removed` row's `Why` begins `by answer <record>`",
                                r"names the plan and the commit that overtook the Check",
                                r"A `keep red` answer changes no Check", r"`by answer <record>: kept red`",
                                r"is not a Missed Impact"])
        self.has(ONE_SET, [r"`remove` to an Overtaken Check question stands in for that line",
                           r"`by answer <record>`"])

    def test_re_anchor_needs_check_review_ok_and_a_planted_break_turning_it_red(self):
        self.has(ONE_SET, [r"`re-anchor` to an Overtaken Check question stands in for that line",
                           r"demand today's approved state, at least as strictly as it demanded the old one",
                           r"Check Review must say ok", r"a planted break of today's state must turn it red",
                           r"`changed` row's `Why` begins `by answer <record>`"])
        self.has(JUDGE, [r"A re-anchored Check", r"names the user's answer `re-anchor`",
                         r"at least as strict about today's approved state",
                         r"plant a break of today's state .{1,60}broken README link",
                         r"the Check must turn red there and pass on the copy without it",
                         r"If it stays green, reply `rejected`"])

    def test_the_docs_describe_the_one_question_and_its_three_answers(self):
        self.has(ASKS, [r"One question about tests a finished plan made wrong", r"You are asked once per run",
                        r"The plan does not wait", r"Re-anchor it", r"Remove it", r"Keep it red",
                        r"With no answer, nothing is changed or removed"])
