"""Task 27.4 (plan/plan-27/task-4.md): /cross-research uses the two small skills. SKILL.md and AGENT.md change only
the lines of slides 2 to 4 of task-4-demos/01-cross-research-uses-them.slides.html and the description's list of
kinds. Six kinds, one check before starting, the save folder kept out of git, brief files per kind, and the three
old playbooks gone. Must-have 1 (no Check runs research) and Must-have 2 (demo 04 slide 9) are checked here too."""
import glob
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import unittest

from test.helpers.base import Check, path
from test.helpers.plan_5 import flat, h2_body, h2_headings
from test.helpers.plan_27 import KEPT, PLAYBOOKS, RULES
from test.cross_research.test_plan_27_task_1_source_rules import STEPS_SHA

SKILL = "skills/cross-research/SKILL.md"
AGENT = "agents/cross-research-chef/AGENT.md"
BEST = "skills/find-best-practice/SKILL.md"
KINDS = ["answer", "options", "best-practice", "principles", "explanation", "examples"]
RUN_ORDER = ["principles", "best-practice", "examples", "options", "explanation", "answer"]
GONE = ["conjure-best-practices.md", "conjure-standards.md", "conjure-options.md"]
SMALL = {"best-practice": "find-best-practice", "options": "research-options"}
SKILLS = ["/cross-research", "find-best-practice", "research-options"]

# sha256 of the non-blank lines of each file before Task 27.4 (commit f8c0ad3) that this Task does not change,
# joined by newlines. The new file, with the changed lines below taken out, must hash the same.
# Plan 30 (Task 30.3) replaced the pasted report with the key points and the Report Page, so these pin its text.
KEPT_SHA = {
    SKILL: "fdf2d50b2495696391f46b88537e1cd236a831312fb817bb40b227e1e63e275c",
    AGENT: "3a7f5f044de1dee2e2d18987af9f763e0bd29d95759b49a516660cf062194815",
}
# The start of every line this Task changes or adds (slides 2 to 4 and the description).
# Plan 23 adds this line to every skill and agent, after this Task fixed KEPT_SHA.
PLAN_23_LINE = "Before anything else, read `"

CHANGED = {
    SKILL: ["description: ", "* **Ask only before the Research Agent starts.**", "* Close one check",
            "  1. **What the research is for.**", "1. **Read the check", "2. **A human caller is asked only",
            "3. **An agent caller is asked nothing.** Close an open check", "3. **Give each part at least one",
            "   * `best-practice`:", "4. **Keep the given types", "   * \"get into the weeds\"",
            "   * \"best\", \"standard\"", "   * \"not sold on this\"", "6. **Order the types",
            "8. **One report, with no repeats.**", "5. **Make git skip the save folder**",
            "   3. **The parts, in run order**", "   5. **The absolute paths**"],
    AGENT: ["3. **The parts**", "5. **The absolute paths**"],
}


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def step(text, number):
    title = next(h for h in h2_headings(text) if h.startswith("%d. " % number))
    return h2_body(text, title)


def item(body, number):
    """Numbered item <number> of a step's STEPS list, with its sub-lines."""
    m = re.search(r"(?ms)^%d\. \*\*.*?(?=^\d+\. \*\*|\Z)" % number, body)
    return m.group(0) if m else ""


def snippet(text):
    m = re.search(r"```sh\n(.*?)```", text, re.S)
    return m.group(1) if m else None


def dedent(code):
    return "\n".join(l[3:] if l.startswith("   ") else l for l in code.splitlines())


