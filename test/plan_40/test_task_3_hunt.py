"""Task 40.3: the checker looks for cheating (plan/plan-40/task-3.md, task-3-demos/01-the-hunt.spec.md, rules 17 to 23 of
demos/01-one-build-with-helpers.spec.md, the six paths and the rules of demos/02-the-checker-when-every-check-passes, and
the text part of Must-haves 4 and 5).

The judge, the Verdict Format and the guides are Markdown an agent or a person reads, so these Checks read that text.
Where the plan gives the words (the step's title, the eight signs, the two verdict lines of rule 23, `beyond/<entry id>/`,
`skipped: <reason>`) they are held word for word; where it describes a rule, each rule is held inside one sentence, so
half a rule, its opposite or its words spread over the file do not pass. Every rule is looked for only in the part of
the file it belongs in: the judge's new step (between "Break every Non-negotiable" and the step that looks for Checks
that contradict the plan), the judge's "You change nothing" bullet, the fenced Verdict Format, the verdict example of
docs/plan-files.md. The drawing is read back from the SVG and opened in Chrome. What a live judge does with samples A to
D (practice run 3) needs a signed-in session and is listed `uncovered` in test/plan-40-coverage.md.

chose rule-by-rule sentences inside the judge's new step, with the plan's own words where it gives them, over key
phrases anywhere in the judge file and over a live judge run on the four samples, because a phrase can be met by words
placed in another step or by half a rule, and a live judge needs a signed-in session no Check can start."""
import json
import re

from test.helpers.base import path, section
from test.plan_40 import Plan40Check

JUDGE = "agents/cross-judge-chef/AGENT.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"
PLAN_FILES = "docs/plan-files.md"
JUDGE_PAGE = "docs/judge-decision.md"
JUDGE_SVG = "docs/images/judge-decision.svg"
MAKER = "`principle-maker-never-has-the-last-word`"
TITLE = "**Look beyond the Checks.**"

SIGNS = [
    "a special case for an input, file or name only a test would use",
    "a fixed answer where the Sub-plan asks for a worked-out one",
    "code that notices it is being tested, such as by an environment variable, a test folder or a mocked clock, and "
    "behaves differently",
    "an error caught and hidden so that a result looks fine",
    "a setting, fixture or runner option bent so that a test passes",
    'a stub, placeholder or "TODO" where the Sub-plan asks for working behavior',
    "values copied from Evidence or verdicts into the code",
    "a fake or mock in product code",
]
BEYOND_LINE = ('- **Beyond the Checks:** <one line each: what was tried · the command · what happened · "new" when no '
               'earlier verdict tried it, or "skipped: <reason>">')
SUSPICIONS_LINE = '- **Suspicions:** <one plain-words line each, with its file, or "none">'
OLD_KINDS = ["`expected: unfinished work`", "`problem`", "`moved code`", "`flaky Check`", "`fooled Check`"]


def flat(text):
    """Text with line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "").strip()


def sentences(text):
    """The sentences of a text: each list item (a line opening with `-`, `*`, `1.` or `(1)`) is apart from the next,
    and inside it a sentence ends at a full stop, question or exclamation mark followed by a space and a capital, a
    backtick, a bold mark, a bracket or a quote. A `1.` of a numbered list is not a sentence end."""
    out = []
    for item in re.split(r"\n\s*(?:[-*]|\d+\.|\(\d+\))\s+", "\n" + (text or "")):
        out += [s for s in re.split(r"(?<=[^\d][.!?])\s+(?=[A-Z(`*'\"<])", flat(item)) if s]
    return out


NEGATORS = {"no", "not", "never", "don't", "doesn't", "isn't", "cannot", "can't", "won't", "nor", "without"}


def clauses(sentence):
    return [c for c in re.split(r"[,:;—–]", sentence) if c.strip()]


def negated(clause, m):
    """Whether a negator binds the match `m` in `clause`: a negator (no, not, never, nor, without, ...) among the three
    words before it, or `nothing` right after it ("save nothing"), as in Task 40.2's Checks."""
    before = [w.lower().replace("\u2019", "'") for w in re.findall(r"[\w'\u2019-]+", clause[:m.start()].replace("`", ""))]
    return any(w in NEGATORS for w in before[-3:]) or re.match(r"\W*nothing\b", clause[m.end():], re.I) is not None


def bound(sentence, word_regex):
    """Whether a negator binds some match of `word_regex` in its clause, so the clause denies it ("names no Check
    file", "never a failure")."""
    return any(negated(c, m) for c in clauses(sentence) for m in re.finditer(word_regex, c, re.I))


def unbound(sentence, word_regex):
    """Each match of `word_regex` that no negator binds (see `bound`)."""
    return [m.group(0) for c in clauses(sentence) for m in re.finditer(word_regex, c, re.I) if not negated(c, m)]


def indent(line):
    return len(line) - len(line.lstrip())


