"""Task 40.4: what the build tells you (plan/plan-40/task-4.md, task-4-demos/01-the-opening-line-and-the-pr.spec.md,
rules 1, 2 and 24 to 27 of demos/01-one-build-with-helpers.spec.md, slides 1 and 7 of its deck, and the text part of
Must-haves 5 and 7).

`/cross-execute`, the PR template, `shipping.md`, the judge and the guide are Markdown an agent or a person reads, so
these Checks read that text. Where the Sub-plan's How gives the words (the opening line and its `Tell the user, in one
line:` sentence, `<n>` and `<k>`, "Say nothing else about agents (decision record 0029)", `Not proven: <the line, word
for word>`, the Plan PR's "with its Task PR link, or 'final check'", `missing suspicion: <line>`, the shipping and
step 4.4 sentences) they are held in those words; each rule is held inside one sentence, with code spans kept whole,
and a negator that binds the rule's key word (one of the three words before it in its clause, or `nothing` right after
it, as in Tasks 40.2 and 40.3) fails it. Every rule is looked for only in the part of the file it belongs in: step 1.4
before "Spawn `cross-execute-chef`", the `## Bad news` row and block of the Task PR and of the Plan PR,
"Reviewing A PR", step 1 of `shipping.md` before its PR Review, step 4.4's report list, `## After the run` of
`docs/when-it-asks-you.md` before its answers. What a live main agent writes (practice runs 1 and 2, Must-have 7) and
what a live PR review replies (practice run 3, Must-have 5) need a signed-in session and are listed `uncovered` in
test/plan-40-coverage.md.

chose rule-by-rule sentences in their own part of each file, with the How's words, over key phrases anywhere in the
file and over a scripted main agent or PR review, because a phrase can be met by words placed elsewhere or by half a
rule, and a live agent needs a signed-in session no Check can start; the opening line is also filled in with slide 1's
numbers and matched against the spec's regex, so its form is proven, not only found."""
import os
import re

from test.helpers.base import section
from test.plan_40 import BASELINE, Plan40Check
from test.plan_40.test_task_3_hunt import bound, flat, sentences

EXECUTE = "skills/cross-execute/SKILL.md"
TEMPLATE = "skills/cross-execute/templates/pr.md"
SHIPPING = "skills/cross-execute/playbooks/shipping.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
GUIDE = "docs/when-it-asks-you.md"
DECK = "plan/plan-40/demos/01-one-build-with-helpers.slides.html"
TASK_FILES = [EXECUTE, TEMPLATE, SHIPPING, JUDGE, GUIDE]

OPENING = "Building plan <id>: <n> Tasks, up to <k> at a time. Each Task gets its own builder and a fresh checker."
OPENING_FORMS = [OPENING, OPENING.replace("<n> Tasks", "<n> Task(s)")]
RULE_1_REGEX = (r"^Building plan \d+: \d+ Tasks?, up to \d+ at a time\. Each Task gets its own builder and a fresh "
                r"checker\.$")
NOT_PROVEN = "`Not proven: <the line, word for word>`"
MISSING = "`missing suspicion: <line>`"
QUOTE = "['\"‘’“”]"


def masked(text):
    """`text` with every code span replaced by `C<n>`, and the spans, so a sentence never ends inside a code span and
    the words inside one (`Not proven`) never count as a negator."""
    spans = []

    def keep(m):
        spans.append(m.group(0))
        return "`C%d`" % (len(spans) - 1)
    return re.sub(r"`[^`\n]+`", keep, text or ""), spans


def said(text):
    """The sentences of `text`, each as (the sentence, the same sentence with its code spans masked)."""
    return [(s, h) for s, h, _ in said_spans(text)]


def said_spans(text):
    """As `said`, with the spans of `text`: the token `C<i>` of a masked sentence stands for span i."""
    hidden, spans = masked(text)
    return [(re.sub(r"`C(\d+)`", lambda m: spans[int(m.group(1))], s), s, spans) for s in sentences(hidden)]


def token(index):
    """The regex of the masked token of span `index`, so a negator can be bound to a code span."""
    return re.escape("`C%d`" % index)


# A negator that negates proof ("could not prove", "no run proved", "cannot be proven") describes the suspicion, in a
# clause of its own ("Any suspicion the checker could not prove is listed ..."), so it binds nothing in the main
# clause. Only these few words may stand between it and the verb of proof.
NEGATOR = r"(?:no|not|never|cannot|can't|can’t|couldn't|couldn’t|didn't|didn’t|nothing|nobody|none|without)"
BETWEEN = (r"(?:the|a|any|one|run|runs|checker|judge|check|checks|try|tries|test|tests|it|they|could|can|did|does|do|"
           r"was|were|is|are|be|been|being|ever|yet|fully)")
