"""Task 36.3: the tour, with your new words (plan/plan-36/task-3.md, task-3-demos/01-the-tour-and-the-words.spec.md,
rules 3 and 16 to 19 of demos/01-prs-you-can-review.spec.md).

The words entry, the renumber check and the tour are Markdown an agent reads, so these Checks read that text, finding
each step by its heading or its first words and each rule by what it says. Practice runs 1 and 2 (Must-have 3, the
Plan PR of run 1) need a live signed-in session and cross-pr-sandbox; test/plan-36-coverage.md lists them uncovered,
needs-human.

chose reading the text over throwaway git repos that run the commands the words entry names, and over a fixed copy of
the expected text, because the Task's How only changes skill text (the numbering is a rule an agent follows, with no
script to run, so a repo-based Check would test the Check's own code), and a fixed copy fails on every wording the
Sub-plan leaves open."""
import os
import re

from test.helpers.base import ROOT
from test.helpers.plan_36 import flat
from test.cross_execute.test_plan_36_task_2_one_pr_per_task import Task2Check

SKILL = "skills/cross-execute/SKILL.md"
SHIPPING = "skills/cross-execute/playbooks/shipping.md"
MERGE = "skills/cross-execute/playbooks/merge.md"
OPENING = "skills/cross-execute/playbooks/opening-a-pr.md"
GUIDES_IN_SCOPE = ("README.md", "docs/plan-files.md", "docs/execution-settings.md", "docs/when-it-asks-you.md")
RENUMBER_COMMIT = r"`docs\(<plan id>\): renumber decision record <old> to <new>`"
PR = r"(pull request|\bPRs?\b)"
OPENS = r"(\bopen(s|ed)?\b|\bcreated?\b|\bmade\b|\bgets?\b)"
DENY = r"(\b(no|not|never|none|without|skip(s|ped|ping)?|no longer)\b|n['’]t\b)"


def guides():
    """README.md and every page of docs/ except the decision records."""
    out = ["README.md"]
    for name in sorted(os.listdir(os.path.join(ROOT, "docs"))):
        if name.endswith(".md"):
            out.append("docs/" + name)
    return out


def tables(text):
    """Each Markdown table as a list of rows, each row a list of cells (the separator row dropped)."""
    found, cur = [], []
    for line in (text or "").splitlines() + [""]:
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.match(r"^:?-*:?$", c) for c in cells):
                cur.append(cells)
        elif cur:
            found.append(cur)
            cur = []
    return found


def denies_a_pr(text):
    """A pull request, or its opening, is denied: "without a pull request", "never opens a PR", "doesn't open one",
    "skipping the pull request", "no longer gets a PR"."""
    return bool(re.search(DENY + r"[^|.;,:]{0,30}" + PR + "|" + DENY + r"[^|.;,:]{0,12}" + OPENS, text or "", re.I))


def names_a_pr(text):
    """A pull request is named and not denied ("without a pull request", "no PR" do not count)."""
    return bool(re.search(PR, text or "", re.I)) and not denies_a_pr(text)


def mode_columns(header):
    off = [i for i, c in enumerate(header) if "hands-off" in c.lower()]      # plan 38 writes `Hands-off`
    on = [i for i, c in enumerate(header) if "hands-on" in c.lower()]
    return (off[0], on[0]) if off and on else (None, None)


class Task3Check(Task2Check):
    GROUP = "task-3"

    def words_bullet(self):
        """The bullet of `/cross-execute` step 3.1 item 5 ("List the entries") that names the plan's waiting words,
        with its sub-bullets, up to the next bullet of the same depth."""
        text = self.text_of(SKILL)
        lines = text.splitlines()
        start = next((i for i, l in enumerate(lines) if re.match(r"^5\. \*\*List the entries\.\*\*", l)), None)
        end = next((i for i, l in enumerate(lines) if re.match(r"^6\. \*\*Label the entries\.\*\*", l)), None)
        if start is None or end is None:
            self.fail("expected step 3.1 of %s to have items `5. **List the entries.**` and `6. **Label the entries.**`"
                      ", found %s" % (SKILL, "neither" if start is end is None else "only one"))
        item = lines[start:end]
        self.save("list-the-entries.txt", "\n".join(item))
        first = next((i for i, l in enumerate(item) if re.match(r"^   \* ", l)
                      and re.search(r"New Words And Decisions|New words, waiting in this plan", l)), None)
        if first is None:
            self.fail("expected item 5 of step 3.1 in %s to have a bullet for the plan's `## New Words And Decisions` "
                      "or its How bullet `New words, waiting in this plan`, found none" % SKILL)
        rest = next((i for i in range(first + 1, len(item)) if re.match(r"^   \* ", item[i])), len(item))
        bullet = "\n".join(item[first:rest])
        self.note("--- the words entry bullet ---\n" + bullet)
        return bullet


