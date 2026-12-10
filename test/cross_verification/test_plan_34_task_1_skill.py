"""Task 34.1: /cross-verification writes Checks you can trust (plan/plan-34/task-1.md,
task-1-demos/01-the-new-steps.spec.md, paths 1, 2 and 8 to 12 of demos/01-what-happens-before-a-check-is-trusted.html).

chose reading the instruction text an agent reads, plus running the sample layer as its own project, over
scripting a model run of /cross-verification and over snapshotting whole files, because a model run needs a
signed-in test home no Check can start, and a snapshot fails on every wording the plan leaves open while these
fail exactly when a rule the plan names is missing."""
import re
import unittest

from test.helpers.base import baseline, section
from test.helpers.plan_34 import (CATALOGUE, EXISTING, NEVER_WEAKEN, SCRATCH, SKILL, Plan34Check, item_named,
                          numbered_item)


# One sentence's worth of text: anything but a full stop that ends a sentence (a file name's dot is fine).
S = r"(?:(?!\.\s).)"


def step(text, heading):
    return section(text, heading, level=2)


class WhereAChecksTests(Plan34Check):
    """Step 5.2: one Check like a person per item, the details through a piece's outside, plain-words failures."""
    GROUP = "task-1"

    def step_5_2(self):
        five = self.part(step(self.text_of(SKILL), r"^5\. Update The Verification Layer$"), "step 5", SKILL)
        return self.part(numbered_item(five, 2), "step 5.2", SKILL)

    def test_one_check_per_item_uses_the_real_app_or_skill_as_a_person_would(self):
        self.expect(self.step_5_2(), [
            r"one Check[^.]{0,120}(per|for each|every) [^.]{0,40}item[^.]{0,160}real app or skill[^.]{0,60}as a person would"
            r"|one Check[^.]{0,160}real app or skill[^.]{0,60}as a person would[^.]{0,120}(per|for each|every) [^.]{0,40}item",
        ], "step 5.2")

    def test_detailed_cases_go_through_a_piece_the_plan_names_or_the_whole_thing(self):
        self.expect(self.step_5_2(), [
            r"detailed cases[^.]{0,120}(outside|through)[^.]{0,60}piece the plan names",
            r"whole (app|thing|skill)[^.]{0,40}(if|when) it names none|names none[^.]{0,80}whole (app|thing|skill)",
        ], "step 5.2")

    def test_never_inside_a_piece_unless_the_request_is_about_that_file(self):
        text = self.step_5_2()
        self.expect(text, [r"unless the request is about that (exact )?file"], "step 5.2")
        self.expect_not(text, [r"unless there is no other way"], "step 5.2")

    def test_a_failure_says_expected_and_found(self):
        self.expect(self.step_5_2(), [r"expected (…|\.\.\.)\s*,\s*found (…|\.\.\.)"], "step 5.2")

    def test_from_scratch_marks_each_items_person_check(self):
        three = self.part(section(self.text_of(SCRATCH), r"^3\. List Every Check$"), "step 3", SCRATCH)
        self.expect(three, [r"`person`", r"(each|every) item[^.]{0,120}`person`|`person`[^.]{0,120}(each|every|per) item"],
                    "from-scratch.md step 3")