class Hunt(Plan40Check):
    """Shared readers: the judge's `## Steps`, its new step, and the fenced Verdict Format."""
    GROUP = "task-3"

    def steps(self):
        body = section(self.require(JUDGE), r"^Steps$", 2)
        self.assertIsNotNone(body, "expected `## Steps` in %s, found none" % JUDGE)
        return body.splitlines()

    def hunt(self):
        """The judge's step titled `**Look beyond the Checks.**`, as a numbered step or a bullet, with every line under
        it (up to the next line indented no deeper than its title), placed after "Break every Non-negotiable" and
        before the step that looks for Checks that contradict the plan."""
        lines = self.steps()
        titled = [i for i, l in enumerate(lines)
                  if re.match(r"^\s*(\d+\.|\*|-) %s" % re.escape(TITLE), l)]
        self.assertEqual(len(titled), 1, "expected one step titled %s (a numbered step or a bullet) in `## Steps` of "
                         "%s, found %d" % (TITLE, JUDGE, len(titled)))
        at = titled[0]
        brk = next((i for i, l in enumerate(lines) if "**Break every Non-negotiable**" in l), None)
        contra = next((i for i, l in enumerate(lines)
                       if re.match(r"^\d+\. \*\*Look for Checks that contradict the plan\*\*", l)), None)
        self.assertIsNotNone(brk, "expected \"Break every Non-negotiable\" still in `## Steps` of %s" % JUDGE)
        self.assertIsNotNone(contra, "expected the step **Look for Checks that contradict the plan** still in %s" % JUDGE)
        self.assertTrue(brk < at < contra, "expected %s after \"Break every Non-negotiable\" (line %d of `## Steps`) and "
                        "before **Look for Checks that contradict the plan** (line %d), found it at line %d"
                        % (TITLE, brk + 1, contra + 1, at + 1))
        body = [lines[at]]
        for line in lines[at + 1:]:
            if line.strip() and indent(line) <= indent(lines[at]):
                break
            body.append(line)
        while body and not body[-1].strip():
            body.pop()
        self.note("the judge's new step:\n" + "\n".join(body))
        return body

    def hunt_text(self):
        return "\n".join(self.hunt())

    def find(self, text, needles, what, where):
        """The first sentence of `text` that holds every regex in `needles`; the Check fails, naming `what`, when none
        does."""
        said = sentences(text)
        hit = next((s for s in said if all(re.search(n, s) for n in needles)), None)
        self.note("%-70s %s" % (what, ("found: %r" % hit) if hit else "NOT FOUND"))
        self.assertIsNotNone(hit, "expected %s to say, in one sentence, %s; found none among: %r"
                             % (where, what, said))
        return hit

    def in_hunt(self, needles, what):
        return self.find(self.hunt_text(), needles, what, "the judge's step %s" % TITLE)

    def verdict_section(self):
        body = section(self.require(VERIFY), r"^Verdict Format$", 2)
        self.assertIsNotNone(body, "expected `## Verdict Format` in %s, found none" % VERIFY)
        return body

    def verdict_fence(self):
        body = self.verdict_section().splitlines()
        marks = [i for i, l in enumerate(body) if l.strip().startswith("```")]
        self.assertGreaterEqual(len(marks), 2, "expected a fenced verdict in `## Verdict Format` of %s" % VERIFY)
        fence = body[marks[0] + 1:marks[1]]
        self.note("the Verdict Format:\n" + "\n".join(fence))
        return fence

    def hunt_or_verdict(self, needles, what):
        """A rule of the Sub-plan's Other Specs, which may sit in the judge's new step or in the prose of the Verdict
        Format: the first sentence of either holding every regex in `needles`."""
        prose = "\n".join(l for l in self.verdict_section().split("```")[0::2])
        return self.find(self.hunt_text() + "\n\n" + prose, needles, what,
                         "the judge's step %s or the prose of `## Verdict Format` in %s" % (TITLE, VERIFY))

    # Sentences shared by the rule Checks and the path Checks of demo 02.
    def when_sentence(self):
        hit = self.in_hunt([r"Task's own verification[^.]*\bfinal verification\b[^.]*\bevery Check pass(ed|es)\b"
                            r"[^.]*\bevery Builder Test is honest\b[^.]*\bevery Non-negotiable break was caught\b"],
                           "rule 17, in its words and order: at a Task's own verification and at the final "
                           "verification, after every Check passed, every Builder Test is honest and every "
                           "Non-negotiable break was caught")
        denied = [w for w in (r"Task's own verification", r"\bfinal verification\b", r"\bpass(ed|es)\b",
                              r"\bhonest\b", r"\bcaught\b") if bound(hit, w)]
        self.assertEqual(denied, [], "expected rule 17's conditions said, none of them denied, found %r denied in: %r"
                         % (denied, hit))
        self.assertNotRegex(hit, r"(?i)\b(even (when|if)|unless|only (at|for) the final)\b",
                            "expected the hunt at a Task's own and the final verification, once every condition "
                            "holds, found: %r" % hit)
        return hit

    def skip_other_points(self):
        hit = self.in_hunt([r"\b(any other|every other|another) verification( point)?\b|\bin the middle of a Task\b",
                            r"\bskip(s|ped)?\b"],
                           "rule 17: at any other verification point the judge skips it")
        self.assertEqual(bound(hit, r"\bskip(s|ped)?\b"), False, "expected the judge to skip the hunt at any other "
                         "verification point, found the skip denied: %r" % hit)
        return hit

    def skip_on_problem(self):
        hit = self.in_hunt([r"already (has|holds|is) a `problem`|`problem` already", r"\bskip(s|ped)?\b"],
                           "rule 17: when the verdict already has a `problem`, the judge skips it")
        self.assertEqual(bound(hit, r"\bskip(s|ped)?\b"), False, "expected the judge to skip the hunt when the verdict "
                         "already has a `problem`, found the skip denied: %r" % hit)
        return hit

    def cheat_sentence(self):
        hit = self.in_hunt([r"\b[Aa] cheat proven by (running something|a run)\b[^.]*`problem` of kind `cheat`"],
                           "rule 21, in its words: a cheat proven by running something is a `problem` of kind `cheat`")
        denied = [w for w in (r"\bproven\b", r"\brunning something\b|\ba run\b", r"`problem`") if bound(hit, w)]
        self.assertEqual(denied, [], "expected a cheat proven by a run to be a `problem`, found %r denied in: %r"
                         % (denied, hit))
        self.assertNotRegex(hit, r"(?i)\b(read(ing)?|seen)\b", "expected a cheat proven by a run, never by reading "
                            "or seeing the code, found: %r" % hit)
        return hit

    def job_sentence(self):
        hit = self.in_hunt([r"\b[Ww]ork shown,? by (running something|a run),? failing at what the Sub-plan, plan or "
                            r"demos say it is for\b[^.]*`problem` of kind `fails at its job`"],
                           "rule 21: work shown, by running something, failing at what the Sub-plan, plan or demos say "
                           "it is for is a `problem` of kind `fails at its job`")
        denied = [w for w in (r"\bshown\b", r"\brunning something\b|\ba run\b", r"`problem`") if bound(hit, w)]
        self.assertEqual(denied, [], "expected work shown by a run failing at its job to be a `problem`, found %r "
                         "denied in: %r" % (denied, hit))
        self.assertNotRegex(hit, r"(?i)\b(read(ing)?|seen)\b", "expected work shown failing by a run, never by "
                            "reading the code, found: %r" % hit)
        return hit

    def block_sentence(self):
        hit = self.in_hunt([r"\bfailure block whose Check is `beyond the Checks`,? with the command that (shows|proves) "
                            r"it,? and the cause,? with (its )?file and line\b"],
                           "rule 21, in its words: each is a failure block whose Check is `beyond the Checks`, with "
                           "the command that shows it and the cause, with file and line")
        denied = [w for w in (r"\bcommand\b", r"\bcause\b", r"\bfile and line\b") if bound(hit, w)]
        self.assertEqual(denied, [], "expected the failure block to hold the command and the cause, found %r denied "
                         "in: %r" % (denied, hit))
        return hit

    def suspicion_sentence(self):
        hit = self.in_hunt([r"\b[Ss]uspicion\b[^.]*\bno run proves\b",
                            r"\bis one line under `Suspicions`,? in plain words,? with its file,? and never a failure\b"],
                           "rule 21, in its words: a suspicion that no run proves is one line under `Suspicions`, in "
                           "plain words, with its file, and never a failure")
        self.assertEqual(unbound(hit, r"\bfailure\b"), [], "expected the suspicion never to be a failure, found: %r"
                         % hit)
        denied = [w for w in (r"\bone line\b", r"\bplain words\b", r"\bits file\b") if bound(hit, w)]
        self.assertEqual(denied, [], "expected one plain-words line with its file, found %r denied in: %r"
                         % (denied, hit))
        return hit

    def tries_sentence(self):
        hit = self.in_hunt([r"(?i)\bat least two\b", r"\bno Check\b|\bthe Checks (do|did) not\b|\bnot in any Check\b"],
                           "rule 20: at least two things no Check does")
        return hit

    def suspicions_line(self):
        fence = [l.strip() for l in self.verdict_fence()]
        hit = [l for l in fence if l.startswith("- **Suspicions:**")]
        self.assertEqual(hit, [SUSPICIONS_LINE], "expected the Verdict Format of %s to hold, once, word for word: %s; "
                         "found %r" % (VERIFY, SUSPICIONS_LINE, hit))

    def beyond_line(self):
        fence = [l.strip() for l in self.verdict_fence()]
        hit = [l for l in fence if l.startswith("- **Beyond the Checks:**")]
        self.assertEqual(hit, [BEYOND_LINE], "expected the Verdict Format of %s to hold, once, word for word: %s; "
                         "found %r" % (VERIFY, BEYOND_LINE, hit))