class Words(Task3Check):
    """`/cross-execute` step 3.1 item 5: the words entry (rule 16, spec 1 and 2) and its numbering (rule 17, spec 3)."""

    def test_the_stopgap_is_replaced_by_one_words_entry(self):
        text = flat(self.text_of(SKILL))
        self.expect_not(text, [r"each record with the next free number"],
                        "%s (rule 16: plan 26's stopgap bullet is replaced)" % SKILL)
        bullet = flat(self.words_bullet())
        self.expect(bullet, [
            r"`?(## )?New Words And Decisions`?",
            r"`New words, waiting in this plan`?",
            r"\b(if|when|only|a plan with)\b[^.]{0,120}New Words And Decisions",
            r"\bone\b[^.]{0,30}unlabeled( words)? entry|\bone\b[^.]{0,30}entry[^.]{0,30}(no label|unlabeled)",
            r"words entry",
            r"file list[^.]{0,80}`GLOSSARY\.md`[^.]{0,40}`docs/adr/`|`GLOSSARY\.md`[^.]{0,40}`docs/adr/`[^.]{0,80}"
            r"file list",
            r"glossary entries[^.]{0,80}`GLOSSARY\.md`",
            r"decision records[^.]{0,80}`docs/adr/`",
            r"Plan Branch",
            r"final verification\W(?![^.]{0,40}" + DENY + r")[^.]{0,60}wait",
            r"`docs\(<plan id>\): new words and decisions`",
        ], "the words entry bullet of step 3.1 item 5 in %s (rule 16, spec 1 and 2)" % SKILL)

    def test_records_are_numbered_against_the_start_branch_and_every_other_plan_branch(self):
        """The git commands are required as written because plan-36.md's How names them for the words entry:
        `git ls-tree` of `docs/adr/` on every remote Plan Branch, listed with `git ls-remote --heads origin 'cross/plan-*'`,
        and on the branch the run started from, after `git fetch`."""
        bullet = flat(self.words_bullet())
        self.expect(bullet, [
            r"highest[^.]{0,40}number|after the (largest|biggest|last)",
            r"`git fetch[^`]*`",
            r"branch (the|its) run started from|start branch",
            r"`git ls-remote --heads origin ['\"]?cross/plan-\*['\"]?`",
            r"`git ls-tree[^`]*`",
            r"every other Plan Branch",
            r"`-task`[^.]{0,80}`-fix`[^.]{0,80}`-p`[^.]{0,80}`-e`[^.]{0,80}`-pictures`|nothing follows the id|"
            r"nothing after the id",
            r"before its Plan PR is opened|(whether or not|open or not)[^.]{0,60}(Plan PR|PR|pull request)|(Plan PR|PR)[^.]{0,30}(open or not|"
            r"is open or not|whether or not)",
            r"without a remote[^.]{0,160}(branch (the|its) run started from|start branch)[^.]{0,80}local Plan "
            r"Branches|without a remote[^.]{0,160}local Plan Branches[^.]{0,80}(branch (the|its) run started from|"
            r"start branch)",
        ], "the words entry of %s numbering each record (rule 17, spec 3)" % SKILL)
        self.expect_not(bullet, [r"\bonly\b[^.]{0,40}before its Plan PR is opened"],
                        "the words entry of %s, which counts a Plan Branch whether or not its Plan PR is open (rule 17)"
                        % SKILL)


