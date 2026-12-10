"""Task 1.1: the Research Agent definition (plan/plan-1/task-1.md, task-1-demos/01-research-agent.spec.md)."""
import os
import re
import unittest

from test.helpers.base import Check, path, run_scoped
from test.helpers.plan_1 import AGENT, AVOID, frontmatter, list_items, names_brief_in_order, sha, snapshot


def ignored(rel):
    return "__pycache__" in rel or rel.endswith(".pyc") or os.path.basename(rel) == ".DS_Store"


class ResearchAgent(Check):
    PLAN = "1"
    GROUP = "task-1"

    def agent(self):
        return self.require(AGENT)

    def rule(self, needles, what):
        """The one bullet of the body that matches every regex in needles; fails naming the rule otherwise."""
        _, body = frontmatter(self.agent())
        bullets = [l for l in list_items(body)]
        self.save("bullets.txt", "\n".join(bullets))
        hits = [b for b in bullets if all(re.search(n, b, re.I) for n in needles)]
        self.note("rule: %s\nneedles: %r\nmatching bullets: %r" % (what, needles, hits))
        self.assertTrue(hits, "%s has no bullet stating that %s" % (AGENT, what))
        return hits[0]

    def test_frontmatter_is_exactly_name_description_model_effort_background(self):
        pairs, _ = frontmatter(self.agent())
        self.note("frontmatter: %r" % pairs)
        self.assertEqual([k for k, _ in pairs], ["name", "description", "model", "effort", "background"],
                         "frontmatter keys are not exactly name, description, model, effort, background")
        values = dict(pairs)
        self.assertEqual(values["name"], "cross-research-chef")
        self.assertEqual(values["model"], "opus")
        self.assertEqual(values["effort"], "medium")
        self.assertEqual(values["background"], "true")
        text = self.agent()
        self.assertEqual(len(re.findall(r"^background: true$", text, re.M)), 1)
        self.assertEqual(re.findall(r"^(hooks|disallowedTools):", text, re.M), [], "hooks or disallowedTools present")

    def test_description_is_one_sentence_naming_the_research_agent_for_cross_research(self):
        pairs, _ = frontmatter(self.agent())
        desc = dict(pairs).get("description", "")
        self.note("description: %r" % desc)
        sentences = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`])", desc.strip()) if s.strip()]
        self.note("sentences: %r" % sentences)
        self.assertEqual(len(sentences), 1, "description is not one sentence")
        self.assertContainsAll(desc, [r"Research Agent", r"/cross-research", r"(one|a single) Research Request",
                                      r"background"], "description")

    def test_shape_heading_role_paragraph_bold_rules_and_length(self):
        text = self.agent()
        _, body = frontmatter(text)
        lines = text.splitlines()
        self.note("lines: %d" % len(lines))
        self.assertRegex(body, r"(?m)^# Cross Research Chef\s*$", "no '# Cross Research Chef' heading")
        after = body.split("# Cross Research Chef", 1)[1]
        paragraphs = [p for p in re.split(r"\n\s*\n", after) if p.strip()]
        self.note("first block after heading: %r" % (paragraphs[0] if paragraphs else None))
        self.assertTrue(paragraphs and not re.match(r"^\s*([*-]|\d+\.|#)", paragraphs[0]),
                        "no role paragraph right after the heading")
        bold = [l for l in list_items(body) if re.match(r"^\s*[*-]\s+\*\*[^*]+\*\*", l)]
        self.note("bold-led bullets: %d" % len(bold))
        self.assertGreaterEqual(len(bold), 6, "fewer than six bold-led rule bullets")
        self.assertNotRegex(body, r"(?i)run settings", "a Run Settings table or section is present")
        self.assertTrue(25 <= len(lines) <= 40, "length %d lines is outside the 25-40 target" % len(lines))

    def test_rule_1_reads_only_the_brief_unless_a_playbook_says_otherwise(self):
        self.rule([r"brief", r"\b(only|nothing (else|beyond))\b", r"playbook", r"read"], "it reads only its brief "
                  "unless a playbook it runs says otherwise")
        self.rule([r"\bnever\b", r"(list|open|explore)", r"project"], "it never lists or opens project files on its own")

    def test_rule_2_never_asks_the_user_and_reports_to_the_main_agent_when_stuck(self):
        self.rule([r"never ask", r"\buser\b", r"stuck", r"main agent", r"resume"],
                  "it never asks the user; when stuck it reports to the main agent, which resumes it")

    def test_rule_3_writes_no_project_file_except_the_saved_result(self):
        self.rule([r"(create|write)", r"edit", r"delete", r"\bsaved? result|result.*\bsaved?\b", r"brief"],
                  "it creates, edits or deletes no project file except the saved result when the brief says save")

    def test_rule_4_pasted_context_never_sent_verbatim_in_a_web_query(self):
        self.rule([r"verbatim", r"(web|search)", r"context", r"(rephrase|own)"],
                  "pasted context is never sent verbatim in a web query, only its own rephrased search terms")

    def test_rule_5_final_message_is_the_findings_per_output_type_per_part(self):
        self.rule([r"final message", r"findings", r"Output Type", r"\bpart", r"order", r"assumptions",
                   r"agent"], "its final message is the findings, one section per Output Type per part, in brief "
                  "order, with the assumptions at the end for an agent caller")

    def test_rule_6_creates_and_coordinates_research_sub_agents(self):
        self.rule([r"sub-?agents?", r"playbook", r"(creat|start)", r"(coordinat|direct)", r"only"],
                  "it creates and coordinates research sub-agents as the playbooks direct, passing each only what "
                  "the playbook says")

    def test_six_rules_are_six_separate_bullets(self):
        found = {
            "brief only": self.rule([r"brief", r"\b(only|nothing (else|beyond))\b", r"playbook", r"read"], "rule 1"),
            "never asks": self.rule([r"never ask", r"stuck", r"main agent"], "rule 2"),
            "writes": self.rule([r"edit", r"delete", r"save"], "rule 3"),
            "verbatim": self.rule([r"verbatim"], "rule 4"),
            "final message": self.rule([r"final message", r"Output Type"], "rule 5"),
            "sub-agents": self.rule([r"sub-?agents?", r"playbook"], "rule 6"),
        }
        self.note("bullet per rule: %r" % found)
        self.assertEqual(len(set(found.values())), 6, "the six rules do not sit in six separate bullets")

    def test_names_the_five_brief_items_in_order_and_reports_an_incomplete_brief(self):
        _, body = frontmatter(self.agent())
        self.assertTrue(names_brief_in_order(body, self.note), "the five brief items are not named in order, "
                        "as five consecutive list items or in one paragraph")
        self.rule([r"(missing|incomplete)", r"report", r"brief"],
                  "an incomplete brief is reported (naming the missing item) instead of guessed")

    def test_uses_glossary_names_and_none_of_their_avoid_words(self):
        text = self.agent()
        self.assertContainsAll(text, [r"Research Agent", r"Research Request", r"Output Type", r"Research Scope"],
                               AGENT, flags=0)
        prose = [l for l in text.splitlines()
                 if not re.match(r"^(# Cross Research Chef|name:)", l)]
        bad = []
        for line in prose:
            line_wo_name = line.replace("cross-research-chef", "")
            for word in AVOID:
                if re.search(word, line_wo_name, re.I):
                    bad.append((word, line))
        self.note("avoid words: %r" % bad)
        self.assertEqual(bad, [], "avoided synonyms used: %r" % bad)

    def test_hard_codes_no_paths(self):
        text = self.agent().replace("~/.claude/skills/principle-work-like-a-professional/SKILL.md", "")
        hits = re.findall(r"(?:~|\$HOME|/Users|/home)/\S*|\b[\w.-]+/[\w./<>-]*\.(?:md|py|json)\b", text)
        self.note("paths: %r" % hits)
        self.assertEqual(hits, [], "the file hard-codes paths: %r" % hits)

    @run_scoped
    def test_agents_folder_gains_only_cross_research_chef(self):
        """`git status --short agents/` shows only `?? agents/cross-research-chef/`; other definitions, hooks and
        the four empty folders unchanged."""
        before = snapshot()["agents_sha256"]
        now = {}
        for dirpath, dirnames, filenames in os.walk(path("agents")):
            for f in filenames:
                rel = os.path.relpath(os.path.join(dirpath, f), path("")).replace(os.sep, "/")
                if not ignored(rel):
                    now[rel] = sha(rel)
        self.note("before: %r\nnow: %r" % (sorted(before), sorted(now)))
        changed = sorted(k for k in before if now.get(k) != before[k])
        added = sorted(set(now) - set(before))
        self.note("changed or removed: %r\nadded: %r" % (changed, added))
        self.assertEqual(changed, [], "existing agent files changed or removed")
        self.assertEqual(added, [AGENT], "agents/ must gain exactly %s" % AGENT)
        for empty in ("cross-plan-chef", "cross-jury-chef", "cross-skill-chef", "cross-teach-chef"):
            entries = [e for e in os.listdir(path("agents/" + empty)) if e != ".DS_Store"] \
                if os.path.isdir(path("agents/" + empty)) else None
            self.note("agents/%s: %r" % (empty, entries))
            # git does not track empty folders, so in a worktree or fresh checkout the folder is simply absent
            self.assertIn(entries, (None, []), "agents/%s is no longer empty" % empty)


if __name__ == "__main__":
    unittest.main()