class StrictWhenInDoubt(Plan34Check):
    """The new Non-negotiable and step 6.1's second run in reverse order (Non-negotiable 1, demo paths 10 and 11).

    Red-first rule, after V3's `fooled Check` (the rule inverted with every keyword kept still passed): chose reading
    the one sentence that names a crash, a skip, an error and could not run, and demanding its verdict there with no
    negation, over quoting the rule word for word and over a live red-first run, because the sentence ties each
    outcome to its verdict and still allows rewording, a word-for-word quote fails on every wording the plan leaves
    open, and a live run needs a signed-in test home no Check can start."""
    GROUP = "task-1"

    # The red-first rule's sentence: what it names, the verdict it must give, and the inversions it must not say.
    RULE_SUBJECT = [r"crash", r"skip", r"errored|error", r"could not run|cannot run"]
    RULE_VERDICT = [r"\b(is|are|counts? as)\s+`red for the wrong reason`", r"\b(is|are)\s+fixed before the judge"]
    RULE_INVERTED = [r"\bnot\s+`red for the wrong reason`", r"\b(not|never|no longer)\s+fixed before the judge",
                     r"\b(is|are|counts? as)\s+(a\s+)?`?pass(ed)?\b"]
    MISSING_TOOL_INVERTED = [r"missing tool" + S + r"{0,80}\b(not|never|no longer|does not|doesn't)\b" + S + r"{0,20}\bfail"]

    def bullet(self):
        nn = self.part(section(self.text_of(SKILL), r"^Non-Negotiables$", level=2), "Non-Negotiables", SKILL)
        return self.part(item_named(nn, "Strict when in doubt"), "the Strict when in doubt bullet", SKILL)

    def red_first_rule(self, bullet):
        return self.sentence_with(bullet, self.RULE_SUBJECT, "the red-first rule's sentence", SKILL)

    def test_strict_when_in_doubt_is_a_non_negotiable(self):
        bullet = self.bullet()
        self.expect(bullet, [
            r"crash", r"skip", r"errored|error", r"could not run|cannot run",
            r"`red for the wrong reason`", r"red-first run",
            r"fixed before the judge",
            r"never skips itself",
            r"missing tool[^.]{0,80}fail[^.]{0,40}with what is missing",
        ], "the Strict when in doubt Non-negotiable")
        rule = self.red_first_rule(bullet)
        self.expect(rule, self.RULE_VERDICT + [r"red-first run"],
                    "the red-first rule's sentence (a crash, a skip, an error or could not run)")
        self.expect_not(rule, self.RULE_INVERTED, "the red-first rule's sentence")
        self.expect_not(bullet, self.MISSING_TOOL_INVERTED, "the Strict when in doubt Non-negotiable, on a missing tool")

    def test_sample_layer_crash_skip_and_missing_tool_are_red_for_the_wrong_reason(self):
        """Non-negotiable 1, Task 34.1 half: the sample layer really gives a crash, a skip and a missing tool when run
        with its own runner (Evidence: sample-run.txt), and the skill's red-first rule calls each of those three
        `red for the wrong reason`, the missing tool with what is missing. The live run is practice run 1."""
        outcomes = self.run_sample()
        self.note("runner outcomes the red-first rule must classify: %r" % outcomes)
        bullet = self.bullet()
        self.expect(bullet, [
            r"crash[^.]{0,200}`red for the wrong reason`|`red for the wrong reason`[^.]{0,200}crash",
            r"skip[^.]{0,200}`red for the wrong reason`|`red for the wrong reason`[^.]{0,200}skip",
            r"missing tool[^.]{0,120}what is missing",
        ], "the red-first rule, for the sample's crash, skip and missing tool")
        rule = self.red_first_rule(bullet)
        self.expect(rule, self.RULE_VERDICT, "the red-first rule's sentence, for the sample's crash and skip")
        self.expect_not(rule, self.RULE_INVERTED, "the red-first rule's sentence, for the sample's crash and skip")
        self.expect_not(bullet, self.MISSING_TOOL_INVERTED, "the red-first rule, for the sample's missing tool")

    # The user's decision of 2026-12-09 (plan-34.md Road map evolution): a run-scoped guard of a finished plan is
    # excused, and every other skip is still red for the wrong reason.
    EXCUSED_RULE = [
        r"`run-scoped guard: plan <id>",
        r"plan-<id>\.md",
        r"`done`" + S + r"{0,40}\bdeleted\b|\bdeleted\b" + S + r"{0,40}`done`",
        r"`excused`",
        r"\b(is|are) not (called |counted )?(`)?red\b|\bnever (called |counted )?(`)?red\b|does not call it red"
        r"|\bnot `red for the wrong reason`",
        r"(every|any) other skip" + S + r"{0,120}(still|is|stays)" + S + r"{0,80}(`red for the wrong reason`|red)",
    ]

    def test_a_run_scoped_guard_of_a_finished_plan_is_excused_and_every_other_skip_is_not(self):
        """(a) a skip whose reason starts `run-scoped guard: plan <id>`, with plan/plan-<id>.md `done` or deleted, is
        `excused`, not red for the wrong reason; (b) every other skip is still red for the wrong reason, and a Check
        still never skips itself otherwise."""
        bullet = self.bullet()
        self.expect(bullet, self.EXCUSED_RULE, "the Strict when in doubt Non-negotiable, on run-scoped guards")
        self.expect(bullet, [r"never skips itself", r"skip" + S + r"{0,200}`red for the wrong reason`"],
                    "the Strict when in doubt Non-negotiable, for every other skip")

    def test_sample_layer_guard_of_a_finished_plan_is_excused_and_other_skips_are_red(self):
        """On the run-scoped guard sample (Evidence: finished-sample-run.txt): the guards of done plan 1 and deleted
        plan 3 skip with run_scoped's exact reason and are excused by the rule; the self-skip of approved plan 2 and the
        plain `not written yet` skip are not, so the rule must tie the excuse to the plan's file being `done` or
        deleted and keep every other skip red."""
        outcomes = self.run_finished_sample()
        self.note("runner outcomes the red-first rule must classify: %r" % outcomes)
        self.expect(self.bullet(), [
            r"`run-scoped guard: plan <id>" + S + r"{0,300}plan-<id>\.md" + S + r"{0,80}(`done`" + S
            + r"{0,40}\bdeleted\b|\bdeleted\b" + S + r"{0,40}`done`)",
            r"`excused`",
            r"(every|any) other skip",
        ], "the red-first rule, for the sample's guards of a done, a deleted and a running plan and its plain skip")

    def test_step_6_1_runs_the_layer_again_in_reverse_order_and_repairs_flaky_checks(self):
        six = self.part(step(self.text_of(SKILL), r"^6\. Prove Red And Judge$"), "step 6", SKILL)
        self.expect(self.part(numbered_item(six, 1), "step 6.1", SKILL), [
            r"second time[^.]{0,40}reverse order|reverse order[^.]{0,40}second time",
            r"(where|when) the runner (has an option|allows)",
            r"(otherwise|else)[^.]{0,60}each Check on its own",
            r"flaky Check",
            r"repair",
        ], "step 6.1")

    def test_guard_checks_are_still_broken_once_when_written(self):
        """Guard: step 5.4's guard-Check break stays word for word (task-1-demos spec: a guard Check is still broken
        once on purpose, as today).
        Changed for plan 39 (plan/plan-39.md Permissions; task-1.md Final Verification 7): step 5.4 may end with plan
        39's one added line asking for `Catches:` and `Misses:`; the text before it is held word for word."""
        five = self.part(step(self.text_of(SKILL), r"^5\. Update The Verification Layer$"), "step 5", SKILL)
        old = numbered_item(step(baseline("34", SKILL), r"^5\. Update The Verification Layer$"), 4)
        now = numbered_item(five, 4)
        self.note("before the build:\n%s\nnow:\n%s" % (old, now))
        head, _, added = (now or "").partition("\n")
        if added and "\n" not in added.strip() and "`Catches:" in added and "`Misses:" in added:
            now = head
        self.assertEqual(now, old, "expected step 5.4 word for word as before the build, found %r" % now)