class SixKinds(Check):
    PLAN = "27"
    GROUP = "task-4"

    def skill(self):
        return self.require(SKILL)

    def test_description_lists_exactly_the_six_kinds(self):
        """Final Verification: the description's list of kinds is exactly the six."""
        desc = re.search(r"(?m)^description: (.*)$", self.skill()).group(1)
        listed = re.search(r"Output Types \(([^)]*)\)", desc)
        self.note("description: %r" % desc)
        self.assertIsNotNone(listed, "the description has no list of Output Types")
        self.assertEqual(sorted(t.strip() for t in listed.group(1).split(",")), sorted(KINDS))

    def test_step_3_lists_exactly_six_kinds_in_the_new_run_order(self):
        """Slide 3: step 3 lists the 6 kinds, and the run order is principles, best-practice, examples, options,
        explanation, answer."""
        body = step(self.skill(), 3)
        listed = re.findall(r"(?m)^   \* `([a-z-]+)`: ", item(body, 3))
        self.note("listed: %r" % listed)
        self.assertEqual(sorted(listed), sorted(KINDS), "step 3.3 does not list exactly the six kinds")
        self.assertIn("These are the only 6:", body)
        order = re.findall(r"`([a-z-]+)`", item(body, 6).split(":", 1)[1])
        self.note("run order: %r" % order)
        self.assertEqual(order, RUN_ORDER)

    def test_standards_and_best_practices_are_read_as_best_practice(self):
        """Spec Behaviors: `Outputs: standards` or `Outputs: best-practices` gives a best-practice part, and no
        other line of SKILL.md names them as kinds."""
        text = self.skill()
        alias = "`standards` or `best-practices` given in `Outputs:` is read as `best-practice`."
        self.assertIn(alias, item(step(text, 3), 4))
        others = [l for l in text.splitlines() if re.search(r"`(standards|best-practices)`", l) and alias not in l]
        self.note("other lines naming the old kinds: %r" % others)
        self.assertEqual(others, [])

    def test_inference_rules_send_practice_wording_to_best_practice(self):
        """Slide 3: "best", "standard", "normal" practice, "how is it usually done" and brainstorming give
        best-practice; "not sold on this" gives best-practice, then examples."""
        rules = flat(item(step(self.skill(), 3), 4))
        self.assertContainsAll(rules, [
            r'"best", "standard" or "normal" practice, "how is it usually done", brainstorming → best-practice\.',
            r'"not sold on this", "is this how it\'s done", "would I need …" → best-practice, then examples\.',
            r'"get into the weeds", "dig into" → first principles and best-practice,'], "step 3.4")


class OneCheck(Check):
    PLAN = "27"
    GROUP = "task-4"

    def test_step_2_has_one_check_and_no_gates(self):
        """Slide 2 / Spec Behaviors: one check, what the research is for; a human gets one question with 2 to 4
        answers only when it is open; an agent caller gets an assumption; the three gates are gone."""
        body = step(self.require(SKILL), 2)
        self.note(body)
        self.assertContainsAll(flat(body), [
            r"Close one check before anything is researched",
            r"What the research is for\. Which decision, task or problem the findings will serve",
            r"A human caller is asked only while the check is open\. Ask one question with 2 to 4 concrete answers",
            r"When the request already closes the check, ask nothing",
            r"The Output Types are inferred in step 3",
            r"An agent caller is asked nothing\. Close an open check with an assumption",
            r"Never research while clarifying"], "step 2")
        self.assertNotRegex(body, r"(?i)\bgates?\b|lean hard|one at a time|confirm")

    def test_non_negotiable_keeps_its_wording_with_the_one_check(self):
        """How: "Ask only before the Research Agent starts" keeps its wording, with "the one check of step 2"."""
        self.assertIn("* **Ask only before the Research Agent starts.** A human caller is asked until the one check "
                      "of step 2 is closed. An agent caller is asked nothing. The Research Agent never asks the "
                      "user.", self.require(SKILL))