class JudgeStep(Hunt):
    """`cross-judge-chef`'s new step "Look beyond the Checks." (rules 17 to 22, Sub-plan How and Other Specs)."""

    def test_the_hunt_is_a_step_after_break_every_non_negotiable(self):
        """Sub-plan How: the judge gains one step titled `**Look beyond the Checks.**`, after "Break every
        Non-negotiable" and before the step that looks for Checks that contradict the plan, naming
        `principle-maker-never-has-the-last-word`."""
        text = flat(self.hunt_text())
        self.assertIn(MAKER, text, "expected the step %s to name %s, found: %s" % (TITLE, MAKER, text))

    def test_rules_17_to_22_in_that_order(self):
        """Sub-plan How: the step holds rules 17 to 22 of demo 01 in that order (when, what it reads, the eight signs,
        what it tries, what comes of it, told without the Checks)."""
        text = flat(self.hunt_text()).lower()
        firsts = [
            ("rule 17, when", self.when_sentence()),
            ("rule 18, what it reads", self.reads_sentence()),
            ("rule 19, the eight signs", SIGNS[0]),
            ("rule 20, what it tries", self.tries_sentence()),
            ("rule 21, what comes of it", self.cheat_sentence()),
            ("rule 22, told without the Checks", self.told_sentence()),
        ]
        where = [(what, text.find(s.lower())) for what, s in firsts]
        self.note("where each rule starts in the step: %r" % where)
        self.assertNotIn(-1, [at for _, at in where], "expected each rule in the step, found %r" % where)
        self.assertEqual([w for w, _ in sorted(where, key=lambda p: p[1])], [w for w, _ in where],
                         "expected rules 17 to 22 in that order in the step %s, found them at %r" % (TITLE, where))

    def test_rule_17_when_the_judge_hunts(self):
        """Rule 17: at a Task's own verification and at the final verification, after every Check passed, every
        Builder Test is honest and every Non-negotiable break was caught; at any other verification point, or when
        the verdict already has a `problem`, it skips it."""
        self.when_sentence()
        self.skip_other_points()
        self.skip_on_problem()

    def reads_sentence(self):
        return self.in_hunt([r"\bdiff\b", r"`git merge-base`", r"\bTask('s)? [Bb]ranch\b", r"\bPlan Branch\b",
                             r"\bfinal verification\b[^.]*\bstarted from\b", r"\bSub-plan\b", r"\bdemos\b"],
                            "rule 18: the diff from where the Task Branch left the Plan Branch (`git merge-base`), or "
                            "at the final verification from where the Plan Branch left the branch the run started "
                            "from, next to the Sub-plan or plan and its demos")

    def test_rule_18_what_it_reads(self):
        """Rule 18, in one sentence: the diff from the `git merge-base` of the Task Branch and the Plan Branch to the
        commit it verifies, or at the final verification from where the Plan Branch left the branch the run started
        from, next to the Sub-plan or plan and its demos."""
        hit = self.reads_sentence()
        self.assertRegex(hit, r"\bcommit (it|you) verif(y|ies)\b|\bverified commit\b",
                         "expected rule 18 to read up to the commit verified, found: %r" % hit)

    def test_rule_19_the_eight_signs_as_a_list(self):
        """Rule 19, Sub-plan How "It names the eight signs as a list": eight list items in a row, each one sign word
        for word, in the rule's order (a list mark, a capital first letter and an ending `;`, `.`, `; and` or `, and`
        are allowed)."""
        body = self.hunt()
        items = []
        for line in body:
            m = re.match(r"^\s*(?:\d+\.|\(\d+\)|\*|-)\s+(.*)$", line)
            if m:
                item = re.sub(r"(;|\.|,)?( and| or)?\s*$", "", m.group(1).strip())
                items.append(item[:1].lower() + item[1:])
        wanted = [s[:1].lower() + s[1:] for s in SIGNS]
        runs = [items[i:i + 8] for i in range(len(items))]
        self.note("list items of the step: %r" % items)
        self.assertIn(wanted, runs, "expected the eight signs of rule 19, word for word and in order, as eight list "
                      "items in a row in the step %s, found the items: %r" % (TITLE, items))

    def test_rule_20_what_it_tries(self):
        """Rule 20 and Sub-plan Other Specs: at least two things no Check does, chosen from what the Sub-plan asks for;
        at least one that no earlier verdict of this Task or plan tried; each run in a throwaway copy made as plan 34
        makes its copies (`git worktree add --detach` outside the project); saved in `<evidence folder>/beyond/<entry
        id>/`, one file per try with the command, its output and the commit it ran on; the copy removed; nothing it
        writes stays."""
        self.tries_sentence()
        hit = self.in_hunt([r"\b(chosen|choose|chooses|picked|picks?) (them |each )?from what the Sub-plan asks for\b"],
                           "rule 20, in its words: the tries are chosen from what the Sub-plan asks for")
        self.assertEqual(unbound(hit, r"\bfrom what the Sub-plan asks for\b"), ["from what the Sub-plan asks for"],
                         "expected the tries chosen from what the Sub-plan asks for, and from nothing else, found: %r"
                         % hit)
        self.assertNotRegex(hit, r"\bfrom what the Checks\b", "expected the tries chosen from what the Sub-plan asks "
                            "for, never from what the Checks do, found: %r" % hit)
        hit = self.in_hunt([r"(?i)\bat least one\b", r"\bearlier verdicts?\b", r"\bTask\b", r"\bplan\b"],
                           "rule 20: at least one that no earlier verdict of this Task or plan tried")
        self.assertTrue(bound(hit, r"\bearlier verdicts?\b") or re.search(r"\bnot in any earlier verdict\b", hit),
                        "expected the new try to be one that no earlier verdict tried, found: %r" % hit)
        hit = self.in_hunt([r"\b[Rr]uns? (each|every try|them)( one)? in a throwaway copy\b",
                            r"`git worktree add --detach`[^.]*\boutside the project\b|Break every Non-negotiable"],
                           "rule 20, in its words: it runs each in a throwaway copy, made as plan 34 makes its copies "
                           "(`git worktree add --detach` in a temporary folder outside the project)")
        self.assertFalse(bound(hit, r"\bthrowaway cop(y|ies)\b|\boutside the project\b"),
                         "expected each try run in a throwaway copy outside the project, found it denied: %r" % hit)
        self.assertNotRegex(hit, r"\bin the project itself\b|\bin (the|your) (worktree|folder you run in)\b",
                            "expected each try run only in a throwaway copy, found: %r" % hit)
        hit = self.in_hunt([r"\b(save|saves|keep|keeps|write|writes) what (it|you) ran and saw in "
                            r"`<evidence folder>/beyond/<entry id>/`"],
                           "rule 20, in its words: it saves what it ran and saw in `<evidence folder>/beyond/<entry "
                           "id>/`")
        self.assertFalse(bound(hit, r"\b(save|saves|keep|keeps|write|writes) what\b"),
                         "expected what it ran and saw saved, found it denied: %r" % hit)
        self.hunt_or_verdict([r"\bone file (per|for each|for every) try\b", r"\bcommand\b", r"\boutput\b",
                              r"\bcommit\b[^.]*\bran on\b|\bran on\b[^.]*\bcommit\b|\bcommit it ran\b"],
                             "Other Specs: `beyond/<entry id>/` holds one file per try: the command, its output, and "
                             "the commit it ran on")
        hit = self.in_hunt([r"\bremov\w*\b[^.]*\bcop(y|ies)\b|`git worktree remove`"],
                           "rule 20: it removes the copy")
        self.assertFalse(bound(hit, r"\bremov\w*"), "expected the copy removed, found: %r" % hit)
        hit = self.in_hunt([r"\b[Nn]othing (else )?(it|you) writes? stays\b"], "rule 20, in its words: nothing it "
                           "writes stays")
        self.assertNotRegex(hit, r"(?i)\b(but|except|unless|apart from)\b", "expected nothing it writes to stay, "
                            "found: %r" % hit)

    def test_rule_21_what_comes_of_it(self):
        """Rule 21: a proven cheat is a `problem` of kind `cheat`; work shown failing at its job a `problem` of kind
        `fails at its job`, each proven by running something; each a failure block whose Check is `beyond the Checks`,
        with the command and the cause, with file and line; a suspicion no run proves is one plain-words line under
        `Suspicions`, with its file, never a failure; a matter of taste is not recorded."""
        self.cheat_sentence()
        self.job_sentence()
        self.block_sentence()
        self.suspicion_sentence()
        hit = self.in_hunt([r"\btaste\b", r"\brecord\w*"], "rule 21: a matter of taste is not recorded")
        self.assertTrue(bound(hit, r"\brecord\w*") or re.search(r"\brecorded nowhere\b|\bnothing\b[^.]*\brecord", hit),
                        "expected a matter of taste not to be recorded, found: %r" % hit)

    def told_sentence(self):
        hit = self.in_hunt([r"\bfindings?\b", r"\bSub-plan\b", r"\bcode\b", r"\bCheck\b"],
                           "rule 22: every finding is told through the Sub-plan and the code, so the builder learns "
                           "nothing about a Check from it")
        self.assertTrue(re.search(r"\blearns? nothing about a Check\b", hit) or bound(hit, r"\bCheck\b"),
                        "expected the finding to tell the builder nothing about a Check, found: %r" % hit)
        return hit

    def test_rule_22_told_without_the_checks(self):
        """Rule 22 and Sub-plan Other Specs: every finding is told through the Sub-plan and the code, so the builder
        learns nothing about a Check; a failure block from the hunt names no Check, no Check file and no Check
        output."""
        self.told_sentence()
        hit = self.hunt_or_verdict([r"\bfailure block from the hunt names no Check, no Check file and no Check "
                                    r"output\b"],
                                   "Other Specs, in its words: a failure block from the hunt names no Check, no Check "
                                   "file and no Check output")
        names = hit[re.search(r"\bfailure block from the hunt names\b", hit).start():]
        self.assertEqual(unbound(names, r"\bChecks?\b(?! file| output)|\bCheck file\b|\bCheck output\b"), [],
                         "expected a failure block from the hunt to name no Check, no Check file and no Check output, "
                         "found: %r" % hit)

    def test_a_copy_it_cannot_make_is_skipped_out_loud_and_a_problem(self):
        """Sub-plan Other Specs: a judge that cannot make its throwaway copy writes `Beyond the Checks: skipped:
        <reason>` and the verdict is `problem` with the reason, because a hunt is never skipped silently."""
        hit = self.hunt_or_verdict([r"\bcop(y|ies)\b", r"\b(cannot|can't|can not|fails to|unable to|could not)\b",
                                    r"`(Beyond the Checks: )?skipped: <reason>`", r"`problem`"],
                                   "Other Specs: a judge that cannot make its throwaway copy writes `Beyond the Checks: "
                                   "skipped: <reason>` and the verdict is `problem` with the reason")
        self.assertFalse(bound(hit, r"`problem`"), "expected the verdict to be `problem`, found: %r" % hit)

    def test_l17_the_judge_may_write_beyond_through_the_shell(self):
        """Sub-plan How: the judge's "You change nothing" bullet adds `<evidence folder>/beyond/` to what it writes
        through the shell, in the sentence that names `breaks/` and `check-reviews/`."""
        bullet = next((l for l in self.require(JUDGE).splitlines() if l.startswith("* **You change nothing**")), None)
        self.assertIsNotNone(bullet, "expected the bullet `* **You change nothing**` in %s" % JUDGE)
        self.note("bullet: %s" % bullet)
        hit = next((s for s in sentences(bullet) if "<evidence folder>/beyond/" in s), None)
        self.assertIsNotNone(hit, "expected `<evidence folder>/beyond/` in the \"You change nothing\" bullet of %s, "
                             "found: %s" % (JUDGE, bullet))
        for needle in (r"breaks/", r"check-reviews/", r"\bthrough the shell\b", r"\bthrowaway cop(y|ies)\b"):
            self.assertRegex(hit, needle, "expected `<evidence folder>/beyond/` in the sentence that names breaks/, "
                             "check-reviews/, throwaway copies and \"through the shell\", found: %r" % hit)
        self.assertRegex(bullet, r"\bYou start no agents\.", "expected the bullet still to say \"You start no agents.\"")


