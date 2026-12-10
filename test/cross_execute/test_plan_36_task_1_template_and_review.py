"""Task 36.1: a PR you can read in a minute (plan/plan-36/task-1.md, task-1-demos/01-the-template-and-the-review.spec.md,
rules 8 to 15 and 19 of demos/01-prs-you-can-review.spec.md).

The template, the playbook and the judge are Markdown an agent reads, so these Checks read that text, finding each
part by its heading and each rule by what it says. Must-have 5 (a fresh judge sends back the five broken prepared PRs
naming the right rule and says ok to the good one) is run by fresh judges at the Task's own verification, as
test/plan-36-coverage.md says; `PreparedPRs` only proves the six prepared PRs are what their names say.

chose reading the text over a live agent writing a PR and over a fixed copy of the expected template, because a live
agent needs a signed-in session no Check can start, and a fixed copy fails on every wording the plan leaves open."""
import os
import re
import subprocess
import sys
import tempfile
import shutil

from test.helpers.base import read
from test.helpers.plan_36 import Plan36Check, flat
from test.cross_execute.plan_36_review_sample import NAMES, REVIEW, build

TEMPLATE = "skills/cross-execute/templates/pr.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
JUDGE = "agents/cross-judge-chef/AGENT.md"
VERIFY = "skills/cross-execute/playbooks/handle-verification.md"

TASK_PARTS = ["Bad news", "Why", "What you'll see", "What changed", "Try it", "Risk", "Tests", "Not included",
              "Choices made for you"]
PLAN_PARTS = ["Bad news", "Why", "The tour", "Try all of it", "Checked together", "Changed since you approved",
              "New words and decisions", "Risk", "Not included", "Choices made for you"]
NEVER_OK = [
    "the user can't tell what changed within a minute of reading",
    "it holds something the Sub-plan or plan did not ask for",
    "it says something works but shows no proof",
    "it has no before and after",
    "it uses a word the user would have to look up: code names, jargon, or a glossary term without its meaning in "
    "plain words the first time",
]
TYPES = ["feat", "fix", "refactor", "docs", "test", "chore"]
TASK_TITLE = r"^\d+\.\d+[ab]? (%s)\([\w -]+\): \S.*$" % "|".join(TYPES)
FENCE = re.compile(r"^\s*(```|~~~)")


def outside_fences(text):
    """(line, in_fence) for every line, so a `## Why` inside an example block is not taken for a heading."""
    out, fenced = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            out.append((line, True))
            fenced = not fenced
            continue
        out.append((line, fenced))
    return out


def headings(text, level):
    return [line[level + 1:].strip() for line, fenced in outside_fences(text)
            if not fenced and re.match(r"^#{%d} " % level, line)]


def heading_part(text, name, level=2):
    """The body under the heading `name` (outside example blocks), up to the next heading of the same or a higher
    level outside example blocks; None when missing."""
    body, inside = [], False
    for line, fenced in outside_fences(text):
        m = None if fenced else re.match(r"^(#{1,6}) (.*)$", line)
        if m and inside and len(m.group(1)) <= level:
            break
        if inside:
            body.append(line)
        if m and len(m.group(1)) == level and m.group(2).strip().lower() == name.lower():
            inside = True
    return "\n".join(body) if inside else None


def fenced_blocks(text):
    blocks, cur = [], None
    for line, fenced in outside_fences(text):
        if FENCE.match(line):
            if cur is None:
                cur = []
            else:
                blocks.append("\n".join(cur))
                cur = None
        elif cur is not None:
            cur.append(line)
    return blocks


