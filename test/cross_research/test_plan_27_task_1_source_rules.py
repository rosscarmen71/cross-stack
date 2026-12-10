"""Task 27.1 (plan/plan-27/task-1.md): the rules for trusting sources are written once, in
skills/cross-research/source-rules.md, with the camp-hunter, the camp block and no word limits. The four kinds that
stay keep their ## Steps word for word and lay out their section from playbooks/templates/<kind>.md."""
import glob
import hashlib
import re
import unittest

from test.helpers.base import Check, path, read
from test.helpers.plan_5 import flat, h2_body, h2_headings
from test.helpers.plan_27 import KEPT, PLAYBOOKS, RULES, research_files

# sha256 of each body (blank lines at the ends stripped) in main before plan 27, from `git show main:<path>`.
STEPS_SHA = {
    "answer": "ddcceeae1ff5077fcd6207314c9506b7f552b51c549a1e0ac0f3800f2d729450",
    "principles": "93b853e6501a1d01d1227a2e24e69642254c2455b635ee115212687679605c4f",
    "explanation": "ef197c8f2fe460051e04c922dc2e1ed0a9dc51267e3fff42f7941f125cd3101c",
    "examples": "7ba0997833917d0aac2ebd52d763c9902c1a63e6fd16ff2809070409edab599b",
}
OUTPUT_SHAPE_SHA = {
    "answer": "caebb0c03d256d47c16d75c14442bbbd49d21bb758a3adaece0c2c5218ebc1a5",
    "principles": "927dffc138cca2695e4f1fe6f84430f25daabf7fc6396de8162ae5defa01f132",
    "explanation": "2c070e074ed15538bb178e168950210361965402c11910a873044e1a2da5a254",
    "examples": "9f28bd0113d93f874445a53cb46a9aaab5336a85b6ad760955fca603d3e794d0",
}

# One key sentence per shared rule of the Task 27.1 spec, exactly as source-rules.md words it.
KEY_SENTENCES = {
    "project facts": "Never open, list or search project files to answer one",
    "rewritten question": "It must not repeat ≥ 8 consecutive words of the brief's `Context:`",
    "pasted text never sent": "Pasted context never leaves the machine verbatim, in a prompt or in a web query.",
    "researchers": "Spawn one `general-purpose` sub-agent per Output Type of the part",
    "numbering": "Turn the researchers' claims into Findings with ids `F1…Fn`",
    "camp-hunter": "on Sonnet when the Research Agent runs on Opus, and on Opus otherwise",
    "Link Checker": "It did not write the claims, and it gets only the claims and their links",
    "verdicts": "Remove every source that is not `ok`",
    "8 outcomes": "Give every point exactly one of these 8 outcomes",
    "camps against conflict": "could both sides be right under different conditions?",
    "independence": "two pages from the same author, organisation or docs site count as one",
    "kinds": "`primary`: the standard, spec, official docs, source code, paper or the maker's own statement",
    "dates and old sources": "A source dated more than 36 months before the run date is marked `⚠ stale`",
    "confidence": "Every Finding has a label, `high`, `medium` or `low`, and a one-line reason",
    "2 independent sources for any pick": "a recommendation or decision line (a pick, or what the report would "
                                          "follow) rests on it, and it has ≥ 2 independent sources",
    "no seller only": "No report relies only on a company selling the thing it recommends",
    "no reliable source": "Say \"No reliable source found\" for a point only after ≥ 3 differently worded standard "
                          "searches plus 1 extended-mode search",
    "camp block": "explain each camp in full with these seven parts, in this order",
    "newcomer words": "Explain every word a newcomer would not know where it is first used",
    "TL;DR": "Each part has its own TL;DR, and the report has no overall TL;DR",
    "Link Checker line": "the part's last line is `_Link Checker dropped <n> finding(s): <reasons>_`",
    "Assumptions": "It is always the last section of the report",
    "checklist": "Before returning the part, check every line below. Fix the part until each holds.",
}

# The steps of source-rules.md, in the order of slide 2 of task-1-demos/01-one-set-of-rules.slides.html.
STEP_ORDER = ["Read the part", "Sort out the points about this project", "Write the part's question in your own words",
              "Start one researcher per Output Type", "Number the Findings", "Start the camp-hunter",
              "Start one fresh Link Checker", "Apply the Link Checker's verdicts",
              "Give every point exactly one of these 8 outcomes", "Set the sources and confidence of each Finding",
              "Write each Output Type section", "Broad Findings in a narrow part", "Write the part ending",
              "Write the TL;DR last", "Check the distinct sources", "Add the Link Checker line", "Return the part"]
CAMP_PARTS = ["How it works", "Why they do it", "Good when · bad when", "What the other camp says", "How common",
              "How good its reasons are", "Read first"]