PROOF = r"(?:prov(?:e|es|ed|en|ing)|confirm(?:s|ed)?|reach(?:es|ed)?|trigger(?:s|ed)?|settl(?:e|es|ed))"
# Verbs that undo a rule without a negator ("... as `Not proven: ...`, is left out.", "... instead of `1 Task, ...`").
UNDO = (r"\b(left out|leaves? out|leaving out|dropped|drops?|kept out|keeps? out|removed|removes?|omitted|omits?|"
        r"excluded|excludes?|deleted|deletes?|skipped|skips?|hidden|hides?|withheld|withholds?|stripped|struck|"
        r"cut|cuts|replaced|replaces?|suppressed|suppress(?:es)?|no longer|stays? out|stayed out|staying out|"
        r"instead of|avoid(?:s|ed|ing)?)\b")
# A negator on the sentence's own predicate ("..., is not shown.", "Suspicions never appear ...", "are not in ...");
# "never a ticket" names what it is not, and a negated undoing verb ("never left out") keeps the rule.
NEG_PRED = (r"(?i)\b(?:no|not|never|cannot|can't|can’t|isn't|aren't|doesn't|don't|won't|nor)\s+"
            r"(?:(?:be|been|ever|also|always|yet|get|gets)\s+)?"
            r"(?!(?:left|dropped|kept|removed|omitted|excluded|deleted|skipped|hidden|withheld|stripped|struck)\b)"
            r"(?:\w+(?:ed|en|wn)|appears?|shows?|go|goes|lists?|holds?|carry|carries|says?|names?|puts?|adds?|gives?|"
            r"keeps?|copy|copies|includes?|has|have|is|are|in|on|part|there|under|among|inside|within)\b")
# What would move the opening line off its moment, before the Execution Agent starts (rule 1, spec Behavior 1).
LATER = (r"(?i)\b(once|after|afterwards|when|whenever|later|finally|until|if|unless|at the end|as soon as|by the time|"
         r"is over|has finished|finishes|is done|reports?|returns?)\b")
REFER = r"(?i)\b(the|this|that|opening) line\b|\b(do|say|tell|give|show|write) (it|this|that)\b"
# What would make a missing suspicion a sixth never-OK rule (rule 26).
SIXTH = (r"(?i)\b(sixth|6th|six (never-OK |never OK )?rules?|rule (6|six)|(new|another|extra|added|additional|one more|"
         r"further) (never-OK |never OK )?rule|(is|as) a (never-OK |never OK )?rule)\b|\b6 ·")


def main_clause(hidden):
    """`hidden` with each negator of proof set aside (see PROOF), so only the main clause's negators bind."""
    return re.sub(r"(?i)\b%s\b(?=(?:\s+%s){0,2}\s+%s\b)" % (NEGATOR, BETWEEN, PROOF), "~", hidden)


def template_part(text, name):
    """The template's `## <name>` part, up to its next `##` heading outside a fenced example (the examples hold `##`
    headings of their own), or None."""
    lines, fence, start, end = (text or "").splitlines(), None, None, None
    for at, line in enumerate(lines):
        mark = re.match(r"^\s*(`{3,})(.*)$", line)
        if mark and fence is None:
            fence = mark.group(1)
            continue
        if mark and len(mark.group(1)) >= len(fence) and not mark.group(2).strip():
            fence = None
            continue
        if fence is not None or not re.match(r"^#{1,2} ", line):
            continue
        if start is None and line == "## %s" % name:
            start = at
        elif start is not None:
            end = at
            break
    return None if start is None else "\n".join(lines[start + 1:end])


def unfenced(text):
    """`text` without its fenced blocks, so only its prose is read."""
    out, fence = [], None
    for line in (text or "").splitlines():
        mark = re.match(r"^\s*(`{3,})", line)
        if mark and (fence is None or len(mark.group(1)) >= len(fence)):
            fence = mark.group(1) if fence is None else None
            continue
        if fence is None:
            out.append(line)
    return "\n".join(out)


def fenced_blocks(text):
    """The inside of each outermost fenced block of `text` (a ```` block may hold ``` fences of its own)."""
    blocks, fence, inside = [], None, []
    for line in (text or "").splitlines():
        mark = re.match(r"^\s*(`{3,})(.*)$", line)
        if fence is None:
            if mark:
                fence, inside = mark.group(1), []
            continue
        if mark and len(mark.group(1)) >= len(fence) and not mark.group(2).strip():
            blocks.append("\n".join(inside))
            fence = None
            continue
        inside.append(line)
    return blocks


def bad_news_blocks(text):
    """The `## Bad news` part of each fenced block of `text` whose first heading is `## Bad news`."""
    out = []
    for block in fenced_blocks(text):
        heads = re.findall(r"(?m)^#{1,6} .*$", block)
        if heads and heads[0].rstrip() == "## Bad news":
            out.append(re.split(r"(?m)^#{1,6} ", block.split(heads[0], 1)[1], 1)[0])
    return out


NOT_PROVEN_BULLET = r"(?m)^\s*[-*] Not proven: \S.*$"


def items(lines, start_regex):
    """The numbered item whose first line matches `start_regex`, with every line under it, up to the next line that
    starts a numbered item or a heading at its indent or less, as text."""
    start = next((i for i, l in enumerate(lines) if re.match(start_regex, l)), None)
    if start is None:
        return None
    depth = len(lines[start]) - len(lines[start].lstrip())
    out = [lines[start]]
    for line in lines[start + 1:]:
        lead = len(line) - len(line.lstrip())
        if line.strip() and lead <= depth and re.match(r"^\s*(\d+\.|#|STEPS)", line):
            break
        out.append(line)
    return "\n".join(out)