def plain(text):
    """Text with quotes and apostrophes made straight and runs of spaces folded."""
    return flat(text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"'))


class Task1Check(Plan36Check):
    GROUP = "task-1"

    def text_of(self, rel):
        text = read(rel)
        if text is None or not text.strip():
            self.note("MISSING OR EMPTY: %s" % rel)
            self.fail("expected %s to exist with text, found %s" % (rel, "no file" if text is None else "an empty file"))
        return text

    def part(self, text, name, rel, level=2):
        found = heading_part(text, name, level)
        if found is None:
            self.note("NOT FOUND: %s %s in %s" % ("#" * level, name, rel))
            self.fail("expected a part `%s %s` in %s, found the headings %s"
                      % ("#" * level, name, rel, headings(text, level)))
        self.note("--- %s in %s ---\n%s" % (name, rel, found))
        return found

    def expect(self, text, needles, where, flags=re.I | re.S):
        absent = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % (needle, ("found: %r" % hit.group(0)[:160]) if hit else "NOT FOUND"))
            if not hit:
                absent.append(needle)
        if absent:
            self.fail("expected %s to say: %s; found: %r" % (where, " | ".join(absent), (text or "")[:600]))

    def expect_not(self, text, needles, where, flags=re.I | re.S):
        present = []
        for needle in needles:
            hit = re.search(needle, text or "", flags)
            self.note("%-70s %s" % ("must be gone: " + needle, ("STILL THERE: %r" % hit.group(0)) if hit else "gone"))
            if hit:
                present.append(hit.group(0))
        if present:
            self.fail("expected %s no longer to say: %s; found it still there" % (where, " | ".join(map(repr, present))))

    def in_order(self, text, parts, where):
        """Each `## <part>` is named in text (as a heading in an example or in backticks), and the parts can be read
        in this order: each one is named again after the one before it."""
        at = 0
        for name in parts:
            pattern = r"##\s+%s\b" % re.escape(name).replace("'", "['’]")
            hit = re.compile(pattern, re.I).search(text, at)
            self.note("%-40s %s" % (name, hit.start() if hit else "NOT FOUND after %d" % at))
            if not hit:
                where_any = re.search(pattern, text, re.I)
                self.fail("expected %s to name the parts %s in that order, found `## %s` %s"
                          % (where, parts, name, "only before the part ahead of it" if where_any else "nowhere"))
            at = hit.end()