class Shipping(Task3Check):
    """shipping.md: the renumber check (rule 18, spec 4), the tour (rules 3, 19, spec 5, 6) and their order."""

    def test_before_the_plan_pr_a_clashing_record_moves_to_the_next_free_number_in_one_commit(self):
        text = flat(self.text_of(SHIPPING))
        if re.search(r"merge\.md`?[^.]{0,60}Record Numbers|Record Numbers[^.]{0,60}merge\.md", text):
            self.note("shipping.md runs merge.md's Record Numbers, which the Merge Check reads")
            self.expect(text, [r"renumber", r"`## Changed since you approved`|Record Numbers"],
                        "%s, the renumber check before the Plan PR (rule 18, spec 4)" % SHIPPING)
            return
        self.expect(text, [
            r"renumber",
            r"different record|clash",
            r"next free (number|one)",
            r"every link",
            r"\bone [^.]{0,20}commit(?! per)",
            RENUMBER_COMMIT,
            r"`## Changed since you approved`",
        ], "%s, the renumber check before the Plan PR (rule 18, spec 4)" % SHIPPING)

    def test_the_plan_pr_is_a_tour_written_from_the_saved_task_descriptions(self):
        text = flat(self.text_of(SHIPPING))
        where = "%s, the Plan PR (rules 3 and 19, spec 5 and 6)" % SHIPPING
        self.expect(text, [
            r"templates/pr\.md",
            r"`## Plan PR`|the template",
            r"`?plan/plan-<id>/prs/`?",
            r"final verification'?s? verdict|verdict of the final verification|final verdict",
            r"`cross/plan-<id>`",
            r"branch the run started from",
            r"`<plan id> <type>\(<scope>\): [^`]+`",
            r"PR Review",
            r"opening-a-pr\.md",
        ], where)
        tour = re.search(r"`## The tour`.*?\.(\s|$).*?\.(\s|$)", text)
        tour = tour.group(0) if tour else ""
        self.note("--- the tour's sentence and the one after it ---\n" + tour)
        self.expect(tour, [
            r"(one|a) (row|picture)[^.]{0,60}(per|for (every|each)|every|each) Task( PR)?",
            r"`a`[^.]{0,20}`b`[^.]{0,30}part|part `a`[^.]{0,20}`b`",
        ], "%s, the sentence that says what `## The tour` holds (spec 6, rule 19)" % SHIPPING)
        if not re.search(r"template", tour, re.I):
            self.expect(tour, [r"\blink", r"picture", r"one line"],
                        "%s, the tour's link, picture and one line (spec 6), unless it follows the template" % SHIPPING)
        self.expect(flat(self.text_of(OPENING)), [r"an empty part left out"],
                    "%s, which leaves out `## New words and decisions` when the plan has no words entry (spec 2)"
                    % OPENING)

    def test_the_renumber_check_and_the_pr_review_come_before_the_plan_pr_opens(self):
        text = flat(self.text_of(SHIPPING))
        where = "%s (shipping step 1: renumber, write the tour, PR Review, then open)" % SHIPPING
        self.before(text, r"renumber", r"PR Review", where)
        self.before(text, r"`## The tour`|tour", r"PR Review", where)
        opening = [m.start() for m in re.finditer(r"opening-a-pr\.md|gh pr create", text)]
        review = re.search(r"PR Review", text)
        self.note("PR Review at %s, opening at %s" % (review and review.start(), opening))
        if not (review and opening and max(opening) > review.start()):
            self.fail("expected %s to open the Plan PR (`opening-a-pr.md` or `gh pr create`) after the PR Review, "
                      "found the PR Review at %s and the opening at %s" % (where, review and review.start(), opening))


class Merge(Task3Check):
    """merge.md: "Record Numbers", rule 18 for whenever the Plan Branch takes in the branch the run started from."""

    def test_merge_has_a_record_numbers_section_with_rule_18(self):
        body = flat(self.sect(MERGE, r"^Record Numbers$"))
        self.expect(body, [
            r"(whenever|every time|each time)[^.]{0,60}(takes? in the branch (the|its) run started from|takes? in the start branch|(start branch|branch (the|its) "
            r"run started from) is taken in|takes? in `?main`?)",
            r"different record|clash",
            r"next free (number|one)",
            r"every link",
            r"\bone [^.]{0,20}commit(?! per)",
            RENUMBER_COMMIT,
            r"`## Changed since you approved`",
        ], "`## Record Numbers` of %s (rule 18, spec 4)" % MERGE)


