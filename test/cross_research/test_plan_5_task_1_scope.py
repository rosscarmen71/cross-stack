"""Task 5.1 (plan/plan-5/task-1.md), altered for Task 27.1 (plan/plan-27/task-1.md): every rule shared by all
research reports is written once, in skills/cross-research/source-rules.md. The two scope playbooks point to it
and differ only in the ending and the source range. No file sets a word cap."""
import re
import unittest

from test.helpers.base import Check
from test.helpers.plan_5 import SCOPE_FILES, SECTIONS, flat, h2_body, h2_headings

NARROW, BROAD = SCOPE_FILES
RULES = "skills/cross-research/source-rules.md"
WORD_CAP = r"\b\d+ words\b|count(s)? (and trim )?the words|over the cap|word caps?\b"

# Every shared rule of Task 5.1 `final verification` (and the shared rules of plan 5's demo specs), as the
# phrases a reader must find in source-rules.md. Case-insensitive unless the rule is an exact string.
SHARED = {
    "finding_format": [r"F1\s*(…|\.\.\.|to|-|–)\s*Fn", r"(through|across) the whole part",
                       r"F\d+ · (high|medium|low): ", r"Why (high|medium|low): ", r"YYYY-MM", r"\bYYYY\b"],
    "source_bar_and_independence": [r"(≥|at least) ?(1|one) (linked )?source",
                                    r"(≥|at least) ?(2|two) independent sources",
                                    r"(different|same) (author|organi[sz]ation)",
                                    r"(two|2) pages from (the same|one) (site|docs site|author|organi[sz]ation)"
                                    r".{0,60}count(s)? as (one|1)"],
    "single_source_context_only": [r"single[- ]source", r"(only )?as context|context only",
                                   r"never .{0,80}recommend|not .{0,40}(used )?to recommend"],
    "recommendation_names_ids": [r"recommendation.{0,80}name[sd]? .{0,40}(finding )?ids?|"
                                 r"name[sd]? the findings? .{0,30}rests? on"],
    "source_kinds_and_order": [r"\bprimary\b", r"\bpractitioner\b", r"\bforum\b",
                               r"primary,? (first,? )?then practitioner,? (then )?forum|primary first"],
    "dates_and_stale": [r"⚠ stale", r"(more than )?36 months", r"date",
                        r"lower(s|ed)? (its |the )?(finding's )?confidence|confidence (is )?lowered",
                        r"software, AI/ML, web,? (or|and) security"],
    "confidence": [r"`?high`?, `?medium`?,? (or|and) `?low`?", r"one-line reason|one line reason|reason in one line"],
    "notice_strings": ["No reliable source found", "⚖ Sources disagree", "⚠ The brief lacked the facts needed"],
    "no_reliable_source": [r"unsourced", r"\blow\b",
                           r"(≥|at least) ?(3|three) (differently[- ]worded|different) (web )?searches",
                           r"(plus |and )?(1|one) extended[- ]mode search"],
    "conflict": [r"both sides", r"stronger", r"reason"],
    "missing_facts": [r"exactly what (facts? )?(is|are) missing|name[sd]? exactly what is missing"],
    "from_brief": [r"from brief", r"quot(e|es|ed|ing)\b|nam(e|es|ed|ing) the (pasted )?fact"],
    "tldr": [r"TL;DR", r"(2–3|2-3|two to three|two or three) sentences", r"no overall TL;DR"],
    "link_checker": [r"Link Checker", r"fresh", r"only the claims and (their )?links|claims and (their )?links only",
                     r"keep.{0,30}downgrad.{0,30}drop", r"opens? (every|each|all( the)?) links?",
                     r"Link Checker dropped <n> finding\(s\): <reasons>",
                     r"not counted|does ?n[o']t count|not .{0,20}count(ed)? (in|toward)",
                     r"absent|no such line|omit|leave .{0,20} out"],
    "sub_agents_and_inputs": [r"one researcher( sub-agent)? (per|for each|for every) Output Type", r"general-purpose",
                              r"Research Agent's (own )?model|same model as the Research Agent|"
                              r"model of the Research Agent",
                              r"question", r"Output Type", r"scope", r"conjure-<type>\.md|conjure playbook",
                              r"never .{0,60}(raw )?Context:|(raw )?Context:.{0,60}never"],
    "tools": [r"WebSearch", r"WebFetch", r"standard( mode)? first|standard mode", r"extended",
              r"\bthin\b", r"\bniche\b", r"\brecent\b", r"deep-research"],
    "dropping_when_too_many": [r"lowest[- ]confidence .{0,40}(first|until)",
                               r"never (cut|drop|trim)s? .{0,80}(recommendation|decision)|"
                               r"(recommendation|decision).{0,80}never (cut|trimmed|dropped)"],
    "broad_to_narrow_handoff": [r"Part <n>·F<k>", r"(not|never) (re-?)?research(ed)?.{0,30}(or )?link-checked again|"
                                r"not researched or link-checked again", r"count(s)? toward"],
    "assumptions_last": [r"Assumptions", r"last"],
}
EXACT = {"notice_strings", }
# Tokens a line may differ by between the two files: the ending and the distinct-source range.
SCOPE_TOKENS = (r"what this means for your decision|map of the field|camps|open debates|key sources|"
                r"3[–-]6|8[–-]15")