class WhenItIsTricky(Plan34Check):
    """Step 3's new paragraph (demo path 2)."""
    GROUP = "task-1"

    def paragraph(self):
        three = self.part(step(self.text_of(SKILL), r"^3\. Run A Playbook$"), "step 3", SKILL)
        hit = re.search(r"^.*When it is tricky.*(\n(?!\s*\n).*)*", three or "", re.M | re.I)
        found = hit.group(0) if hit else None
        if found and found.lstrip().startswith("#"):
            found = section(three, r"When it is tricky")
        return self.part(found, "the When it is tricky paragraph", SKILL)

    def test_the_three_cases_and_only_them(self):
        self.expect(self.paragraph(), [
            r"first Checks",
            r"no clear way to test",
            r"fooled[^.]{0,20}(or|and) rejected|rejected[^.]{0,20}(or|and) fooled",
            r"only (in|then|when|these|those|in these|in those)\b|(otherwise|in any other case|any other)[^.]{0,80}"
            r"(no ways|compares? nothing|nothing is compared|no line)",
        ], "When it is tricky")

    def test_compares_3_ways_picks_the_best_catcher_then_the_simplest_and_asks_nobody(self):
        self.expect(self.paragraph(), [
            r"at least 3 ways|at least three ways",
            r"most likely to catch a real break",
            r"then the simplest",
            r"ask(s)? nobody|nobody is asked|never ask",
            r"`principle-exhaust-the-design-space`",
        ], "When it is tricky")

    def test_leaves_one_line_in_the_history_why_or_a_comment_at_the_top(self):
        self.expect(self.paragraph(), [
            r"chose X over Y and Z because",
            r"history[^.]{0,40}`?Why`?[^.]{0,60}one-set",
            r"comment at the top of the Check[^.]{0,80}filed by plan",
        ], "When it is tricky")