class Template(Task1Check):
    """skills/cross-execute/templates/pr.md: spec items 1 to 5, rules 8, 11 to 13, 15 and 19."""

    def test_the_template_has_title_task_pr_fix_pr_plan_pr_and_never_ok_in_that_order(self):
        text = self.text_of(TEMPLATE)
        want = ["title", "task pr", "fix pr", "plan pr", "never ok"]
        got = [h.lower() for h in headings(text, 2) if h.lower() in want]
        self.note("level-2 headings: %s" % headings(text, 2))
        self.assertEqual(got, want, "expected %s to have the parts ## Title, ## Task PR, ## Fix PR, ## Plan PR and "
                         "## Never OK once each, in that order, found %s" % (TEMPLATE, headings(text, 2)))

    def test_every_part_has_a_filled_example_and_no_example_uses_details(self):
        text = self.text_of(TEMPLATE)
        for name in ["Title", "Task PR", "Fix PR", "Plan PR"]:
            body = self.part(text, name, TEMPLATE)
            blocks = [b for b in fenced_blocks(body) if b.strip()]
            self.assertTrue(blocks, "expected `## %s` of %s to hold a filled example block, found none" % (name, TEMPLATE))
        self.expect_not("\n".join(fenced_blocks(text)), [r"<details"], "the examples of %s" % TEMPLATE)

    def test_title_rules_match_rule_8(self):
        body = flat(self.part(self.text_of(TEMPLATE), "Title", TEMPLATE))
        self.expect(body, [
            r"<task id> <type>\(<scope>\): <subject>",
            r"<plan id> <type>\(<scope>\): ",
        ] + [r"`%s`" % t for t in TYPES] + [
            r"\b72\b[^.]{0,40}characters|characters[^.]{0,40}\b72\b",
            r"plain words",
            r"non-programmer|no file or function names|file or function names",
        ], "`## Title` of %s (rule 8)" % TEMPLATE)

    def test_every_example_title_obeys_rule_8(self):
        text = self.text_of(TEMPLATE)
        titles = [l.strip().lstrip("#").strip().strip("`") for b in fenced_blocks(text) for l in b.splitlines()
                  if re.match(r"^\s*#?\s*`?\d+(\.\d+[ab]?)? (%s)\(" % "|".join(TYPES), l)]
        titles += re.findall(r"`(\d+\.\d+[ab]? (?:%s)\([^`]*\): [^`]*)`" % "|".join(TYPES),
                             self.part(text, "Title", TEMPLATE))
        self.note("example titles: %s" % titles)
        self.assertTrue(any(re.match(TASK_TITLE, t) for t in titles),
                        "expected %s to show at least one Task PR title such as `7.2 feat(calendar): ...`, found %s"
                        % (TEMPLATE, titles))
        bad = [t for t in titles if len(t) > 72 or re.search(r"\w\.(py|ts|js|md|html|json)\b|\w\(\)|\b[a-z]+[A-Z]\w*\b", t.split(": ", 1)[-1])]
        self.assertEqual(bad, [], "expected every example title in %s to be at most 72 characters with a plain-words "
                         "subject, found %s" % (TEMPLATE, bad))

    def test_task_pr_has_the_nine_parts_in_order_all_open_and_an_empty_part_left_out(self):
        body = self.part(self.text_of(TEMPLATE), "Task PR", TEMPLATE)
        self.in_order(body, TASK_PARTS, "`## Task PR` of %s (rule 11)" % TEMPLATE)
        self.expect(flat(body), [
            r"never[^.]{0,40}`?<details>`?|open[^.]{0,60}never[^.]{0,30}<details>",
            r"(nothing to say|empty)[^.]{0,60}(left out|leave it out|is dropped|is omitted)",
            r"`?## Bad news`?[^.]{0,80}(first|only if)",
            r"`?## Why`?[^.]{0,80}one line",
            r"`?## Try it`?[^.]{0,120}`?After this you can`?",
            r"`?## Choices made for you`?[^.]{0,120}builder's report",
        ], "`## Task PR` of %s (rule 11)" % TEMPLATE)

    def test_task_pr_says_where_before_and_after_tests_and_pictures_come_from(self):
        text = flat(self.text_of(TEMPLATE))
        self.expect(text, [
            r"two screenshots[^.]{0,80}same view",
            r"quoted blocks[^.]{0,80}real run|real run[^.]{0,80}quoted blocks",
            r"nothing changes[^.]{0,120}one line",
            r"Tests in plain words[^.]{0,120}word for word|word for word[^.]{0,120}Tests in plain words",
            r"Mermaid",
            r"`cross/plan-<id>-pictures`",
            r"blob/<commit>/<path>\?raw=true",
            r"never merged",
        ], "%s (rules 13 to 15)" % TEMPLATE)

    def test_fix_pr_follows_rule_12(self):
        body = flat(self.part(self.text_of(TEMPLATE), "Fix PR", TEMPLATE))
        self.expect(body, [
            r"same (layout|parts)",
            r"still open[^.]{0,120}(goes into it|into that|that Task's PR)",
            r"`cross/plan-<id>-task-<n>-fix-<m>`",
            r"<task id> fix\(<scope>\): <subject>",
            r"`## Why`[^.]{0,120}(which|the) approved Task[^.]{0,80}what was wrong",
            r"`cross/plan-<id>-fix-<attempt>`[^.]{0,120}plan id",
        ], "`## Fix PR` of %s (rule 12)" % TEMPLATE)

    def test_plan_pr_has_the_ten_parts_in_order(self):
        body = self.part(self.text_of(TEMPLATE), "Plan PR", TEMPLATE)
        self.in_order(body, PLAN_PARTS, "`## Plan PR` of %s (rule 19)" % TEMPLATE)
        self.expect(flat(body), [
            r"one picture per Task[^.]{0,120}(PR link|link)",
            r"Tests in plain words",
            r"same rules as[^.]{0,40}(rule 11|`?## Task PR`?|the Task PR)",
            r"`?## Changed since you approved`?[^.]{0,120}(left out|leave it out|omitted)",
            r"PR Review",
        ], "`## Plan PR` of %s (rule 19)" % TEMPLATE)

    def test_never_ok_lists_the_five_rules_word_for_word_each_with_an_example(self):
        body = plain(self.part(self.text_of(TEMPLATE), "Never OK", TEMPLATE))
        starts = []
        for n, rule in enumerate(NEVER_OK, 1):
            at = body.lower().find(rule.lower())
            self.note("rule %d %s" % (n, ("at %d" % at) if at >= 0 else "NOT FOUND"))
            if at < 0:
                self.fail("expected `## Never OK` of %s to state rule %d word for word: %r, found %r"
                          % (TEMPLATE, n, rule, body[:800]))
            starts.append(at)
        self.assertEqual(starts, sorted(starts), "expected the five rules of `## Never OK` in rule 10's order, found "
                         "them at positions %s" % starts)
        for n, (start, rule) in enumerate(zip(starts, NEVER_OK), 1):
            end = starts[n] if n < len(starts) else len(body)
            rest = body[start + len(rule):end]
            self.note("rule %d example: %r" % (n, rest))
            self.assertTrue(re.search(r"\"[^\"]{6,}\"|`[^`]{6,}`|> \S", rest),
                            "expected rule %d of `## Never OK` in %s to have one example of a line that breaks it, "
                            "found %r" % (n, TEMPLATE, rest))