class Tells(Plan40Check):
    GROUP = "task-4"

    def find(self, text, needles, what, where, denied=(), undone=False):
        """The first sentence of `text` that holds every regex in `needles` (read on the sentence with its code spans);
        the Check fails, naming `what`, when none does, or when a negator of the main clause binds any of `denied`
        (plain words, read on the sentence with its code spans masked) or a code span a needle matches. With `undone`,
        it also fails when the sentence's own predicate is negated ("..., is not shown.") or an undoing verb no negator
        binds ("left out", "dropped", "kept out", "removed", "omitted", "is cut", "no longer", "stay out", "instead of",
        "avoid") stands in it."""
        found = said_spans(text)
        hit = next(((s, m, sp) for s, m, sp in found if all(re.search(n, s) for n in needles)), None)
        self.note("%-70s %s" % (what, ("found: %r" % hit[0]) if hit else "NOT FOUND"))
        self.assertIsNotNone(hit, "expected %s to say, in one sentence, %s; found none among: %r"
                             % (where, what, [s for s, _, _ in found]))
        sentence, hidden, spans = hit
        main = main_clause(hidden)
        held = [token(i) for i, span in enumerate(spans) if "`C%d`" % i in hidden and any(re.search(n, span)
                                                                                         for n in needles)]
        negated = [w for w in list(denied) + held if bound(main, w)]
        self.assertEqual(negated, [], "expected %s to say %s, found %r denied in: %r" % (where, what, negated, sentence))
        if undone:
            undoing = [m.group(0) for m in re.finditer(NEG_PRED, main)]
            undoing += [m.group(0) for m in re.finditer(UNDO, main, re.I)
                        if not bound(main, r"\b%s\b" % re.escape(m.group(0)))]
            self.note("negated predicates or undoing verbs: %r" % undoing)
            self.assertEqual(undoing, [], "expected %s to say %s, found it undone by %r in: %r"
                             % (where, what, undoing, sentence))
        return sentence

    # Readers of each part.
    def step_1_4(self):
        body = section(self.require(EXECUTE), r"^1\. Identify The Plan or Task$", 2)
        self.assertIsNotNone(body, "expected `## 1. Identify The Plan or Task` in %s, found none" % EXECUTE)
        text = items(body.splitlines(), r"^4\. Hand over to the Execution Agent\.")
        self.assertIsNotNone(text, "expected step 1.4 `4. Hand over to the Execution Agent.` in %s, found none" % EXECUTE)
        text = flat(text)
        self.note("step 1.4:\n%s" % text)
        return text

    def before_spawn(self):
        """Step 1.4 up to "Spawn `cross-execute-chef`", where the How puts the opening line."""
        text = self.step_1_4()
        at = text.find("Spawn `cross-execute-chef`")
        self.assertGreaterEqual(at, 0, "expected step 1.4 of %s still to say \"Spawn `cross-execute-chef`\", found: %r"
                                % (EXECUTE, text))
        return text[:at]

    def opening_sentence(self):
        """The sentence that tells the opening line, before "Spawn `cross-execute-chef`", said at that moment: neither
        it nor another sentence there about the line moves it to a later time or a condition ("Once the run is over,
        tell the user ..."), since rule 1 and spec Behavior 1 have it said before the Execution Agent starts."""
        forms = "|".join(re.escape("`%s`" % f) for f in OPENING_FORMS)
        text = self.before_spawn()
        sentence = self.find(text, [r"\b[Tt]ell the user\b", r"\bin one line\b", forms],
                             "\"Tell the user, in one line: `%s`\", before \"Spawn `cross-execute-chef`\"" % OPENING,
                             "step 1.4 of %s" % EXECUTE, denied=(r"\b[Tt]ell\b", r"\bone line\b"))
        moved = [s for s, m in said(text) if (s == sentence or re.search(REFER, m) or "`Building plan" in s)
                 and [w for w in re.findall(LATER, m) if not bound(m, r"\b%s\b" % re.escape(w[0] if isinstance(w, tuple)
                                                                                      else w))]]
        self.note("sentences before the spawn that tell the line at another moment: %r" % moved)
        self.assertEqual(moved, [], "expected step 1.4 to tell the opening line before it starts the Execution Agent, "
                         "with no later moment or condition, found: %r" % moved)
        return sentence

    def opening_form(self):
        sentence = self.opening_sentence()
        return next(f for f in OPENING_FORMS if "`%s`" % f in sentence)

    def part(self, name):
        """The template's `## <name>` part (see `template_part`)."""
        body = template_part(self.require(TEMPLATE), name)
        self.assertIsNotNone(body, "expected `## %s` in %s, found none" % (name, TEMPLATE))
        return body

    def bad_news_row(self, name):
        rows = [l for l in self.part(name).splitlines() if re.match(r"^\| `## Bad news` \|", l)]
        self.assertEqual(len(rows), 1, "expected one `## Bad news` row in the table of `## %s` of %s, found %r"
                         % (name, TEMPLATE, rows))
        cell = re.sub(r"^\| `## Bad news` \|\s*|\s*\|\s*$", "", rows[0])
        self.note("`## %s`'s `## Bad news` row: %r" % (name, cell))
        return cell

    def keeps_first_and_only_if(self, cell, name):
        """The Why: `## Bad news` is always first and shown only when there is something (plan 36's layout)."""
        for words in ("Only if there is any", "Always first"):
            self.assertIn(words, cell, "expected the `## Bad news` row of `## %s` still to say %r, found: %r"
                          % (name, words, cell))

    def review(self):
        body = section(self.require(JUDGE), r"^Reviewing A PR$", 2)
        self.assertIsNotNone(body, "expected `## Reviewing A PR` in %s, found none" % JUDGE)
        return body

    def review_reads_sentence(self):
        return self.find(self.review(), [r"\breads?\b", r"\blast verdict of the PR's entry\b",
                                         r"`plan/plan-<id>/verdicts/", r"\bfor the Plan PR,? every Task's last verdict\b"],
                         "it also reads the last verdict of the PR's entry in `plan/plan-<id>/verdicts/`, and for the "
                         "Plan PR every Task's last verdict", "\"Reviewing A PR\" of %s" % JUDGE,
                         denied=(r"\breads?\b", r"\blast verdict\b"))

    def review_sends_back_sentence(self):
        return self.find(self.review(), [r"\bsends? (it |the PR )?back\b|\bsend back\b", re.escape(MISSING),
                                         r"\b[Ff]or each `Suspicions` line\b",
                                         r"\b(not in|missing from|left out of|absent from) `## Bad news`"],
                         "it sends back %s for each `Suspicions` line not in `## Bad news`" % MISSING,
                         "\"Reviewing A PR\" of %s" % JUDGE, denied=(r"\bsends?\b", r"\bback\b", r"\beach\b"))