WORD_CAP = r"\b\d+ words\b|count(s)? (and trim )?the words|over the cap|word caps?\b"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def steps(text):
    """(number, title, body) of each numbered top-level step of ## Steps."""
    body = h2_body(text, "Steps")
    return [(int(m.group(1)), m.group(2), m.group(3))
            for m in re.finditer(r"(?ms)^(\d+)\. \*\*(.+?)\*\*(.*?)(?=^\d+\. \*\*|\Z)", body)]


class SourceRules(Check):
    PLAN = "27"
    GROUP = "task-1"

    def rules(self):
        return self.require(RULES)

    def test_each_key_sentence_is_in_exactly_one_research_file(self):
        """Must-have 5: each shared rule's key sentence is in exactly one file under skills/cross-research/,
        skills/find-best-practice/ and skills/research-options/, and that file is source-rules.md."""
        files = {f: read(f) for f in research_files()}
        self.note("research files read: %r" % sorted(files))
        bad = {}
        for rule, sentence in KEY_SENTENCES.items():
            where = sorted(f for f, t in files.items() if sentence in t)
            self.note("%-36s %r" % (rule, where))
            if where != [RULES]:
                bad[rule] = where
        self.assertEqual(bad, {}, "key sentences not in exactly source-rules.md: %r" % bad)

    def test_no_research_file_sets_a_word_limit(self):
        """FV: no research file sets a word limit."""
        found = {}
        for f in research_files():
            hits = [m.group(0) for m in re.finditer(WORD_CAP, flat(read(f)), re.I)]
            if hits:
                found[f] = hits
        self.note("word caps found: %r" % found)
        self.assertEqual(found, {}, "research files that set a word limit: %r" % found)

    def test_steps_come_in_the_slide_order_numbered_without_gaps(self):
        """Spec Rules / slide 2: source-rules.md holds the shared steps in order, the camp-hunter right after the
        Findings are numbered and before the Link Checker."""
        found = steps(self.rules())
        self.note("\n".join("%d. %s" % (n, t) for n, t, _ in found))
        self.assertEqual([n for n, _, _ in found], list(range(1, len(STEP_ORDER) + 1)), "steps are not 1..n")
        titles = [t for _, t, _ in found]
        off = [(want, got) for want, got in zip(STEP_ORDER, titles) if not got.startswith(want)]
        self.assertEqual(len(titles), len(STEP_ORDER), "step count differs: %r" % titles)
        self.assertEqual(off, [], "steps out of order: %r" % off)

    def test_camp_hunter_step_says_when_which_model_and_what_it_sees(self):
        """Spec Behaviors: when people could disagree or the agent is unsure, after every researcher returns, one
        fresh camp-hunter runs on the other model, sees only the claims, and its findings go to the Link Checker.
        A plain fact gets none."""
        step = flat(next(b for n, t, b in steps(self.rules()) if t.startswith("Start the camp-hunter")))
        self.assertContainsAll(step, [r"people could disagree", r"unsure", r"plain fact .{0,60}(skip|no)|"
                                      r"skip it for a plain fact", r"after every researcher .{0,30}returned",
                                      r"one fresh", r"on Sonnet when the Research Agent runs on Opus, and on Opus "
                                      r"otherwise", r"only the researchers' claims", r"never the question, the brief",
                                      r"missed", r"evidence against", r"Link Checker"], "the camp-hunter step")
        link = flat(next(b for n, t, b in steps(self.rules()) if t.startswith("Start one fresh Link Checker")))
        self.assertContainsAll(link, [r"the camp-hunter when it ran, has returned"], "the Link Checker step")

    def test_conflict_is_told_apart_from_camps(self):
        """Spec Behaviors: sides that could both be right under different conditions are camps with the camp block;
        otherwise a conflict names the stronger side with a reason."""
        outcomes = flat(next(b for n, t, b in steps(self.rules()) if t.startswith("Give every point")))
        self.assertContainsAll(outcomes, [r"one side must be wrong", r"could both sides be right under different "
                                          r"conditions\?", r"camps, not a conflict", r"camp block",
                                          r"stronger side named with a reason"], "the 8 outcomes")

    def test_camp_block_is_its_own_section_with_seven_parts_in_order(self):
        """Spec Rules: the camp block is its own section, with the seven parts of demo 03 in order, one line and a
        link for a small disagreement, and no reason that is only "most people do it"."""
        text = self.rules()
        self.assertIn("Camp Block", h2_headings(text), "no ## Camp Block section")
        block = h2_body(text, "Camp Block")
        self.note(block)
        at = [block.find("- %s:" % p) for p in CAMP_PARTS]
        self.note("positions: %r" % dict(zip(CAMP_PARTS, at)))
        self.assertNotIn(-1, at, "camp parts missing: %r" % [p for p, i in zip(CAMP_PARTS, at) if i < 0])
        self.assertEqual(at, sorted(at), "camp parts out of order")
        self.assertContainsAll(flat(block), [r"one line and a link", r"Leave no camp out",
                                             r"never only \"most people do it\" or \"it is better\""], "camp block")

    def test_demo_05_rules_hold(self):
        """demos/05-source-rules.spec.md Rules and Behaviors hold against source-rules.md."""
        self.assertContainsAll(flat(self.rules()), [
            r"at least 1 linked source, or a from brief citation",
            r"opens? every link", r"keep, downgrade .{0,20}or drop",
            r"A Finding with no source left is dropped",
            r"primary first, then practitioner, then forum", r"YYYY-MM, or YYYY when only the year is known",
            r"36 months", r"lowers the label one step", r"software, AI/ML, web or security",
            r"high, medium or low, and a one-line reason",
            r"what the report would follow\) rests on it, and it has ≥ 2 independent sources",
            r"A maker's guide to using its own tool still counts", r"Names and links are never left out",
            r"never presented as fact", r"Unsourced reasoning with confidence low",
            r"names exactly what is missing", r"Never open, list or search project files",
            r"Pasted context never leaves the machine verbatim", r"No section has a word limit"],
            RULES)

    def test_must_have_2_stays_the_same_lines_hold(self):
        """Must-have 2 (Task 27.1 lines of demo 04 slide 9): a fresh agent opens every link, every source shows its
        kind and date, every finding has a confidence label, pasted notes never go word for word into a search."""
        text = flat(self.rules())
        self.assertContainsAll(text, [r"Start one fresh Link Checker", r"Open every link below with WebFetch",
                                      r"Every source shows its kind \(primary, practitioner or forum\) and its date",
                                      r"Every Finding has a confidence label",
                                      r"never leaves the machine verbatim, in a prompt or in a web query"], RULES)