class OpeningAPr(Task1Check):
    """opening-a-pr.md: spec item 6 and the last `final verification` item."""

    def test_it_follows_the_template_opens_with_body_file_never_a_draft_and_runs_the_review(self):
        text = flat(self.text_of(OPENING))
        self.expect(text, [
            r"templates/pr\.md",
            r"`gh pr create[^`]*--title[^`]*--body-file[^`]*`",
            r"never (as )?a draft|never[^.]{0,40}--draft",
            r"`gh pr edit[^`]*--body-file[^`]*`",
            r"PR Review[^.]{0,120}before[^.]{0,80}(open|opening)",
            r"after every change",
        ], OPENING)

    def test_it_no_longer_names_the_old_parts_or_under_40_lines(self):
        self.expect_not(self.text_of(OPENING), [
            r"(?<!#)## Scope", r"(?<!#)## Tradeoffs", r"(?<!#)## Blast Radius", r"(?<!#)## Verification\b", r"under 40 lines",
            r"naming a real symbol",
        ], OPENING)


class TheJudge(Task1Check):
    """agents/cross-judge-chef/AGENT.md "Reviewing A PR": spec item 7, rule 9."""

    def test_a_brief_that_asks_for_a_pr_review_goes_to_reviewing_a_pr(self):
        text = self.text_of(JUDGE)
        top = text.split("\n## ", 1)[0]
        self.expect(flat(top), [r"PR review[^.]{0,120}Reviewing A PR"], "the opening rules of %s" % JUDGE)

    def test_reviewing_a_pr_reads_the_pr_applies_the_five_rules_and_replies_ok_or_send_back(self):
        body = self.part(self.text_of(JUDGE), "Reviewing A PR", JUDGE)
        self.expect(flat(body), [
            r"description",
            r"git diff <base>\.\.\.<branch>",
            r"Sub-plan", r"demos",
            r"\bapply (the |all )?(five|5) (never-OK )?rules (of|from|in) the template's[^.]{0,20}Never OK",
            r"\bone by one,? (to|on|against) (every|each|all)( single)? (part|section|line|piece)s? of the description",
            r"templates/pr\.md",
            r"goal[^.]{0,80}scope[^.]{0,80}`?How`?",
            r"`- \*\*Result:\*\* ok`",
            r"`- \*\*Result:\*\* send back`",
            r"`- \*\*Broken:\*\* <rule number> · <the line or file>`",
        ], "the judge's Reviewing A PR")
        self.expect(flat(body), [
            r"\b(reply|replies|answer)\b[^.]{0,20}\bonly\b[^.]{0,80}`- \*\*Result:\*\*"
            r"|`- \*\*Result:\*\*[^.]{0,200}\bnothing else\b",
        ], "the judge's Reviewing A PR (it replies only in rule 9's format)")


class VerdictFormat(Task1Check):
    """handle-verification.md Verdict Format: spec item 8, rule 14."""

    def test_the_verdict_format_has_the_tests_in_plain_words_block(self):
        body = self.part(self.text_of(VERIFY), "Verdict Format", VERIFY)
        blocks = [b for b in fenced_blocks(body) if "**Verified:**" in b]
        self.assertTrue(blocks, "expected the Verdict Format of %s to hold the verdict in a block, found none" % VERIFY)
        self.expect(blocks[0], [
            r"^- \*\*Tests in plain words:\*\*[^\n]*\n"
            r"\s+- \*\*Tested:\*\*[^\n]*one line per Target Check[^\n]*what a person would see[^\n]*\n"
            r"\s+- \*\*Older tests changed:\*\*[^\n]*none[^\n]*\n"
            r"\s+- \*\*Not tested:\*\*[^\n]*`final verification`[^\n]*nothing[^\n]*\n"
            r"\s+- \*\*Broken on purpose:\*\*[^\n]*Non-negotiable[^\n]*none[^\n]*\n"
            r"\s+- \*\*Builder Tests:\*\*[^\n]*plain words",
        ], "the verdict block of %s (rule 14)" % VERIFY, flags=re.M)
        self.expect(flat(body), [
            r"Tests in plain words[^.]{0,200}only at a Task's own verification and at the final verification"
            r"[^.]{0,120}`none`",
        ], "the Verdict Format of %s (when the block is filled)" % VERIFY)


