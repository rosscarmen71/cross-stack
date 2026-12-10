"""Task 5.2 (plan/plan-5/task-2.md): the 7 conjure playbooks each hold their Output Type's trigger wording, its
"look first / then" sources and its section shape, and restate no shared rule of the scope playbooks.

Altered for Task 27.1 (plan/plan-27/task-1.md): the section shape of answer, principles, explanation and examples
moved word for word to playbooks/templates/<type>.md, and their ## Output Shape points to it.

The expected values per type are the Rules table of plan/plan-5/task-2-demos/01-section-shapes.spec.md, which
copies plan 5 `how` -> "Where each type looks first", SKILL.md step 3.4 and 01-sample-reports.spec.md -> Rules."""
import re
import unittest

from test.helpers.base import Check
from test.helpers.plan_5 import FOLDER, SECTIONS, SKILL, TYPES, flat, h2_body, h2_headings

# type: (When To Use phrases, look-first phrases, then phrases, Output Shape phrases, ending phrases)
SHAPES = {
    "principles": (
        [r"get into the weeds", r"dig into"],
        [r"foundational papers", r"books", r"(official )?design docs"],
        [r"practitioner essays"],
        [r"3[–-]7 principles", r"one-line rule", r"why it holds", r"source"],
        [r"bear on the request"]),
    "best-practices": (
        [r"get into the weeds", r"dig into"],
        [r"named projects'? docs", r"engineering blogs", r"conference talks"],
        [r"forums", r"(only )?to confirm .{0,40}common"],
        [r"3[–-]7 practices", r"who", r"why", r"trade-off"],
        [r"common", r"contested"]),
    "standards": (
        [r"not sold on this", r"is this how it's done", r"would I need"],
        [r"standards bodies", r"(?-i:\bIETF\b)", r"(?-i:\bW3C\b)", r"(?-i:\bISO\b)", r"(?-i:\bECMA\b)",
         r"official vendor specs"],
        [r"dominant tools'? docs", r"de facto standards?"],
        [r"name", r"version", r"body", r"formal", r"de facto", r"MUST", r"SHOULD"],
        [r"(request's case|the case) is covered|whether .{0,40}covered"]),
    "examples": (
        [r"come up with examples", r"different ways", r"what do others do"],
        [r"public repos", r"source code", r"case studies", r"postmortems"],
        [r"blog write-ups"],
        [r"3[–-]6 real cases", r"what they did", r"link", r"relates?"],
        [r"pattern across"]),
    "options": (
        [r"what are my choices", r"which approach"],
        [r"(each|every) option's official docs|official docs (of|for) (each|every) option"],
        [r"practitioner comparisons"],
        [r"comparison table", r"2[–-]5 options", r"criteria", r"decision"],
        [r"(one )?recommendation .{0,40}nam(es|ing) .{0,30}Findings?"]),
    "explanation": (
        [r"does \S+ guarantee", r"\bwhy\b", r"what does this mean", r"\bexplain\b"],
        [r"specs", r"source code", r"official docs"],
        [r"expert explainers"],
        [r"causal chain", r"every step sourced"],
        [r"so what"]),
    "answer": (
        [r"which one should I use", r"tell me"],
        [r"primary source", r"settles"],
        [r"one confirming source"],
        [r"direct answer", r"(≤|at most|no more than) ?(2|two) sentences", r"evidence"],
        [r"confidence", r"what would change the answer"]),
}
# Types whose Output Shape has an item range: the minimum applies only in broad parts.
RANGED = ["principles", "best-practices", "examples", "options"]
# Shared rules of the scope playbooks (Task 5.1) that a conjure file must not restate.
SHARED_RULES = {
    "Finding format": r"\bF\d+\b ?· ?(high|medium|low)|_?Why (high|medium|low):|F1\s*(…|\.\.\.)\s*Fn",
    "source kind label line": r"· (primary|practitioner|forum) · \d{4}|primary first, then practitioner",
    "notice: no reliable source": r"No reliable source found",
    "notice: conflict": r"Sources disagree",
    "notice: missing facts": r"brief lacked the facts",
    "from brief citation": r"from brief",
    "source bar": r"(≥|at least) ?(2|two) independent|independent sources\b|two pages from the same",
    "stale": r"⚠ stale|\bstale\b|36 months",
    "confidence labels": r"high, medium,? (or|and) low|`high`, `medium`",
    "TL;DR": r"TL;DR",
    "word caps": r"(≤|at most|no more than) ?(400|900) words|\b(400|900) words",
    "Link Checker": r"Link Checker",
    "fast-moving topic": r"fast-moving",
}