class NeedsHuman(Plan34Check):
    """🟡 items become needs-human Checks (demo path 12)."""
    GROUP = "task-1"

    def test_from_scratch_adds_a_needs_human_check_for_every_yellow_item(self):
        three = self.part(section(self.text_of(SCRATCH), r"^3\. List Every Check$"), "step 3", SCRATCH)
        self.expect(three, [
            r"🟡[^.]{0,120}`needs-human`|`needs-human`[^.]{0,120}🟡",
            r"drives? the real surface",
            r"(picture|screenshot)[^.]{0,80}(next to|beside)[^.]{0,30}demo",
            r"Evidence",
        ], "from-scratch.md step 3")

    def test_step_7_returns_the_needs_human_checks_with_picture_and_demo(self):
        seven = self.part(step(self.text_of(SKILL), r"^7\. Return$"), "step 7", SKILL)
        self.expect(seven, [r"`needs-human` Checks?[^\n]{0,120}picture[^\n]{0,60}demo"], "step 7")


class TheJudgesThreeQuestions(Plan34Check):
    """Step 6.3 and 6.4: the judge asks three questions of every changed existing Check (demo paths 6 and 7)."""
    GROUP = "task-1"

    def six(self):
        return self.part(step(self.text_of(SKILL), r"^6\. Prove Red And Judge$"), "step 6", SKILL)

    def test_step_6_3_asks_three_questions_of_every_changed_existing_check(self):
        self.expect(self.part(numbered_item(self.six(), 3), "step 6.3", SKILL), [
            r"(each|every) changed (existing )?Check",
            r"(did the plan ask for it|asked for by the plan|plan asked for it)",
            r"repair that still demands the same thing",
            r"check(s)? less",
            r"still fails? on every break the old version failed on",
            r"old and the new version[^.]{0,80}same broken throwaway cop",
            r"`principle-maker-never-has-the-last-word`",
        ], "step 6.3")

    def test_step_6_4_has_a_rejected_change_undone_and_redone_by_a_fresh_handler(self):
        self.expect(self.part(numbered_item(self.six(), 4), "step 6.4", SKILL), [
            r"rejected",
            r"undo(ne)?|revert",
            r"(fresh|new) Verification Handler|`cross-verification-chef`",
            r"judged again|new judge",
        ], "step 6.4")


