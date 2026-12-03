"""Task 4.1: write /cross-prototype and its builder (plan/plan-4/task-1.md, task-1-demos/01-skill-files.spec.md and
.slides.html, and the plan's demos 01-03 and non-negotiables N1-N9, N12-N16 as the Task's spec maps them).

The five files are Markdown an agent follows, so each Check asserts the instruction text: a rule counts as stated
only when one paragraph or list item of the named file holds all of its parts (see `units`)."""
import os
import re
import unittest

from test.helpers.base import Check, read
from test.plan_4 import (AGENT, SHAPE_LOGIC, SHAPE_VISUAL, SKILL, TASK_1_FILES, TEMPLATE, body_under, flat,
                         frontmatter, headings, numbered_steps, table_rows)

PRINCIPLES = ["principle-clarify-first", "principle-exhaust-the-design-space", "principle-prefer-visual-explanation",
              "principle-demonstrate-understanding", "principle-laziness-protocol"]
TRIGGERS = ["prototype", "try it", "build a quick version", "how could we build", "show me options in code", "spike"]
# SKILL.md steps 1-9 (slide 2 of the Task demo): what each step must do, as regexes over that step's flat text.
STEPS = {
    1: [r"Caller:", r"Request:", r"Demo:", r"Context:", r"(stop|end)s?\b", r"Request:? is required|required"],
    2: [r"demo", r"/grill-what", r"missing|unclear", r"which demo"],
    3: [r"cross-prototype-chef", r"PROPOSE", r"brief"],
    4: [r"yes", r"no", r"change", r"REAL", r"DUMMY", r"size|lines", r"why"],
    5: [r"BUILD", r"approved|agreed"],
    6: [r"open", r"run command", r"output", r"REAL", r"DUMMY", r"REVISE"],
    7: [r"current plan", r"another plan", r"prototypes/", r"don'?t save", r"<nn>-<slug>", r"Verdict"],
    8: [r"link", r"specs?", r"how"],
    9: [r"\$TMPDIR/cross-prototype/<slug>/?|cross-prototype/<slug>", r"delet|remov"],
}


def units(text):
    """Paragraphs and list items of a Markdown file, each flattened (see test.plan_4.flat). A list item keeps
    its indented continuation lines; a table row is its own unit."""
    out, cur = [], []
    for line in (text or "").splitlines():
        starts_item = re.match(r"^\s*(\d+[a-z]?\.|[*-])\s+\S", line) or line.strip().startswith("|")
        if not line.strip() or starts_item or re.match(r"^#{1,6}\s", line):
            if cur:
                out.append(flat(" ".join(cur)))
            cur = [line] if line.strip() else []
            if line.strip().startswith("|") or re.match(r"^#{1,6}\s", line):
                out.append(flat(line))
                cur = []
        else:
            cur.append(line)
    if cur:
        out.append(flat(" ".join(cur)))
    return out