# Kinds whose section shape lives in playbooks/templates/<type>.md (Task 27.1).
TEMPLATED = ["answer", "principles", "explanation", "examples"]


def path_of(t):
    return "%s/conjure-%s.md" % (FOLDER, t)


def template_of(t):
    return "%s/templates/%s.md" % (FOLDER, t)


class ConjureFiles(Check):
    PLAN = "5"
    GROUP = "task-2"

    def test_closest_fit_heading_reads_type_closest_fit(self):
        """FV: a closest-fit type's heading reads `### <type> (closest fit)`, in every conjure file."""
        bad = []
        for t in TYPES:
            text = self.require(path_of(t))
            ok = re.search(r"### (%s|<type>) \(closest fit\)" % re.escape(t), text)
            self.note("%s: %s" % (t, ok.group(0) if ok else "NOT FOUND"))
            if not ok:
                bad.append(t)
        self.assertEqual(bad, [], "no `### <type> (closest fit)` heading rule in: %r" % bad)

    def test_trigger_wording_matches_skill_step_3_4(self):
        """FV (source): the trigger phrases expected in each When To Use are the ones SKILL.md step 3.4 gives
        (so the playbooks stay in step with the skill that picks them). Guard: true now."""
        whole = self.require(SKILL)
        step = re.search(r"(?ms)^4\. \*\*Keep the given types, then infer\.\*\*.*?(?=^5\. )", whole)
        self.assertIsNotNone(step, "SKILL.md step 3.4 (Keep the given types, then infer) not found")
        skill = flat(step.group(0))
        missing = []
        for t, (when, _, _, _, _) in SHAPES.items():
            for p in when:
                if p in (r"\bwhy\b", r"\bexplain\b"):
                    continue
                hit = re.search(p, skill, re.I)
                self.note("%-15s %-30s %s" % (t, p, "in SKILL.md" if hit else "NOT IN SKILL.md"))
                if not hit:
                    missing.append((t, p))
        self.assertEqual(missing, [], "trigger phrases not in SKILL.md step 3.4: %r" % missing)


def _sections(t):
    def test(self):
        text = self.require(path_of(t))
        heads = h2_headings(text)
        self.note("%s: %d bytes, ## headings %r" % (path_of(t), len(text.encode("utf-8")), heads))
        self.assertEqual(heads, SECTIONS, "conjure-%s.md sections are not exactly %r in order" % (t, SECTIONS))
        steps = [l for l in h2_body(text, "Steps").splitlines() if re.match(r"^\d+\.\s+\S", l)]
        self.note("numbered steps: %d" % len(steps))
        self.assertGreaterEqual(len(steps), 1, "conjure-%s.md ## Steps is not numbered" % t)
        checks = h2_body(text, "Checks").strip()
        self.note("## Checks:\n%s" % checks)
        self.assertTrue(checks, "conjure-%s.md ## Checks is empty" % t)
    test.__doc__ = "FV: conjure-%s.md is non-empty and has exactly the 4 sections, in order." % t
    return test


def _when(t):
    def test(self):
        body = flat(h2_body(self.require(path_of(t)), "When To Use"))
        self.assertContainsAll(body, SHAPES[t][0], "conjure-%s.md ## When To Use" % t)
    test.__doc__ = "FV: ## When To Use of conjure-%s.md matches its trigger wording in SKILL.md step 3.4." % t
    return test