class OpeningLine(Tells):
    """`/cross-execute` step 1.4: the opening line (rules 1 and 2, spec Behavior 1 and Rules, Sub-plan How, slide 1)."""

    def test_step_1_4_tells_the_opening_line_in_one_line_before_spawning(self):
        """Sub-plan How, rule 1, spec Behavior 1: in step 1.4, before "Spawn `cross-execute-chef`", "Tell the user, in
        one line: `Building plan <id>: <n> Tasks, up to <k> at a time. Each Task gets its own builder and a fresh
        checker.`" (`<n> Task(s)` allowed, as rule 1 writes it)."""
        self.opening_sentence()

    def test_the_opening_line_filled_in_matches_the_spec_regex_and_slide_1(self):
        """Spec Rules (the regex), spec Examples row 1, slide 1: the line of step 1.4 with plan 7's numbers (3 Tasks, up
        to 2 at a time) is the line slide 1 shows, and matches the spec's regex."""
        form = self.opening_form()
        filled = form.replace("<id>", "7").replace("<n> Task(s)", "3 Tasks").replace("<n>", "3").replace("<k>", "2")
        deck = self.require(DECK)
        slide = next((s for s in re.findall(r"<section.*?</section>", deck, re.S)
                      if "What the build says at its start" in s), None)
        self.assertIsNotNone(slide, "expected the deck's slide \"What the build says at its start\"")
        plain = flat(re.sub(r"<[^>]+>", " ", slide).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))
        shown = re.search(r"Building plan 7: .*? fresh checker\.", plain)
        self.note("step 1.4's line for plan 7: %r\nslide 1 shows: %r" % (filled, shown and shown.group(0)))
        self.assertRegex(filled, RULE_1_REGEX, "expected step 1.4's line, filled in, to match the spec's regex")
        self.assertIsNotNone(shown, "expected slide 1 to show the opening line")
        self.assertEqual(filled, shown.group(0), "expected step 1.4's line for plan 7 to be the line slide 1 shows")

    def test_n_counts_the_tasks_of_the_run_with_those_added_in_step_1_2(self):
        """Sub-plan How, rule 1, spec Examples row 2: "`<n>` counts the Tasks of the run, with those added in step 1.2"."""
        self.find(self.before_spawn(), [r"`<n>`", r"\bTasks (of|in) the run\b", r"\badded\b",
                                        r"\bstep 1\.2\b|\bdepends? on\b"],
                  "`<n>` counts the Tasks of the run, with those added in step 1.2", "step 1.4 of %s" % EXECUTE,
                  denied=(r"\bcounts?\b", r"\badded\b", r"\bTasks\b"))

    def test_k_is_the_smaller_of_parallel_entries_and_the_most_tasks_none_depending_on_another(self):
        """Sub-plan How, rule 1, spec Examples rows 1 and 3: "`<k>` is the smaller of `Parallel entries` and the most
        Tasks of the run none of which depends on another, directly or through others"."""
        self.find(self.before_spawn(), [r"`<k>`", r"\bthe smaller of `Parallel entries`",
                                        r"\b(the most|the largest number of) Tasks (of|in) the run\b",
                                        r"\bnone of which depends? on another\b", r"\bdirectly or through others\b"],
                  "`<k>` is the smaller of `Parallel entries` and the most Tasks of the run none of which depends on "
                  "another, directly or through others", "step 1.4 of %s" % EXECUTE,
                  denied=(r"\bsmaller\b", r"\bmost\b", r"\bdirectly\b"))

    def test_one_task_says_1_task_up_to_1_at_a_time(self):
        """Rule 1, global spec Examples row 3: "With one Task, it says `1 Task, up to 1 at a time`": the line is written
        `<n> Task(s)`, or step 1.4 says `1 Task` for one Task (never `1 Tasks`)."""
        if self.opening_form().find("Task(s)") >= 0:
            return
        self.find(self.before_spawn(), [r"(?<![\d.])1 Task\b(?!s)"],
                  "that one Task is said `1 Task, up to 1 at a time` (rule 1), since the line is written `<n> Tasks`",
                  "step 1.4 of %s" % EXECUTE, denied=(r"\b1\b",), undone=True)

    def test_step_1_4_says_nothing_else_about_agents_decision_record_0029(self):
        """Sub-plan How, rule 2: "Say nothing else about agents (decision record 0029)"."""
        self.find(self.step_1_4(), [r"\b[Ss]ay nothing else about (the )?agents\b", r"\b0029\b"],
                  "\"Say nothing else about agents (decision record 0029)\"", "step 1.4 of %s" % EXECUTE)

    def test_guard_the_opening_line_never_gives_agents_helpers_a_time_or_a_cost(self):
        """Rule 2, How out of scope (guard): the opening line of step 1.4, if any, names no agents, helpers, time or
        cost, and no sentence of step 1.4 has the main agent tell the user a total of agents, a number of helpers, how
        long the run takes or what it costs."""
        text = self.step_1_4()
        for form in re.findall(r"`(Building plan [^`]*)`", text):
            self.note("the opening line: %r" % form)
            self.assertNotRegex(form, r"(?i)\b(agents?|helpers?|minutes?|hours?|seconds?|days?|costs?|tokens?|price|"
                                r"usd|eta|estimated?)\b|\$|\d+\s*(m|h|min|s)\b",
                                "expected the opening line to give no agents, helpers, time or cost, found: %r" % form)
        tell = r"\b(tell|say|says|write|writes|show|shows|give|gives|mention|report|announce)\b"
        about = (r"\b(total|number|how many|count|estimate)\b[^.]*\b(agents|helpers)\b|\b(agents|helpers)\b[^.]*"
                 r"\b(in total|total|number|how many|count)\b|\bhow long\b|\b(time|minutes|hours|duration)\b[^.]*\btakes?\b"
                 r"|\bcosts?\b|\btokens?\b")
        bad = [s for s, m in said(text) if re.search(tell, m, re.I) and not bound(m, tell) and re.search(about, m, re.I)
               and not bound(m, r"\b(agents|helpers|time|cost|costs|tokens|long)\b")]
        self.note("sentences of step 1.4 that tell a count of agents or helpers, a time or a cost: %r" % bad)
        self.assertEqual(bad, [], "expected step 1.4 never to tell a total of agents, a number of helpers, a time or a "
                         "cost (rule 2), found: %r" % bad)

    def test_guard_step_1_4_keeps_its_old_sentences_word_for_word(self):
        """Final Verification, "Lines no rule here touches stay word for word" (guard): every sentence of step 1.4 as
        the plan found it (baseline 7c112aa) is still in step 1.4, word for word and in order; the opening line goes
        between them."""
        with open(os.path.join(BASELINE, EXECUTE), encoding="utf-8") as handle:
            old = items(handle.read().splitlines(), r"^4\. Hand over to the Execution Agent\.")
        text, at, lost = self.step_1_4(), 0, []
        for sentence, _ in said(flat(old)):
            found = text.find(sentence, at)
            self.note("%s %r" % ("kept " if found >= 0 else "LOST ", sentence))
            if found < 0:
                lost.append(sentence)
            else:
                at = found + len(sentence)
        self.assertEqual(lost, [], "expected every old sentence of step 1.4 still there, word for word and in order, "
                         "found these gone or moved: %r" % lost)


