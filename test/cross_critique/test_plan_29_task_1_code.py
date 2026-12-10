"""Task 29.1: Critiquing code (plan/plan-29/task-1.md, demos 01, 02, 05, 06 and task-1-demos/01).

The door SKILL.md, playbooks/code.md and playbooks/tickets.md, plus the row in rules/cross-doors.md."""
import os
import re
import subprocess
import tempfile

from test.helpers.base import section
from test.helpers.plan_29 import (ALWAYS, CODE, DESIGN_ASKS, SKILL, TICKETS, WHERE_IT_MAKES_SENSE,
                          SkillText, frontmatter)

DOORS = "rules/cross-doors.md"


class Door(SkillText):
    GROUP = "task-1"

    def test_nn10_locked_door_with_no_invitation(self):
        fields = frontmatter(self.require(SKILL))
        self.note("frontmatter: %r" % fields)
        self.assertEqual(fields.get("name"), "cross-critique")
        self.assertEqual(fields.get("disable-model-invocation"), "true")
        self.assertNotRegex(fields.get("description", ""), r"\bUse (when|for)\b")

    def test_nn10_row_in_the_doors_with_its_one_job(self):
        rules = self.require(DOORS)
        doors = section(rules, r"^The doors$") or ""
        row = [l for l in doors.splitlines() if l.startswith("| `/cross-critique`")]
        self.note("row: %r" % row)
        self.assertEqual(len(row), 1, "rules/cross-doors.md has no single /cross-critique row")
        self.assertRegex(row[0], r"broken, badly designed or could be better.*ticket for each")
        later = [l for l in rules.splitlines() if l.startswith("Later plans add rows")]
        self.note("later line: %r" % later)
        self.assertTrue(all("/cross-critique" not in l for l in later), "the 'Later plans' line still names it")

    def test_reads_the_professional_principle_at_its_start(self):
        body = self.require(SKILL).split("---", 2)[2]
        start = "\n".join(body.splitlines()[:15])
        self.assertIn("principle-work-like-a-professional", start)

    def test_six_steps_in_order(self):
        steps = re.findall(r"^### (\d)\. (\w+)", self.require(SKILL), re.M)
        self.note("steps: %r" % steps)
        self.assertEqual(steps, [("1", "What"), ("2", "Copy"), ("3", "Attack"), ("4", "Prove"), ("5", "Ticket"),
                                 ("6", "Tell")])

    def test_what_nothing_named_looks_at_changes_and_what_uses_them(self):
        body = self.sec(SKILL, r"^1\. What$")
        self.assertContainsAll(body, [r"nothing named.{0,40}changed since the last commit.{0,80}whatever uses it",
                                      r"nothing changed.{0,40}What should I critique: a folder, a finished plan, "
                                      r"or everything\?.{0,40}start nothing",
                                      r"first reply.{0,80}how many files use it.{0,80}throwaway copy.{0,80}"
                                      r"nothing in the project changes"], SKILL)

    def test_a_skill_opens_the_skill_playbook(self):
        body = self.sec(SKILL, r"^1\. What$")
        self.assertRegex(body, r"skill.{0,80}open `playbooks/skill\.md`")

    def test_copy_in_the_temp_folder_deleted_at_the_end(self):
        body = self.sec(SKILL, r"^2\. Copy$")
        self.assertContainsAll(body, [r"system's temp folder", r"never work in the user's folder",
                                      r"git clone", r"remote remove origin", r"every helper gets its own copy",
                                      r"never start a helper with `isolation: \"worktree\"`",
                                      r"never run `git worktree add` in the project",
                                      r"delete every copy at the end"], SKILL)

    def test_nn1_only_critique_and_the_exclude_line_change(self):
        rules = self.sec(SKILL, r"^Non-Negotiables$")
        self.assertContainsAll(rules, [r"never changes the project",
                                       r"only writes in the project are its own `critique/` folder and the "
                                       r"`critique/` line in `\.git/info/exclude`",
                                       r"no tracked file changes, `\.gitignore` included"], SKILL)

    def test_nn6_asks_before_a_test_team_and_never_for_one_round(self):
        body = self.sec(SKILL, r"^3\. Attack$")
        self.assertContainsAll(body, [r"one round of attackers \(`interrogate`\) never asks",
                                      r"too much for one round, ask before a test team \(`swarm`\)",
                                      r"how many testers, why, and roughly how long", r"\(yes/no\)",
                                      r"start no tester until the user answers",
                                      r"on a no, do one round on the same scope, say it covers less, and name "
                                      r"the parts that got only a light look"], SKILL)

    def test_asks_nothing_else_during_a_run(self):
        rules = self.sec(SKILL, r"^Non-Negotiables$")
        self.assertRegex(rules, r"(?i)asks only two things.{0,200}test team.{0,80}nothing else during a run")

    def test_never_a_contest(self):
        text = self.require(SKILL) + self.require(CODE) + self.require(TICKETS)
        lines = [l for l in text.splitlines() if "arena" in l]
        self.note("arena lines: %r" % lines)
        self.assertTrue(lines, "nothing says it never uses arena")
        self.assertTrue(all(re.search(r"\bnever\b", l, re.I) for l in lines), "arena named without 'never'")

    def test_organization_questions_go_to_cross_design_and_plain_bugs_do_not(self):
        rules = self.sec(SKILL, r"^Non-Negotiables$")
        prove = self.sec(SKILL, r"^4\. Prove$")
        self.assertContainsAll(rules, [r"Never a 🏗️ sub-issue without its \"it is a problem\"",
                                       r"Never ask it about a plain bug"], SKILL)
        self.assertContainsAll(prove, [re.escape("`%s`" % DESIGN_ASKS), r"\"Fine\" means no sub-issue and no hunch",
                                       r"one better way.{0,60}\"A better way\""], SKILL)

    def test_hunches_are_kept_never_dropped(self):
        rules = self.sec(SKILL, r"^Non-Negotiables$")
        self.assertRegex(rules, r"Missing a real problem is worse than a false alarm.{0,80}search harder.{0,120}"
                                r"hunch: one line on the parent ticket, never dropped and never a sub-issue")

    def test_nn8_never_says_fine_without_checking(self):
        rules = self.sec(SKILL, r"^Non-Negotiables$")
        self.assertRegex(rules, r"never says something is fine that it did not check.{0,80}\"couldn't check\"")

    def test_tell_ends_with_the_few_lines_and_the_link(self):
        body = self.sec(SKILL, r"^6\. Tell$")
        self.assertContainsAll(body, [r"each kind \(❌, 🏗️, 💡\)", r"worst one in one sentence",
                                      r"what it couldn't check", r"how many hunches",
                                      r"link to the parent ticket.{0,40}`critique/<nn>-<slug>/00-parent\.md`",
                                      r"private file in `critique/` and say it is not on GitHub"], SKILL)

    def test_progress_lines_while_it_works(self):
        body = self.sec(SKILL, r"^The steps$")
        self.assertRegex(body, r"progress lines.{0,40}what it read.{0,40}which attacks.{0,40}one line for each suspected problem as soon "
                               r"as its fate is known \(ticket, hunch, or "
                               r"`/cross-design` said fine")

    def test_points_to_files_that_exist(self):
        for rel in (CODE, TICKETS):
            self.require(rel)