class SaveOutOfGit(Check):
    PLAN = "27"
    GROUP = "task-4"

    def test_step_4_adds_the_save_folder_to_git_exclude_before_the_run(self):
        """Slide 4 / How: in a git project, before a run that saves, the skill adds the save folder to
        .git/info/exclude if it is missing, and changes no tracked file."""
        body = step(self.require(SKILL), 4)
        line = flat(item(body, 5))
        self.note(line)
        self.assertContainsAll(line, [r"Make git skip the save folder when saving, in a git project only",
                                      r"before the Research Agent starts",
                                      r"add the save folder to \.git/info/exclude if it is not there yet",
                                      r"Change no tracked file"], "step 4.5")
        self.assertNotIn(".gitignore", body)

    def test_snippet_is_the_small_skills_snippet_with_the_save_folder(self):
        """Hard rule: the sh snippet is find-best-practice's, with research/ made the save folder `d`."""
        ours, theirs = snippet(step(self.require(SKILL), 4)), snippet(self.require(BEST))
        self.assertIsNotNone(ours, "step 4 has no sh block")
        lines = dedent(ours).splitlines()
        self.assertEqual(lines[0], "d='research/'")
        self.assertEqual("\n".join(lines[1:]).replace('"$d"', "'research/'"), dedent(theirs).rstrip("\n"))

    def run_snippet(self, code, folder):
        tmp = tempfile.mkdtemp()
        try:
            repo = os.path.join(tmp, "repo")
            git = lambda *a: subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, check=True)
            os.makedirs(repo)
            git("init", "-q")
            with open(os.path.join(repo, ".gitignore"), "w") as handle:
                handle.write("*.log\n")
            git("add", ".")
            git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
            exclude = os.path.join(repo, ".git", "info", "exclude")
            with open(exclude, "a") as handle:
                handle.write("no-newline-at-end")
            code = code.replace("d='research/'", "d='%s'" % folder)
            for _ in range(2):
                subprocess.run(["sh", "-c", code], cwd=repo, check=True)
            os.makedirs(os.path.join(repo, folder))
            with open(os.path.join(repo, folder, "01-x.md"), "w") as handle:
                handle.write("report\n")
            with open(exclude) as handle:
                lines = handle.read().splitlines()
            status = git("status", "--porcelain", "--untracked-files=all").stdout
            self.note("%s: exclude %r, status %r" % (folder, lines[-3:], status))
            self.assertEqual(lines.count(folder), 1, "%s is not listed exactly once" % folder)
            self.assertIn("no-newline-at-end", lines, "the last old line was joined to the save folder")
            self.assertEqual(status, "", "git status lists something")
            outside = os.path.join(tmp, "nogit")
            os.makedirs(outside)
            subprocess.run(["sh", "-c", code], cwd=outside, check=True,
                           env=dict(os.environ, GIT_CEILING_DIRECTORIES=tmp))
            self.assertEqual(os.listdir(outside), [], "it wrote something outside git")
        finally:
            shutil.rmtree(tmp)

    def test_snippet_keeps_the_save_folder_out_of_git(self):
        """Must-have 3: following the save step in a throwaway git project lists research/ (or the given folder)
        in .git/info/exclude once, git status shows nothing for a saved report, no tracked file changes, and
        outside git nothing is written."""
        code = snippet(step(self.require(SKILL), 4))
        self.assertIsNotNone(code, "step 4 has no sh block")
        for folder in ("research/", "notes/research/"):
            self.run_snippet(dedent(code), folder)


