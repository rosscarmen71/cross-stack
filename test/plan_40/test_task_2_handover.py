"""Task 40.2: a fresh agent takes over (plan/plan-40/task-2.md, task-2-demos/01-the-handover.spec.md, rules 13 to 16 of
demos/01-one-build-with-helpers.spec.md, slide 4 of its deck, and the text part of Must-have 6).

The playbook, the skill, the agent and the guide are Markdown an agent reads, so these Checks read that text. Where the
Sub-plan's How gives the words (step 4.5's "Running out of room." sentence, the Handover block, step 3.2 item 3's and
step 1.4's sentences, the `cross-execute-chef` bullet) they are held word for word; where it describes a step (step 8,
the guide's sentence) each part is held by what it says, one sentence at a time. Every rule is looked for only inside
the part of the file it belongs in: step 4.5's pass bullet, step 5.4's report, step 8, step 3.2 item 3, step 1.4, the
agent's bullets, the paragraph after the guide's first one. What a live build does (practice run 2) needs a signed-in
session and is listed `uncovered` in test/plan-40-coverage.md. Lines no rule touches are held by the plan-level guard.

chose the Sub-plan's own words found inside their own step over key phrases anywhere in the file and over a live
handover in a practice run, because a phrase can be met by words placed in another step or by half a rule, and a live
handover needs a signed-in session no Check can start."""
import re

from test.helpers.base import section
from test.plan_40 import Plan40Check

EXEC_CHEF = "agents/cross-execute-chef/AGENT.md"
EXECUTE = "skills/cross-execute/SKILL.md"
TASK = "skills/cross-execute/playbooks/handle-task.md"
LIFE = "docs/task-life-cycle.md"
DECK = "plan/plan-40/demos/01-one-build-with-helpers.slides.html"
SPEC = "plan/plan-40/task-2-demos/01-the-handover.spec.md"
HELPERS_PRINCIPLE = "`principle-use-helpers-on-purpose`"

RUNNING_OUT = ("**Running out of room.** If Claude Code has compacted your conversation, or you can no longer hold the "
               "Task in mind, and every helper is merged or stopped, stop here and report `handover` (step 5.4). Never "
               "do this inside the fix loop. (`principle-use-helpers-on-purpose`)")
HANDOVER_BLOCK = [
    "- **Handover:** after <item>, at <commit>, verdict <pass or pass with expected failures>",
    "- **Done:** <items>",
    "- **Left:** <items, in order>",
    '- **Tried:** <the attempt lines so far, or "none">',
    '- **Choices made:** <each, and why, or "none">',
    '- **Builder Tests:** <each file added or changed, or "none">',
    '- **Worth knowing:** <what is not in a commit, or "nothing">',
]
ON_HANDOVER = ("On `handover`, keep the entry `running`, save its verdict, and start a fresh Execution Sub-agent with the "
               "brief of `handle-task.md` step 1 plus the Handover block.")
MAIN_AGENT = ("On a `handover` report, start a fresh `cross-execute-chef` with the same brief, the Run Settings from the "
              "report, and 'carry on at step 3.2 from the queue file'.")
CHEF_BULLET = ("* **Running out of room.** Once Claude Code has compacted your conversation, start no new entry, wait "
               "until no agent you started is running, and end with a report to the main agent that opens with "
               "`handover` and lists the Run Settings you hold. A `needs-human` entry is later continued by a fresh "
               "Execution Sub-agent with its record and the answer, because a fresh you cannot resume another's "
               "sub-agent.")


def flat(text):
    """Text with Markdown line breaks and runs of spaces folded, so a sentence split over lines still matches."""
    return re.sub(r"\s+", " ", text or "").strip()