class Code(SkillText):
    GROUP = "task-1"

    def test_the_12_kinds_split_into_always_and_where_it_makes_sense(self):
        text = self.require(CODE)
        rows = re.findall(r"^\| (?:\*\*)?([^|*]+?)(?:\*\*)? \|", section(text, r"^The 12 kinds of attack$"), re.M)
        self.note("rows: %r" % rows)
        always_at, where_at = rows.index("Always"), rows.index("Where it makes sense")
        self.assertEqual(rows[always_at + 1:where_at], ALWAYS)
        self.assertEqual(rows[where_at + 1:], WHERE_IT_MAKES_SENSE)

    def test_skipped_kinds_carry_a_reason_and_other_catches_the_rest(self):
        text = self.require(CODE)
        self.assertContainsAll(text, [r"first six on every part", r"write why when one is skipped",
                                      r"fits none of them goes under `Other`"], CODE)

    def test_interrogate_runs_inside_the_copy(self):
        steps = self.sec(CODE, r"^Steps$")
        self.assertContainsAll(steps, [r"Attack with `interrogate`.{0,40}from inside the copy",
                                       r"asks the user nothing", r"\"Dropped\" findings.{0,40}each one becomes a hunch"],
                               CODE)

    def test_helpers_on_purpose_at_the_attackers_and_test_team(self):
        steps = self.sec(CODE, r"^Steps$")
        line = [l for l in steps.splitlines() if "principle-use-helpers-on-purpose" in l]
        self.note("line: %r" % line)
        self.assertTrue(line and re.search(r"interrogate.{0,200}swarm", line[0]))
        self.require("skills/principle-use-helpers-on-purpose/SKILL.md")

    def test_second_fresh_agent_follows_the_written_steps(self):
        steps = self.sec(CODE, r"^Steps$")
        line = [l for l in steps.splitlines() if "principle-maker-never-has-the-last-word" in l]
        self.note("line: %r" % line)
        self.assertTrue(line, "the second-agent step does not name principle-maker-never-has-the-last-word")
        self.assertRegex(line[0], r"fresh agent that did not find it.{0,40}fresh copy.{0,40}follows only those steps")
        self.require("skills/principle-maker-never-has-the-last-word/SKILL.md")

    def test_never_breaks_is_a_hunch_and_sometimes_gets_more_runs(self):
        steps = self.sec(CODE, r"^Steps$")
        self.assertContainsAll(steps, [r"Never breaks: a hunch",
                                       r"only some of the time: run it more times, with different fresh agents",
                                       r"At least two did: proven.{0,60}\"broke in 2 of 5 runs\"",
                                       r"Fewer: a hunch"], CODE)

    def test_expert_comparison_on_the_few_biggest_choices(self):
        steps = self.sec(CODE, r"^Steps$")
        self.assertContainsAll(steps, [r"expert building something of the same size and purpose",
                                       r"only the few biggest choices", r"say which choices you looked up",
                                       r"tool maker's own guide or another trusted source",
                                       r"backed by a named source is a 💡 problem", r"without one is a hunch",
                                       r"Never open `/cross-research`"], CODE)

    def test_same_cause_shares_one_sub_issue(self):
        self.assertRegex(self.sec(CODE, r"^Steps$"), r"same cause share one sub-issue")

    def test_coverage_marks(self):
        body = self.sec(CODE, r"^Fill the Coverage Grid$")
        self.assertContainsAll(body, [r"✔ tried and held", r"❌ broke", r"💭 a hunch", r"\? couldn't check",
                                      r"— skipped", r"never reached stays blank.{0,40}unfinished"], CODE)