class BriefFiles(Check):
    PLAN = "27"
    GROUP = "task-4"

    def files_for(self, kind):
        """The files brief item 5 of SKILL.md step 5 lists for a part of this kind, as paths from the project
        root."""
        text = flat(item(step(self.require(SKILL), 5), 1))
        five = text[text.index("5. The absolute paths"):]
        if kind in SMALL:
            m = re.search(r"for %s,? (?:they are )?(\S+\.md) and (\S+\.md)" % re.escape(kind), five, re.I)
            self.assertIsNotNone(m, "item 5 names no files for %s" % kind)
            names = [m.group(1), m.group(2)]
        else:
            m = re.search(r"For every other type they are (\S+\.md) and (\S+\.md)", five)
            self.assertIsNotNone(m, "item 5 names no files for the other kinds")
            names = [n.replace("<type>", kind) for n in (m.group(1), m.group(2))]
        self.assertIn("this file, to source-rules.md", five)
        self.assertIn("playbooks/scope-<scope>.md for each Research Scope", five)
        rels = [os.path.normpath(os.path.join("skills/cross-research", n)).replace(os.sep, "/") for n in names]
        return rels + [RULES, PLAYBOOKS + "/scope-narrow.md"]

    def test_each_kind_gets_its_method_layout_rules_and_scope_file(self):
        """Spec Behaviors: a best-practice piece lists find-best-practice's method.md and template.md, an options
        piece research-options', any other kind conjure-<kind>.md and templates/<kind>.md, and every brief lists
        source-rules.md and a scope file. Every listed file exists."""
        missing = {}
        for kind in KINDS:
            files = self.files_for(kind)
            self.note("%-14s %r" % (kind, files))
            if kind in SMALL:
                self.assertEqual(files[:2], ["skills/%s/method.md" % SMALL[kind], "skills/%s/template.md" % SMALL[kind]])
            else:
                self.assertEqual(files[:2], ["%s/conjure-%s.md" % (PLAYBOOKS, kind),
                                             "%s/templates/%s.md" % (PLAYBOOKS, kind)])
            gone = [f for f in files if not os.path.isfile(path(f))]
            if gone:
                missing[kind] = gone
        self.assertEqual(missing, {}, "listed files that do not exist: %r" % missing)

    def test_small_skills_list_the_same_method_and_layout(self):
        """Plan How: a piece and a typed small skill run the same method: each small skill's brief lists its own
        method.md and template.md."""
        for kind, name in SMALL.items():
            brief = flat(self.require("skills/%s/SKILL.md" % name))
            self.assertContainsAll(brief, [r"method\.md in this folder", r"template\.md in this folder",
                                           r"\.\./cross-research/source-rules\.md"], name)

    def test_agent_brief_item_5_names_these_files(self):
        """How: AGENT.md item 5 names source-rules.md, each kind's method and layout, and method.md and
        template.md for best-practice and options; "one playbook per Output Type" is gone."""
        text = self.require(AGENT)
        five = next(l for l in text.splitlines() if l.startswith("5. **The absolute paths**"))
        self.note(five)
        self.assertContainsAll(five, [r"`source-rules\.md`", r"per Output Type its method and its layout",
                                      r"For `best-practice` and `options` these are the small skill's `method\.md` "
                                      r"and `template\.md`"], "AGENT.md item 5")
        self.assertNotIn("one playbook per Output Type", text)

    def test_one_report_with_no_repeats(self):
        """Demo 1 /cross-research tab / Spec Behaviors: a best-practice and an options piece are two parts; the
        best-practice one runs first and the options one reuses its Findings as Part <n>·F<k>."""
        skill = self.require(SKILL)
        self.assertContainsAll(flat(item(step(skill, 3), 8)), [
            r"When a request needs both best-practice and options on one topic, they are two parts with the same "
            r"Research Scope", r"The best-practice part runs first", r"reuses its camps instead of looking them up "
                                                                       r"again"], "step 3.8")
        self.assertIn("which `best-practice` findings pass into which `options` part", skill)
        self.assertIn("and which parts' Findings pass into which.", self.require(AGENT))
        rules = flat(self.require(RULES))
        self.assertContainsAll(rules, [
            r"or a best-practice part's Findings into an options part of the same scope \(read as the broad and the "
            r"narrow part\), the narrow part cites each one as Part <n>·F<k>",
            r"Output Shape gives, which is the layout file the brief lists for it \(templates/<type>\.md, or a small "
            r"skill's template\.md\)"], RULES)


class OldPlaybooksGone(Check):
    PLAN = "27"
    GROUP = "task-4"

    def test_three_playbooks_are_deleted(self):
        there = [g for g in GONE if os.path.exists(path("%s/%s" % (PLAYBOOKS, g)))]
        self.note("still there: %r" % there)
        self.assertEqual(there, [])

    def test_nothing_in_skills_or_agents_names_them(self):
        hits = []
        for top in ("skills", "agents"):
            for f in glob.glob(path(top) + "/**/*", recursive=True):
                if os.path.isfile(f) and not f.endswith(".pyc"):
                    with open(f, encoding="utf-8", errors="ignore") as handle:
                        text = handle.read()
                    hits += [(os.path.relpath(f, path("")), g) for g in GONE if g in text]
        self.note("pointers: %r" % hits)
        self.assertEqual(hits, [])