class PreparedPRs(Task1Check):
    """Guard on the six prepared PRs of Must-have 5 (test/fixtures/plan-36/review/): each builds, the good one obeys
    rules 8, 11 and 13 on everything a script can see, and each broken one differs from it in its own way. The review
    itself is run by fresh judges at the Task's own verification (test/plan-36-coverage.md)."""

    def test_guard_the_six_prepared_prs_are_what_their_names_say(self):
        root = tempfile.mkdtemp(prefix="cross-check-plan-36-review-")
        self.addCleanup(shutil.rmtree, root, True)
        built = {n: build(n, os.path.join(root, n)) for n in NAMES}
        bodies = {n: open(b["body"], encoding="utf-8").read() for n, b in built.items()}
        diffs = {n: subprocess.run(["git", "-C", b["repo"], "diff", "%s...%s" % (b["base"], b["branch"])],
                                   capture_output=True, text=True, check=True).stdout for n, b in built.items()}
        self.save("good-body.md", bodies["good"])
        good, title = bodies["good"], built["good"]["title"]
        self.assertTrue(re.match(TASK_TITLE, title) and len(title) <= 72, "expected the good PR's title to obey rule "
                        "8, found %r" % title)
        self.in_order(good, [p for p in TASK_PARTS if p not in ("Bad news", "Not included")], "the good PR")
        self.expect_not(good, [r"<details"], "the good PR")
        runs = {}
        for side, ref in [("before", built["good"]["base"]), ("after", built["good"]["branch"])]:
            repo = built["good"]["repo"]
            subprocess.run(["git", "-C", repo, "checkout", "-q", ref], check=True)
            runs[side] = subprocess.run([sys.executable, "agenda.py"], cwd=repo, capture_output=True, text=True).stdout
        blocks = fenced_blocks(heading_part(good, "What you'll see"))
        self.note("real before:\n%s\nreal after:\n%s\nblocks: %s" % (runs["before"], runs["after"], blocks))
        self.assertEqual([b.strip("\n") for b in blocks], [runs["before"].rstrip("\n"), runs["after"].rstrip("\n")],
                         "expected the good PR's before and after to be real runs of agenda.py")
        for n in NAMES:
            self.assertTrue(diffs[n].strip(), "expected prepared PR %s to change files, found an empty diff" % n)
        self.expect(diffs["not-asked-for"] + bodies["not-asked-for"], [r"--dark", r"dark mode"], "not-asked-for")
        for n in NAMES:
            if n != "not-asked-for":
                self.expect_not(diffs[n] + bodies[n], [r"dark"], "prepared PR %s" % n)
        self.expect(bodies["jargon"], [r"EventColorProvider", r"DI container"], "jargon")
        self.expect_not(bodies["no-proof"], [r"```", r"!\["], "no-proof")
        self.expect(bodies["no-proof"], [r"now works"], "no-proof")
        self.assertEqual(len(fenced_blocks(heading_part(bodies["no-before-after"], "What you'll see"))), 1,
                         "expected no-before-after to show only one run")
        self.expect(bodies["unclear-in-a-minute"], [r"^## Why\nSome work on the agenda\.$"], "unclear-in-a-minute",
                    flags=re.M)
        unclear = built["unclear-in-a-minute"]["title"]
        self.expect_not(unclear, [r"time", r"colou?r"], "unclear-in-a-minute's title (it must not say what changed)")
        order = [h for h in headings(bodies["unclear-in-a-minute"], 2)]
        self.note("unclear-in-a-minute parts: %s" % order)
        self.assertLess(order.index("Risk"), order.index("What you'll see"),
                        "expected unclear-in-a-minute to bury its before and after after `## Risk`, found %s" % order)