def same_but_scope(line):
    """A line with the scope's own name and values replaced, so lines that differ only by them compare equal."""
    line = re.sub(r"\b(narrow|broad)\b", "<scope>", line, flags=re.I)
    return re.sub(r"3[–-]6|8[–-]15", "<n>", line)


class ScopeFiles(Check):
    PLAN = "5"
    GROUP = "task-1"

    def texts(self):
        return {f: self.require(f) for f in SCOPE_FILES}

    def test_both_files_non_empty_with_exactly_the_four_sections_in_order(self):
        """FV: both files are non-empty and have exactly the 4 sections, in order."""
        bad = {}
        for f, text in self.texts().items():
            heads = h2_headings(text)
            self.note("%s: %d bytes, ## headings %r" % (f, len(text.encode("utf-8")), heads))
            if heads != SECTIONS:
                bad[f] = heads
        self.assertEqual(bad, {}, "sections are not exactly %r in order: %r" % (SECTIONS, bad))

    def test_steps_are_numbered(self):
        """How / File layout: `## Steps` is a numbered list."""
        bad = []
        for f, text in self.texts().items():
            steps = h2_body(text, "Steps")
            numbered = [l for l in steps.splitlines() if re.match(r"^\d+\.\s+\S", l)]
            self.note("%s: %d numbered steps" % (f, len(numbered)))
            if len(numbered) < 2:
                bad.append(f)
        self.assertEqual(bad, [], "## Steps is not a numbered list in %r" % bad)

    def test_the_two_files_differ_only_in_ending_and_source_range(self):
        """Final State / spec rule: the files differ only in the ending and the distinct-source range; every
        other line is worded identically in both."""
        t = self.texts()
        n = [l.strip() for l in t[NARROW].splitlines() if l.strip()]
        b = [l.strip() for l in t[BROAD].splitlines() if l.strip()]
        only_n = [l for l in n if l not in set(b)]
        only_b = [l for l in b if l not in set(n)]
        self.note("lines only in scope-narrow.md:\n  " + "\n  ".join(only_n))
        self.note("lines only in scope-broad.md:\n  " + "\n  ".join(only_b))
        norm_n, norm_b = set(map(same_but_scope, n)), set(map(same_but_scope, b))
        stray = [l for l in only_n if not re.search(SCOPE_TOKENS, l, re.I) and same_but_scope(l) not in norm_b]
        stray += [l for l in only_b if not re.search(SCOPE_TOKENS, l, re.I) and same_but_scope(l) not in norm_n]
        self.note("differing lines that are not about the ending or the source range:\n  " + "\n  ".join(stray))
        self.assertEqual(stray, [], "the scope files differ in lines that are not about the ending or the source "
                                    "range: %r" % stray)

    def test_narrow_alone_has_its_ending_and_source_range(self):
        """FV (Task 27.1 spec): scope-narrow.md has the ending "What this means for your decision", 3-6 distinct
        sources or up to 10 when it shows camps, and none of the broad values."""
        text = flat(self.texts()[NARROW])
        self.assertContainsAll(text, [r"What this means for your decision", r"3[–-]6 distinct sources",
                                      r"up to 10 when it shows camps"], NARROW)
        wrong = [p for p in (r"8[–-]15 distinct",) if re.search(p, text, re.I)]
        self.note("broad values found in narrow: %r" % wrong)
        self.assertEqual(wrong, [], "scope-narrow.md carries broad values %r" % wrong)

    def test_broad_alone_has_its_ending_and_source_range(self):
        """FV: scope-broad.md has the ending "Map of the field" (camps, key sources, open debates), 8-15 distinct
        sources, and none of the narrow values."""
        text = flat(self.texts()[BROAD])
        self.assertContainsAll(text, [r"Map of the field", r"camps", r"key sources", r"open debates",
                                      r"8[–-]15 distinct sources"], BROAD)
        wrong = [p for p in (r"3[–-]6 distinct", r"up to 10 when") if re.search(p, text, re.I)]
        self.note("narrow values found in broad: %r" % wrong)
        self.assertEqual(wrong, [], "scope-broad.md carries narrow values %r" % wrong)

    def test_ending_is_tied_to_a_single_scope_in_each_file(self):
        """FV: each file names its own ending as the part's ending (the other file's ending is not the one it
        tells the agent to write)."""
        t = self.texts()
        own = {NARROW: r"end(s|ing)?\b.{0,80}What this means for your decision",
               BROAD: r"end(s|ing)?\b.{0,80}Map of the field"}
        missing = [f for f, p in own.items() if not re.search(p, flat(t[f]), re.I)]
        self.note("files that do not tell the part to end with their ending: %r" % missing)
        self.assertEqual(missing, [], "these files do not say the part ends with their ending: %r" % missing)

    def test_each_scope_file_sends_the_agent_to_source_rules(self):
        """Task 27.1 spec: the scope file sends the Research Agent to source-rules.md for every shared step."""
        missing = [f for f, t in self.texts().items()
                   if not re.search(r"Follow every step and check of source-rules\.md", flat(t))]
        self.note("scope files without the pointer: %r" % missing)
        self.assertEqual(missing, [], "these scope files do not point to source-rules.md: %r" % missing)

    def test_no_word_cap_in_the_scope_files_or_source_rules(self):
        """Task 27.1 FV: no research file sets a word limit (the old <= 400 / <= 900 caps are gone)."""
        texts = dict(self.texts(), **{RULES: self.require(RULES)})
        found = {f: [m.group(0) for m in re.finditer(WORD_CAP, flat(t), re.I)] for f, t in texts.items()}
        found = {f: hits for f, hits in found.items() if hits}
        self.note("word caps found: %r" % found)
        self.assertEqual(found, {}, "word caps remain: %r" % found)


def _make(rule, patterns):
    def test(self):
        texts = {RULES: self.require(RULES)}
        flags = 0 if rule in EXACT else re.I
        absent = {}
        for f, text in texts.items():
            body = text if rule in EXACT else flat(text)
            self.note("== %s" % f)
            for p in patterns:
                hit = re.search(p, body, flags)
                self.note("  %-70s %s" % (p, ("found: %r" % hit.group(0)) if hit else "NOT FOUND"))
                if not hit:
                    absent.setdefault(f, []).append(p)
        self.assertEqual(absent, {}, "shared rule '%s' is missing from: %r" % (rule, absent))
    test.__doc__ = ("FV: the shared rule '%s' appears in source-rules.md (ADR 0009, altered for Task 27.1)." % rule)
    return test


for _rule, _patterns in SHARED.items():
    setattr(ScopeFiles, "test_shared_rule_%s_in_source_rules" % _rule, _make(_rule, _patterns))


if __name__ == "__main__":
    unittest.main()