class OnlyTheseLinesChange(Check):
    PLAN = "27"
    GROUP = "task-4"

    def test_every_other_line_of_skill_and_agent_is_unchanged(self):
        """Spec Rules: apart from the lines this Task lists, SKILL.md and AGENT.md are word for word as before,
        in the same order."""
        bad = {}
        for rel, starts in CHANGED.items():
            text = self.require(rel)
            fence = snippet(step(text, 4)) if rel == SKILL else None
            drop = set(fence.splitlines()) | {"   ```sh", "   ```"} if fence else set()
            kept = [l for l in text.splitlines()
                    if l.strip() and l not in drop and not l.startswith(PLAN_23_LINE)
                    and not any(l.startswith(s) for s in starts)]
            now = sha("\n".join(kept))
            self.note("%s: %d kept lines, sha %s" % (rel, len(kept), now))
            if now != KEPT_SHA[rel]:
                bad[rel] = now
        self.assertEqual(bad, {}, "lines outside this Task's list changed: %r" % bad)


class StaysTheSame(Check):
    """Must-have 2: one Check per line of demo 04 slide 9, against the new text."""
    PLAN = "27"
    GROUP = "task-4"

    def test_1_research_runs_in_the_background(self):
        skill = flat(self.require(SKILL))
        self.assertContainsAll(skill, [r"Never research inline\. Every run goes through cross-research-chef in the "
                                       r"background", r"Spawn cross-research-chef once, as a background agent"], SKILL)
        self.assertRegex(self.require(AGENT), r"(?m)^background: true$")

    def test_2_a_fresh_agent_opens_every_link_and_drops_unbacked_claims(self):
        rules = flat(self.require(RULES))
        self.assertContainsAll(rules, [r"Start one fresh Link Checker", r"Open every link below with WebFetch",
                                       r"Drop a Finding when none of its links is ok"], RULES)

    def test_3_every_source_shows_its_kind_and_date_and_old_ones_are_marked(self):
        self.assertContainsAll(flat(self.require(RULES)), [
            r"Every source shows its kind \(primary, practitioner or forum\) and its date",
            r"A source dated more than 36 months before the run date is marked ⚠ stale"], RULES)

    def test_4_every_finding_has_a_confidence_label_and_a_guess_is_marked(self):
        self.assertContainsAll(flat(self.require(RULES)), [
            r"Every Finding has a confidence label", r"labelled Unsourced reasoning with confidence low, and is never "
                                                     r"presented as fact"], RULES)

    def test_5_pasted_notes_never_go_word_for_word_into_a_search(self):
        self.assertContainsAll(flat(self.require(SKILL)), [r"Text pasted into the brief as context is never sent "
                                                           r"verbatim in a web query"], SKILL)
        self.assertContainsAll(flat(self.require(AGENT)), [r"Pasted context never leaves the machine verbatim"], AGENT)

    def test_6_try_it_ends_with_a_yes_or_no_offer_of_cross_prototype(self):
        self.assertContainsAll(flat(item(step(self.require(SKILL), 3), 4)), [
            r'"try it", "build a quick version" → no type of its own', r"naming the question for /cross-prototype, "
                                                                        r"and ask the user yes or no",
            r"Never start it without a yes"], "step 3.4")

    def test_7_teach_me_is_turned_away_for_cross_teach(self):
        self.assertContainsAll(flat(step(self.require(SKILL), 1)), [
            r"A request to be taught, stop", r"a future /cross-teach will\. Start no Research Agent"], "step 1")

    def test_8_answer_principles_explanation_examples_keep_their_search_methods(self):
        bad = {}
        for k in KEPT:
            now = hashlib.sha256(h2_body(self.require("%s/conjure-%s.md" % (PLAYBOOKS, k)), "Steps").strip("\n")
                                 .encode("utf-8")).hexdigest()
            if now != STEPS_SHA[k]:
                bad[k] = now
        self.note("changed: %r" % bad)
        self.assertEqual(bad, {}, "## Steps changed")
        self.assertIn("For every other type they are `playbooks/conjure-<type>.md`", self.require(SKILL))

    def test_9_nothing_runs_or_offers_research(self):
        """The three research skills stay locked, the Research Agent never offers a door, and /cross-research
        offers neither small skill."""
        for rel in (SKILL, BEST, "skills/research-options/SKILL.md"):
            text = self.require(rel)
            self.assertEqual(len(re.findall(r"(?m)^disable-model-invocation: true$", text)), 1, rel)
            self.assertNotRegex(re.search(r"(?m)^description: (.*)$", text).group(1), r"\bUse (?:when|for)\b", rel)
        self.assertIn("and never offer one.", self.require(AGENT))
        offers = [l for l in self.require(SKILL).splitlines() if re.search(r"\boffer", l, re.I)]
        self.note("offer lines: %r" % offers)
        self.assertEqual(offers, [])