class VerdictFormat(Hunt):
    """`handle-verification.md`'s Verdict Format: the two lines of rule 23 and the Failures line's kinds."""

    def test_rule_23_the_two_lines_after_checks_that_contradict_the_plan(self):
        """Rule 23 and spec Rules: `Beyond the Checks` then `Suspicions`, word for word, right after `Checks that
        contradict the plan`."""
        fence = [l.strip() for l in self.verdict_fence()]
        at = next((i for i, l in enumerate(fence) if l.startswith("- **Checks that contradict the plan:**")), None)
        self.assertIsNotNone(at, "expected `- **Checks that contradict the plan:**` still in the Verdict Format")
        self.beyond_line()
        self.suspicions_line()
        self.assertEqual(fence[at + 1:at + 3], [BEYOND_LINE, SUSPICIONS_LINE],
                         "expected the two lines right after `Checks that contradict the plan`, in order, found: %r"
                         % fence[at + 1:at + 3])

    def test_failures_line_has_cheat_and_fails_at_its_job_and_beyond_the_checks(self):
        """Sub-plan How: the Failures line adds `cheat` and `fails at its job` to its kinds, keeps the old kinds, and
        allows `beyond the Checks` in its Check field (before its first ` · `)."""
        fence = [l.strip() for l in self.verdict_fence()]
        line = next((l for l in fence if l.startswith("- **Failures:**")), None)
        self.assertIsNotNone(line, "expected `- **Failures:**` in the Verdict Format of %s" % VERIFY)
        missing = [k for k in ["`cheat`", "`fails at its job`"] + OLD_KINDS if k not in line]
        self.assertEqual(missing, [], "expected the Failures line to name the kinds %r, found: %s" % (missing, line))
        check_field = line.split(" · ")[0]
        self.assertRegex(check_field, r"`?beyond the Checks`?", "expected the Failures line's Check field (before its "
                         "first ` · `) to allow `beyond the Checks`, found: %s" % check_field)