class KeptKinds(Check):
    PLAN = "27"
    GROUP = "task-1"

    def test_steps_of_the_four_kept_conjure_playbooks_are_unchanged(self):
        """Must-have 4: ## Steps of conjure-answer, -principles, -explanation and -examples are word for word as in
        main before plan 27 (sha256 of each body)."""
        bad = {}
        for k in KEPT:
            now = sha(h2_body(self.require("%s/conjure-%s.md" % (PLAYBOOKS, k)), "Steps").strip("\n"))
            self.note("%-12s want %s now %s" % (k, STEPS_SHA[k], now))
            if now != STEPS_SHA[k]:
                bad[k] = now
        self.assertEqual(bad, {}, "## Steps changed: %r" % bad)

    def test_each_template_holds_the_old_output_shape_word_for_word(self):
        """How: the old ## Output Shape body moved to playbooks/templates/<kind>.md word for word, under one title
        line."""
        bad = {}
        for k in KEPT:
            text = self.require("%s/templates/%s.md" % (PLAYBOOKS, k))
            title, _, body = text.partition("\n")
            now = sha(body.strip("\n"))
            self.note("%-12s title %r want %s now %s" % (k, title, OUTPUT_SHAPE_SHA[k], now))
            if now != OUTPUT_SHAPE_SHA[k] or title != "# Output Template: %s" % k:
                bad[k] = (title, now)
        self.assertEqual(bad, {}, "templates differ from the old Output Shape: %r" % bad)

    def test_templates_folder_holds_only_the_four_kinds(self):
        """Road Map file scope: playbooks/templates/ holds answer, principles, explanation and examples."""
        now = sorted(f.rsplit("/", 1)[1] for f in glob.glob(path("%s/templates/*" % PLAYBOOKS)))
        self.note("templates: %r" % now)
        self.assertEqual(now, sorted("%s.md" % k for k in KEPT))

    def test_adrs_name_where_the_rules_and_layouts_live(self):
        """FV: ADR 0009 and ADR 0020 each have one added line naming where the rules and the layouts now live."""
        adr9 = self.require(glob.glob(path("docs/adr/0009-*.md"))[0].split(path(""))[1])
        adr20 = self.require(glob.glob(path("docs/adr/0020-*.md"))[0].split(path(""))[1])
        line9 = [l for l in adr9.splitlines() if l.startswith("Changed on 2026-12-09")]
        line20 = [l for l in adr20.splitlines() if l.startswith("Changed on 2026-12-09")]
        self.note("ADR 0009: %r\nADR 0020: %r" % (line9, line20))
        self.assertEqual(len(line9), 1, "ADR 0009 has no single 2026-12-09 line")
        self.assertEqual(len(line20), 1, "ADR 0020 has no single 2026-12-09 line")
        self.assertIn("skills/cross-research/source-rules.md", line9[0])
        self.assertIn("skills/cross-research/playbooks/templates/<type>.md", line20[0])


if __name__ == "__main__":
    unittest.main()