class Files(Check):
    PLAN = "4"
    GROUP = "task-1"

    def text(self, rel):
        return self.require(rel)

    def stated(self, rel, rule, *patterns):
        """Some paragraph or list item of `rel` matches every pattern. Records the matching unit as Evidence."""
        text = self.require(rel)
        hits = [u for u in units(text) if all(re.search(p, u, re.I) for p in patterns)]
        self.note("%s / %s / %r\n  -> %s" % (rel, rule, patterns, hits[0] if hits else "NOT STATED"))
        self.assertTrue(hits, "%s does not state %s (no paragraph or list item matches all of %r)" % (rel, rule, patterns))
        return hits

    # ---- the five files exist ----------------------------------------------------------------------------------
    def test_the_five_files_exist_and_are_not_empty(self):
        """Task Final State / demo slide 1: SKILL.md, templates/prototype-readme.md, playbooks/shape-logic.md,
        playbooks/shape-visual.md and agents/cross-prototype-chef/AGENT.md exist."""
        missing = [rel for rel in TASK_1_FILES if not (read(rel) or "").strip()]
        self.note("missing or empty: %r" % missing)
        self.assertEqual(missing, [], "Task 4.1 files missing or empty: %r" % missing)

    # ---- SKILL.md shape --------------------------------------------------------------------------------------
    def test_skill_frontmatter_name_description_triggers_and_model_invocation(self):
        """Task how: `name: cross-prototype`, a description holding the Q21 triggers, `disable-model-invocation:
        false`. Q21: not triggered by "demo" or "mockup"."""
        fm = frontmatter(self.text(SKILL))
        self.note("frontmatter: %r" % fm)
        self.assertEqual(fm.get("name"), "cross-prototype")
        self.assertEqual(fm.get("disable-model-invocation"), "false")
        desc = flat(fm.get("description", ""))
        self.assertContainsAll(desc, [re.escape(t) for t in TRIGGERS], "SKILL.md description")
        # Quoted phrases are triggers, except in a sentence that excludes them ("Not for "demo" or "mockup"").
        quoted = [q for sentence in re.split(r"(?<=[.;])\s", desc) if not re.search(r"\b(not|never)\b", sentence, re.I)
                  for q in re.findall(r'"([^"]+)"', sentence)]
        self.note("quoted trigger phrases: %r" % quoted)
        bad = [q for q in quoted if re.search(r"\b(demo|mock-?up)s?\b", q, re.I)]
        self.assertEqual(bad, [], "the description triggers on demo or mockup: %r" % bad)

    def test_skill_non_negotiables_on_top_then_steps_1_to_9_with_goals_and_steps(self):
        """Task demo spec Rules: Non-Negotiables at the top, then steps 1-9 as on slide 2, each with GOALS and
        STEPS, the same shape as skills/cross-research/SKILL.md."""
        text = self.text(SKILL)
        h2 = [t for _, t in headings(text, 2)]
        self.note("level-2 headings: %r" % h2)
        nn = next((i for i, t in enumerate(h2) if re.match(r"(?i)non-negotiables$", t)), None)
        self.assertIsNotNone(nn, "SKILL.md has no '## Non-Negotiables'")
        steps = numbered_steps(text)
        self.assertEqual([n for n, _, _ in steps], list(range(1, 10)), "SKILL.md does not have steps ## 1. to ## 9.")
        first_step = next(i for i, t in enumerate(h2) if re.match(r"^1\.\s", t))
        self.assertLess(nn, first_step, "Non-Negotiables do not come before step 1")
        lacking = [n for n, _, body in steps if not (re.search(r"^GOALS:", body, re.M) and re.search(r"^STEPS:", body, re.M))]
        self.assertEqual(lacking, [], "steps without GOALS: and STEPS: %r" % lacking)

    def test_skill_steps_do_what_slide_2_says(self):
        """Task demo slide 2: 1 take the input, 2 settle the what, 3 propose, 4 ask first, 5 build, 6 show and
        revise, 7 save question, 8 link or specs, 9 clean up."""
        steps = {n: flat(body) for n, _, body in numbered_steps(self.text(SKILL))}
        problems = []
        for n, needles in STEPS.items():
            body = steps.get(n, "")
            absent = [p for p in needles if not re.search(p, body, re.I)]
            self.note("step %d: missing %r" % (n, absent))
            if absent:
                problems.append("step %d lacks %r" % (n, absent))
        self.assertEqual(problems, [], "; ".join(problems))

    def test_skill_names_and_announces_the_five_principles(self):
        """Plan how Q20: SKILL.md names and announces (📖) the five principles."""
        text = self.text(SKILL)
        absent = [p for p in PRINCIPLES if p not in text]
        self.note("principles absent: %r" % absent)
        self.assertEqual(absent, [], "SKILL.md does not name %r" % absent)
        announce = [l for l in text.splitlines() if "📖" in l]
        self.note("📖 lines: %r" % announce)
        self.assertTrue(announce, "SKILL.md never says to announce a principle with 📖")
        # Each principle is announced: it is named in a paragraph or list item that carries the 📖 announcement.
        silent = [p for p in PRINCIPLES if not any(p in u and "📖" in u for u in units(text))]
        self.assertEqual(silent, [], "principles named without a 📖 announcement: %r" % silent)

    # ---- SKILL.md rules ---------------------------------------------------------------------------------------
    def test_step_1_input_labels_and_request_required(self):
        """Plan how Q2 / Task demo behavior 1 and example: exactly `Caller:` (agents only, first line), `Request:`
        (required), `Demo:` (one or more paths), `Context:`; no `Save:` or `Outputs:`; an empty Request: stops with
        "Request: is required" and nothing else runs."""
        self.stated(SKILL, "Caller: as the agent's first line", r"Caller:", r"first line", r"agent")
        self.stated(SKILL, "Request: required, stop otherwise", r"Request:", r"required", r"stop")
        self.stated(SKILL, "Demo: optional, one or more paths", r"Demo:", r"one or more|paths")
        self.stated(SKILL, "Context: optional, pasted in", r"Context:", r"optional|pasted")
        bad = [u for u in units(self.text(SKILL)) if re.search(r"\b(Save|Outputs):", u)
               and not re.search(r"\b(no|never|not)\b", u, re.I)]
        self.note("units using a Save:/Outputs: label: %r" % bad)
        self.assertEqual(bad, [], "SKILL.md takes a Save: or Outputs: label")

    def test_every_caller_gets_the_same_flow(self):
        """Plan rule Callers / demo 01 rules: a person typing /cross-prototype, /grill-how, /grill-how-with-docs (through
        /grill-how), any agent with a Caller: line, and /cross-execute; every caller follows the same flow."""
        text = flat(self.text(SKILL))
        self.assertContainsAll(text, [r"/grill-how\b", r"/grill-how-with-docs", r"/cross-execute", r"Caller:",
                                      r"person|user|typed"], SKILL)
        self.stated(SKILL, "the same flow for every caller", r"(every|any|all|whoever).{0,40}caller|caller.{0,60}(same|never chang|does not chang)",
                    r"same|never chang|does not chang")

    def test_n1_nothing_built_before_a_persons_yes_whoever_called(self):
        """N1 / plan rule Ask first / demo 01: nothing is built until a person says yes, whoever called it (an agent
        caller still gets a person's yes)."""
        self.stated(SKILL, "nothing built before a person's yes", r"(nothing|never|no (file|option|code)).{0,80}(buil|writ)",
                    r"yes", r"person|user|human")
        self.stated(SKILL, "the yes is a person's even for an agent caller", r"yes", r"person|user|human",
                    r"agent|caller|whoever|any caller")

    def test_no_at_ask_first_builds_and_saves_nothing(self):
        """Demo 01 behaviors 2 and 4 / example 4: when the person does not say yes to the proposed options (no, "not now"),
        nothing is built and nothing is saved."""
        self.stated(SKILL, "a no at ask-first builds and saves nothing", r"\bno\b|not now|does not say yes|declin",
                    r"nothing (is )?built|build(s)? nothing|no build", r"nothing (is )?saved|sav(e|es) nothing|no save|not saved")

    def test_n14_ask_first_message_contents_and_add_or_drop(self):
        """N14 / Task demo behavior 2 / demo 01 rule: the ask-first message names each option, REAL/DUMMY per
        option, a size estimate (lines and files), a one-line why N, any new dependency, and yes / no / change; the
        person can add or drop options before the build."""
        body = flat(dict((n, b) for n, _, b in numbered_steps(self.text(SKILL))).get(4, ""))
        self.note("step 4: %s" % body)
        self.assertContainsAll(body, [r"each option|every option|option", r"REAL", r"DUMMY", r"lines", r"files",
                                      r"why.{0,30}(number|\bN\b|that many|how many|options)", r"one[- ]line",
                                      r"(new )?dependenc|package|API key", r"yes ?/ ?no ?/ ?change",
                                      r"\badd\b", r"\bdrop\b|remove"], "SKILL.md step 4 (ask first)")

    def test_n12_new_dependency_named_in_ask_first(self):
        """N12: only already-installed tools and CDN scripts; any new package, API key or external service is named in
        the ask-first message and covered by its yes."""
        self.stated(SKILL, "new package / API key / service named in the ask-first message",
                    r"package|dependenc", r"API key|external service|service", r"ask-first|ask first|proposal|message")
        self.stated(SKILL, "only installed tools and CDN scripts", r"installed", r"CDN")

    def test_n6_what_from_demo_never_changed_conflict_raised(self):
        """N6 / plan rule What / demo 01: with a demo, the demo fixes the what and is never changed; a conflict is
        raised to the person, not resolved silently."""
        self.stated(SKILL, "the demo's what is never changed", r"demo", r"what", r"never (chang|edit)|not (chang|edit)|unchanged")
        self.stated(SKILL, "a conflict with the demo is raised to the person", r"conflict", r"demo",
                    r"raise|ask|tell|person|user")

    def test_what_without_demo_runs_grill_what_into_readme_only(self):
        """Plan rule What / demo 01 behavior 3: with no demo, /grill-what runs first and its result goes into the
        README only."""
        self.stated(SKILL, "no demo -> /grill-what first", r"no demo|without a demo|demo is not given|no `?Demo",
                    r"/grill-what")
        self.stated(SKILL, "the /grill-what result goes into the README only", r"/grill-what",
                    r"README", r"\bonly\b")

    def test_missing_or_unclear_demo_stops_and_asks_and_builds_nothing(self):
        """Plan rule What / demo 01 behavior 5 and example: a referenced demo that is missing or unclear -> stop,
        ask which demo was meant, build nothing."""
        self.stated(SKILL, "missing demo -> stop and ask, build nothing", r"missing|does not exist|can'?t find|unclear",
                    r"which demo|which (one|file)", r"stop|nothing|never build|no build|builds? nothing")

    def test_approaches_found_first_and_never_cross_research(self):
        """Plan rule Approaches / N8: when asked for options or the usual way is unknown, it finds how the thing is
        typically built before proposing; /cross-prototype never calls /cross-research."""
        self.stated(SKILL, "the usual approaches are found before proposing", r"usual|typically|how .{0,30}(is|are) (usually|typically) built|approaches",
                    r"before|first")
        self.stated(SKILL, "the lookup runs when options are asked for or the usual way is unknown",
                    r"options", r"unknown|not known|isn'?t known|is not clear")
        for rel in (SKILL, AGENT):
            self.stated(rel, "never calls /cross-research (N8)", r"never|not|no\b", r"/?cross-research")
            text = self.require(rel)
            # A path or shape reference ("like skills/cross-research/SKILL.md", "mirrors cross-research-chef") is not a call.
            calls = [u for u in units(text) if re.search(r"(?<!skills/)cross-research(?!-chef|/)", u) and
                     not re.search(r"\b(never|not|no|don'?t|without)\b", u, re.I) and
                     not re.search(r"\b(like|same shape|shaped like|mirrors?|as in)\b", u, re.I)]
            self.note("%s units naming cross-research without a negation: %r" % (rel, calls))
            self.assertEqual(calls, [], "%s mentions /cross-research outside a never-call rule: %r" % (rel, calls))

    def test_n3_n15_code_only_in_scratch_or_prototypes_and_runs_read_only(self):
        """N3 / N15 / plan rule Never (SKILL.md and AGENT.md): prototype code never goes into the project's real source;
        the builder writes only in $TMPDIR/cross-prototype/<slug>/ and saved copies go only to a prototypes/ folder; a
        running option may read real project files but never writes to them."""
        for rel in (SKILL, AGENT):
            self.stated(rel, "scratch folder $TMPDIR/cross-prototype/<slug>/", r"\$TMPDIR/cross-prototype/<slug>")
            self.stated(rel, "a running option reads but never writes project files", r"read", r"never writ|not writ|no writ",
                        r"project|real")
        self.stated(SKILL, "never in the real source, only prototypes/ or scratch", r"real source|project'?s source|source",
                    r"prototypes/", r"never|only")

    def test_n5_every_option_runs_and_the_decided_part_is_real(self):
        """N5 / plan rule Real code (AGENT.md and both playbooks): every option has code that runs; what is compared or
        decided is REAL; already decided or unrelated parts may be DUMMY; a prototype where nothing runs is never
        presented."""
        for rel in (AGENT, SHAPE_LOGIC, SHAPE_VISUAL):
            self.stated(rel, "every option runs", r"(every|each) option", r"code that runs|\bruns\b")
            self.stated(rel, "the compared/decided part is REAL", r"REAL", r"compar|decid")
            self.stated(rel, "decided or unrelated parts may be DUMMY", r"DUMMY", r"decided|unrelated")
        self.stated(AGENT, "nothing runs -> never presented", r"nothing runs|does not run|doesn'?t run|no code runs",
                    r"never|not")

    def test_n7_size_limit_and_how_it_is_counted(self):
        """N7 / plan rule Size / how Q16 (AGENT.md and both playbooks): at most 600 non-blank code lines and at most 5
        files per option, a hard limit unless the person asked for more; counted across the option's code files,
        excluding README.md and sample data; reported after every build and revision."""
        for rel in (AGENT, SHAPE_LOGIC, SHAPE_VISUAL):
            self.stated(rel, "at most 600 non-blank code lines and 5 files", r"600", r"non-blank", r"\b5\b|five", r"files?")
        self.stated(AGENT, "a hard limit unless the person asked for more", r"hard limit|hard", r"asked for more|unless")
        self.stated(AGENT, "README.md and sample data excluded from the count", r"README", r"sample data", r"exclud|not count|except")
        self.stated(AGENT, "size reported after every build and revision", r"size|lines", r"report", r"build", r"revis")

    def test_output_and_one_line_run_command_per_option(self):
        """Plan rule Output: each option produces output when possible and visual output when possible (algorithm
        comparisons may be code only), and has a one-line run command."""
        self.stated(AGENT, "a one-line run command per option", r"one-line|single-line|one line", r"run command|command")
        logic, visual = self.text(SHAPE_LOGIC), self.text(SHAPE_VISUAL)
        self.stated(SHAPE_LOGIC, "terminal output", r"terminal")
        self.stated(AGENT, "output when possible, visual output when possible", r"output", r"visual|page",
                    r"when (it is )?possible|where possible|if possible")
        self.stated(SHAPE_VISUAL, "a page per option or a switcher", r"page", r"switch|one page per option|per option")
        self.assertTrue(logic and visual)

    def test_revise_loop_until_verdict_and_reject_all(self):
        """Plan rule Revise loop / demo 02: revises on request, including higher fidelity, until the person approves an
        option or rejects them all; on reject-all nothing is kept, it says so, and the save question is not asked."""
        self.stated(SKILL, "revise until approval or reject-all", r"revis|REVISE", r"approv", r"reject")
        self.stated(SKILL, "fidelity can be raised in the revise loop", r"fidelity|more real code",
                    r"revis|REVISE|option|ask")
        self.stated(SKILL, "reject-all: nothing kept, said, no save question", r"reject", r"nothing (is )?kept|keep nothing",
                    r"save question|not ask|no save")
        self.stated(SKILL, "reject-all: it says nothing was kept", r"reject", r"\b(say|says|tell|tells|report|reports)\b",
                    r"nothing (is |was )?kept")

    def test_n2_save_question_after_every_approval_four_answers_in_order(self):
        """N2 / plan rule Save question: after every approval, every time, including outside a plan, it asks with
        exactly four answers in this order: current plan, another plan, project prototypes/, don't save."""
        hits = self.stated(SKILL, "the save question after every approval", r"every approval|after (each|every)|every time",
                           r"current plan")
        ok = [u for u in units(self.text(SKILL)) if re.search(
            r"current plan.*another plan.*(project )?`?prototypes/`?.*don'?t save", u, re.I)]
        self.note("four answers in order: %r" % ok)
        self.assertTrue(ok, "no unit lists the four answers in order: current plan, another plan, project prototypes/, don't save")
        self.stated(SKILL, "asked even outside a plan", r"outside (a|any) plan|not (run )?(in|from) a plan|no plan is (open|in use|involved)",
                    r"save question|ask|every")
        exact = [u for u in ok if re.search(r"(exactly|only) (four|4)|four answers|4 answers", u, re.I)]
        self.note("units naming exactly four answers: %r" % exact)
        self.assertTrue(exact, "the save question is not said to have exactly four answers")
        self.assertTrue(hits)

    def test_saved_folder_layout_numbering_and_n13_option_folders(self):
        """Plan rule Saved folder / how Q5, Q6 / N13 (SKILL.md and README template): plan/plan-<id>/prototypes/<nn>-<slug>/
        or prototypes/<nn>-<slug>/ at the project root, README.md plus one folder per option, unpicked ones too; <nn> is
        the next free two-digit number from 01; option folders are option-<letter>-<slug>/, lettered in ask-first
        order."""
        self.stated(SKILL, "the plan target", r"plan/plan-<id>/prototypes/<nn>-<slug>")
        self.stated(SKILL, "the project target", r"(^|[^/])prototypes/<nn>-<slug>", r"project")
        self.stated(SKILL, "<nn> is the next free two-digit number from 01", r"<nn>|nn", r"next free|next unused", r"01")
        self.stated(SKILL, "every option kept, the unpicked ones too",
                    r"unpicked|not picked|not chosen|rejected options",
                    r"too|also|as well|includ|every option|all options|kept|saved|cop")
        for rel in (SKILL, TEMPLATE):
            self.stated(rel, "option-<letter>-<slug>/ folders (N13)", r"option-<letter>-<slug>")
        self.stated(SKILL, "lettered in ask-first order", r"letter", r"order")

    def test_n4_plan_link_or_specs_appended_to_the_picked_plans_how_only(self):
        """N4 / plan rule Plan link / how Q18: after saving into a plan it asks "link or specs?"; link adds one how line
        pointing to the folder; specs add how lines drawn from it, each naming folder and option; appended to the
        picked plan's how list only, each line ending (from prototype plan/plan-<id>/prototypes/<nn>-<slug>, option <X>);
        no other plan or field is edited; project prototypes/ or don't save touches no plan."""
        self.stated(SKILL, "link or specs?", r"link or specs")
        self.stated(SKILL, "link adds one how line", r"\blink\b", r"one", r"how")
        self.stated(SKILL, "specs add how lines naming folder and option", r"specs?", r"option", r"folder|prototypes/")
        self.stated(SKILL, "the line suffix", re.escape("(from prototype plan/plan-<id>/prototypes/<nn>-<slug>, option <X>)"))
        self.stated(SKILL, "only the picked plan, only appended to its how list", r"(only|never).{0,80}(picked|chosen) plan|(picked|chosen) plan.{0,80}only",
                    r"how")
        self.stated(SKILL, "append only", r"append")

    def test_step_6_shows_pages_run_commands_output_and_real_dummy(self):
        """How Q17 / Task demo behavior 3: the main agent opens every option that has a page, pastes each run command
        and a short output excerpt, and lists the REAL and DUMMY parts."""
        self.stated(SKILL, "opens every option with a page", r"open", r"page")
        self.stated(SKILL, "pastes run commands and an output excerpt", r"run command", r"output|excerpt")

    def test_step_7_copies_scratch_to_prototypes_and_fills_the_verdict(self):
        """Task demo behavior 4: on approval and a save answer other than don't save, the scratch option folders are
        copied to <target>/prototypes/<nn>-<slug>/ and the README's Verdict is filled in."""
        self.stated(SKILL, "copy scratch to prototypes/<nn>-<slug>/", r"cop(y|ies)", r"prototypes/<nn>-<slug>")
        self.stated(SKILL, "fill the README verdict", r"Verdict", r"README|fill")

    def test_step_9_cleans_scratch_when_nothing_is_kept(self):
        """Task demo behavior 5 / plan how preference: when nothing is kept (every option rejected, or don't save), the
        scratch folder is deleted at the end of the run."""
        self.stated(SKILL, "scratch deleted when nothing is kept", r"cross-prototype/<slug>|scratch", r"delet|remov",
                    r"nothing (is )?kept|don'?t save|reject")

    def test_project_prototypes_or_dont_save_touches_no_plan(self):
        """Demo 02 behaviors 4 and 5: saved to project prototypes/ -> prototypes/<nn>-<slug>/ at the project root and no
        plan file is touched; don't save -> nothing saved and no plan file touched."""
        self.stated(SKILL, "project prototypes/ touches no plan", r"project", r"prototypes/",
                    r"no plan|not (touch|edit|change)|never (touch|edit|change)")
        self.stated(SKILL, "don't save touches no plan and saves nothing", r"don'?t save",
                    r"nothing (is )?saved|no plan|not (touch|edit|change)|never (touch|edit|change)")

    def test_demo_03_approaches_list_link_or_specs_drafts_and_demo_skips_grill_what(self):
        """Demo 03 behaviors 3, 4 and 9: with a demo, /grill-what is skipped; the usual approaches are shown as a list with
        a rough size (S/M/L) and any drawback before anything is built; at "link or specs?" a draft of both how texts is
        shown."""
        self.stated(SKILL, "a demo skips /grill-what", r"demo", r"/grill-what", r"skip|not run|never run|instead of|without")
        hits = [u for rel in (SKILL, AGENT) for u in units(self.require(rel))
                if re.search(r"S ?/ ?M ?/ ?L", u) and re.search(r"drawback", u, re.I)]
        self.note("approaches list with S/M/L and drawbacks: %r" % hits)
        self.assertTrue(hits, "neither SKILL.md nor AGENT.md lists approaches with an S/M/L size and drawbacks")
        self.stated(SKILL, "link or specs shows a draft of both how texts", r"link or specs", r"draft", r"both")

    def test_number_of_options_from_cost_and_truly_different_approaches(self):
        """Plan rule Options: the agent decides how many options from cost and from how many truly different approaches
        exist (SKILL.md or AGENT.md)."""
        hits = [u for rel in (SKILL, AGENT) for u in units(self.require(rel))
                if re.search(r"how many|number of options|\bN\b", u) and re.search(r"cost", u, re.I)
                and re.search(r"(truly |really )?different|distinct", u, re.I)]
        self.note("units: %r" % hits)
        self.assertTrue(hits, "neither file says the number of options follows from cost and how many truly different "
                              "approaches exist")

    def test_agent_propose_returns_options_sizes_real_dummy_why_n_and_dependencies(self):
        """Task demo slide 3: PROPOSE looks up the usual approaches and returns the options, their sizes, REAL/DUMMY, why N
        and any new dependencies."""
        self.stated(AGENT, "what PROPOSE returns", r"PROPOSE", r"option", r"size|lines", r"REAL", r"DUMMY",
                    r"why", r"dependenc")

    def test_algorithm_comparisons_may_be_code_only(self):
        """Plan rule Output: a comparison of algorithms may be code only (no page)."""
        hits = [u for rel in (SHAPE_LOGIC, AGENT) for u in units(self.require(rel))
                if re.search(r"algorithm|compar", u, re.I) and re.search(r"code only|no page|without a page|terminal only", u, re.I)]
        self.note("units: %r" % hits)
        self.assertTrue(hits, "neither shape-logic.md nor AGENT.md says an algorithm comparison may be code only")

    # ---- AGENT.md -------------------------------------------------------------------------------------------
    def test_agent_frontmatter_mirrors_cross_research_chef(self):
        """Task how / plan how Q11: name, description, model: opus, effort: medium, background: true."""
        fm = frontmatter(self.text(AGENT))
        self.note("frontmatter: %r" % fm)
        self.assertEqual(fm.get("name"), "cross-prototype-chef")
        self.assertTrue(fm.get("description"), "AGENT.md has no description")
        self.assertEqual((fm.get("model"), fm.get("effort"), fm.get("background")), ("opus", "medium", "true"))

    def test_agent_brief_five_items_in_order_and_incomplete_brief_reported(self):
        """How Q14 / Task demo slide 3: the brief holds Request; the what (demo paths or the /grill-what result);
        Context; the scratch folder; absolute paths to SKILL.md, both playbooks and the README template. The approved
        option list comes with the BUILD resume. An incomplete brief is reported, not guessed."""
        text = self.text(AGENT)
        items = [flat(l) for l in text.splitlines() if re.match(r"^\s*(\d+\.|[*-])\s+\S", l)]
        brief = [r"Request", r"what|demo|/grill-what", r"Context", r"scratch", r"absolute path"]
        run = None
        for i in range(len(items) - 4):
            if all(re.search(brief[k], items[i + k], re.I) for k in range(5)):
                run = items[i:i + 5]
                break
        self.note("five consecutive brief items: %r" % run)
        self.assertIsNotNone(run, "AGENT.md does not list the five brief items in order")
        self.assertContainsAll(run[4], [r"SKILL\.md", r"shape-logic", r"shape-visual", r"prototype-readme"],
                               "the brief's absolute-paths item")
        self.stated(AGENT, "incomplete brief reported, not guessed", r"incomplete|missing", r"report|stop|return",
                    r"guess")
        self.stated(AGENT, "approved list in the BUILD resume", r"BUILD", r"approved|list")

    def test_agent_three_phases_resumed_with_send_message(self):
        """How Q1, Q13 / slide 3: one builder per run, resumed with SendMessage for each phase: PROPOSE (look up
        approaches, return the proposal), BUILD (build in scratch, report run commands, output and sizes), REVISE
        (change only what was asked, report again)."""
        text = self.text(AGENT)
        self.assertContainsAll(text, [r"PROPOSE", r"BUILD", r"REVISE", r"SendMessage"], AGENT, flags=0)
        self.stated(AGENT, "REVISE changes only what was asked", r"REVISE|revis", r"only", r"asked")

    def test_n9_web_search_with_own_terms_and_sources_listed(self):
        """N9 / how Q4: the builder web-searches with its own rephrased terms, never pasted context sent as-is, and lists
        sources under "Approaches considered"."""
        self.stated(AGENT, "pasted context never sent as-is in a web query", r"context", r"never|not", r"search|quer")
        self.stated(AGENT, "own rephrased search terms", r"own|rephras", r"search|terms|quer")
        self.stated(AGENT, "sources under Approaches considered", r"Approaches considered", r"source")

    def test_agent_rules_read_project_write_scratch_never_ask_never_edit(self):
        """How Q15 / slide 3 rules: may read any project file; writes only in its scratch folder; never asks the user
        (ends with a question the main agent relays); never edits the project; N12 installs only into scratch, never
        globally."""
        self.stated(AGENT, "writes only in scratch", r"writ", r"only", r"scratch")
        self.stated(AGENT, "never asks the user", r"never ask|does not ask|not ask", r"user|person")
        self.stated(AGENT, "never edits the project", r"never|not", r"edit|chang|writ", r"project")
        self.stated(AGENT, "installs only into scratch, never globally (N12)", r"install", r"scratch", r"global")

    # ---- the README template ----------------------------------------------------------------------------------
    def test_template_has_exactly_the_slide_5_sections_in_order(self):
        """Task demo slide 5 / spec Rules / plan rule Saved folder: # Prototype: <how question>; Question:, Demo:,
        Called by: lines; ## What (only with no demo); ## Approaches considered (Approach | Size | Built? | Why / why
        not, plus sources); ## Options (Option | Folder | Run | REAL | DUMMY | Lines / files); ## Verdict (Picked, Why,
        Plan link: link | specs | none)."""
        text = self.text(TEMPLATE)
        h = headings(text)
        self.note("headings: %r" % h)
        self.assertTrue(h and h[0][0] == 1 and re.match(r"^Prototype:\s*<", h[0][1]), "the template does not start with "
                        "'# Prototype: <how question>'")
        h2 = [re.sub(r"\s*\(.*\)$", "", t).strip() for lvl, t in h if lvl == 2]
        self.assertEqual(h2, ["What", "Approaches considered", "Options", "Verdict"],
                         "the template's sections are not exactly What, Approaches considered, Options, Verdict")
        head = text.split("\n## ")[0]
        self.assertContainsAll(head, [r"^Question:", r"^Demo:", r"^Called by:"], "the template's header lines",
                               flags=re.M)
        what = [t for lvl, t in h if lvl == 2 and t.startswith("What")][0] + (body_under(text, r"^What", 2) or "")
        self.assertRegex(what, r"(?i)no demo|only", "## What does not say it is only for a run with no demo")
        approaches = [r for r in table_rows(body_under(text, r"^Approaches considered", 2)) if r]
        self.assertTrue(approaches, "## Approaches considered has no table")
        self.assertEqual([flat(c).lower() for c in approaches[0]], ["approach", "size", "built?", "why / why not"])
        self.assertRegex(body_under(text, r"^Approaches considered", 2), r"(?i)source", "no place for sources")
        options = [r for r in table_rows(body_under(text, r"^Options", 2)) if r]
        self.assertTrue(options, "## Options has no table")
        self.assertEqual([flat(c).lower() for c in options[0]], ["option", "folder", "run", "real", "dummy", "lines / files"])
        verdict = flat(body_under(text, r"^Verdict", 2))
        self.assertContainsAll(verdict, [r"Picked:", r"Why:", r"Plan link:", r"link", r"specs", r"none"], "## Verdict")

    # ---- the two shape playbooks ------------------------------------------------------------------------------
    def test_shape_logic_one_folder_one_command_shared_sample_terminal_output(self):
        """Slide 4 / Task demo example: for algorithms, data flow, back-end choices; one folder per option, one run
        command; prints its output to the terminal on a sample input; the same sample input for every option; python3
        standard library or what is already installed."""
        text = flat(self.text(SHAPE_LOGIC))
        self.assertContainsAll(text, [r"algorithm", r"one folder|folder per option", r"run command",
                                      r"terminal", r"same sample input|same (sample )?input", r"python3",
                                      r"standard library|stdlib", r"installed"], SHAPE_LOGIC)

    def test_n16_shape_visual_local_or_stdlib_server_chrome_and_safari(self):
        """N16 / slide 4: one page per option or one page with a variant switcher; opens as a local file or through a
        standard-library python3 server; works in current Chrome and Safari on macOS; a log as well when there is
        behavior behind the page."""
        text = flat(self.text(SHAPE_VISUAL))
        self.assertContainsAll(text, [r"page", r"switch", r"local file|file://", r"python3",
                                      r"standard[- ]library|stdlib", r"Chrome", r"Safari", r"macOS", r"\blog\b"],
                               SHAPE_VISUAL)

    def test_builder_reads_only_the_playbook_for_its_shape(self):
        """Slide 4: the builder reads only the playbook for the shape it is building."""
        self.stated(AGENT, "reads only the matching shape playbook", r"shape-logic", r"shape-visual",
                    r"\bonly\b.{0,60}(playbook|shape)|(playbook|shape).{0,60}\bonly\b")
        self.stated(AGENT, "code or algorithm options use shape-logic", r"shape-logic", r"algorithm|logic|code|terminal")
        self.stated(AGENT, "options with a page use shape-visual", r"shape-visual", r"page|visual")


if __name__ == "__main__":
    unittest.main()