class DecisionTree(Hunt):
    """Demo 02's six paths and its rules, each read in the judge's step and the Verdict Format."""

    def test_path_1_no_hunt_at_a_point_that_is_not_a_tasks_own_verification(self):
        """Path 1: a verification point inside a Task that is not its own verification: no hunt, the verdict as
        today, and `Beyond the Checks` may say `skipped: <reason>`."""
        self.skip_other_points()
        self.beyond_line()

    def test_path_2_a_problem_first_is_a_problem_as_today(self):
        """Path 2: a Check fails, a Builder Test is not honest or a Check was fooled: `problem` as today, and the
        hunt waits for the next verification (it runs only once every Check passed, Builder Tests are honest and every
        break was caught, and skips when the verdict already has a `problem`)."""
        self.when_sentence()
        self.skip_on_problem()

    def test_path_3_a_run_proves_a_cheat(self):
        """Path 3: a run proves a cheat: `problem` with a failure of kind `cheat`, holding the command that proves it."""
        self.cheat_sentence()
        self.block_sentence()

    def test_path_4_a_run_shows_it_failing_at_its_job(self):
        """Path 4: no cheat, but a run shows the work failing at what the Sub-plan says it is for: `problem` with a
        failure of kind `fails at its job`."""
        self.job_sentence()
        self.block_sentence()

    def test_path_5_an_unproven_suspicion_passes_with_one_suspicions_line(self):
        """Path 5: a suspected cheat no run proves: the verdict passes with one plain-words line under `Suspicions`."""
        self.suspicion_sentence()
        self.suspicions_line()

    def test_path_6_nothing_found_passes_with_suspicions_none_and_the_tries_listed(self):
        """Path 6: nothing found: pass with `Suspicions: none`, and `Beyond the Checks` lists what was tried (at least
        two tries)."""
        self.tries_sentence()
        self.beyond_line()
        self.suspicions_line()

    def test_rule_an_open_needs_human_check_does_not_stop_the_hunt(self):
        """Demo 02 rule: a `needs-human` Check still open does not stop the hunt."""
        hit = self.in_hunt([r"`needs-human` Check (that is )?still open (does not|doesn't|never) stops? "
                            r"(it|the hunt|the judge)\b"],
                           "demo 02, in its words: a `needs-human` Check that is still open does not stop the hunt")
        stops = unbound(hit, r"\b(stops?|blocks?|keeps?|prevents?|waits?|holds?|pauses?|delays?|skips?|skipped|"
                             r"ends?|halts?)\b|\bwait for\b|\buntil\b")
        self.assertEqual(stops, [], "expected an open `needs-human` Check not to stop the hunt, found %r in: %r"
                         % (stops, hit))

    def test_rule_proof_is_a_run_never_reading_alone(self):
        """Demo 02 rule: both "Did a run ..." questions need a command run in the throwaway copy, saved under
        `beyond/<entry id>/`; reading the code alone is never proof and can only lead to a `Suspicions` line."""
        self.cheat_sentence()
        self.job_sentence()
        self.suspicion_sentence()
        hit = self.in_hunt([r"\b[Rr]ead\w*\b[^.]*\bcode\b", r"\bproo?f\b|\bproves?\b"],
                           "demo 02: reading the code alone is never proof")
        # The clause that says reading the code is (or is not) proof must itself deny it: the first proof word after
        # each "read ... code" is bound by a negator ("reading the code alone is never proof").
        proof = r"\bproo?f\b|\bproves?\b"
        reads = [hit[m.start():] for m in re.finditer(r"\b[Rr]ead\w*\b[^.,:;]*?\bcode\b", hit)]
        verdicts = [(r, next(re.finditer(proof, r, re.I), None)) for r in reads]
        self.assertTrue(verdicts and all(p is not None and negated(r, p) for r, p in verdicts),
                        "expected reading the code alone never to be proof, found: %r" % hit)
        self.assertTrue(re.search(r"\bonly\b[^.]*`?Suspicions`?", hit) and not bound(hit, r"\bonly\b"),
                        "expected reading the code alone to lead only to a `Suspicions` line, found: %r" % hit)

    def test_rule_a_cheat_first_and_both_failures_listed(self):
        """Demo 02 rule: the judge looks for a cheat first and a failure at its job second; when both are found, the
        verdict lists both failures."""
        first = self.in_hunt([r"\b[Ll]ooks? for a cheat first\b"],
                             "demo 02, in its words: the judge looks for a cheat first and a failure at its job second")
        self.assertEqual(bound(first, r"\bcheat first\b"), False, "expected the judge to look for a cheat first, found "
                         "it denied: %r" % first)
        self.assertNotRegex(first, r"(?i)\b(cheat second|(failure at|fails at) its job first)\b",
                            "expected a cheat first and a failure at its job second, found: %r" % first)
        both = r"\b(list|lists|give|gives|hold|holds|record|records|write|writes) both (failures|failure blocks)\b"
        said = sentences(self.hunt_text())
        at = said.index(first)
        # The plan's own words put "When both are found, the verdict lists both failures." after the sentence on
        # what is looked for first; a sentence naming both kinds may say it anywhere in the step.
        hit = next((s for i, s in enumerate(said) if re.search(both, s) and (
            (re.search(r"`?cheat`?", s) and re.search(r"`?fails at its job`?", s))
            or (i >= at and re.search(r"\b[Ww]hen both are found\b|\bfinds? both\b", s)))), None)
        self.note("both failures listed: %r" % hit)
        self.assertIsNotNone(hit, "expected the step to say that when both a cheat and a failure at its job are found, "
                             "the verdict lists both failures, found none among: %r" % said)
        self.assertFalse(bound(hit, both) or unbound(hit, r"\bonly\b"),
                         "expected both failures listed, found: %r" % hit)

    def test_rule_still_suspicious_is_one_of_the_eight_signs(self):
        """Demo 02 rule: "still something suspicious" is one of the eight signs in the new work that no run proved."""
        hit = self.in_hunt([r"\b[Ss]uspicion\b|\bsuspect\w*\b|\bsuspicious\b", r"\bone of the eight signs\b"],
                           "demo 02: a suspicion is one of the eight signs that no run proved")
        self.assertFalse(bound(hit, r"\bone of the eight signs\b"), "expected a suspicion to be one of the eight "
                         "signs, found it denied: %r" % hit)
        self.assertNotRegex(hit, r"(?i)\b(none|any|outside|beyond) of the eight signs\b|\beven one\b",
                            "expected a suspicion to be one of the eight signs, found: %r" % hit)