def exclude_snippet(text):
    blocks = re.findall(r"```sh\n(.*?)```", text, re.S)
    return [b for b in blocks if "info/exclude" in b]


def git(cwd, *args):
    return subprocess.run(["git"] + list(args), cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True, check=True).stdout


class Tickets(SkillText):
    GROUP = "task-1"

    def run_snippet(self, snippet, cwd):
        subprocess.run(["sh", "-c", snippet], cwd=cwd, check=True)

    def make_repo(self, root):
        repo = os.path.join(root, "app")
        os.makedirs(repo)
        git(repo, "init", "-q")
        with open(os.path.join(repo, ".gitignore"), "w") as handle:
            handle.write("node_modules/\n")
        with open(os.path.join(repo, "app.js"), "w") as handle:
            handle.write("1\n")
        git(repo, "add", ".")
        git(repo, "-c", "user.email=a@b", "-c", "user.name=a", "commit", "-qm", "init")
        return repo

    def test_nn1_the_exclude_step_keeps_critique_out_of_git_and_changes_no_tracked_file(self):
        snippets = exclude_snippet(self.require(TICKETS))
        self.note("snippets: %r" % snippets)
        self.assertEqual(len(snippets), 1, "tickets.md has no single sh block that writes .git/info/exclude")
        with tempfile.TemporaryDirectory() as root:
            repo = self.make_repo(root)
            tree = os.path.join(root, "tree")
            git(repo, "worktree", "add", "-q", tree)
            for cwd in (repo, tree, repo):
                self.run_snippet(snippets[0], cwd)
                os.makedirs(os.path.join(cwd, "critique", "01-app"), exist_ok=True)
                with open(os.path.join(cwd, "critique", "01-app", "00-parent.md"), "w") as handle:
                    handle.write("# Critique: app\n")
                status = git(cwd, "status", "--porcelain")
                self.note("%s status: %r" % (cwd, status))
                self.assertEqual(status, "", "critique/ shows in git status in %s" % cwd)
            exclude = git(repo, "rev-parse", "--git-path", "info/exclude").strip()
            with open(os.path.join(repo, exclude)) as handle:
                lines = handle.read().splitlines()
            self.note("exclude: %r" % lines)
            self.assertEqual(lines.count("critique/"), 1, "run three times, critique/ must be there once")
            self.assertEqual(git(repo, "diff", "HEAD", "--", ".gitignore"), "")

    def test_exclude_comes_before_anything_is_written(self):
        self.assertRegex(self.require(TICKETS), r"Before writing anything in `critique/`")

    def test_where_they_go(self):
        text = self.sec(TICKETS, r"^Where they go$")
        self.assertContainsAll(text, [r"titled `Critique: <what it looked at>`", r"sub-issue",
                                      r"one folder per run, `critique/<nn>-<slug>/`", r"`00-parent\.md`",
                                      r"`critique/01-recipe-app/01-minus-eggs\.md`"], TICKETS)
        self.assertRegex(self.require(TICKETS), r"Use no labels")

    def test_reads_earlier_parent_tickets_open_and_closed(self):
        steps = self.sec(TICKETS, r"^Steps$")
        self.assertRegex(steps, r"Read earlier parent tickets.{0,80}before the first ticket.{0,120}open and closed")

    def test_nn7_closed_problems_stay_closed(self):
        steps = self.sec(TICKETS, r"^Steps$")
        self.assertRegex(steps, r"Closed by the user: make nothing, unless it broke again after a fix or got "
                                r"clearly worse")

    def test_each_proven_problem_takes_the_tree_of_demo_06_in_order(self):
        steps = self.sec(TICKETS, r"^Steps$")
        self.assertInOrder(steps, [r"Not worth fixing:\*\* no sub-issue", r"Ticketed before",
                                   r"Same cause as a sub-issue in this run",
                                   r"security risk a stranger could really use, on a public project",
                                   r"Otherwise:\*\* make its sub-issue now"], TICKETS)
        self.assertRegex(steps, r"messy file that works and nobody changes is left out")

    def test_nn5_security_risk_stays_off_a_public_github(self):
        steps = self.sec(TICKETS, r"^Steps$")
        self.assertRegex(steps, r"private file in the run folder, `critique/<nn>-<slug>/private-<problem>\.md`.{0,80}Nothing about it goes "
                                r"on GitHub: no sub-issue, no comment, and no hint on the parent ticket")

    def test_parent_first_unfinished_then_worst_first_or_order_found(self):
        steps = self.sec(TICKETS, r"^Steps$")
        self.assertContainsAll(steps, [r"Make the parent ticket.{0,60}before any attack, marked unfinished",
                                       r"run finishes:\*\* order the sub-issues worst first, and take off the "
                                       r"unfinished mark",
                                       r"stops partway:\*\* leave the unfinished mark, and the sub-issues in the "
                                       r"order found"], TICKETS)

    def test_parent_ticket_sections_in_order(self):
        body = self.sec(TICKETS, r"^The parent ticket$")
        self.assertInOrder(body, [r"\*\*Unfinished\*\*", r"\*\*What I found:\*\*", r"Close the ones you don't want",
                                  r"\*\*What it tried\.\*\*", r"\*\*Hunches \(not proven, no ticket\):\*\*",
                                  r"\*\*Left out on purpose:\*\*"], TICKETS)
        self.assertContainsAll(body, [r"kinds of attack it got through and the ones it never reached",
                                      r"worst one in one sentence", r"\"0 problems worth a ticket\"",
                                      r"What stays open is what you want done"], TICKETS)

    def test_what_it_tried_is_a_grid_or_one_row_per_kind(self):
        body = self.sec(TICKETS, r"^The parent ticket$")
        self.assertContainsAll(body, [r"more than one part, a Coverage Grid: one row per part, one column per kind "
                                      r"of attack",
                                      r"one part, one row per kind of attack",
                                      r"why each \"couldn't check\" and each \"skipped\"",
                                      r"Never mark ✔ for what it did not try",
                                      r"light look"], TICKETS)

    def test_nothing_found_still_makes_the_parent(self):
        body = self.sec(TICKETS, r"^The parent ticket$")
        self.assertRegex(body, r"finds nothing still makes the parent ticket: 0 problems, what it tried, what it "
                               r"couldn't check, and its hunches")

    def test_sub_issue_sections_in_order(self):
        body = self.sec(TICKETS, r"^A sub-issue$")
        self.assertRegex(body, r"title starts with the kind's icon \(❌, 🏗️ or 💡\)")
        self.assertRegex(body, r"about a minute")
        self.assertInOrder(body, [r"\*\*Why it matters:\*\*",
                                  r"\*\*What's broken\*\*, \*\*What's badly designed\*\* or \*\*What could be better",
                                  r"\*\*Proof\*\*", r"\*\*Root cause:\*\*", r"\*\*The same mistake elsewhere:\*\*",
                                  r"\*\*Blast radius:\*\*", r"\*\*A better way \(a suggestion\):\*\*"], TICKETS)

    def test_blast_radius_comes_from_the_skill(self):
        body = self.sec(TICKETS, r"^A sub-issue$")
        self.assertRegex(body, r"Blast radius:\*\*.{0,60}with `blast-radius`, run in the throwaway copy")
        self.assertRegex(body, r"Skip its step 6, which starts an `arena`")

    def test_proof_by_kind(self):
        body = self.sec(TICKETS, r"^A sub-issue$")
        self.assertContainsAll(body, [r"❌: numbered steps, then \"What happened\" and \"What should have happened\"",
                                      r"second, fresh agent following these steps",
                                      r"🏗️: the exact places, and the real trouble they caused",
                                      r"/cross-design was asked",
                                      r"💡: what professionals do, the trusted source by name, and what the user "
                                      r"would gain",
                                      r"For 🏗️, it is `/cross-design`'s one better way"], TICKETS)