class Template(Tells):
    """The PR template's `## Bad news` (rules 24 and 25, spec Behaviors 2 and 4, Sub-plan How, slide 7)."""

    def test_task_pr_bad_news_row_holds_each_suspicion_as_not_proven(self):
        """Sub-plan How, rule 24, spec Behavior 2: the Task PR's `## Bad news` row gains "Each line of the last
        verdict's `Suspicions`, as `Not proven: <the line, word for word>`", and is still only if there is any, and
        always first."""
        cell = self.bad_news_row("Task PR")
        self.find(cell, [r"\b[Ee]ach line of the last verdict's `Suspicions`,? as " + re.escape(NOT_PROVEN)],
                  "each line of the last verdict's `Suspicions`, as %s" % NOT_PROVEN,
                  "the `## Bad news` row of `## Task PR` in %s" % TEMPLATE,
                  denied=(r"\bline\b", r"\blast verdict's\b", r"\bas\b"), undone=True)
        self.keeps_first_and_only_if(cell, "Task PR")

    def test_task_pr_bad_news_block_holds_a_not_proven_bullet(self):
        """Plan L125 and Sub-plan How ("the `## Bad news` row and block of the Task PR"), rule 24 ("one bullet"), slide
        7: within the template's `## Task PR` part, some fenced block whose first heading is `## Bad news` holds a
        bullet `- Not proven: ...`. The plan names no change to the Task PR's example, so that is not asked."""
        blocks = bad_news_blocks(self.part("Task PR"))
        self.save("task-pr-bad-news-blocks.md", "\n----\n".join(blocks))
        self.note("`## Bad news` blocks of `## Task PR`: %r" % blocks)
        bullets = [b for news in blocks for b in re.findall(NOT_PROVEN_BULLET, news)]
        self.assertTrue(bullets, "expected a fenced block of `## Task PR` in %s whose first heading is `## Bad news` "
                        "to hold a bullet `- Not proven: <a Suspicions line>`, found these `## Bad news` blocks: %r"
                        % (TEMPLATE, blocks))

    def test_plan_pr_bad_news_block_holds_not_proven_bullets_with_a_task_pr_link_or_final_check(self):
        """Plan L125 (the block for the Plan PR too), Sub-plan How, rule 25, slide 7: within the template's `## Plan PR`
        part, some fenced block whose first heading is `## Bad news` holds a `- Not proven: ...` bullet with a Task PR
        link and another with "final check"."""
        blocks = bad_news_blocks(self.part("Plan PR"))
        self.save("plan-pr-bad-news-blocks.md", "\n----\n".join(blocks))
        self.note("`## Bad news` blocks of `## Plan PR`: %r" % blocks)
        link = r"\]\(\S+\)|https?://\S+"
        held = []
        for news in blocks:
            bullets = re.findall(NOT_PROVEN_BULLET, news)
            linked = [b for b in bullets if re.search(link, b)]
            final = [b for b in bullets if re.search(r"(?i)\bfinal check\b", b) and b not in linked]
            if linked and final:
                held.append((linked, final))
        self.assertTrue(held, "expected a fenced block of `## Plan PR` in %s whose first heading is `## Bad news` to "
                        "hold a `- Not proven: ...` bullet with its Task PR link and another with \"final check\", "
                        "found these `## Bad news` blocks: %r" % (TEMPLATE, blocks))

    def test_plan_pr_bad_news_row_holds_every_not_proven_line_with_its_link_or_final_check(self):
        """Sub-plan How, rule 25, spec Behavior 4: the Plan PR's `## Bad news` gains "every `Not proven` line of the
        run, each with its Task PR link, or 'final check'", and is still only if there is any, and always first."""
        cell = self.bad_news_row("Plan PR")
        self.find(cell, [r"\b[Ee]very `Not proven` line of the run\b", r"\beach with its Task PR link,? or " + QUOTE
                         + r"final check" + QUOTE],
                  "every `Not proven` line of the run, each with its Task PR link, or 'final check'",
                  "the `## Bad news` row of `## Plan PR` in %s" % TEMPLATE,
                  denied=(r"\b[Ee]very\b", r"\bline of the run\b", r"\bTask PR link\b", r"\bfinal check\b"),
                  undone=True)
        self.keeps_first_and_only_if(cell, "Plan PR")

    def test_guard_the_five_never_ok_rules_do_not_change(self):
        """Rule 26, Sub-plan How ("The five never-OK rules do not change") (guard): the template's `## Never OK` lists
        the same five rules, each with its lines, and "Reviewing A PR" step 2 applies the same five, word for word, as
        the plan found them (baseline 7c112aa); a missing suspicion is never a sixth."""
        def numbered(text, start, stop):
            lines = text.splitlines()
            at = next(i for i, l in enumerate(lines) if re.match(start, l))
            end = next((i for i in range(at + 1, len(lines)) if re.match(stop, lines[i])), len(lines))
            return [l for l in lines[at:end] if l.strip()]

        for rel, start, stop in ((TEMPLATE, r"^## Never OK$", r"^Each line is named"),
                                 (JUDGE, r"^2\. \*\*Apply the five rules", r"^3\. \*\*Be strict")):
            with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
                old = numbered(handle.read(), start, stop)
            try:
                new = numbered(self.require(rel), start, stop)
            except StopIteration:
                self.fail("expected %r still in %s" % (start, rel))
            self.note("%s, from %s: %d lines then, %d now" % (rel, start, len(old), len(new)))
            self.assertEqual(new, old, "expected the five never-OK rules of %s unchanged, word for word" % rel)
        with open(os.path.join(BASELINE, JUDGE), encoding="utf-8") as handle:
            old_review = section(handle.read(), r"^Reviewing A PR$", 2) or ""
        with open(os.path.join(BASELINE, TEMPLATE), encoding="utf-8") as handle:
            old_never = template_part(handle.read(), "Never OK") or ""
        sixth = []
        for where, old, new in (("\"Reviewing A PR\" of %s" % JUDGE, old_review, self.review()),
                                ("`## Never OK` of %s" % TEMPLATE, old_never, self.part("Never OK"))):
            old_lines, old_sentences = set(old.splitlines()), {s for s, _ in said(old)}
            for line in new.splitlines():
                if line not in old_lines and re.match(r"^\s*([6-9]|\d\d)\. ", line):
                    sixth.append("%s: %s" % (where, line.strip()))
            for sentence, hidden in said(new):
                if sentence in old_sentences:
                    continue
                if re.search(SIXTH, hidden) or (re.search(r"(?i)\bnever[- ]OK\b", hidden) and not re.search(
                        r"(?i)\bfive never[- ]OK rules (do not|don't|never) change\b", hidden)):
                    sixth.append("%s: %s" % (where, sentence))
        self.note("new sentences or numbered lines that add a never-OK rule: %r" % sixth)
        self.assertEqual(sixth, [], "expected no sixth never-OK rule beside the five (rule 26), found: %r" % sixth)

    def test_guard_a_suspicion_is_never_a_ticket(self):
        """Rule 24 ("It is never a ticket"), Sub-plan Out of scope and How out of scope (guard): no sentence of the five
        files this Task changes has a suspicion or a `Not proven` line become a ticket, an issue or a PR comment."""
        bad = []
        for rel in TASK_FILES:
            for sentence, hidden in said(self.require(rel)):
                if not re.search(r"(?i)suspicion|Not proven", sentence):
                    continue
                if [w for w in re.findall(r"(?i)\b(tickets?|issues?|comments? on the PR|PR comments?)\b", hidden)
                        if not bound(hidden, r"\b%s\b" % re.escape(w))]:
                    bad.append("%s: %s" % (rel, sentence))
        self.note("sentences that make a suspicion a ticket, an issue or a comment: %r" % bad)
        self.assertEqual(bad, [], "expected a suspicion never to become a ticket, an issue or a PR comment, found: %r"
                         % bad)