def sentences(text):
    """The sentences of flat text, split after a full stop, question or exclamation mark followed by a space."""
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(`*'\"<])", flat(text)) if s]


def quoted(sentence):
    """A regex for a sentence of the Sub-plan whose 'quoted' words may be in straight, curly or double quotes."""
    out = re.escape(sentence)
    return out.replace(re.escape("'"), "['\u2018\u2019\"\u201c\u201d]")


def block_lines(lines, start_regex, stop_regex):
    """The lines from the first matching `start_regex` up to (not including) the next matching `stop_regex`."""
    start = next((i for i, l in enumerate(lines) if re.match(start_regex, l)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if re.match(stop_regex, lines[i])), len(lines))
    return lines[start:end]


def report_of(check):
    """Step 5.4 of handle-task.md, from `4. **Report**` up to the next step heading, as lines."""
    body = section(check.require(TASK), r"^5\. Wrap Up$", 3)
    check.assertIsNotNone(body, "expected a step `### 5. Wrap Up` in %s, found none" % TASK)
    part = block_lines(body.splitlines(), r"^4\. \*\*Report\*\*", r"^\d+\. ")
    check.assertIsNotNone(part, "expected step 5.4 `4. **Report**` in %s, found none" % TASK)
    return part


def fenced(lines):
    """Every fenced block in `lines`, each as (index of its opening line, its list of lines)."""
    out, inside, start = [], None, None
    for at, line in enumerate(lines):
        if line.strip().startswith("```"):
            if inside is None:
                inside, start = [], at
            else:
                out.append((start, inside))
                inside = None
        elif inside is not None:
            inside.append(line)
    return out


def fences(lines):
    """Every fenced block in `lines`, each as its list of lines."""
    return [block for _, block in fenced(lines)]


NEGATORS = {"no", "not", "never", "don't", "doesn't", "isn't", "cannot", "can't", "won't", "nor"}


def clauses(sentence):
    """The clauses of a sentence, split at commas, colons, semicolons and dashes."""
    return [c for c in re.split(r"[,:;—–]", sentence) if c.strip()]


def unnegated(sentence, word_regex):
    """Each match of `word_regex` in `sentence` that no negator binds: a negator (no, not, never, ...) among the three
    words before it in the same clause ("no longer" is not one), or `nothing` right after it ("redo nothing")."""
    out = []
    for clause in clauses(sentence):
        for m in re.finditer(word_regex, clause, re.I):
            before = re.findall(r"[\w'’-]+", clause[:m.start()].replace("`", ""))
            before = [w.lower().replace("’", "'") for w in before]
            window = [w for i, w in enumerate(before[-3:])
                      if not (w == "no" and before[-3:][i + 1:i + 2] == ["longer"])]
            if any(w in NEGATORS for w in window) or re.match(r"\W*nothing\b", clause[m.end():], re.I):
                continue
            out.append(m.group(0))
    return out


def fits(template, line):
    """Whether `line` is `template` with each `<placeholder>` filled in."""
    pieces = re.split(r"<[^<>]*(?:<[^<>]*>[^<>]*)*>", template)
    return re.match("^" + ".+".join(re.escape(p) for p in pieces) + "$", line) is not None


class HandleTask(Plan40Check):
    """`handle-task.md`: step 4.5's "Running out of room.", step 5.4's `handover` and Handover block, and the new step 8
    (rules 13 to 15, spec Behaviors 1, 2 and 4, Examples rows 1 to 3, Sub-plan Other Specs)."""
    GROUP = "task-2"

    def step(self, number, title):
        body = section(self.require(TASK), r"^%d\. %s$" % (number, title), 3)
        self.assertIsNotNone(body, "expected a step `### %d. %s` in %s, found none" % (number, title, TASK))
        return body

    def pass_bullet(self):
        """Step 4.5's pass bullet: the line `* **Pass**, or **pass with expected failures**` with every line under it,
        up to the next bullet of step 4.5's list or the end of the item."""
        lines = self.step(4, "Execute Each Actionable Item").splitlines()
        item = block_lines(lines, r"^5\. \*\*At a verification point\.\*\*", r"^\d+\. |^\s*\*\*The fix loop\.\*\*")
        self.assertIsNotNone(item, "expected step 4 item `5. **At a verification point.**` in %s, found none" % TASK)
        bullet = block_lines(item, r"^   \* \*\*Pass\*\*, or \*\*pass with expected failures\*\*", r"^   \* |^\S")
        self.assertIsNotNone(bullet, "expected step 4.5's bullet `* **Pass**, or **pass with expected failures**` in %s"
                             % TASK)
        while bullet and not bullet[-1].strip():
            bullet.pop()
        self.note("step 4.5 pass bullet:\n" + "\n".join(bullet))
        return "\n".join(bullet)

    def report(self):
        """Step 5.4, from `4. **Report**` up to the next step heading."""
        return report_of(self)

    def test_step_4_5_running_out_of_room_hands_over_on_a_pass(self):
        """Rule 13, spec Behavior 1, Example row 1: the Sub-plan's sentence, word for word, inside step 4.5's pass
        bullet (on a pass, never elsewhere)."""
        bullet = flat(self.pass_bullet())
        self.note("looked for, inside the pass bullet: %s" % RUNNING_OUT)
        self.assertIn(RUNNING_OUT, bullet, "expected the Sub-plan's \"Running out of room.\" sentences, word for word, "
                      "inside step 4.5's pass bullet of %s, found: %s" % (TASK, bullet))

    def test_guard_the_fix_loop_never_hands_over(self):
        """Rule 13, spec Behavior 2, Example row 2: compacted in the fix loop, the builder carries on; the fix loop (from
        `**The fix loop.**` up to `**Review a changed Check**`) never says to report `handover`. A sentence is excused
        only where a negator binds the handover itself ("never hand over", "do not report `handover`"), not because
        "no" or "not" stands elsewhere in it; a sentence on running out of room or compaction must also say to carry
        on or not to hand over."""
        lines = self.step(4, "Execute Each Actionable Item").splitlines()
        loop = block_lines(lines, r"^\s*\*\*The fix loop\.\*\*", r"^\s*\*\*Review a changed Check\*\*")
        self.assertIsNotNone(loop, "expected `**The fix loop.**` in step 4 of %s" % TASK)
        text = flat("\n".join(loop))
        self.note("fix loop:\n" + "\n".join(loop))
        hand = r"\bhandover\b|\bhand(s|ed|ing)? (it )?over\b"
        hits = []
        for s in sentences(text):
            if unnegated(s, hand):
                hits.append(s)
            elif (re.search(r"running out of room|compact\w*|no longer hold", s, re.I)
                  and not re.search(r"\b(carry|carries|go|goes|keep|keeps) on\b|\bkeep going\b", s, re.I)
                  and not re.search(hand, s, re.I)):
                hits.append(s)
        self.note("sentences of the fix loop that hand over: %r" % hits)
        self.assertEqual(hits, [], "expected the fix loop never to hand over, found: %r" % hits)

    def test_step_5_4_entries_allows_t_handover(self):
        """Rule 14, Sub-plan How: `Entries` allows `T<n>: handover`; the V<n> part stays as it is."""
        block = [l.strip() for f in fences(self.report()) for l in f]
        entries = [l for l in block if l.startswith("- **Entries:**")]
        self.note("Entries lines: %r" % entries)
        self.assertEqual(len(entries), 1, "expected one `- **Entries:**` line in step 5.4's report of %s, found %d"
                         % (TASK, len(entries)))
        hit = re.match(r"^- \*\*Entries:\*\* T<n>: (.*?)\. V<n>: (.*)$", entries[0])
        self.assertTrue(hit, "expected `- **Entries:** T<n>: ... . V<n>: ...`, found: %s" % entries[0])
        task_values = [v.strip() for v in hit.group(1).split("|")]
        self.assertEqual(sorted(task_values), sorted(["done", "needs-human", "failed", "handover"]),
                         "expected `T<n>:` to allow done, needs-human, failed and handover, found: %r" % task_values)
        self.assertEqual(hit.group(2), "done | needs-human | failed",
                         "expected `V<n>: done | needs-human | failed` kept, found: %s" % hit.group(2))

    def test_step_5_4_the_handover_block_only_on_handover(self):
        """Rule 14, Sub-plan How, Example row 1: step 5.4's report gains the Handover block, word for word and in order,
        and only on `handover`: the sentence that leads into the block's fence (the last one before it, with the one
        before that when it says "only then") ties the block to `handover` with "only then", "only on", "only when",
        "only for", "only if" or "only in", and never says "always" or "every"."""
        part = self.report()
        found, at = None, None
        for start, fence in fenced(part):
            stripped = [l.strip() for l in fence]
            for i in range(len(stripped)):
                if stripped[i:i + len(HANDOVER_BLOCK)] == HANDOVER_BLOCK:
                    found, at = fence[i:i + len(HANDOVER_BLOCK)], start
        self.note("step 5.4:\n" + "\n".join(part))
        self.assertIsNotNone(found, "expected the Handover block, word for word and in order, in a fenced block of step "
                             "5.4 of %s, found none" % TASK)
        indent = [len(l) - len(l.lstrip()) for l in found]
        self.assertTrue(all(i > indent[0] for i in indent[1:]), "expected Done to Worth knowing nested under the "
                        "`Handover` line, found indents %r" % indent)
        above = part[:at]
        while above and not above[-1].strip():
            above.pop()
        lead = []
        while above and above[-1].strip() and not above[-1].strip().startswith("```"):
            lead.insert(0, above.pop())
        said = sentences("\n".join(lead))
        self.note("the text leading into the block's fence: %r" % said[-2:])
        self.assertTrue(said, "expected a sentence right before the Handover block's fence in step 5.4 of %s saying it "
                        "is only for `handover`, found none" % TASK)
        last = said[-1]
        tie = r"\bonly,? (then|on|when|for|if|in)\b"
        bound = re.search(tie, last, re.I) and (
            "handover" in last or (re.search(r"\bonly,? then\b", last, re.I) and len(said) > 1 and "handover" in said[-2]))
        self.assertTrue(bound and not re.search(r"\b(always|every)\b", last, re.I),
                        "expected the sentence leading into the Handover block (step 5.4 of %s) to say the report gains "
                        "it only on `handover` (\"only then\", \"only on\", ...), found: %r" % (TASK, last))

    def test_step_8_when_you_take_over(self):
        """Rule 15, spec Behavior 4, Sub-plan How: step 8 for the fresh builder, each part in its own sentence."""
        body = self.step(8, "When You Take Over")
        self.note("step 8:\n" + body)
        said = sentences(body)
        wanted = {
            "a fresh Execution Sub-agent whose brief holds a Handover block":
                r"fresh Execution Sub-agent[^.]*brief[^.]*Handover|Handover[^.]*brief[^.]*fresh Execution Sub-agent",
            "reads the Sub-plan and plan as in step 2.1": r"\b[Rr]ead\w*[^.]*Sub-plan[^.]*plan[^.]*step 2\.1",
            "works in the existing worktree and branch": r"existing worktree and branch",
            "checks that the branch tip is the Handover's commit": r"branch tip[^.]*Handover'?s? commit|"
                                                                    r"Handover'?s? commit[^.]*branch tip",
            "rebuilds its to-do list from `Left`": r"to-do list[^.]*`Left`",
            "goes on at step 4 with the first item left": r"step 4[^.]*first item (left|not done|under `Left`)|"
                                                          r"first item (left|not done|under `Left`)[^.]*step 4",
            "its report covers the whole Task": r"report[^.]*whole Task",
        }
        absent = []
        for what, needle in wanted.items():
            hit = next((s for s in said if re.search(needle, s)), None)
            self.note("%-62s %s" % (what, ("found: %r" % hit) if hit else "NOT FOUND"))
            if not hit:
                absent.append(what)
        self.assertEqual(absent, [], "%s step 8: expected, each in one sentence, found missing: %s"
                         % (TASK, " | ".join(absent)))

    def test_step_8_a_wrong_branch_tip_is_needs_human_and_nothing_changes(self):
        """Sub-plan Other Specs, Example row 3: a fresh builder that finds the branch tip is not the Handover's commit
        reports `needs-human` with both commits, and changes nothing."""
        said = sentences(self.step(8, "When You Take Over"))
        tip = r"branch tip[^.]*Handover'?s? commit|Handover'?s? commit[^.]*branch tip"
        differs = r"\b(is not|isn't|differs|does not match|doesn't match|is other than)\b"
        explicit = (r"\btip\b[^.]*%s[^.]*Handover|Handover'?s? commit[^.]*%s[^.]*\btip\b|\btip\b[^.]*≠"
                    % (differs, differs))
        anaphoric = r"^(If|When) (it|they|the two|that)\b[^,]*%s|^(If|When) (they|the two) differ|^(If not|Otherwise)\b" \
                    % differs
        hits = []
        for i, s in enumerate(said):
            if not ("`needs-human`" in s and "both commits" in s
                    and re.search(r"chang\w* nothing|nothing (is )?changed|without changing anything", s)):
                continue
            if re.search(explicit, s) or (re.search(anaphoric, s) and i > 0 and re.search(tip, said[i - 1])):
                hits.append(s)
        self.note("sentences holding the wrong-tip rule: %r" % hits)
        self.assertTrue(hits, "expected step 8 of %s to say, in one sentence (or one that opens \"If it is not\" right "
                        "after the sentence on the branch tip and the Handover's commit), that when the tip is not the "
                        "Handover's commit the builder reports `needs-human` with both commits and changes nothing, found "
                        "none in: %r" % (TASK, said))

    def test_step_8_gives_no_new_fix_attempts(self):
        """Sub-plan Other Specs: a handover does not reset or add fix attempts. Step 8 exists, and no sentence of it
        grants new, fresh, reset, more, another or added fix attempts; a sentence is excused only where a negator binds
        that word ("does not reset or add fix attempts"), not because "no" stands elsewhere in it. "new" before
        "(verification) point" is about the point, not the attempts."""
        said = sentences(self.step(8, "When You Take Over"))
        grant = r"\b(new|fresh|more|another)\b(?!\s+(verification\s+)?points?\b)|\breset\w*|\badd(s|ed|ing)?\b"
        grants = [s for s in said if re.search(r"fix attempts?", s) and unnegated(s, grant)]
        self.note("sentences of step 8 that grant fix attempts: %r" % grants)
        self.assertEqual(grants, [], "expected step 8 of %s to give no new fix attempts, found: %r" % (TASK, grants))

    def test_step_8_redoes_nothing_that_is_committed(self):
        """Rule 15, spec Behavior 4: the fresh builder redoes nothing under `Done`, nothing committed. Step 8 exists, and
        no sentence of it tells the builder to redo, repeat, re-run or re-execute work that is done or committed; a
        sentence is excused only where a negator binds that verb ("never redo", "redo nothing")."""
        said = sentences(self.step(8, "When You Take Over"))
        redo = (r"\bre-?do(es|ne|ing)?\b|\brepeat\w*|\bre-?run\w*|\bre-?execut\w*|\bre-?implement\w*|\bstart\w* over\b|"
                r"\b(do|does|run|runs|build|builds|make|makes)\b[^.,;:]{0,40}?\bagain\b")
        done = r"`Done`|\bdone\b|\bcommitted\b|\balready\b"
        hits = [s for s in said if re.search(done, s, re.I) and unnegated(s, redo)]
        self.note("sentences of step 8 that redo done work: %r" % hits)
        self.assertEqual(hits, [], "expected step 8 of %s never to redo work that is done or committed, found: %r"
                         % (TASK, hits))


class ExecutionAgent(Plan40Check):
    """`/cross-execute` step 3.2 item 3 and step 1.4, and the `cross-execute-chef` bullet (rules 15 and 16, spec
    Behaviors 3 and 5, Rules 2 and 3, Example row 4)."""
    GROUP = "task-2"

    def item(self, lines, start, what):
        part = block_lines(lines, start, r"^\d+\. |^#")
        self.assertIsNotNone(part, "expected %s in %s, found none" % (what, EXECUTE))
        text = flat("\n".join(part))
        self.note("%s:\n%s" % (what, text))
        return text

    def step_3_2_item_3(self):
        body = section(self.require(EXECUTE), r"^3\.2\. Run The Execution Queue$", 3)
        self.assertIsNotNone(body, "expected `### 3.2. Run The Execution Queue` in %s" % EXECUTE)
        return self.item(body.splitlines(), r"^3\. \*\*Record every report\.\*\*", "step 3.2 item 3")

    def test_step_3_2_item_3_on_handover_keeps_the_entry_running(self):
        """Rule 15, spec Behavior 3, Sub-plan How: the sentence word for word inside step 3.2 item 3 (the playbook may be
        named `handle-task.md` or `./playbooks/handle-task.md`)."""
        text = self.step_3_2_item_3()
        wanted = re.escape(ON_HANDOVER).replace(re.escape("`handle-task.md`"), r"`(\./playbooks/)?handle-task\.md`")
        self.assertRegex(text, wanted, "expected, inside step 3.2 item 3 of %s: %s" % (EXECUTE, ON_HANDOVER))

    def test_every_handover_gets_a_dated_road_map_line(self):
        """Spec Rule 3: a dated line in `road map evolution` for every handover, in the spec's two forms, each in a
        sentence about `road map evolution` in its own place: a builder's handover in step 3.2 item 3, the Execution
        Agent's own in the `cross-execute-chef` bullet `* **Running out of room.**` among its rules."""
        rules = self.require(EXEC_CHEF).split("## Default Run Settings")[0]
        bullet = next((l for l in rules.splitlines() if l.startswith("* **Running out of room.**")), "")
        self.note("cross-execute-chef bullet: %r" % bullet)
        absent = []
        for form, place, where in (
                ("<date> · T<n> handed over after <item> at <commit>", self.step_3_2_item_3(),
                 "step 3.2 item 3 of %s" % EXECUTE),
                ("<date> · the Execution Agent handed over after <entry>", flat(bullet),
                 "the `* **Running out of room.**` bullet of %s" % EXEC_CHEF)):
            hit = [s for s in sentences(place) if form in s and "road map evolution" in s]
            self.note("%-58s %s" % (form, ("found: %r" % hit[0]) if hit else "NOT FOUND in " + where))
            if not hit:
                absent.append("%s (in %s)" % (form, where))
        self.assertEqual(absent, [], "expected each form in a sentence on `road map evolution`, in its own place, found "
                                     "missing: %s" % " | ".join(absent))

    def test_step_1_4_main_agent_starts_a_fresh_execution_agent_on_handover(self):
        """Rule 16, spec Behavior 5, Sub-plan How: the sentence word for word in step 1.4, after "The main agent runs
        none of them"."""
        body = section(self.require(EXECUTE), r"^1\. Identify The Plan or Task$", 2)
        self.assertIsNotNone(body, "expected `## 1. Identify The Plan or Task` in %s" % EXECUTE)
        text = self.item(body.splitlines(), r"^4\. Hand over to the Execution Agent\.", "step 1.4")
        main = text.find("The main agent runs none of them")
        self.assertGreaterEqual(main, 0, "expected step 1.4 still to say what the main agent does")
        hit = re.search(quoted(MAIN_AGENT), text[main:])
        self.assertTrue(hit, "expected, in step 1.4 of %s after \"The main agent runs none of them\": %s"
                        % (EXECUTE, MAIN_AGENT))

    def test_execution_agent_hands_over_with_nothing_running(self):
        """Rule 16, spec Behavior 5, Example row 4, Sub-plan How: one bullet in `cross-execute-chef`, word for word, among
        its rules (before `## Default Run Settings`), naming `principle-use-helpers-on-purpose`."""
        text = self.require(EXEC_CHEF)
        rules = text.split("## Default Run Settings")[0]
        bullets = [l for l in rules.splitlines() if l.startswith("* **Running out of room.**")]
        self.note("bullets: %r" % bullets)
        self.assertEqual(len(bullets), 1, "expected one bullet `* **Running out of room.**` among the rules of %s, "
                         "found %d" % (EXEC_CHEF, len(bullets)))
        self.assertTrue(bullets[0].startswith(CHEF_BULLET), "expected the bullet word for word: %s\nfound: %s"
                        % (CHEF_BULLET, bullets[0]))
        self.assertIn(HELPERS_PRINCIPLE, bullets[0][len(CHEF_BULLET):],
                      "expected the bullet to end with (%s), found: %s" % (HELPERS_PRINCIPLE, bullets[0]))


class GuideAndSlide(Plan40Check):
    """`docs/task-life-cycle.md` (Final State) and slide 4 of the deck with the spec's examples (Final Verification)."""
    GROUP = "task-2"

    def test_task_life_cycle_says_a_long_task_may_change_builders(self):
        """Sub-plan Final State and How: one sentence after the guide's first paragraph says that a long Task may change
        builders after a passed check: it names a long Task, builders and a passed check, says builders may change
        ("may change", "can switch", "may take over"), and denies none of it."""
        from test.helpers.base import baseline
        first = next(p for p in baseline("40", LIFE).split("\n\n") if p.startswith("An **Actionable Item**"))
        text = self.require(LIFE)
        at = text.find(first)
        self.assertGreaterEqual(at, 0, "expected the guide's first paragraph kept, found it changed")
        rest = text[at + len(first):]
        line_end = rest.split("\n", 1)[0]
        added = line_end if line_end.strip() else next((p for p in rest.split("\n\n") if p.strip()), "")
        self.note("text right after the first paragraph: %r" % added)
        said = sentences(added)
        self.assertEqual(len(said), 1, "expected one sentence right after the first paragraph of %s, found %r"
                         % (LIFE, said))
        for needle, what in ((r"\blong Task\b", "a long Task"), (r"\bbuilders?\b", "builders"),
                             (r"\bpass\w*\b[^.]*\b(check|verification)\b|\b(check|verification)\b[^.]*\bpass\w*\b",
                              "a passed check"),
                             (r"\b(may|can)\b[^.,;:]*\b(change|switch|take over|hand over|pass)",
                              "that builders may change (\"may change builders\", \"a fresh builder may take over\")")):
            self.assertRegex(said[0], re.compile(needle, re.I), "expected the sentence to name %s, found: %s"
                             % (what, said[0]))
        self.assertNotRegex(said[0], re.compile(r"\b(not|never|cannot|can't|keeps one builder|only one builder)\b", re.I),
                            "expected the sentence to say builders may change, found it denies it: %s" % said[0])

    def handover_template(self):
        for fence in fences(report_of(self)):
            stripped = [l.strip() for l in fence]
            start = next((i for i, l in enumerate(stripped) if l.startswith("- **Handover:**")), None)
            if start is not None:
                return stripped[start:start + len(HANDOVER_BLOCK)]
        self.fail("expected a Handover block in step 5.4 of %s, found none" % TASK)

    def test_slide_4_and_the_spec_examples_fit_the_handover_block(self):
        """Slide 4 describes the result, spec Example row 1: the deck's handover note has the shipped block's fields in
        its order, and each of its lines, and the spec's `Handover: after item 4, at <commit>, verdict pass`, fits the
        block's line."""
        deck = self.require(DECK)
        slides = re.findall(r"<section.*?</section>", deck, re.S)
        slide = next((s for s in slides if "A fresh builder takes over" in s), None)
        self.assertIsNotNone(slide, "expected the deck's slide \"A fresh builder takes over\"")
        plain = re.sub(r"<[^>]+>", "", slide).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        note = [l.strip() for l in plain.splitlines() if re.match(r"^\s*- \*\*[^*]+:\*\*", l)]
        self.note("slide 4's handover note:\n" + "\n".join(note))
        template = self.handover_template()
        self.note("step 5.4's Handover block:\n" + "\n".join(template))
        fields = lambda lines: [re.match(r"^- \*\*([^*]+):\*\*", l).group(1) for l in lines]
        self.assertEqual(fields(note), fields(HANDOVER_BLOCK), "expected the slide's note to have the Sub-plan's fields")
        self.assertEqual(fields(template), fields(note), "expected the shipped block to have the slide's fields, in order")
        unfit = [l for t, l in zip(template, note) if not fits(t, l)]
        spec = self.require(SPEC)
        example = re.search(r"`Handover: (after item 4, at <commit>, verdict pass)`", spec)
        self.assertTrue(example, "expected the spec's Example row 1")
        if not fits(template[0], "- **Handover:** " + example.group(1)):
            unfit.append("spec: Handover: " + example.group(1))
        self.assertEqual(unfit, [], "expected each line of the slide's note and the spec's example to fit the shipped "
                                    "block, found these that do not: %r" % unfit)