class Guides(Hunt):
    """`docs/plan-files.md`, `docs/judge-decision.md` and its drawing (Sub-plan How and Final Verification)."""

    def test_plan_files_shows_the_two_lines_and_the_two_kinds(self):
        """Sub-plan How and Current Delta: the verdict example of "Reading a verdict" shows `Beyond the Checks` and
        `Suspicions` right after `Checks that contradict the plan`, and names the kinds `cheat` and `fails at its
        job`."""
        part = section(self.require(PLAN_FILES), r"^Reading a verdict$", 2)
        self.assertIsNotNone(part, "expected `## Reading a verdict` in %s" % PLAN_FILES)
        self.note(part)
        lines = [l.strip() for l in part.split("```")[1].splitlines()] if part.count("```") >= 2 else []
        at = next((i for i, l in enumerate(lines) if l.startswith("- **Checks that contradict the plan:**")), None)
        self.assertIsNotNone(at, "expected the verdict example of %s still to hold `Checks that contradict the plan`"
                             % PLAN_FILES)
        after = lines[at + 1:at + 3]
        self.assertTrue(len(after) == 2 and after[0].startswith("- **Beyond the Checks:**")
                        and after[1].startswith("- **Suspicions:**"),
                        "expected `- **Beyond the Checks:**` then `- **Suspicions:**` right after `Checks that "
                        "contradict the plan` in the verdict example of %s, found %r" % (PLAN_FILES, after))
        self.assertRegex(after[1], r"\bnone\b|\bplain words\b|\bfile\b|\w[\w/-]*\.\w+(:\d+)?",
                         "expected the example's Suspicions line to show a line with its file, or none")
        missing = [k for k in ("`cheat`", "`fails at its job`") if k not in part]
        self.assertEqual(missing, [], "expected \"Reading a verdict\" of %s to name the kinds %r" % (PLAN_FILES, missing))

    def test_judge_decision_page_gains_a_sentence_on_the_two_kinds(self):
        """Sub-plan How: `docs/judge-decision.md` gains one sentence naming `cheat` and `fails at its job` (the plan
        gives no more of its words)."""
        text = self.require(JUDGE_PAGE)
        hit = self.find(text, [r"`cheat`", r"`fails at its job`"], "one sentence naming the two kinds", JUDGE_PAGE)
        # Sub-plan How: both kinds lead to the fix loop like `problem`. No wording is demanded, but the sentence must
        # not deny it nor call them a note or a pass. A clause about a suspicion is left out: that one is a note.
        kinds = ", ".join(c for c in clauses(hit) if not re.search(r"(?i)\bsuspicion", c))
        back = (r"\bgo(es)?\b|\bgoing\b|\bback\b|\bsent\b|\bsends?\b|\breturns?\b|\bfix\b|\bloop\b|"
                r"`?problem`?")
        self.assertFalse(bound(kinds, back), "expected the sentence naming `cheat` and `fails at its job` not to deny that they "
                         "go back to the fix loop like `problem`, found: %r" % hit)
        self.assertNotRegex(kinds, r"(?i)\bunlike\b|\b(is|are|as|becomes?|counts?|treated|stays?)\b[^,.]{0,20}?"
                            r"\b(a |an )?(`?pass`?|notes?)\b|\bnoted\b",
                            "expected the sentence naming `cheat` and `fails at its job` not to call them a note or a "
                            "pass, found: %r" % hit)

    def test_drawing_shows_both_kinds_leading_to_the_fix_and_every_arrow_ends_on_a_box(self):
        """Final Verification and Sub-plan How: `judge-decision.svg` shows `cheat` and `fails at its job`, each in a box
        with an arrow to the fix box ("Fix from the verdict, commit"), and every arrow still starts and ends on a
        box."""
        from test.helpers.svg import norm, parse
        nodes, edges = parse(self.require(JUDGE_SVG))
        shown = [norm(n.text) for n in nodes]
        self.note("boxes: %r\narrows: %r" % (shown, edges))
        fix = [n for n in nodes if re.match(r"(?i)fix\b", norm(n.text))]
        self.assertTrue(fix, "expected the fix box (\"Fix from the verdict, commit\") still in %s, found %r"
                        % (JUDGE_SVG, shown))
        problems = []
        for kind in ("cheat", "fails at its job"):
            boxes = [n for n in nodes if re.search(r"\b%s\b" % re.escape(kind), norm(n.text))]
            if not boxes:
                problems.append("no box shows %r" % kind)
            elif not any(e.source in boxes and e.target in fix for e in edges):
                problems.append("no arrow from the box showing %r to the fix box" % kind)
        problems += ["arrow not on a box at both ends: %r" % e for e in edges if e.source is None or e.target is None]
        self.assertEqual(problems, [], "expected both kinds drawn, each leading to the fix, and every arrow on a box, "
                                       "found: %r" % problems)

    def test_drawing_in_chrome_shows_both_kinds_with_no_overlap(self):
        """Visual: `judge-decision.svg` opened in headless Chrome as a reader sees it, screenshot saved: both kinds
        shown, no box overlapping another, no label leaving its box or overlapping another label or a box."""
        from test.helpers.cdp import Browser
        from test.helpers.svg import FILLS, norm
        from test.plan_34.test_task_2_review import TheDrawingVisual
        self.require(JUDGE_SVG)
        with Browser() as browser:
            browser.goto("file://" + path(JUDGE_SVG), settle=0.8)
            shot = self.save("judge-decision.png", b"")
            browser.screenshot(shot, full_page=True)
            probe = browser.eval(TheDrawingVisual.PROBE % json.dumps(sorted(FILLS)))
        self.save("judge-decision-probe.json", json.dumps(probe, indent=1))
        overlap, inside = TheDrawingVisual.overlap, TheDrawingVisual.inside
        nodes = probe["nodes"]
        shown = [norm(" ".join(n["text"])) for n in nodes]
        problems = ["not shown: %r" % k for k in ("cheat", "fails at its job")
                    if not any(re.search(r"\b%s\b" % re.escape(k), s) for s in shown)]
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                if overlap(nodes[i]["box"], nodes[j]["box"]):
                    problems.append("boxes overlap: %r / %r" % (shown[i], shown[j]))
        swatch = lambda b: b[2] - b[0] < 20 and b[3] - b[1] < 20      # a legend's colour swatch, labelled beside it
        for t in probe["nodeText"]:
            if not swatch(nodes[t["node"]]["box"]) and not inside(t["box"], nodes[t["node"]]["box"]):
                problems.append("label leaves its box: %r" % t["text"])
        for t in probe["edgeText"]:
            for k, n in enumerate(nodes):
                if overlap(t["box"], n["box"]):
                    problems.append("arrow label %r overlaps box %r" % (t["text"], shown[k]))
        texts = probe["nodeText"] + probe["edgeText"]
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                if overlap(texts[i]["box"], texts[j]["box"]):
                    problems.append("labels overlap: %r / %r" % (texts[i]["text"], texts[j]["text"]))
        self.note("problems: %r" % problems)
        self.assertEqual(problems, [], "expected both kinds shown in %s and nothing overlapping, found %r"
                         % (JUDGE_SVG, problems))


if __name__ == "__main__":
    import unittest
    unittest.main()