class Review(Tells):
    """The judge's "Reviewing A PR" (rule 26, spec Behavior 3, Sub-plan How, the PR part of Must-have 5 as text)."""

    def test_review_reads_the_last_verdict_and_every_tasks_for_the_plan_pr(self):
        """Sub-plan How, rule 26, Other Specs ("only the last verdict of each Task counts"): it also reads the last
        verdict of the PR's entry in `plan/plan-<id>/verdicts/`, and for the Plan PR every Task's last verdict."""
        self.review_reads_sentence()

    def test_review_sends_back_missing_suspicion_for_each_line_not_in_bad_news(self):
        """Sub-plan How, rule 26, spec Behavior 3 and Examples row 5: it sends back `missing suspicion: <line>` for each
        `Suspicions` line not in `## Bad news`."""
        self.review_sends_back_sentence()

    def test_the_reply_carries_missing_suspicion(self):
        """Spec Behavior 3 ("replies `send back` with `missing suspicion: <line>`"): step 4's reply, which allows
        nothing else, names `missing suspicion: <line>` among what a send back holds."""
        lines = self.review().splitlines()
        step = items(lines, r"^4\. \*\*Reply\*\*")
        self.assertIsNotNone(step, "expected step 4 `**Reply**` of \"Reviewing A PR\" in %s" % JUDGE)
        self.save("reply-step.md", step)
        if "nothing else" not in flat(step):
            return
        said_it, denied = [], []
        for sentence, hidden, spans in said_spans(unfenced(step)):
            main = main_clause(hidden)
            for i, span in enumerate(spans):
                if "`C%d`" % i not in hidden or "missing suspicion: <line>" not in span:
                    continue
                clause = next(c for c in re.split(r"[,:;—–]", main) if "`C%d`" % i in c)
                before = re.findall(r"[\w'’-]+", clause[:clause.index("`C%d`" % i)].replace("`", ""))
                undone = re.search(UNDO + r"(\s+\w+){0,2}\s*$", " ".join(before), re.I)
                (denied if bound(main, token(i)) or undone else said_it).append(sentence)
        self.note("sentences of step 4 letting a send back hold it: %r\nsentences denying it: %r" % (said_it, denied))
        self.assertEqual(denied, [], "expected step 4 of \"Reviewing A PR\" never to deny that a send back holds "
                         "`missing suspicion: <line>`, found: %r" % denied)
        self.assertTrue(said_it, "expected step 4 of \"Reviewing A PR\", whose reply allows nothing else, to let a "
                        "send back hold `missing suspicion: <line>`, in a sentence (its example alone is not the rule), "
                        "found: %r" % step)