class NoResearchRun(Check):
    """Must-have 1: no test or Check runs /cross-research, find-best-practice or research-options."""
    PLAN = "27"
    GROUP = "task-4"

    STARTS_CLAUDE = re.compile(r"""\[\s*["']claude["']|["']claude -p\b""")

    def python_files(self):
        out = {}
        for f in glob.glob(os.path.join(path("test"), "**", "*.py"), recursive=True):
            if "__pycache__" not in f:
                with open(f, encoding="utf-8") as handle:
                    out[os.path.relpath(f, path("")).replace(os.sep, "/")] = handle.read()
        return out

    def test_no_check_starts_a_model_or_names_a_research_skill_in_a_command(self):
        """A Check file (test_*.py or *_checks.py) never starts the claude CLI, and no subprocess line in it
        names a research skill."""
        bad = []
        for rel, text in self.python_files().items():
            name = os.path.basename(rel)
            if not (name.startswith("test_") or name.endswith("_checks.py")):
                continue
            if self.STARTS_CLAUDE.search(text):
                bad.append((rel, "starts claude"))
            for line in text.splitlines():
                if re.search(r"subprocess\.|os\.system|Popen", line) and any(s in line for s in SKILLS):
                    bad.append((rel, line.strip()))
        self.note("bad: %r" % bad)
        self.assertEqual(bad, [])

    def test_scripts_that_start_a_model_are_manual_and_no_check_calls_them(self):
        """The scripts that do start the claude CLI are manual (run with python3 -m, not found by unittest), and
        no Check calls their run functions."""
        files = self.python_files()
        starters = sorted(rel for rel, t in files.items() if self.STARTS_CLAUDE.search(t))
        self.note("scripts that start claude: %r" % starters)
        for rel in starters:
            self.assertFalse(os.path.basename(rel).startswith("test_"), rel)
            self.assertNotRegex(files[rel], r"\((?:Check|unittest\.TestCase)\)", rel)
            module = rel[:-3].replace("/", ".")
            for other, text in files.items():
                alias = re.search(r"import %s(?: as (\w+))?|from [\w.]+ import %s(?: as (\w+))?"
                                  % (re.escape(module), re.escape(module.rsplit(".", 1)[1])), text)
                if not alias or other == rel:
                    continue
                name = alias.group(1) or alias.group(2) or module.rsplit(".", 1)[1]
                calls = re.findall(r"\b%s\.(main|run_\w+|judge_\w+)\(" % re.escape(name), text)
                self.note("%s imports %s as %s, run calls %r" % (other, rel, name, calls))
                self.assertEqual(calls, [], "%s calls a run function of %s" % (other, rel))


if __name__ == "__main__":
    unittest.main()