class Guides(Task3Check):
    """The guides tell the new story: a Task PR in every mode, the Plan PR tour and the three new words."""

    def test_no_guide_says_a_task_gets_a_pr_only_with_hands_on(self):
        found = []
        for rel in guides():
            text = self.text_of(rel)
            for table in tables(text):
                off, on = mode_columns(table[0])
                if off is None:
                    continue
                for row in table[1:]:
                    if len(row) <= max(off, on):
                        continue
                    a, b = row[off], row[on]
                    opens_on = re.search(PR + r"[^|]{0,60}" + OPENS + "|" + OPENS + r"[^|]{0,40}" + PR, b, re.I)
                    if opens_on and a.strip() and not names_a_pr(a):
                        found.append("%s: | %s |" % (rel, " | ".join(row)))
            for sentence in re.split(r"(?<=[.!?])\s+|\n", text):
                every = re.search(r"(every|each) Task[^.|]{0,30}(gets?|opens?|has)[^.|]{0,20}" + PR, sentence, re.I)
                waits = re.search(r"wait[^.|]{0,40}\bonly\b[^.|]{0,80}hands-on", sentence, re.I)
                if (every and not re.search(r"hands-off", sentence, re.I)) or waits:
                    continue
                if (re.search(r"\bonly\b[^.|]{0,80}hands-on", sentence, re.I)
                        and re.search(OPENS + r"[^.|]{0,40}" + PR + "|" + PR + r"[^.|]{0,40}" + OPENS, sentence, re.I)):
                    found.append("%s: %s" % (rel, sentence.strip()))
                    continue
                on = re.search(r"hands-on`?(.*)", sentence, re.I)
                off = re.search(r"hands-off`?([^;]*)", sentence, re.I)
                gives_pr = (off and not denies_a_pr(off.group(1))
                            and re.search(PR + "|" + OPENS, off.group(1), re.I))
                if (on and off and re.search(r"merg", off.group(1), re.I) and not gives_pr
                        and re.search(OPENS + r"[^.;|]{0,40}" + PR + "|" + PR + r"[^.;|]{0,40}" + OPENS,
                                      on.group(1).split("hands-off")[0], re.I)):
                    found.append("%s: %s" % (rel, sentence.strip()))
        self.note("guides read: %s" % ", ".join(guides()))
        self.note("lines that give a Task a PR only with hands-on:%s" % "".join("\n    " + f for f in found))
        self.assertEqual(found, [], "expected no guide to say a Task gets a pull request only with `hands-on`, found: "
                                    "%r" % found)

    def test_the_task_merge_approval_rows_give_a_task_pr_in_hands_off_too(self):
        rows = []
        for rel in ("docs/execution-settings.md", "docs/when-it-asks-you.md"):
            for table in tables(self.text_of(rel)):
                off, on = mode_columns(table[0])
                if off is None:
                    continue
                for row in table[1:]:
                    if len(row) > max(off, on) and re.search(r"Task merge approval|^`?Mode`?$|A Task passes its verification",
                                                             row[0]):
                        rows.append((rel, row[off], row))
        self.note("rows:%s" % "".join("\n    %s: %r" % (r, row) for r, _a, row in rows))
        if not rows:
            self.fail("expected the hands-off and hands-on tables of docs/execution-settings.md and "
                      "docs/when-it-asks-you.md to keep a row for a Task that passes, found none")
        bad = [(rel, cell) for rel, cell, _row in rows if not names_a_pr(cell)]
        self.assertEqual(bad, [], "expected the `hands-off` cell of every row for a passing Task to say it opens a "
                                  "pull request too (merged right away), found: %r" % bad)

    def test_readme_tells_of_a_pr_per_task_and_the_plan_pr_tour(self):
        text = self.text_of("README.md")
        body = flat("\n".join(l for l in text.splitlines() if not l.lstrip().startswith("![")))
        self.expect(body, [
            r"(pull request|\bPR\b)[^.|]{0,80}(each|every|per) Task|(each|every) Task[^.|]{0,80}(pull request|\bPR\b)",
            r"Plan PR|(last|final) pull request",
            r"\btour\b",
            r"new words|decision records?",
        ], "README.md where it describes the PRs a build makes")
        lone = [body[max(0, m.start() - 60):m.end() + 40] for m in re.finditer(r"\bone pull request\b", body, re.I)
                if not re.search(r"(each|every|per) Task[^.|]{0,40}$", body[max(0, m.start() - 60):m.start()], re.I)
                and not re.match(r"[^.|]{0,40}((per|for each|for every) Task|Plan PR)", body[m.end():], re.I)]
        self.note("unqualified \"one pull request\": %r" % lone)
        self.assertEqual(lone, [], "expected README.md to say a build makes a PR per Task and a Plan PR, found "
                                   "\"one pull request\" on its own in: %r" % lone)

    def test_the_guides_explain_the_three_new_words(self):
        text = flat("\n".join(self.text_of(rel) for rel in GUIDES_IN_SCOPE))
        self.expect(text, [
            r"PR Review[^.]{0,200}(judge|before you)|judge[^.]{0,160}PR Review",
            r"Pictures Branch[^.]{0,200}(picture|image|screenshot)|(picture|image|screenshot)[^.]{0,160}"
            r"Pictures Branch",
            r"Words Entry[^.]{0,200}(glossary|new words|decision record)|(new words|decision record)[^.]{0,160}"
            r"Words Entry",
        ], "the guides %s, in plain words (How)" % ", ".join(GUIDES_IN_SCOPE))

    def test_plan_files_shows_the_saved_pr_descriptions(self):
        self.expect(flat(self.text_of("docs/plan-files.md")), [r"prs/[^.|]{0,120}(description|pull request|\bPR)"],
                    "docs/plan-files.md, where it lists what a run writes (rule 7, the tour's source)")