class ShippingAndReport(Tells):
    """`shipping.md` (rule 25, spec Behavior 4), `/cross-execute` step 4.4 (rule 27, spec Behavior 5) and the guide."""

    def test_shipping_gathers_each_tasks_last_suspicions_and_the_final_checks_for_bad_news(self):
        """Sub-plan How, rule 25, Other Specs: step 1 of `shipping.md`, before its PR Review, gathers each Task's last
        `Suspicions` line from `plan/plan-<id>/verdicts/`, with its Task PR link, and the final verification's, for the
        Plan PR's `## Bad news`."""
        lines = self.require(SHIPPING).splitlines()
        step = items(lines, r"^1\. \*\*Open one PR\*\*")
        self.assertIsNotNone(step, "expected step 1 `**Open one PR**` in %s" % SHIPPING)
        before = step.split("**Run the PR Review**")[0]
        self.assertNotEqual(before, step, "expected step 1 of %s still to run the PR Review" % SHIPPING)
        self.find(before, [r"\b[Gg]athers?\b", r"\beach Task's last `Suspicions`", r"`plan/plan-<id>/verdicts/`?",
                           r"\bwith its Task PR link\b", r"\bthe final verification's\b", r"`## Bad news`"],
                  "gather each Task's last `Suspicions` line from `plan/plan-<id>/verdicts/`, with its Task PR link, "
                  "and the final verification's, for the Plan PR's `## Bad news`",
                  "step 1 of %s, before its PR Review" % SHIPPING,
                  denied=(r"\b[Gg]athers?\b", r"\blast\b", r"\bfinal verification's\b"))

    def test_step_4_4_reports_how_many_suspicions_and_that_they_are_in_bad_news(self):
        """Sub-plan How, rule 27, spec Behavior 5: one bullet of step 4.4's report: the number of suspicions the run
        left, and that they are in the PRs' `## Bad news`."""
        body = section(self.require(EXECUTE), r"^4\. Wrap Up$", 2)
        self.assertIsNotNone(body, "expected `## 4. Wrap Up` in %s" % EXECUTE)
        step = items(body.splitlines(), r"^4\. \*\*Report to the main agent\*\*")
        self.assertIsNotNone(step, "expected step 4.4 `**Report to the main agent**` in %s" % EXECUTE)
        bullets = [b for b in re.findall(r"(?m)^\s+[*-] (.+)$", step)]
        self.note("step 4.4's list:\n%s" % "\n".join(bullets))
        hit = [b for b in bullets if re.search(r"\b(the number of|how many) suspicions (the run left|left by the run)\b",
                                               b)
               and re.search(r"\bthey are in the PRs['’] `## Bad news`", b)]
        self.assertTrue(hit, "expected a bullet of step 4.4's report giving the number of suspicions the run left, and "
                        "that they are in the PRs' `## Bad news`, found: %r" % bullets)
        hidden = masked(hit[0])[0]
        negated = [w for w in (r"\bnumber\b|\bhow many\b", r"\bsuspicions\b", r"\bthey are\b") if bound(hidden, w)]
        self.assertEqual(negated, [], "expected the bullet to give the number, found %r denied in %r" % (negated, hit[0]))

    def test_guide_says_where_suspicions_appear_by_the_final_report(self):
        """Sub-plan Final State and How: `docs/when-it-asks-you.md` gains one sentence by the final report (`## After
        the run`, before the answers) saying suspicions are in the pull requests' `## Bad news` (or as `Not proven`
        lines)."""
        body = section(self.require(GUIDE), r"^After the run$", 2)
        self.assertIsNotNone(body, "expected `## After the run` in %s" % GUIDE)
        near = body.split("- **Yes:**")[0]
        self.find(near, [r"(?i)\bsuspicions?\b", r"Bad news|Not proven", r"(?i)\bpull requests?\b|\bPRs?\b"],
                  "where suspicions appear: in the pull requests' `## Bad news`", "`## After the run` of %s, by the "
                  "final report" % GUIDE, denied=(r"\bpull requests?\b|\bPRs?\b", r"\bsuspicions?\b",
                                                      r"\b(appears?|are|is|shows?|listed|lists?|says?)\b"),
                  undone=True)


