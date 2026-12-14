"""Task 58.2: one run per Shared Job (plan/plan-58/task-2.md, task-2-demos/01-behavior.spec.md, demos/01-shared-work.spec.md).

The skill and playbooks are Markdown an agent reads, so these Checks read that text, finding each rule by what it
says. The Claim itself is proven by builder-tests/test_claim.py (two processes at once, a set clock); two live runs
1 s apart need /cross-execute on a test project and are proven at the plan's Final Verification.

chose reading the text over a live run, because a live run needs two signed-in chats no Check can start."""
import os
import re

from test.helpers.base import Check, path

SKILL = "skills/cross-execute/SKILL.md"
MOVE = "skills/cross-verification/playbooks/move.md"
NEW_BRANCH = "skills/cross-execute/playbooks/new-branch.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
EVENTS = "skills/cross-execute/playbooks/pr-events.md"
OLD_PROBLEMS = "skills/cross-execute/playbooks/old-problems.md"
TOOL = "tools/claim"
WORKFLOW = "docs/workflow.md"
ASKS = "docs/when-it-asks-you.md"


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class SharedJobs(Check):
    PLAN = "58"
    GROUP = "task-2"

    def text(self, rel):
        return flat(self.require(rel))

    def has(self, rel, needles):
        self.assertContainsAll(self.text(rel), needles, rel)

    def test_the_tool_is_an_executable_script_with_the_four_verbs(self):
        self.require(TOOL)
        self.assertTrue(os.access(path(TOOL), os.X_OK), "%s is not executable" % TOOL)
        self.has(TOOL, [r"take", r"renew", r"release", r"show", r"rev-parse.{1,8}--git-common-dir", r"os\.mkdir\(",
                        r"cross.{1,6}claims", r"owner\.md", r"last written"])

    def test_skill_names_the_shared_jobs_and_the_wait_line(self):
        self.has(SKILL, [r"\*\*Shared Jobs\.\*\*", r"move-checks", r"old-problems",
                         r"tools/claim take <job> --plan <id>",
                         r"<job> owned by plan <x> \(since <time>\), waiting for it to be proven",
                         r"plan <x>'s <job> claim was stale; plan <y> took it over",
                         r"Never ask the user who owns a job",
                         r"tools/claim renew <job>", r"finishes a Queue Entry and at each wake-up"])

    def test_the_move_start_is_claimed_and_a_losing_run_builds_on_the_owners_pr(self):
        self.has(SKILL, [r"take the `move-checks` Claim first",
                         r"release the Claim as proven with the Move PR's link",
                         r"A run that loses it.{1,200}starts no Handler",
                         r"prs/move\.md` marked `owned by plan <x>`",
                         r"never asks the user who owns the Move"])

    def test_move_md_says_only_the_claim_holder_starts_the_move(self):
        self.has(MOVE, [r"Only the run that holds the `move-checks` Claim starts it",
                        r"lost the Claim waits and builds on the winner's Move PR",
                        r"took over a stale Claim first deletes", r"built on top of the move"])

    def test_the_move_pr_is_recorded_the_same_way_by_a_losing_run(self):
        self.has(NEW_BRANCH, [r"prs/move\.md`, which a run that waited for another plan's Move marks `owned by plan <x>`"])
        self.has(OPENING, [r"opens no Move PR", r"owned by plan <x>"])

    def test_pr_events_release_the_claim_and_leave_the_owners_move_pr_to_the_owner(self):
        self.has(EVENTS, [r"owned by plan <x>.{1,60}leaves the Move PR itself to plan <x>'s run",
                          r"tools/claim release move-checks --plan <id>",
                          r"asks nothing"])

    def test_old_problem_tickets_are_made_while_holding_the_old_problems_claim(self):
        self.has(OLD_PROBLEMS, [r"Take the `old-problems` Claim .{1,60} for steps 1 and 2 only",
                                r"release it as soon as the ticket exists or is found",
                                r"\(already open\)", r"still write the `news` record"])

    def test_old_bug_fixes_are_listed_once_per_cause(self):
        self.has(OLD_PROBLEMS, [r"\*\*One fix per cause\.\*\*", r"old-problems\.fixes\.md",
                                r"<cause> · plan <id> · <entry branch>",
                                r"Wait for that entry's fix commit", r"git cherry-pick -x",
                                r"its own `with` verification on its own branch", r"opens no PR of its own"])

    def test_the_docs_mention_the_one_run_per_job_rule(self):
        self.has(WORKFLOW, [r"owned by plan 6", r"you are never asked who owns it"])
        self.has(ASKS, [r"you are not asked which of them owns it"])
