"""Task 29.2: Critiquing a skill (plan/plan-29/task-2.md, demo 04 and task-2-demos/01)."""
from test.helpers.plan_29 import SKILL, SKILL_PLAYBOOK, SkillText


class SkillPlaybook(SkillText):
    GROUP = "task-2"

    def test_skill_md_opens_it_for_a_skill(self):
        self.require(SKILL_PLAYBOOK)
        self.assertRegex(self.sec(SKILL, r"^1\. What$"), r"skill.{0,80}open `playbooks/skill\.md`")

    def test_run_for_real_never_judged_by_reading(self):
        self.assertRegex(self.require(SKILL_PLAYBOOK), r"only by really running it\. Never judge it only by reading it")

    def test_its_own_promises_are_the_measure(self):
        text = self.require(SKILL_PLAYBOOK)
        self.assertContainsAll(text, [r"own promises are the measure of what it should have done",
                                      r"professionals do is used only for 💡 problems"], SKILL_PLAYBOOK)

    def test_first_reply_says_how_it_attacks(self):
        steps = self.sec(SKILL_PLAYBOOK, r"^Steps$")
        self.assertRegex(steps, r"(?i)first reply.{0,80}difficult requests.{0,60}fresh agent acting as the user.{0,40}"
                                r"throwaway copy.{0,40}nothing in the project changes")

    def test_each_request_tests_and_names_one_promise(self):
        steps = self.sec(SKILL_PLAYBOOK, r"^Steps$")
        self.assertContainsAll(steps, [r"each promise its own text makes, quoted",
                                       r"One for each promise that matters",
                                       r"Each request names the promise it tests"], SKILL_PLAYBOOK)

    def test_nn1_a_fresh_agent_plays_the_user_in_a_copy(self):
        steps = self.sec(SKILL_PLAYBOOK, r"^Steps$")
        self.assertContainsAll(steps, [r"fresh agent plays the user, in its own throwaway copy",
                                       r"writes down how it answered",
                                       r"Everything the skill does stays in that copy"], SKILL_PLAYBOOK)

    def test_run_shows_request_promise_and_result(self):
        self.assertRegex(self.sec(SKILL_PLAYBOOK, r"^Steps$"),
                         r"show each request, the promise it tests and its result as a progress line: broke \(twice\), "
                         r"broke \(2 of 5\), held, or hunch")

    def test_nn2_a_second_agent_repeats_each_break(self):
        steps = self.sec(SKILL_PLAYBOOK, r"^Steps$")
        self.assertContainsAll(steps, [r"principle-maker-never-has-the-last-word",
                                       r"second fresh agent runs the same request",
                                       r"Never breaks: a hunch",
                                       r"only some of the time: run it more times.{0,40}At least two different agents hit "
                                       r"it: proven.{0,40}\"broke in 2 of 5 runs\"",
                                       r"Fewer: a hunch"], SKILL_PLAYBOOK)

    def test_requests_count_toward_the_test_team_question(self):
        self.assertRegex(self.sec(SKILL_PLAYBOOK, r"^Steps$"),
                         r"principle-use-helpers-on-purpose.{0,160}count toward the test-team question")

    def test_organization_problems_go_to_cross_design(self):
        self.assertRegex(self.sec(SKILL_PLAYBOOK, r"^Steps$"),
                         r"Organization problems inside the skill.{0,80}go to `/cross-design` first")

    def test_missing_connectors_are_couldnt_check(self):
        self.assertRegex(self.sec(SKILL_PLAYBOOK, r"^Steps$"),
                         r"connectors or accounts the copy doesn't have.{0,20}\"couldn't check\".{0,60}Never as fine")

    def test_broken_ticket_shows_what_it_did_beside_what_it_should_have_done(self):
        self.assertRegex(self.sec(SKILL_PLAYBOOK, r"^Steps$"),
                         r"Proof holds the steps \(the request, and how the pretend user answered\), then what the "
                         r"skill did beside what it should have done, taken from the two runs")