class Slides(Tells):
    """Slide 7 of the deck ("A suspicion on the PR") against the template (slide 1 is held by the opening line's
    Check)."""

    def test_slide_7_fits_the_template(self):
        """Final Verification (slides 1 and 7 describe the result), rules 24 and 25: the Bad news line slide 7 shows
        starts as the template's Task PR form does, and the Plan PR row holds slide 7's "each with its Task PR link"."""
        deck = self.require(DECK)
        slide = next((s for s in re.findall(r"<section.*?</section>", deck, re.S) if "A suspicion on the PR" in s), None)
        self.assertIsNotNone(slide, "expected the deck's slide \"A suspicion on the PR\"")
        plain = flat(re.sub(r"<[^>]+>", " ", slide).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))
        shown = re.search(r"Bad news (Not proven: [^()]+\([^)]+\)\.)", plain)
        self.note("slide 7's Bad news line: %r" % (shown and shown.group(1)))
        self.assertIsNotNone(shown, "expected slide 7 to show a `Not proven:` line under Bad news")
        cell = self.bad_news_row("Task PR")
        form = re.search(r"`(Not proven: )<the line, word for word>`", cell)
        self.assertIsNotNone(form, "expected the Task PR's `## Bad news` row to give the form %s, found: %r"
                             % (NOT_PROVEN, cell))
        self.assertTrue(shown.group(1).startswith(form.group(1)), "expected slide 7's line to start as the template's "
                        "form does")
        self.assertIn("each with its Task PR link", plain, "expected slide 7 to say the Plan PR lists each with its "
                      "Task PR link")
        self.assertIn("each with its Task PR link", self.bad_news_row("Plan PR"), "expected the Plan PR's `## Bad "
                      "news` row to list each `Not proven` line with its Task PR link, as slide 7 says")
