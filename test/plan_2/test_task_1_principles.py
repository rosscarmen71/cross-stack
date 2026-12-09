"""Task 2.1: the six new principle skills (plan/plan-2/task-1.md, task-1-demos/01-principles.spec.md)."""
import re

from test.helpers.base import Check, read

SIX = ["get-specific", "get-sharp", "get-measurable", "clarify-first", "prefer-visual-explanation",
       "demonstrate-understanding"]


def rel(name):
    return "skills/principle-%s/SKILL.md" % name


def split(text):
    """(frontmatter dict, body) of a skill file; frontmatter is {} when absent."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, m.group(2)


def body_of(check, name):
    return split(check.require(rel(name)))[1]


class Principles(Check):
    GROUP = "task-1"

    # -- Rules of task-1.md and the spec's format rule --------------------------------------------

    def test_six_files_exist_and_are_not_empty(self):
        missing = []
        for name in SIX:
            text = read(rel(name))
            self.note("%s: %s" % (rel(name), "missing" if text is None else "%d chars" % len(text.strip())))
            if not text or not text.strip():
                missing.append(rel(name))
        self.assertEqual(missing, [], "missing or empty principle files: %s" % missing)

    def test_every_file_has_disable_model_invocation(self):
        lacking = []
        for name in SIX:
            text = read(rel(name)) or ""
            meta = split(text)[0]
            self.note("%s: disable-model-invocation=%r" % (rel(name), meta.get("disable-model-invocation")))
            if meta.get("disable-model-invocation") != "true":
                lacking.append(rel(name))
        self.assertEqual(lacking, [], "grep -L 'disable-model-invocation: true' returns: %s" % lacking)

    def test_frontmatter_name_matches_folder(self):
        wrong = []
        for name in SIX:
            meta = split(read(rel(name)) or "")[0]
            self.note("%s: name=%r" % (rel(name), meta.get("name")))
            if meta.get("name") != "principle-" + name:
                wrong.append(rel(name))
        self.assertEqual(wrong, [], "frontmatter name is not principle-<name> in: %s" % wrong)

    def test_description_starts_apply_when_in_one_sentence(self):
        wrong = []
        for name in SIX:
            description = split(read(rel(name)) or "")[0].get("description", "")
            sentences = [s for s in re.split(r"(?<=[.!?])\s+", description.strip()) if s]
            self.note("%s: %r (%d sentence(s))" % (rel(name), description, len(sentences)))
            if not description.startswith("Apply when") or len(sentences) != 1:
                wrong.append(rel(name))
        self.assertEqual(wrong, [], "description must be one sentence starting 'Apply when': %s" % wrong)

    def test_one_heading_and_two_to_five_short_paragraphs(self):
        wrong = []
        for name in SIX:
            body = split(read(rel(name)) or "")[1]
            headings = re.findall(r"^#\s+\S.*$", body, re.M)
            deeper = re.findall(r"^#{2,6}\s", body, re.M)
            paragraphs = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("#")]
            self.note("%s: %d '#' heading(s), %d deeper heading(s), %d paragraph(s)"
                      % (rel(name), len(headings), len(deeper), len(paragraphs)))
            if len(headings) != 1 or deeper or not 2 <= len(paragraphs) <= 5:
                wrong.append(rel(name))
        self.assertEqual(wrong, [], "need exactly one '#' heading and 2-5 paragraphs: %s" % wrong)

    # -- Behaviors and Examples of the spec ----------------------------------------------------------

    def test_get_specific_names_vague_word_asks_for_concrete_and_backs_off_on_its_fine(self):
        body = body_of(self, "get-specific")
        self.assertContainsAll(body, [r"vague", r"\bnumber", r"\bexample", r"it[’']s fine", r"🟡"],
                               rel("get-specific"))
        words = [w for w in ["better", "faster", "clean", "enough", "nice", "soon", "some"]
                 if re.search(r"\b%s\b" % w, body, re.I)]
        self.note("vague example words named: %s" % words)
        self.assertGreaterEqual(len(words), 2, "get-specific names fewer than 2 example vague words")

    def test_get_measurable_asks_for_a_check_and_backs_off_only_on_no_measurable_way(self):
        body = body_of(self, "get-measurable")
        self.assertContainsAll(body, [r"measur", r"\bask", r"(check|compare|measure)", r"no measurable way"], rel("get-measurable"))
        asks = [l for l in body.splitlines() if re.search(r"\bask", l, re.I) and re.search(r"(check|measur|compar)", l, re.I)]
        self.note("lines asking for a way to check: %r" % asks)
        self.assertTrue(asks, "get-measurable never tells the agent to ask for a way to check the statement")

    def test_get_sharp_offers_rewordings_and_never_pushes(self):
        body = body_of(self, "get-sharp")
        self.assertContainsAll(body, [r"reword", r"(2\s*[–-]\s*3|two or three)", r"which .*(meant|mean)",
                                      r"(never|not|n[’']t)\s+(push|press)", r"complex"], rel("get-sharp"))

    def test_clarify_first_lists_every_research_trigger(self):
        """Altered for plan 26 (plan/plan-26/task-1.md Other Specs): research is offered when outside facts would
        help or a recommendation is a guess, no longer on every explanation."""
        body = body_of(self, "clarify-first")
        self.assertContainsAll(body, [r"outside facts would help", r"only a guess", r"(not sharp|unclear|vague)",
                                      r"Do not offer it just because you are explaining"], rel("clarify-first"))

    def test_clarify_first_says_research_never_runs_without_a_yes(self):
        """Altered for plan 26: one or two trusted pages are read without asking; a bigger search still needs a yes."""
        body = body_of(self, "clarify-first")
        sentences = re.split(r"(?<=[.!?])\s+", body)
        hits = [s for s in sentences if re.search(r"search", s, re.I) and re.search(r"\bonly\b", s, re.I)
                and re.search(r"\byes\b", s, re.I)]
        pages = [s for s in sentences if re.search(r"one or two trusted pages", s) and re.search(r"without asking", s)]
        self.note("sentences with search + only + yes: %r\ntrusted-page sentences: %r" % (hits, pages))
        self.assertTrue(hits, "clarify-first has no sentence saying a bigger search runs only on the user's yes")
        self.assertTrue(pages, "clarify-first does not say one or two trusted pages are read without asking")

    def test_clarify_first_biases_to_follow_ups_and_offers_research_in_the_same_reply(self):
        """Altered for plan 26: a broad question is split, a missing background is explained with a picture and the
        question asked again, and a second confusion gets a different explanation."""
        body = body_of(self, "clarify-first")
        self.assertContainsAll(body, [r"follow[- ]up", r"split it into smaller questions", r"with a picture",
                                      r"ask the same question again", r"second time"], rel("clarify-first"))

    def test_prefer_visual_explanation_adds_a_visual_plus_text_whenever_one_can_be_made(self):
        body = body_of(self, "prefer-visual-explanation")
        self.assertContainsAll(body, [r"visual", r"\btext\b", r"whenever"], rel("prefer-visual-explanation"))
        forms = [f for f in ["table", "ASCII", "diagram", "mockup"] if re.search(f, body, re.I)]
        self.note("visual forms named: %s" % forms)
        self.assertGreaterEqual(len(forms), 2, "prefer-visual-explanation names fewer than 2 visual forms")

    def test_demonstrate_understanding_shows_a_demo_and_gets_feedback_before_building(self):
        body = body_of(self, "demonstrate-understanding")
        self.assertContainsAll(body, [r"demo", r"feedback", r"before .*build"], rel("demonstrate-understanding"))