def _steps(t):
    def test(self):
        body = flat(h2_body(self.require(path_of(t)), "Steps"))
        _, first, then, _, _ = SHAPES[t]
        self.assertContainsAll(body, first + then, "conjure-%s.md ## Steps" % t)
        last_first = max(re.search(p, body, re.I).start() for p in first)
        first_then = min(re.search(p, body, re.I).start() for p in then)
        self.note("last look-first phrase at %d, first then phrase at %d" % (last_first, first_then))
        self.assertLess(last_first, first_then, "conjure-%s.md names its 'then' sources before its 'look first' "
                                                "sources" % t)
        self.assertContainsAll(body, [r"look first|first\b", r"\bthen\b"], "conjure-%s.md ## Steps order words" % t)
    test.__doc__ = ("FV: ## Steps of conjure-%s.md names its 'look first' sources, then its 'then' sources "
                    "(plan how -> Where each type looks first)." % t)
    return test


def _shape(t):
    def test(self):
        body = flat(self.require(template_of(t)) if t in TEMPLATED else h2_body(self.require(path_of(t)),
                                                                                "Output Shape"))
        _, _, _, shape, ending = SHAPES[t]
        self.assertContainsAll(body, shape + ending, "conjure-%s.md ## Output Shape" % t)
        self.assertContainsAll(body, [r"\bends? with|ending|\bend\b"], "conjure-%s.md ## Output Shape ending" % t)
        if t in RANGED:
            self.assertContainsAll(body, [r"broad", r"narrow", r"(≥|at least) ?(1|one) (item|option|principle|"
                                          r"practice|case)", r"maximum|max\b|at most|still hold|both"],
                                   "conjure-%s.md ## Output Shape (minimums only in broad, >= 1 in narrow, "
                                   "maximums in both)" % t)
    test.__doc__ = ("FV: ## Output Shape of conjure-%s.md (or its template, Task 27.1) matches its row in "
                    "01-sample-reports.spec.md -> Rules (counts, contents, ending; minimums only in broad parts)." % t)
    return test


def _pointer(t):
    def test(self):
        body = flat(h2_body(self.require(path_of(t)), "Output Shape")).strip()
        self.note("## Output Shape of conjure-%s.md: %r" % (t, body))
        want = ("Lay out the section as templates/%s.md gives. When the sources show camps, show each with the camp "
                "block in source-rules.md." % t)
        self.assertEqual(body, want, "conjure-%s.md ## Output Shape is not the pointer to its template" % t)
    test.__doc__ = ("Task 27.1: ## Output Shape of conjure-%s.md is only the pointer to templates/%s.md plus the camps "
                    "line." % (t, t))
    return test


def _no_shared(t):
    def test(self):
        whole = self.require(path_of(t)) + ("\n" + self.require(template_of(t)) if t in TEMPLATED else "")
        raw = re.sub(r"(?ms)^\s*```.*?^\s*```", "", whole)
        pointers = [l for l in raw.splitlines() if re.search(r"scope playbook", l, re.I)]
        self.note("lines that point to the scope playbook (not counted as restating): %r" % pointers)
        text = flat("\n".join(l for l in raw.splitlines() if l not in pointers))
        found = {}
        for name, p in SHARED_RULES.items():
            hit = re.search(p, text, re.I if name not in ("TL;DR",) else 0)
            self.note("%-28s %s" % (name, ("RESTATED: %r" % hit.group(0)) if hit else "absent"))
            if hit:
                found[name] = hit.group(0)
        self.assertEqual(found, {}, "conjure-%s.md restates shared rules of the scope playbooks: %r" % (t, found))
    test.__doc__ = ("FV / How (ADR 0009): conjure-%s.md restates no shared rule of Task 5.1 (a line that points "
                    "to 'the scope playbook' may name one; a fenced example section may use the format)." % t)
    return test


for _t in TYPES:
    _n = _t.replace("-", "_")
    setattr(ConjureFiles, "test_%s_four_sections_in_order" % _n, _sections(_t))
    setattr(ConjureFiles, "test_%s_when_to_use_matches_skill_triggers" % _n, _when(_t))
    setattr(ConjureFiles, "test_%s_steps_look_first_then" % _n, _steps(_t))
    setattr(ConjureFiles, "test_%s_output_shape_matches_spec_row" % _n, _shape(_t))
    setattr(ConjureFiles, "test_%s_restates_no_shared_rule" % _n, _no_shared(_t))
    if _t in TEMPLATED:
        setattr(ConjureFiles, "test_%s_output_shape_points_to_its_template" % _n, _pointer(_t))


if __name__ == "__main__":
    unittest.main()
