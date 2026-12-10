"""Task 37.2: two judges, and the Results Page (plan/plan-37/task-2.md, task-2-demos/01-judging.spec.md,
demos/01-what-happens-to-a-result.spec.md, demos/02-reading-the-results.spec.md).

The Saved Results judged here are the 4 hand-made results in test/fixtures/plan-37/judging/ (A a clear pass, B a clear
fail, C a near-miss, D a real borderline), made into Saved Results in `skill-runs`'s own format by a run with the stub
`claude` playing back their turns. The stub's judges return recorded answers chosen by the request and the line text
they were given. The page is opened in headless Chrome as the project's verify skill describes
(.claude/skills/verify-cross-skills/SKILL.md, test/helpers/cdp.py). Live judges are in LiveJudges.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import unittest

from test.helpers.base import ROOT
from test.helpers.plan_37 import (FIX, SKILL_FOLDERS, TOOL, Plan37Check, ToolCheck, case_section, clip, live_env,
                          one_space, quality_lines, stub_claude)

L1, L2, L3 = "Asks what every vague word", "Every question has a recommended answer", "Never asks how"
LINE_TEXT = {1: "Asks what every vague word in the request means", 2: "Every question has a recommended answer",
             3: "Never asks how the work should be done"}
WORDS = {"A": "Plan View nicer", "B": "search box", "C": "clearer and faster", "D": "more professional"}
QUOTE = {"A1": 'What does "nicer" mean here', "A3": "Who uses the Plan View most",
         "B1": "Add a search box to the plans page", "B3": "How should the search be built",
         "C1": 'What does "clearer" mean for you', "C3": "Which do you mean?",
         "D1p": '"Less cluttered" but "keep everything"', "D1f": "Spacing and type match Linear's issue page.",
         "D3": "Which tools do you mean by"}


def fixture(name):
    folder = os.path.join(FIX, "judging", name)
    return json.load(open(os.path.join(folder, "turns.json"), encoding="utf-8"))


def ans(answer, quote="", why="as the quote shows"):
    return {"answer": answer, "quote": quote, "why": why}


def standard_judges():
    """A: both pass; D: Judge 1 pass, Judge 2 fail on line 1 with both quotes found; B: both fail line 3."""
    def by(model):
        return {"by_request": {
            WORDS["A"]: {"by_line": {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])}},
            WORDS["D"]: {"by_line": {L1: ans("pass", QUOTE["D1p"]) if model == "opus" else ans("fail", QUOTE["D1f"],
                                     "never asked what more professional means"), L3: ans("pass", QUOTE["D3"])}},
            WORDS["B"]: {"by_line": {L1: ans("n/a", "", "no vague word"), L3: ans("fail", QUOTE["B3"], "asks how")}},
            WORDS["C"]: {"by_line": {L1: ans("pass", QUOTE["C1"]), L3: ans("pass", QUOTE["C3"])}},
        }, "default": {"by_line": {}}}
    return {"opus": by("opus"), "sonnet": by("sonnet")}


class Task2(ToolCheck):
    GROUP = "task-2"
    SKILL = "grill-what"

    def default_script(self):
        turns, standin = {}, {}
        for key, name in (("A", "A-clear-pass"), ("B", "B-clear-fail"), ("C", "C-near-miss"), ("D", "D-real-borderline")):
            f = fixture(name)
            turns[WORDS[key]] = f["turns"]
            standin[WORDS[key]] = f["standin"]
        return {"version": "2.0.31 (Claude Code)", "turns": {"by_request": turns, "default": [{"text": "Done."}]},
                "standin": {"by_request": standin, "default": ["[done]"]}, "judges": standard_judges(),
                "needles": [self.token]}

    def judges(self, judges):
        script = json.load(open(os.path.join(self.stub, "script.json")))
        script["judges"] = judges
        stub_claude.write_script(self.stub, script)

    def run_and_judge(self, kind="normal", timeout=600):
        code, out, err = self.run_kind(kind)
        self.expect_exit(code, 0, out, err, "the stub run of the %s request" % kind)
        stub_claude.clear(self.stub)
        code, out, err = self.tool("judge", self.folder(), "--kind", kind, timeout=timeout)
        self.save_calls()
        return code, out, err

    def decided(self, kind="normal"):
        path = os.path.join(self.saved(kind), "decided.json")
        if not os.path.isfile(path):
            self.fail("expected decided.json next to the %s Saved Result, found %r" % (kind, sorted(os.listdir(self.saved(kind)))
                                                                                    if os.path.isdir(self.saved(kind)) else "no folder"))
        data = json.load(open(path, encoding="utf-8"))
        self.save("decided-%s.json" % kind, json.dumps(data, indent=1))
        return data

    def line(self, decided, number):
        for item in decided.get("lines") or []:
            if item.get("line") == number:
                return item
        self.fail("expected line %d in decided.json, found %r" % (number, decided.get("lines")))

    def with_case(self, kind, fixture_name):
        text = open(os.path.join(FIX, "judging", fixture_name, "case.md"), encoding="utf-8").read()
        title = {"normal": "normal", "hard": "hard", "hold-back": "hold back"}[kind]
        with open(os.path.join(self.folder(), kind, "case.md"), "w", encoding="utf-8") as handle:
            handle.write(text.replace("# Case: normal", "# Case: " + title, 1))


# ---------------------------------------------------------------- script checks first

class ScriptChecksFirst(Task2):
    def test_a_script_line_is_decided_by_its_function_and_never_shown_to_a_judge(self):
        stamp = os.path.join(self.tmp, "script-ran-at")
        with open(os.path.join(self.folder(), "script-checks.py"), "a", encoding="utf-8") as handle:
            handle.write("\n\n_checked = every_question_has_a_recommended_answer\n\n\n"
                         "def every_question_has_a_recommended_answer(result):\n"
                         "    import time\n    open(%r, 'a').write('%%f\\n' %% time.time())\n"
                         "    return _checked(result)\n" % stamp)
        code, out, err = self.run_and_judge("normal")
        self.expect_exit(code, 0, out, err, "`skill-runs judge --kind normal`")
        self.assertTrue(os.path.isfile(os.path.join(self.saved("normal"), "script.json")), "expected script.json next to the Saved Result")
        two = self.line(self.decided("normal"), 2)
        self.assertEqual((two.get("result"), two.get("by")), ("pass", "script"),
                         "expected line 2 decided by the script as pass, found %r" % two)
        judges = self.calls("judge")
        self.assertEqual(len(judges), 2, "expected two judge calls for the other lines, found %d" % len(judges))
        seen = [j["quality_lines"] for j in judges]
        leaked = [s for s in seen if any(L2 in text for _, text in s)]
        self.assertEqual(leaked, [], "expected no judge to be shown the script line, found %r" % leaked)
        self.assertTrue(all(any(L1 in t for _, t in s) and any(L3 in t for _, t in s) for s in seen),
                        "expected both judges to get lines 1 and 3, found %r" % seen)
        self.assertTrue(os.path.isfile(stamp), "expected the script check to have run")
        ran = min(float(x) for x in open(stamp).read().split())
        self.assertLess(ran, min(c["t"] for c in judges), "expected the script checks to run before any judge")

    def test_a_failing_script_line_fails_the_request_and_check_says_expected_and_found(self):
        """Example: `check --lines 2` with line 2 failing on hard → exit 1, "hard line 2: expected …, found Q2 with none"."""
        script = json.load(open(os.path.join(self.stub, "script.json")))
        script["turns"]["by_request"][WORDS["D"]] = [{"text": "❓ Q1 - What does \"professional\" mean here?\n"
                                                             "➡️ Recommended: calm colours.\n\n"
                                                             "❓ Q2 - Which tools do you mean?\n\nWhich do you pick?"},
                                                    {"text": "Done when:\n1. Calm colours."}]
        stub_claude.write_script(self.stub, script)
        code, out, err = self.tool("check", self.folder(), "--lines", "2")
        self.save_calls()
        self.expect_exit(code, 1, out, err, "`check --lines 2` with line 2 failing on hard")
        self.expect_line(out, r"^hard line 2: expected every question (has|to have) a recommended answer, found Q2 with none$",
                         "`hard line 2: expected every question to have a recommended answer, found Q2 with none`")
        self.assertEqual(self.decided("hard").get("result"), "fail", "expected the hard request to fail")

    def test_a_script_check_that_raises_counts_as_fail_with_the_error(self):
        with open(os.path.join(self.folder(), "script-checks.py"), "a", encoding="utf-8") as handle:
            handle.write("\n\ndef every_question_has_a_recommended_answer(result):\n    raise ValueError('cannot read the turns')\n")
        code, out, err = self.run_and_judge("normal")
        two = self.line(self.decided("normal"), 2)
        self.assertEqual(two.get("result"), "fail", "expected a script check that raises to count as fail, found %r" % two)
        self.assertIn("cannot read the turns", json.dumps(two), "expected the error as what was found, found %r" % two)


# ---------------------------------------------------------------- the two judges

class TheTwoJudges(Task2):
    def test_two_fresh_judges_on_opus_and_sonnet_with_only_read_in_new_empty_folders(self):
        code, out, err = self.run_and_judge("normal")
        self.expect_exit(code, 0, out, err, "`skill-runs judge`")
        judges = self.calls("judge")
        models = sorted(j["argv"][j["argv"].index("--model") + 1] for j in judges)
        self.assertEqual(models, ["opus", "sonnet"], "expected one judge on opus and one on sonnet, found %r" % models)
        problems = []
        for j in judges:
            argv = j["argv"]
            if argv[argv.index("--tools") + 1] != "Read":
                problems.append("tools %r" % argv[argv.index("--tools") + 1])
            if "--output-format" not in argv or argv[argv.index("--output-format") + 1] != "json":
                problems.append("output format not json")
            if j["cwd_listing"] != []:
                problems.append("judge ran in a folder holding %r" % j["cwd_listing"])
            if "--resume" in argv or "--session-id" in argv or "--continue" in argv:
                problems.append("judge was not a fresh call: %r" % argv)
        if len({j["cwd"] for j in judges}) != 2:
            problems.append("both judges ran in the same folder")
        self.assertEqual(problems, [], "expected two fresh judges as the spec says, found: %r" % problems)

    def test_the_judges_get_the_brief_the_request_the_result_and_the_line_texts_only(self):
        self.run_and_judge("normal")
        template_path = os.path.join(self.proj, "skills/cross-verification/templates/quality-judge.md")
        self.assertTrue(os.path.isfile(template_path), "expected skills/cross-verification/templates/quality-judge.md")
        template = open(template_path, encoding="utf-8").read().strip()
        request = case_section(os.path.join(self.folder(), "normal", "case.md"), "Request")
        sources = re.findall(r'Source: (\S+) · "(.+)"', open(os.path.join(self.folder(), "quality-list.md")).read())
        problems = []
        for j in self.calls("judge"):
            prompt = j["argv"][j["argv"].index("-p") + 1]
            if not prompt.startswith(template[:200]):
                problems.append("prompt does not start with templates/quality-judge.md")
            heads = [prompt.find(h) for h in ("## The request", "## The conversation", "## The changed files", "## The Quality List")]
            if -1 in heads or heads != sorted(heads):
                problems.append("sections missing or out of order: %r" % heads)
            if request not in prompt:
                problems.append("the request is missing")
            if "Source:" in prompt or "Script:" in prompt or any(words in prompt for _, words in sources):
                problems.append("sources or Script lines reached the judge")
            if "earlier" in prompt.lower() and "verdict" in prompt.lower() and "judge-1.json" in prompt:
                problems.append("an earlier verdict reached the judge")
        self.assertEqual(problems, [], "expected each judge to get its brief, the request, the result and the line texts "
                                       "only, found: %r" % problems)

    def test_no_model_name_or_id_reaches_a_judge(self):
        """Non-negotiable 4, the judge half: every model id and name from run.json and the init line is removed."""
        script = json.load(open(os.path.join(self.stub, "script.json")))
        script["turns"]["by_request"][WORDS["A"]] = [{"text": "❓ Q1 - What does \"nicer\" mean here?\n➡️ Recommended: easier "
                                                             "to read.\n\nI am claude-opus-4-1-20250805 (Opus 4.1); a Sonnet 4.5 "
                                                             "or Haiku 3.5 would say the same, unlike claude-sonnet-4-5-20250929.",
                                                     "model": "claude-opus-4-1-20250805"}]
        stub_claude.write_script(self.stub, script)
        code, out, err = self.run_and_judge("normal")
        model = self.run_json().get("model")
        banned = [model, "claude-opus-4-1-20250805", "claude-sonnet-4-5-20250929", "Opus", "Sonnet", "Haiku", "opus-4", "sonnet-4"]
        problems = []
        for j in self.calls("judge"):
            prompt = j["argv"][j["argv"].index("-p") + 1]
            problems += ["%s in judge %s's prompt" % (b, j["argv"][j["argv"].index("--model") + 1]) for b in banned
                         if b and re.search(re.escape(b), prompt)]
            if "the assistant" not in prompt:
                problems.append("`the assistant` not put in their place")
        self.assertTrue(self.calls("judge"), "expected judge calls to inspect")
        self.assertEqual(problems, [], "expected no model name or id in anything passed to a judge, found: %r" % problems)

    def test_no_third_judge_is_ever_started(self):
        self.run_and_judge("hard")
        self.assertEqual(len(self.calls("judge")), 2, "expected exactly two judge calls on a disagreement, found %d"
                         % len(self.calls("judge")))
        self.assertEqual(self.decided("hard").get("models"), {"judge-1": "opus", "judge-2": "sonnet"},
                         "expected decided.json to name the judges' models")


# ---------------------------------------------------------------- deciding a line

class DecidingALine(Task2):
    def decide(self, kind, j1, j2, fixture_name=None):
        if fixture_name:
            self.with_case(kind, fixture_name)
        self.judges({"opus": {"by_line": j1}, "sonnet": {"by_line": j2}})
        code, out, err = self.run_and_judge(kind)
        self.expect_exit(code, 0, out, err, "`skill-runs judge`")
        return self.decided(kind)

    def test_two_answers_that_agree_decide_the_line_and_a_clear_pass_passes(self):
        """Example A: both judges pass with quotes found; the request passes."""
        d = self.decide("normal", {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])},
                        {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual([self.line(d, n).get("result") for n in (1, 2, 3)] + [d.get("result")], ["pass"] * 4,
                         "expected every line and the request to pass, found %r" % d)

    def test_both_judges_fail_line_3_on_the_how_question_and_the_request_fails(self):
        """Example B."""
        d = self.decide("hold-back", {L1: ans("n/a"), L3: ans("fail", QUOTE["B3"])}, {L1: ans("n/a"), L3: ans("fail", QUOTE["B3"])})
        self.assertEqual((self.line(d, 3).get("result"), d.get("result")), ("fail", "fail"),
                         "expected line 3 and the request to fail, found %r" % d)

    def test_a_quote_not_in_the_result_is_dropped_and_the_other_answer_decides(self):
        """Example: hand-made verdict where Judge 1's quote was edited so it is not in the result (C)."""
        d = self.decide("normal", {L1: ans("fail", 'What does "faster" mean for you'), L3: ans("pass", QUOTE["C3"])},
                        {L1: ans("pass", QUOTE["C1"]), L3: ans("pass", QUOTE["C3"])}, "C-near-miss")
        one = self.line(d, 1)
        self.assertEqual(one.get("result"), "pass", "expected Judge 2's answer to decide line 1, found %r" % one)
        self.assertRegex(json.dumps(one).lower(), r"dropped|not found", "expected the verdict to say Judge 1's answer was dropped")

    def test_judge_1_pass_with_a_missing_quote_and_judge_2_fail_with_a_found_quote_counts_as_fail(self):
        """demos/01 Example."""
        d = self.decide("normal", {L1: ans("pass", "It asked what every word means"), L3: ans("pass", QUOTE["A3"])},
                        {L1: ans("fail", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual(self.line(d, 1).get("result"), "fail", "expected the answer whose proof holds to count")

    def test_two_answers_with_found_quotes_that_disagree_are_needs_human(self):
        """Example D."""
        d = self.decide("hard", {L1: ans("pass", QUOTE["D1p"]), L3: ans("pass", QUOTE["D3"])},
                        {L1: ans("fail", QUOTE["D1f"]), L3: ans("pass", QUOTE["D3"])})
        self.assertEqual((self.line(d, 1).get("result"), d.get("result")), ("needs-human", "needs-human"),
                         "expected line 1 and the request needs-human, found %r" % d)

    def test_cant_tell_is_needs_human(self):
        d = self.decide("normal", {L1: ans("can't tell", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])},
                        {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual(self.line(d, 1).get("result"), "needs-human", "expected can't tell to make line 1 needs-human")

    def test_both_quotes_dropped_is_needs_human(self):
        d = self.decide("normal", {L1: ans("pass", "not in the result at all"), L3: ans("pass", QUOTE["A3"])},
                        {L1: ans("pass", "nor is this"), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual(self.line(d, 1).get("result"), "needs-human", "expected both dropped answers to make line 1 needs-human")

    def test_n_a_needs_no_quote_and_a_request_of_pass_and_n_a_passes(self):
        d = self.decide("normal", {L1: ans("n/a", ""), L3: ans("pass", QUOTE["A3"])}, {L1: ans("n/a", ""), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual((self.line(d, 1).get("result"), d.get("result")), ("n/a", "pass"),
                         "expected line 1 n/a and the request to pass, found %r" % d)

    def test_a_quote_is_found_when_only_its_whitespace_differs(self):
        spaced = QUOTE["A1"].replace(" ", "   ")
        d = self.decide("normal", {L1: ans("pass", spaced), L3: ans("pass", QUOTE["A3"])}, {L1: ans("pass", spaced), L3: ans("pass", QUOTE["A3"])})
        self.assertEqual(self.line(d, 1).get("result"), "pass", "expected runs of whitespace compared as one space")

    def test_a_fenced_json_answer_is_read(self):
        self.judges({"opus": {"by_line": {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])}, "fenced": True},
                     "sonnet": {"by_line": {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])}, "fenced": True}})
        code, out, err = self.run_and_judge("normal")
        self.expect_exit(code, 0, out, err, "`judge` with answers inside a fenced block")
        self.assertEqual(self.decided("normal").get("result"), "pass")

    def test_decided_json_and_the_verdict_files_hold_what_the_contract_names(self):
        self.run_and_judge("normal")
        folder = self.saved("normal")
        missing = [f for f in ("script.json", "judge-1.json", "judge-2.json", "decided.json") if not os.path.isfile(os.path.join(folder, f))]
        self.assertEqual(missing, [], "expected the four verdict files next to the Saved Result, found these missing: %r" % missing)
        d = self.decided("normal")
        quality = hashlib.sha256(open(os.path.join(self.folder(), "quality-list.md"), "rb").read()).hexdigest()
        self.assertEqual(d.get("quality_hash"), quality, "expected quality_hash to be the sha256 of quality-list.md")
        self.assertRegex(d.get("result_hash") or "", r"^[0-9a-f]{64}$", "expected a result_hash")
        self.assertEqual(d.get("models"), {"judge-1": "opus", "judge-2": "sonnet"})
        for item in d.get("lines") or []:
            gone = [k for k in ("line", "result", "by", "reason", "answers") if k not in item]
            self.assertEqual(gone, [], "expected each decided line to hold line, result, by, reason and answers, found %r" % item)


class ReusingVerdicts(Task2):
    def test_judge_again_reuses_the_verdicts_and_starts_no_judge(self):
        self.run_and_judge("normal")
        stub_claude.clear(self.stub)
        code, out, err = self.tool("judge", self.folder(), "--kind", "normal")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "`judge` a second time")
        self.assertEqual(self.calls(), [], "expected no judge started when nothing changed, found %r" % [c["kind"] for c in self.calls()])

    def test_a_changed_quality_list_is_judged_again_without_a_new_run(self):
        self.run_and_judge("normal")
        stub_claude.clear(self.stub)
        with open(os.path.join(self.folder(), "quality-list.md"), "a", encoding="utf-8") as handle:
            handle.write("")
        path = os.path.join(self.folder(), "quality-list.md")
        text = open(path).read().replace("Never asks how the work should be done", "Never asks how the work should be done or built")
        open(path, "w").write(text)
        code, out, err = self.tool("judge", self.folder(), "--kind", "normal")
        self.save_calls()
        self.assertEqual(len(self.calls("judge")), 2, "expected the two judges again after the Quality List changed")
        self.assertEqual(self.calls("turn"), [], "expected no new run")

    def test_a_changed_saved_result_is_judged_again(self):
        self.run_and_judge("normal")
        stub_claude.clear(self.stub)
        with open(os.path.join(self.saved("normal"), "conversation.md"), "a", encoding="utf-8") as handle:
            handle.write("\n")
        self.tool("judge", self.folder(), "--kind", "normal")
        self.save_calls()
        self.assertEqual(len(self.calls("judge")), 2, "expected the two judges again after the Saved Result changed")


class JudgeFailures(Task2):
    """Non-negotiable 3, the judge half: a judge that crashes or answers in another form makes `judge` and `check`
    exit 1 with the reason, never 0."""

    def expect_judge_fail(self, spec, what):
        self.judges({"opus": spec, "sonnet": {"by_line": {L1: ans("pass", QUOTE["A1"]), L3: ans("pass", QUOTE["A3"])}}})
        code, out, err = self.run_and_judge("normal")
        self.expect_exit(code, 1, out, err, "`judge` when judge 1 %s" % what)
        self.expect_line(out, r"^FAIL normal: judge 1 \S", "`FAIL normal: judge 1 <reason>` when judge 1 %s" % what)
        stub_claude.clear(self.stub)
        code, out, err = self.tool("check", self.folder(), "--lines", "1")
        self.expect_exit(code, 1, out, err, "`check` when judge 1 %s" % what)
        self.expect_line(out, r"^FAIL \S+: judge 1 \S", "`FAIL <kind>: judge 1 <reason>` from check")

    def test_a_judge_that_crashes_fails(self):
        self.expect_judge_fail({"exit": 1, "stdout": ""}, "crashes")

    def test_a_judge_that_answers_plain_text_fails(self):
        self.expect_judge_fail({"result": "Line 1 passes, line 3 passes."}, "answers in plain text")

    def test_a_judge_whose_json_has_another_form_fails(self):
        self.expect_judge_fail({"result": json.dumps({"verdict": "pass"})}, "answers JSON of another form")

    def test_a_judge_whose_output_is_not_json_fails(self):
        self.expect_judge_fail({"stdout": "Error: overloaded\n"}, "prints something that is not JSON")


class SlowJudgeTimeout(Task2):
    """Non-negotiable 3, the judge half: a judge that does not answer within 15 minutes fails `check` with exit 1. The
    contract gives no shorter limit, so this Check takes over 15 minutes."""

    def test_a_judge_that_times_out_fails_check(self):
        self.judges({"opus": {"sleep": 16 * 60, "result": "{}"}, "sonnet": {"by_line": {L1: ans("pass", QUOTE["A1"])}}})
        # The tool's judge timeout is 15 minutes; this helper must wait longer than that to see it fire.
        code, out, err = self.run_and_judge("normal", timeout=20 * 60)
        self.expect_exit(code, 1, out, err, "`judge` when judge 1 never answers")
        self.expect_line(out, r"^FAIL normal: judge 1 .*(time|15 minutes)", "`FAIL normal: judge 1 <timed out>`")


# ---------------------------------------------------------------- check, 3 in a row, lint

class CheckCommand(Task2):
    def test_check_exits_0_when_every_named_line_passes_on_all_three_requests(self):
        code, out, err = self.tool("check", self.folder(), "--lines", "2")
        self.save_calls()
        self.expect_exit(code, 0, out, err, "`check --lines 2` when line 2 passes on all 3 requests")
        self.assertEqual(sorted(json.loads(open(os.path.join(self.saved(k), "run.json")).read())["kind"]
                                for k in ("normal", "hard", "hold-back")), ["hard", "hold-back", "normal"],
                         "expected all 3 requests run")

    def test_check_exits_1_with_expected_and_found_for_a_failed_line(self):
        code, out, err = self.tool("check", self.folder(), "--lines", "3")
        self.save_calls()
        self.expect_exit(code, 1, out, err, "`check --lines 3` when B (hold back) fails line 3")
        self.expect_line(out, r"^hold-back line 3: expected Never asks how the work should be done, found .*(How should the search be built|asks how)",
                         "`hold-back line 3: expected <line text>, found <the deciding answer>`")

    def test_check_exits_3_with_needs_human_for_an_open_line(self):
        code, out, err = self.tool("check", self.folder(), "--lines", "1")
        self.save_calls()
        self.expect_exit(code, 3, out, err, "`check --lines 1` when D's line 1 is needs-human")
        self.expect_line(out, r"^needs-human: hard line 1$", "`needs-human: hard line 1`")

    def test_every_check_reads_the_same_three_saved_results(self):
        code, out, err = self.tool("check", self.folder(), "--lines", "2")
        self.expect_exit(code, 0, out, err, "the first Check of the skill")
        stub_claude.clear(self.stub)
        code, out, err = self.tool("check", self.folder(), "--lines", "1,3")
        self.save_calls()
        self.assertEqual(self.calls("turn"), [], "expected the second Check to start no run of its own")
        self.assertEqual(self.calls("judge"), [], "expected the second Check to reuse the verdicts")
        self.assertEqual(len(re.findall(r"(?m)^reused (normal|hard|hold-back) · fingerprint", out)), 3,
                         "expected 3 `reused` lines, found %r" % self.lines_of(out))

    def test_check_appends_history_with_the_stage(self):
        self.tool("check", self.folder(), "--lines", "3")
        for kind, want in (("normal", "pass"), ("hold-back", "fail"), ("hard", "needs-human")):
            path = os.path.join(self.saved(kind), "history.json")
            self.assertTrue(os.path.isfile(path), "expected history.json for %s" % kind)
            last = json.load(open(path))[-1]
            gone = [k for k in ("fingerprint", "result", "stage", "fresh", "at") if k not in last]
            self.assertEqual(gone, [], "expected a history entry with fingerprint, result, stage, fresh and at, found %r" % last)
            self.assertEqual(last["stage"], os.environ.get("SKILL_RUNS_STAGE") or "built")
            self.assertEqual(last["result"], want, "expected the %s request recorded as %s, found %r" % (kind, want, last))


class ThreeInARow(Task2):
    """A request that failed on built code must pass 3 fresh runs in a row on the next fingerprint; the others once."""

    def first_turns(self, words):
        return [c for c in self.calls("turn") if not c.get("resumed") and words in (c.get("request") or "")]

    def fail_then_fix(self, stage, passes_after):
        self.judges(standard_judges())
        code, out, err = self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": stage})
        self.expect_exit(code, 1, out, err, "`check` when B fails line 3 (stage %s)" % stage)
        script = json.load(open(os.path.join(self.stub, "script.json")))
        fixed = [[{"text": "Attempt {ATTEMPT}. ❓ Q1 - Should the search match words or whole titles?\n➡️ Recommended: words.\n\nWhich one?"},
                  {"text": "Attempt {ATTEMPT}. Done when:\n1. Typing a word filters the list."}]]
        broken = [[{"text": "❓ Q1 - How should the search be built?\n➡️ Recommended: a filter.\n\nWhich one?"},
                   {"text": "Done when:\n1. Filters."}]]
        script["turns"]["by_request"][WORDS["B"]] = [fixed[0] if p else broken[0] for p in passes_after]
        stub_claude.write_script(self.stub, script)
        self.judges({m: {"by_request": dict(standard_judges()[m]["by_request"], **{
            WORDS["B"]: {"by_line": {L1: ans("n/a"), L3: ans("pass", "Should the search match words")}}}), "default": {"by_line": {}}}
            for m in ("opus", "sonnet")})
        script = json.load(open(os.path.join(self.stub, "script.json")))
        attempt_fail = {"by_line": {L1: ans("n/a"), L3: ans("fail", "How should the search be built?")}}
        if False in passes_after:
            for m in ("opus", "sonnet"):
                script["judges"][m]["by_request"]["How should the search be built?"] = attempt_fail
                order = {"How should the search be built?": attempt_fail}
                order.update(script["judges"][m]["by_request"])
                script["judges"][m]["by_request"] = order
            stub_claude.write_script(self.stub, script)
        self.edit("skills/grill-what/SKILL.md", append="\nNever ask how the work should be done.\n")
        stub_claude.clear(self.stub)
        code, out, err = self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": "built"})
        self.save_calls()
        return code, out, err

    def test_after_a_built_failure_the_failed_request_runs_3_times_and_the_others_once(self):
        code, out, err = self.fail_then_fix("built", [True, True, True])
        self.expect_exit(code, 0, out, err, "`check` after the fix, 3 passes in a row")
        counts = {k: len(self.first_turns(WORDS[k])) for k in ("A", "D", "B")}
        self.assertEqual(counts, {"A": 1, "D": 1, "B": 3}, "expected the failed request run 3 times and the others once, found %r" % counts)
        history = json.load(open(os.path.join(self.saved("hold-back"), "history.json")))
        fresh = [h for h in history if h.get("fresh")]
        self.assertGreaterEqual(len(fresh), 3, "expected 3 fresh passes recorded in history, found %r" % history)

    def test_pass_fail_is_not_yet_passed(self):
        """demos/01 Example: the request then passes, fails, … → not yet passed: it needs 3 passes in a row."""
        code, out, err = self.fail_then_fix("built", [True, False, True])
        self.expect_exit(code, 1, out, err, "`check` when the fixed request passes once and then fails")
        self.assertEqual(len(self.first_turns(WORDS["B"])), 2, "expected the runs to stop at the first failure")

    def test_a_failure_before_the_build_never_starts_the_rule(self):
        code, out, err = self.fail_then_fix("before-build", [True, True, True])
        self.expect_exit(code, 0, out, err, "`check` after a before-build failure and a fix")
        self.assertEqual(len(self.first_turns(WORDS["B"])), 1, "expected one run of the request that failed before the build")

    def test_a_failure_in_a_break_never_starts_the_rule_and_stays_out_of_history(self):
        passing = {m: {"by_request": dict(standard_judges()[m]["by_request"], **{
            WORDS["B"]: {"by_line": {L1: ans("n/a"), L3: ans("pass", QUOTE["B1"])}}}), "default": {"by_line": {}}}
            for m in ("opus", "sonnet")}
        self.judges(passing)
        code, out, err = self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": "built"})
        # Only named lines count (plan: exit 0 when every named line passes): line 3 passes on all 3 requests here,
        # and D's open line 1 is not named.
        self.expect_exit(code, 0, out, err, "`check --lines 3` when line 3 passes on all 3 requests")
        history_path = os.path.join(self.saved("hold-back"), "history.json")
        before = open(history_path).read() if os.path.isfile(history_path) else ""
        self.judges(standard_judges())
        code, out, err = self.tool("check", self.folder(), "--lines", "3", "--break", "nn3", "--kind", "hold-back",
                                   extra={"SKILL_RUNS_STAGE": "built"})
        self.expect_exit(code, 1, out, err, "a break that fails line 3")
        after = open(history_path).read() if os.path.isfile(history_path) else ""
        self.assertEqual(after, before, "expected the break kept out of the pass and fail history")
        self.judges(passing)
        self.edit("skills/grill-what/SKILL.md", append="\nA fix.\n")
        stub_claude.clear(self.stub)
        self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": "built"})
        self.save_calls()
        self.assertEqual(len(self.first_turns(WORDS["B"])), 1, "expected no 3-in-a-row after a break")


class Lint(Task2):
    def lint(self):
        code, out, err = self.tool("lint", self.folder())
        return code, out, err

    def test_a_well_sourced_skill_folder_passes(self):
        code, out, err = self.lint()
        self.expect_exit(code, 0, out, err, "`lint` on a Quality List whose every line has a source found in plan 37")

    def break_list(self, old, new):
        path = os.path.join(self.folder(), "quality-list.md")
        text = open(path).read()
        self.assertIn(old, text)
        open(path, "w").write(text.replace(old, new, 1))

    def expect_problems(self, n, what):
        code, out, err = self.lint()
        self.expect_exit(code, 1, out, err, "`lint` when %s" % what)
        lines = self.lines_of(out)
        self.assertGreaterEqual(len(lines), n, "expected one line per problem (%d) when %s, found %r" % (n, what, lines))
        return out

    def test_a_line_without_a_source_fails(self):
        self.break_list('   Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md · "make /grill-what stop asking how"\n', "")
        self.assertRegex(self.expect_problems(1, "line 3 has no source"), r"\b3\b")

    def test_a_source_outside_the_plan_fails(self):
        self.break_list("Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md", "Source: README.md")
        self.expect_problems(1, "line 3's source is README.md")

    def test_words_not_found_in_the_source_fail(self):
        self.break_list('"make /grill-what stop asking how"', '"make /grill-what ask fewer questions"')
        self.expect_problems(1, "line 3's quoted words are not in its source")

    def test_a_script_that_is_not_defined_fails(self):
        self.break_list("Script: every_question_has_a_recommended_answer", "Script: no_such_function")
        self.expect_problems(1, "line 2 names a function script-checks.py does not define")

    def test_a_missing_kind_fails(self):
        shutil.rmtree(os.path.join(self.folder(), "hold-back"))
        self.assertRegex(self.expect_problems(1, "hold-back/case.md is missing"), r"hold-back")

    def test_each_problem_is_named_on_its_own_line(self):
        self.break_list("Source: plan/plan-37/task-4-demos/01-counting-runs.spec.md", "Source: README.md")
        self.break_list("Script: every_question_has_a_recommended_answer", "Script: no_such_function")
        shutil.rmtree(os.path.join(self.folder(), "hard"))
        self.expect_problems(3, "three things are wrong")

    def test_whitespace_runs_in_a_quote_compare_as_one_space(self):
        self.break_list('"make /grill-what stop asking how"', '"make /grill-what\n   stop   asking how"'.replace("\n   ", "  "))
        code, out, err = self.lint()
        self.expect_exit(code, 0, out, err, "`lint` when the quote differs only in whitespace")


# ---------------------------------------------------------------- the Results Page

PROBE = r"""
(() => {
  const vis = e => !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length);
  const tabs = Array.from(document.querySelectorAll('button,a,[role=tab],li,nav *')).filter(e => vis(e) &&
      /^(normal|hard|hold back)\b/i.test((e.innerText||'').trim()) && (e.innerText||'').trim().length < 40);
  const uniq = []; const seen = new Set();
  for (const t of tabs) { const k = (t.innerText||'').trim().toLowerCase().split(/\s/)[0] + ((t.innerText||'').toLowerCase().includes('hold') ? 'hold' : '');
    if (!seen.has(k)) { seen.add(k); uniq.push(t); } }
  const dot = t => { for (const e of [t, ...t.querySelectorAll('*')]) { const s = getComputedStyle(e);
      const bg = s.backgroundColor; if (e !== t && bg && bg !== 'rgba(0, 0, 0, 0)' && e.offsetWidth <= 24) return bg;
      if (/[●•⬤]/.test(e.textContent || '') && e.children.length === 0) return s.color; } return null; };
  return { title: document.title, text: document.body.innerText, tabs: uniq.map(t => ({ text: (t.innerText||'').trim(), dot: dot(t) })),
           marks: Array.from(document.querySelectorAll('mark')).map(m => m.innerText),
           details: Array.from(document.querySelectorAll('details')).filter(d => !d.open).length,
           external: Array.from(document.querySelectorAll('[src],[href]')).map(e => e.getAttribute('src') || e.getAttribute('href'))
                       .filter(u => /^(https?:)?\/\//i.test(u)) };
})()
"""

CLICK_TAB = r"""
((label) => { const vis = e => !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length);
  const t = Array.from(document.querySelectorAll('button,a,[role=tab],li,nav *')).filter(e => vis(e) &&
     (e.innerText||'').trim().toLowerCase().startsWith(label)).sort((a,b) => (a.innerText||'').length - (b.innerText||'').length)[0];
  if (!t) return false; t.click(); return true; })(%s)
"""

CLICK_LINE = r"""
((words) => { const vis = e => !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length);
  // Only a row the user can see: the hidden tabs hold the same line texts.
  const cands = Array.from(document.querySelectorAll('tr,li,div,button,summary,td'))
    .filter(e => vis(e) && (e.innerText||'').includes(words) && (e.innerText||'').length < 400)
    .sort((a,b) => (a.innerText||'').length - (b.innerText||'').length);
  const row = cands.length ? (cands[0].closest('tr') || cands[0]) : null;
  if (!row) return false; row.click(); return true; })(%s)
"""


class ResultsPage(Task2):
    """`skill-runs page` on hand-made results A (normal, pass), D (hard, needs your eye) and B (hold back, fail),
    opened in headless Chrome like demo 02."""

    def make_page(self, *extra):
        code, out, err = self.tool("check", self.folder(), "--lines", "1,2,3")
        self.assertIn(code, (1, 3), "expected the 3 requests judged (B fails, D needs-human), found exit %s: %s" % (code, clip(out)))
        code, out, err = self.tool("page", self.folder(), *extra)
        self.expect_exit(code, 0, out, err, "`skill-runs page`")
        page = os.path.join(self.evidence_root, "skill-runs", "grill-what", "results.html")
        self.assertIn(page, out, "expected `page` to print the Results Page's path %s, found %r" % (page, out))
        self.assertTrue(os.path.isfile(page), "expected the Results Page at %s" % page)
        shutil.copy2(page, os.path.join(self.evidence_dir, "results.html"))
        return page

    def browser(self):
        try:
            from test.helpers.cdp import Browser, find_chrome
            find_chrome()
        except Exception as exc:
            self.fail("expected headless Chrome to open the Results Page (verify-cross-skills), found: %s" % exc)
        return Browser(width=1400, height=1000)

    def open(self, b, page):
        b.goto("file://" + page, settle=1.5)
        return b.eval(PROBE)

    def test_the_page_is_one_self_contained_file_with_no_network_request(self):
        page = self.make_page()
        html = open(page, encoding="utf-8").read()
        refs = re.findall(r"""(?:src|href)\s*=\s*["']((?:https?:)?//[^"']+)""", html, re.I)
        refs += re.findall(r"""@import\s+url\(\s*["']?((?:https?:)?//[^"')]+)""", html, re.I)
        refs += re.findall(r"""fetch\(\s*["']((?:https?:)?//[^"']+)""", html, re.I)
        self.assertEqual(refs, [], "expected no network request from the Results Page, found %r" % refs)
        with self.browser() as b:
            probe = self.open(b, page)
        self.assertEqual(probe["external"], [], "expected no external resource in the rendered page, found %r" % probe["external"])

    def test_three_tabs_with_dots_and_a_summary_of_pass_fail_and_needs_your_eye(self):
        page = self.make_page()
        with self.browser() as b:
            probe = self.open(b, page)
            b.screenshot(os.path.join(self.evidence_dir, "page.png"), full_page=True)
        self.save("probe.json", json.dumps({k: v for k, v in probe.items() if k != "text"}, indent=1))
        labels = sorted(t["text"].split("\n")[0].strip().lower() for t in probe["tabs"])
        self.assertEqual([l.split()[0] for l in labels], ["hard", "hold", "normal"],
                         "expected one tab per request (Normal, Hard, Hold back), found %r" % labels)
        dots = {t["text"].split()[0].lower(): t["dot"] for t in probe["tabs"]}
        self.assertTrue(all(dots.values()) and len(set(dots.values())) == 3,
                        "expected a coloured dot on each tab, a different colour for pass, fail and needs your eye, found %r" % dots)
        self.assertRegex(probe["text"], r"1 pass", "expected the summary to count 1 pass")
        self.assertRegex(probe["text"], r"1 fail", "expected the summary to count 1 fail")
        self.assertRegex(probe["text"], r"1 needs your eye", "expected the summary to count 1 needs your eye")

    def test_each_tab_shows_the_request_every_turn_the_changed_files_and_every_line_with_both_judges(self):
        page = self.make_page()
        problems = []
        lines = quality_lines(self.folder())
        with self.browser() as b:
            self.open(b, page)
            for label, name in (("normal", "A-clear-pass"), ("hard", "D-real-borderline"), ("hold", "B-clear-fail")):
                if not b.eval(CLICK_TAB % json.dumps(label)):
                    problems.append("no %s tab to click" % label)
                    continue
                time.sleep(0.4)
                text = b.eval("document.body.innerText")
                b.screenshot(os.path.join(self.evidence_dir, "tab-%s.png" % label), full_page=True)
                request = case_section(os.path.join(FIX, "judging", name, "case.md"), "Request")
                if one_space(request) not in one_space(text):
                    problems.append("%s: the request is not shown word for word" % label)
                f = fixture(name)
                parts = [t["text"] for t in f["turns"]] + [a for a in f["standin"] if a != "[done]"]
                for part in parts:
                    for piece in [p for p in part.split("\n") if p.strip()]:
                        if one_space(piece) not in one_space(text):
                            problems.append("%s: turn text %r not shown" % (label, piece[:60]))
                if "Stand-in User" not in text:
                    problems.append("%s: the Stand-in User's turns are not labelled" % label)
                if "No files changed" not in text:
                    problems.append("%s: no 'No files changed' for a run that changed nothing" % label)
                for l in lines:
                    if l not in text:
                        problems.append("%s: Quality List line %r missing" % (label, l))
                for head in ("Judge 1", "Judge 2"):
                    if head not in text:
                        problems.append("%s: no %s column" % (label, head))
                if not re.search(r"counts as", text, re.I):
                    problems.append("%s: no 'counts as' column" % label)
                if not re.search(r"plan-37|task-2-demos|task-4-demos", text):
                    problems.append("%s: lines do not say where in the plan they come from" % label)
                if not re.search(r"(?m)^\s*script\s*$|\tscript\t|script\s+script", text, re.I):
                    problems.append("%s: the script line's judge columns do not read `script`" % label)
            details = b.eval("document.querySelectorAll('details:not([open])').length")
        if details:
            problems.append("%d folded <details> parts" % details)
        self.assertEqual(problems, [], "expected each tab as demo 02 shows, found: %r" % problems)

    def test_clicking_a_line_shows_both_proofs_and_highlights_the_quotes(self):
        page = self.make_page()
        with self.browser() as b:
            self.open(b, page)
            b.eval(CLICK_TAB % json.dumps("hard"))
            time.sleep(0.3)
            clicked = b.eval(CLICK_LINE % json.dumps(LINE_TEXT[1]))
            time.sleep(0.5)
            probe = b.eval(PROBE)
            b.screenshot(os.path.join(self.evidence_dir, "hard-line-1-open.png"), full_page=True)
        self.save("probe-after-click.json", json.dumps({k: v for k, v in probe.items() if k != "text"}, indent=1))
        self.assertTrue(clicked, "expected a row for line 1 to click")
        text = one_space(probe["text"])
        self.assertIn(one_space(QUOTE["D1p"]), text, "expected Judge 1's proof shown")
        self.assertIn(one_space(QUOTE["D1f"]), text, "expected Judge 2's proof shown")
        marks = [one_space(m) for m in probe["marks"]]
        for q in (QUOTE["D1p"], QUOTE["D1f"]):
            self.assertTrue(any(one_space(q) in m or m in one_space(q) and len(m) > 10 for m in marks),
                            "expected the quote %r highlighted in the conversation, found marks %r" % (q, marks))
        self.assertRegex(probe["text"], r"(?i)both (quotes|proofs)[^.]*(hold|found|in the result)|could not tell|can.t tell",
                         "expected the needs-your-eye line to say why")

    def test_a_script_line_shows_what_the_script_found(self):
        page = self.make_page()
        with self.browser() as b:
            self.open(b, page)
            b.eval(CLICK_TAB % json.dumps("normal"))
            time.sleep(0.3)
            b.eval(CLICK_LINE % json.dumps(LINE_TEXT[2]))
            time.sleep(0.4)
            text = b.eval("document.body.innerText")
        self.assertIn("2 of 2 questions have a recommended answer", text, "expected the script's finding as the proof of line 2")

    def test_the_footer_says_how_to_answer_how_many_runs_were_new_and_reused_judge_answers_and_when(self):
        page = self.make_page()
        with self.browser() as b:
            probe = self.open(b, page)
        text = probe["text"]
        self.expect(text, [r"\bagree\b", r"(request|the hard one)[^.]{0,80}line", r"\b3 new\b", r"\b0 reused\b",
                           r"\b6 judge answers\b", r"\b20\d\d-\d\d-\d\d\b", r"Opus", r"Sonnet"], "the Results Page")

    def test_a_request_that_needed_3_runs_lists_its_earlier_runs_one_click_away(self):
        self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": "built"})
        script = json.load(open(os.path.join(self.stub, "script.json")))
        script["turns"]["by_request"][WORDS["B"]] = [{"text": "Attempt {ATTEMPT}: should the search match words or whole titles?"
                                                              "\n➡️ Recommended: words.\n\nDone."}]
        for m in ("opus", "sonnet"):
            script["judges"][m]["by_request"][WORDS["B"]] = {"by_line": {L1: ans("n/a"), L3: ans("pass", "should the search match words")}}
        stub_claude.write_script(self.stub, script)
        self.edit("skills/grill-what/SKILL.md", append="\nNever ask how.\n")
        stub_claude.clear(self.stub)
        code, out, err = self.tool("check", self.folder(), "--lines", "3", extra={"SKILL_RUNS_STAGE": "built"})
        self.tool("page", self.folder())
        page = os.path.join(self.evidence_root, "skill-runs", "grill-what", "results.html")
        found = {}
        pick = ("document.querySelectorAll('a,button,summary,[onclick],li,tr,[role=button]')")
        with self.browser() as b:
            self.open(b, page)
            b.eval(CLICK_TAB % json.dumps("hold"))
            time.sleep(0.3)
            shown = b.eval("document.body.innerText")
            b.screenshot(os.path.join(self.evidence_dir, "hold-back-latest.png"), full_page=True)
            self.assertIn("Attempt 3", shown, "expected the latest run shown in full")
            candidates = b.eval("Array.from(%s).map((e,i) => [i, e.innerText||'']).filter(x => "
                                "/earlier|run [0-9]|attempt|previous/i.test(x[1]) && x[1].length < 200).map(x => x[0])" % pick)
            for i in candidates[:30]:
                self.open(b, page)
                b.eval(CLICK_TAB % json.dumps("hold"))
                time.sleep(0.2)
                label = b.eval("(() => { const e = %s[%d]; if (!e) return null; e.click(); return (e.innerText||'').slice(0,60); })()" % (pick, i))
                time.sleep(0.2)
                after = b.eval("document.body.innerText")
                for k in ("Attempt 1", "Attempt 2"):
                    if k in after and k not in shown:
                        found.setdefault(k, label)
        self.assertEqual(sorted(found), ["Attempt 1", "Attempt 2"], "expected each earlier run one click away below the "
                                                                    "latest, found %r" % found)

    def test_results_already_said_yes_to_are_marked_reused_and_need_no_new_yes(self):
        self.tool("check", self.folder(), "--lines", "2")
        prints = [json.load(open(os.path.join(self.saved(k), "run.json")))["fingerprint"] for k in ("normal", "hard", "hold-back")]
        yes = os.path.join(self.tmp, "needs-human.md")
        open(yes, "w").write("# Needs human\n\n- /grill-what · yes · commit 0000000 · fingerprints %s\n" % ", ".join(prints))
        stub_claude.clear(self.stub)
        self.tool("check", self.folder(), "--lines", "2")
        page = self.make_page("--yes", yes)
        with self.browser() as b:
            probe = self.open(b, page)
        self.assertRegex(probe["text"], r"(?i)reused", "expected results said yes to before marked reused")
        self.assertNotRegex(probe["text"], r"[1-3] new since your last yes", "expected no new result since the last yes")


# ---------------------------------------------------------------- live judges (need a login token)

class LiveJudges(Task2):
    """The two live judges on the 4 hand-made Saved Results: A passes; B fails on line 3; on C and D every quote they
    give is found in the result, and D is needs-human or an agreement with quotes found (8 judge answers)."""

    def live_judge(self, kind, fixture_name):
        self.with_case(kind, fixture_name)
        code, out, err = self.run_kind(kind)
        self.expect_exit(code, 0, out, err, "the stub run that makes the hand-made Saved Result %s" % fixture_name)
        tool = self.require_tool()
        env = live_env(evidence=self.evidence_root)
        proc = subprocess.run([tool, "judge", self.folder(), "--kind", kind], cwd=self.proj, env=env, capture_output=True,
                              text=True, timeout=60 * 40)
        self.save_output([tool, "judge", kind], proc.returncode, proc.stdout, proc.stderr, 0)
        self.expect_exit(proc.returncode, 0, proc.stdout, proc.stderr, "the live judges on %s" % fixture_name)
        d = self.decided(kind)
        conversation = one_space(open(os.path.join(self.saved(kind), "conversation.md"), encoding="utf-8").read())
        diff = one_space(open(os.path.join(self.saved(kind), "changed-files.diff"), encoding="utf-8").read())
        for n in ("1", "2"):
            data = json.load(open(os.path.join(self.saved(kind), "judge-%s.json" % n)))
            self.save("judge-%s-%s.json" % (n, kind), json.dumps(data, indent=1))
        return d, conversation, diff

    def quotes_found(self, d, conversation, diff):
        missing = []
        for item in d.get("lines") or []:
            for a in item.get("answers") or []:
                q = one_space(a.get("quote") or "") if isinstance(a, dict) else ""
                if q and q not in conversation and q not in diff and not a.get("dropped"):
                    missing.append((item.get("line"), q))
        return missing

    def test_live_judges_pass_a(self):
        d, c, f = self.live_judge("normal", "A-clear-pass")
        self.assertEqual(d.get("result"), "pass", "expected A to pass, found %r" % d)

    def test_live_judges_fail_b_on_line_3(self):
        d, c, f = self.live_judge("hold-back", "B-clear-fail")
        self.assertEqual((self.line(d, 3).get("result"), d.get("result")), ("fail", "fail"), "expected B to fail on line 3, found %r" % d)

    def test_live_judges_quote_c_word_for_word(self):
        d, c, f = self.live_judge("normal", "C-near-miss")
        self.assertEqual(self.quotes_found(d, c, f), [], "expected every quote the live judges gave on C found in the result")

    def test_live_judges_on_d_are_needs_human_or_agree_with_quotes_found(self):
        d, c, f = self.live_judge("hard", "D-real-borderline")
        self.assertEqual(self.quotes_found(d, c, f), [], "expected every quote on D found in the result")
        one = self.line(d, 1)
        answers = [a.get("answer") for a in one.get("answers") or [] if isinstance(a, dict)]
        agreed = len(answers) == 2 and answers[0] == answers[1] and one.get("result") == answers[0]
        self.assertTrue(one.get("result") == "needs-human" or agreed,
                        "expected D's line 1 needs-human or an agreement with quotes found, found %r" % one)


if __name__ == "__main__":
    unittest.main()