class RepairRule(Plan34Check):
    """The principle, from-existing.md and the skill catalogue allow a repair that still demands the same thing, once
    a second fresh agent has said yes, and none still says a Check may change only when the plan changed the behavior."""
    GROUP = "task-1"

    ONLY_THE_PLAN = (r"one legitimate reason to change a Check is that the plan changes the behavior"
                     r"|may change only when the plan changes the behavior"
                     r"|Only a change in the asserted behavior, cited from the plan, justifies it"
                     r"|may only change when the plan changes the behavior")

    def lines_of(self, rel, pattern):
        lines = [l for l in self.text_of(rel).splitlines() if re.search(pattern, l)]
        self.note("%s lines matching %r:\n%s" % (rel, pattern, "\n".join(lines)))
        if not lines:
            self.fail("expected a line matching %r in %s, found none" % (pattern, rel))
        return lines

    def no_plan_only_sentence(self, rel, lines):
        bad = [s for l in lines for s in re.split(r"(?<=[.!?])\s+", l)
               if re.search(self.ONLY_THE_PLAN, s) and not re.search(r"repair[^.]{0,80}(still )?demands the same thing", s)]
        self.note("%s sentences that still allow only a plan change: %r" % (rel, bad))
        self.assertEqual(bad, [], "expected no sentence in %s to allow a change only when the plan changed the "
                                  "behavior, found %r" % (rel, bad))

    def test_the_principle_allows_a_reviewed_repair(self):
        text = self.text_of(NEVER_WEAKEN)
        description = self.lines_of(NEVER_WEAKEN, r"^description:")
        self.expect(description[0], [r"repair that still demands the same thing", r"second fresh agent"],
                    "the principle's description (L3)")
        self.expect(text, [re.escape("or it is a repair that still demands the same thing. Either way, a second fresh "
                                     "agent reviews the change before anyone relies on it "
                                     "(`principle-maker-never-has-the-last-word`).")],
                    "the principle's body (L11)", flags=0)
        self.no_plan_only_sentence(NEVER_WEAKEN, text.splitlines())

    def test_from_existing_allows_a_reviewed_repair(self):
        four = self.part(section(self.text_of(EXISTING), r"^4\. Match Against The Existing Layer$"), "step 4", EXISTING)
        item = self.part(numbered_item(four, 5), "step 4.5", EXISTING)
        self.expect(item, [r"repair[^.]{0,80}(still )?demands the same thing", r"(second )?fresh agent"],
                    "from-existing.md step 4.5")
        self.no_plan_only_sentence(EXISTING, item.splitlines())

    def test_the_skill_catalogue_allows_a_reviewed_repair(self):
        row = self.lines_of(CATALOGUE, r"^\| `principle-never-weaken-a-check` \|")
        self.expect(row[0], [r"repair[^|]{0,80}(still )?demands the same thing", r"(second )?fresh agent"],
                    "the catalogue's principle-never-weaken-a-check row")
        self.no_plan_only_sentence(CATALOGUE, row)


class StepsKeepTheirNumbers(Plan34Check):
    """Spec Rules: the steps keep their numbers, and no new step is added; every changed step names its principle."""
    GROUP = "task-1"

    def test_steps_keep_their_numbers(self):
        """The `## N.` steps stay as they are and no step gains a sub-step, except step 7, whose list of parts may
        gain parts at its end (task-1.md How: step 7 gains one part)."""
        def shape(text):
            heads = re.findall(r"^## (\d+\. .+)$", text, re.M)
            return [(h, re.findall(r"^(\d+)\. ", step(text, "^" + re.escape(h) + "$") or "", re.M)) for h in heads]
        old, new = shape(baseline("34", SKILL)), shape(self.text_of(SKILL))
        self.note("before: %r\nnow:    %r" % (old, new))
        self.assertEqual([h for h, _ in new], [h for h, _ in old], "expected the steps %r, found %r"
                         % ([h for h, _ in old], [h for h, _ in new]))
        for (head, was), (_, now) in zip(old, new):
            ok = now[:len(was)] == was and (len(now) == len(was) or head == "7. Return")
            self.assertTrue(ok, "expected step %r to keep its sub-steps %r%s, found %r"
                            % (head, was, " (parts may only be added at the end)" if head == "7. Return" else "", now))

    def test_principles_list_names_each_principle_at_the_steps_this_task_changes(self):
        end = self.part(section(self.text_of(SKILL), r"^Principles$", level=2), "Principles", SKILL)
        entry = lambda name: next((l for l in end.splitlines() if l.startswith("* **`%s`**" % name)), "")
        for name, steps in (("principle-exhaust-the-design-space", r"\b3\b"),
                            ("principle-maker-never-has-the-last-word", r"\b6(\.3)?\b"),
                            ("principle-shaping-or-settled-work", r"\b5(\.2)?\b")):
            line = entry(name)
            where = re.split(r"\.\s", line.split("**:", 1)[-1], 1)[0] if line else ""
            self.note("%s: %r (steps part %r)" % (name, line, where))
            self.assertRegex(where, r"^\s*steps? .*%s" % steps,
                             "expected the Principles list to name %s at step %s, found %r" % (name, steps, line))


if __name__ == "__main__":
    unittest.main()
