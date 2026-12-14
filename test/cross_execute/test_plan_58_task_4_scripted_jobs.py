"""Task 58.4: scripted jobs on Sonnet (plan/plan-58/task-4.md, task-4-demos/01-behavior.spec.md, demos/03-sonnet-and-replay.spec.md).

The Run Settings table and the skills are Markdown an agent reads, so these Checks read that text, finding each rule
by what it says. The PR Review Catch Proof was not run (the user skipped it on 2026-12-13), so PR Review stays on
Opus and these Checks pin that.

chose reading the text over a live run, because a live run needs a signed-in chat that starts real agents."""
import re

from test.helpers.base import Check

CHEF = "agents/cross-execute-chef/AGENT.md"
SKILL = "skills/cross-execute/SKILL.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
JOB_PR = "skills/job-pr/SKILL.md"
PROOF = "plan/plan-58/catch-proof.md"


def flat(text):
    return re.sub(r"\s+", " ", text or "")


class ScriptedJobsOnSonnet(Check):
    PLAN = "58"
    GROUP = "task-4"

    def text(self, rel):
        return flat(self.require(rel))

    def has(self, rel, needles):
        self.assertContainsAll(self.text(rel), needles, rel)

    def row(self):
        found = [r for r in self.require(CHEF).splitlines() if r.startswith("| Model: scripted jobs")]
        self.assertEqual(len(found), 1, "%s needs exactly one `Model: scripted jobs` row" % CHEF)
        return flat(found[0])

    def test_the_run_settings_table_has_the_scripted_jobs_row(self):
        self.assertContainsAll(self.row(), [r"^\| Model: scripted jobs \| `sonnet`, effort `high` \|",
                                            r"Move's Verification Handler", r"git-only Queue Entries",
                                            r"spawn's `model`"], CHEF)

    def test_the_row_keeps_pr_review_on_opus_and_says_why(self):
        self.assertContainsAll(self.row(), [r"PR Review stays on Opus until its Catch Proof",
                                            r"plan/plan-58/catch-proof\.md",
                                            r"at least as often as Opus", r"That proof has not run"], CHEF)

    def test_the_move_handler_is_started_on_the_scripted_jobs_model(self):
        step = [l for l in self.require(SKILL).splitlines() if l.startswith("0.5. **Move old Checks first.**")]
        self.assertEqual(len(step), 1, "%s has no step 0.5" % SKILL)
        self.assertContainsAll(flat(step[0]), [r"Start that Handler on the `Model: scripted jobs` row of the Run Settings",
                                               r"spawn's `model` and effort"], SKILL)

    def test_git_only_entries_are_started_on_the_scripted_jobs_model(self):
        self.has(SKILL, [r"The git-only entries \(creating the plan branch and any other git action\) run on the "
                         r"`Model: scripted jobs` row instead, passed as the spawn's `model` and effort"])

    def test_no_other_entry_kind_is_moved_to_the_scripted_jobs_row(self):
        text = self.text(SKILL)
        self.assertEqual(len(re.findall(r"Model: scripted jobs", text)), 2,
                         "%s names the scripted-jobs row somewhere other than the Move and git-only entries" % SKILL)
        for kind in (r"Shipping the run", r"A guard", r"A Check repair", r"An old bug"):
            line = [l for l in self.require(SKILL).splitlines() if re.search(r"\*\*%s" % kind, l)]
            self.assertTrue(line, "%s lost its %s entry" % (SKILL, kind))
            self.assertNotIn("scripted jobs", line[0], "%s entry was put on the scripted-jobs row" % kind)

    def test_pr_review_is_not_on_the_scripted_jobs_row(self):
        for rel in (OPENING, JOB_PR):
            text = self.text(rel)
            self.assertNotIn("Model: scripted jobs", text, "%s puts PR Review on the scripted-jobs row" % rel)
            self.assertNotRegex(text, r"(?i)PR Review.{0,80}\bsonnet\b", "%s puts PR Review on Sonnet" % rel)
        self.has(OPENING, [r"PR Review stays on Opus behind its Catch Proof"])
        self.has(JOB_PR, [r"on Opus \(PR Review stays there behind its Catch Proof"])

    def test_the_catch_proof_file_says_it_did_not_run_and_has_an_empty_table(self):
        self.has(PROOF, [r"Not run", r"2026-12-13", r"about 60 paid review agents", r"PR Review stays on Opus",
                         r"every past `Broken:` line", r"cross-stack and Evonics_Gym",
                         r"3 times on Opus and 3 times on Sonnet", r"5 times each",
                         r"\| Caught Break \| Source \| Rule \| Opus catches \| Sonnet catches \| Verdict \|"])
        rows = [l for l in self.require(PROOF).splitlines() if l.startswith("|")]
        body = [l for l in rows[2:] if l.strip("| ")]
        self.assertEqual(body, [], "the Catch Proof table must stay empty while the proof has not run")
