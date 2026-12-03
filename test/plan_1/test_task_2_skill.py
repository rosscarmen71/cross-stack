"""Task 1.2: the skill file (plan/plan-1/task-2.md, task-2-demos/01-skill-file.spec.md, demos/01 and 02 specs).

The skill is Markdown an agent follows, so its observable surface is the instruction text: each Check asserts
that the step an agent reads tells it to do what the spec requires.
"""
import re
import unittest

from test.helpers.base import Check, section
from test.plan_1 import AVOID, OUTPUT_TYPES, PLAYBOOKS, SKILL, frontmatter, list_items, names_brief_in_order
from test.plan_4 import SEVEN_TYPES

STEPS = ["1. Take The Input", "2. Clarify", "3. Split Into Parts", "4. Check Earlier Results", "5. Build The Brief",
         "6. Start The Research Agent", "7. Return The Findings"]
HEADINGS = ["Goal", "Non-Negotiables", "Input", "Output"] + STEPS
TRIGGERS = [r"I don['’]t know what to do", r"not sure", r"not sold on this", r"get into the weeds",
            r"come up with examples", r"explain", r"research", r"what does this mean"]


class SkillFile(Check):
    PLAN = "1"
    GROUP = "task-2"

    def skill(self):
        return self.require(SKILL)

    def step(self, n):
        body = section(self.skill(), r"^%s$" % re.escape(STEPS[n - 1]), level=2)
        self.note("## %s:\n%s" % (STEPS[n - 1], body))
        self.assertIsNotNone(body, "%s has no '## %s' section" % (SKILL, STEPS[n - 1]))
        return body

    def test_guard_frontmatter_name_and_model_invocation_stay(self):
        text = self.skill()
        pairs, _ = frontmatter(text)
        self.note("frontmatter: %r" % pairs)
        self.assertEqual(dict(pairs).get("name"), "cross-research")
        self.assertEqual(len(re.findall(r"^disable-model-invocation: false$", text, re.M)), 1,
                         "disable-model-invocation: false is not set exactly once")

    def test_description_names_sourced_findings_triggers_and_excludes_teach_me(self):
        desc = dict(frontmatter(self.skill())[0]).get("description", "")
        self.note("description: %r" % desc)
        self.assertNotRegex(desc, r"TODO", "description still has a TODO")
        self.assertContainsAll(desc, [r"finding", r"sourc", r"Output Types?"] + TRIGGERS, "description")
        teach = [c for c in re.split(r"(?<=[.;])\s", desc) if re.search(r"teach me", c, re.I)]
        self.note("teach-me clauses: %r" % teach)
        self.assertTrue(any(re.search(r"\b(not|never|n['’]t)\b", c, re.I) for c in teach),
                        "description does not say 'teach me' requests are not for this skill")

    def test_no_todo_and_at_most_200_lines(self):
        text = self.skill()
        lines = text.count("\n") + (0 if text.endswith("\n") else 1)
        todos = len(re.findall(r"TODO", text))
        self.note("lines: %d, TODO count: %d" % (lines, todos))
        self.assertEqual(todos, 0, "TODO markers left")
        self.assertLessEqual(lines, 200, "more than 200 lines")

    def test_sections_in_order_each_numbered_with_goals_and_steps(self):
        text = self.skill()
        heads = re.findall(r"^## (.+?)\s*$", text, re.M)
        self.note("## headings: %r" % heads)
        self.assertEqual(heads, HEADINGS, "the ## sections are not exactly %r in this order" % HEADINGS)
        for name in STEPS:
            body = section(text, r"^%s$" % re.escape(name), level=2) or ""
            ok = re.search(r"^GOALS:", body, re.M) and re.search(r"^STEPS:", body, re.M)
            self.note("%s: GOALS and STEPS %s" % (name, "present" if ok else "MISSING"))
            self.assertTrue(ok, "## %s lacks GOALS: or STEPS:" % name)

    def test_states_absolute_path_and_agent_definition_path_go_into_every_agent_prompt(self):
        text = self.skill()
        lines = [l for l in re.split(r"\n\s*\n", text) if re.search(r"absolute path", l, re.I)
                 and re.search(r"every (prompt|agent)", l, re.I)]
        self.note("paragraphs: %r" % lines)
        self.assertTrue(lines, "no line says this file's absolute path goes into every agent prompt")
        self.assertTrue(any("../../agents/<name>/AGENT.md" in l for l in lines),
                        "the agent definition path ../../agents/<name>/AGENT.md is not given with it")

    def test_input_lists_exactly_the_five_labels_with_their_rules(self):
        body = section(self.skill(), r"^Input$", level=2)
        self.note("## Input:\n%s" % body)
        self.assertIsNotNone(body, "no ## Input section")
        labels = re.findall(r"(?:`|\*\*)([A-Z][A-Za-z-]*:)(?:[^`*\n]*)(?:`|\*\*)", body)
        self.note("labels: %r" % labels)
        self.assertEqual(sorted(set(labels)), sorted(["Caller:", "Request:", "Context:", "Outputs:", "Save:"]),
                         "Input labels are not exactly Caller:, Request:, Context:, Outputs:, Save:")
        def line(label):
            hits = [l for l in re.split(r"\n(?=\s*([*-]|\d+\.)\s)|\n\s*\n", body)
                    if l and re.search(r"(`|\*\*)%s" % re.escape(label), l)]
            self.note("%s -> %r" % (label, hits))
            return " ".join(hits)
        self.assertContainsAll(line("Caller:"), [r"agent", r"first line", r"(no|absent|without|missing).*human|"
                                                 r"human.*(no|absent|without|missing)"], "Caller: rule")
        self.assertContainsAll(line("Request:"), [r"required"], "Request: rule")
        self.assertContainsAll(line("Context:"), [r"optional", r"past", r"never.*path|path.*never|not.*path"],
                               "Context: rule")
        self.assertContainsAll(line("Outputs:"), [r"optional", r"infer", r"never (drop|remov)|kept|keep"],
                               "Outputs: rule")
        self.assertContainsAll(line("Save:"), [r"optional|default", r"\bno\b", r"research/"], "Save: rule")

    def test_step_1_stops_on_teach_me_naming_cross_teach_and_on_missing_request(self):
        body = self.step(1)
        self.assertContainsAll(body, [r"teach", r"/cross-teach", r"stop", r"Request:?.*(missing|absent|no |empty)|"
                                      r"(missing|absent|no |empty).*Request", r"required"], "step 1")

    def test_step_2_names_the_three_gates_and_branches_on_the_caller(self):
        body = self.step(2)
        self.assertContainsAll(body, [
            r"three gates|gates?",
            r"decision|task|problem", r"broad",                      # gate 1
            r"Output Types?.*confirm|confirm.*Output Types?",       # gate 2
            r"already knows|ruled out",                             # gate 3
            r"human", r"ask", r"open",
            r"agent caller|Caller:", r"(ask|asks) nothing|no questions", r"assumptions", r"closed",
        ], "step 2")

    def test_step_3_defines_scope_by_outcome_and_lists_the_eight_output_types_once(self):
        """Altered for plan 4 (plan/plan-4.md rule: /cross-research lists 7 Output Types, `prototypes` is gone): step 3
        lists exactly the 7 remaining types once each; a `prototypes` item is now an extra type. The method name is
        kept so plan 1's Coverage Map still finds it."""
        body = self.step(3)
        self.assertContainsAll(body, [r"`?narrow`?", r"`?broad`?", r"outcome|serves?\b", r"exactly one|one scope|a single scope", r"at least one|≥ ?1",
                                      r"broad.*(before|first).*narrow|narrow.*after.*broad", r"closest",
                                      r"(report|state|say)", r"given"], "step 3")
        typed = {}
        for item in list_items(body) + [l for l in body.splitlines() if l.startswith("|")]:
            m = (re.match(r"^\s*(?:\d+\.|[*-])\s+[*`]*([a-z-]+)[*`]*\s*[:\-–—]+\s*\S", item) or
                 re.match(r"^\|\s*[*`]*([a-z-]+)[*`]*\s*\|\s*[^|\s]", item))
            if m and m.group(1) in OUTPUT_TYPES + ["answers", "option", "example", "prototype", "principle",
                                                   "standard", "best-practice", "explanations"]:
                typed.setdefault(m.group(1), []).append(item)
        self.note("listed types: %r" % sorted(typed))
        self.assertEqual(sorted(typed), sorted(SEVEN_TYPES), "step 3 does not list exactly the 7 Output Types "
                         "(no `prototypes`) with a one-line meaning each")
        twice = [t for t, items in typed.items() if len(items) > 1]
        self.assertEqual(twice, [], "Output Types listed more than once: %r" % twice)

    def test_step_4_reads_frontmatter_only_and_names_the_fields_and_same_topic(self):
        body = self.step(4)
        self.assertContainsAll(body, [r"frontmatter only|only (the|each file['’]s) frontmatter",
                                      r"`date`", r"`request`", r"`output-types`", r"`scope`", r"`caller`",
                                      r"same topic", r"research/", r"brief"], "step 4")

    def test_step_5_five_items_in_order_inline_and_playbook_rule(self):
        body = self.step(5)
        self.assertTrue(names_brief_in_order(body, self.note), "step 5 does not list the five brief items in order")
        self.assertContainsAll(body, [r"inline|in the spawn prompt", r"spawn prompt",
                                      r"`?(playbooks/)?scope-<scope>\.md`?", r"`?(playbooks/)?conjure-<type>\.md`?",
                                      r"absolute path", r"only"], "step 5")
        files = [l for l in body.splitlines() if re.search(r"brief file|(write|save|store)s? the brief (to|in|into)", l, re.I)]
        self.note("lines about a brief file: %r" % files)
        self.assertTrue(all(re.search(r"\b(no|never|not)\b", l, re.I) for l in files),
                        "step 5 names a brief file: %r" % files)

    def test_step_6_spawns_cross_research_chef_in_the_background_and_relays_questions(self):
        body = self.step(6)
        self.assertContainsAll(body, [r"cross-research-chef", r"background", r"spawn|start",
                                      r"relay|pass(es)?.*question", r"resume", r"/cross-execute"], "step 6")

    def test_step_7_pastes_the_final_message_unchanged_and_confirms_the_saved_path(self):
        body = self.step(7)
        self.assertContainsAll(body, [r"final message", r"unchanged", r"chat", r"agent caller|calling skill|return",
                                      r"Save: yes|save", r"path"], "step 7")
        self.assertContainsAll(self.skill(), [r"research/<nn>-<slug>\.md", r"next free", r"two-digit"], SKILL)

    def test_never_researches_inline(self):
        """Plan rule: every run goes through cross-research-chef; the skill never researches inline."""
        hits = [l for l in self.skill().splitlines()
                if re.search(r"\b(never|not)\b[^.]*\b(inline|itself|in the main (chat|agent|context))\b", l, re.I)
                and re.search(r"research", l, re.I)]
        self.note("never-inline lines: %r" % hits)
        self.assertTrue(hits, "SKILL.md does not say the research is never done inline")

    def test_guard_does_not_describe_the_research_method(self):
        """Demo 02 rule: SKILL.md does not describe how research is done (a proxy: the method words the plan
        leaves to the playbooks, a jury and the Stanford method, do not appear)."""
        text = self.skill()
        hits = re.findall(r"(?i)\bjury\b|stanford", text)
        self.note("method words: %r" % hits)
        self.assertEqual(hits, [], "SKILL.md describes the research method: %r" % hits)

    def test_non_negotiables_keep_the_playbook_rules_and_route_every_run_through_the_agent(self):
        body = section(self.skill(), r"^Non-Negotiables$", level=2)
        self.note("## Non-Negotiables:\n%s" % body)
        self.assertIsNotNone(body, "no ## Non-Negotiables section")
        items = list_items(body)
        checks = {
            "verbatim": [r"verbatim", r"(web|search)", r"context"],
            "writes": [r"(file|write)", r"(saved result|result.*sav|sav.*result)"],
        }
        missing = []
        for what, needles in checks.items():
            hit = [i for i in items if all(re.search(n, i, re.I) for n in needles)]
            self.note("%s: %r" % (what, hit))
            if not hit:
                missing.append(what)
        self.assertEqual(missing, [], "Non-Negotiables lacks: %r" % missing)

    def test_playbooks_referred_only_by_name_and_no_step_sends_the_agent_exploring(self):
        text = self.skill()
        refs = set(re.findall(r"(?:playbooks/)?((?:scope|conjure)-[a-z<>-]+\.md)", text))
        self.note("playbook refs: %r" % sorted(refs))
        allowed = set(PLAYBOOKS) | {"scope-<scope>.md", "conjure-<type>.md"}
        self.assertTrue(refs, "no playbook referred to")
        self.assertEqual(sorted(refs - allowed), [], "unknown playbook names referred to")
        explore = [l for l in text.splitlines() if re.search(r"\b(explore|look around|browse)\b", l, re.I)]
        self.note("explore lines: %r" % explore)
        self.assertTrue(all(re.search(r"\b(never|not|no)\b", l, re.I) for l in explore),
                        "a line sends the Research Agent to explore the project: %r" % explore)

    def test_uses_glossary_names_and_none_of_their_avoid_words(self):
        text = self.skill()
        self.assertContainsAll(text, [r"Research Request", r"Research Agent", r"Output Type", r"Research Scope"],
                               SKILL, flags=0)
        bad = []
        for line in text.splitlines():
            stripped = line.replace("cross-research-chef", "")
            for word in AVOID:
                if re.search(word, stripped, re.I):
                    bad.append((word, line))
            if re.search(r"(?<!web )(?<!search )\bquer(y|ies)\b", stripped, re.I):
                bad.append(("query", line))
        self.note("avoid words: %r" % bad)
        self.assertEqual(bad, [], "avoided synonyms used: %r" % bad)


if __name__ == "__main__":
    unittest.main()
