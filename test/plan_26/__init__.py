"""Plan 26 (Interviews): the exact text its Sub-plans' Other Specs put into each file.

EDITS maps a project file to (task, old, new) replacements. Applied to the file as it was before the build
(test/fixtures/plan-26/baseline/), they give the only text the file may have after it: every other line stays
word for word, in order (Must-have 1).
"""
import os

from test.helpers.base import FIXTURES, read
from test.plan_28 import CROSS_PLAN_DELTA as PLAN_28_DELTA

BASELINE = os.path.join(FIXTURES, "plan-26", "baseline")

REMOVED_SKILLS = ["grill-what" + "-with-docs", "grill-how" + "-with-docs", "grill" + "-with-docs", "grill" + "_me"]
REMOVED_FOLDERS = ["skills/" + REMOVED_SKILLS[0], "skills/" + REMOVED_SKILLS[1], "skills/" + REMOVED_SKILLS[2],
                   "skills/third-party/matt_pocock/" + REMOVED_SKILLS[3]]
USER_GRILL_ME_COPY = "plan/plan-26/your-" + REMOVED_SKILLS[3] + "/SKILL.md"
USER_GRILL_ME_SHA256 = "35fa2c1ce16504d283e429d15a1903d46b1fecaccca56b4dc4f14fd7f667ded9"

INTERVIEWS = ["skills/grill-what/SKILL.md", "skills/grill-how/SKILL.md", "skills/grill-non-negotiables/SKILL.md",
              "skills/third-party/matt_pocock/grilling/SKILL.md"]

NEW_PRINCIPLE = "skills/principle-ask-only-real-choices/SKILL.md"
NEW_PRINCIPLE_TEXT = """---
name: principle-ask-only-real-choices
description: Apply whenever you are about to give the user multiple choice, or a choice comes up that someone has to make.
disable-model-invocation: true
---

# Ask Only Real Choices

A list padded with near-copies or weak options makes the user do the filtering, and a question about something they will never see makes them guess. Put to the user only the choices they would notice, and only the options worth choosing between.

**Options.** Give 2 to 4 good, clearly different options, never more than 5. Leave out any option that is nearly the same as another, does not fit what was asked, cannot realistically be built, or has a serious problem. Do not list what you left out: the user can always ask for more. Say which option you would pick and why. If only one answer is good, say so and ask whether the user agrees, with no filler. Check your own list before asking, and start no extra agents to do it.

**Who decides.** A choice is the user's when they would notice the difference: in what they see, wait for, pay, lose or have to do. Put each of those to them. Decide every other choice yourself. Nothing is silently assumed: list every choice you made under **I decided these** in the read-back, so the user can object before they agree. Put first every pick that is hard to undo, marked ⚠, with one line on why. A choice you made is never recorded as something the user asked for.
"""

FACTS_OLD = "Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait."
FACTS_NEW = "Finding _facts_ is your job, never the user's: don't ask them for anything you could look up yourself. Look up a quick fact yourself, such as one or two files. Hand a big search to a helper with a fresh context window (`principle-use-helpers-on-purpose`), and don't block on it: a running search is an unsettled prerequisite, so only the questions downstream of it wait for its report; ask the rest of the frontier now. The _decisions_ the user would notice are theirs: put each to them and wait. Decide the rest yourself, as `principle-ask-only-real-choices` says."

PRINCIPLES_LINE = "**Principles:** `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`."


def head(up):
    return [PRINCIPLES_LINE,
            "Before the first round, read each principle named above in full (`%sprinciple-<name>/SKILL.md`) and print one line for each: `📖 Applying principle-<name>`. They hold in every round." % up,
            "Draw every question that can be drawn, as the `## Sketches` section of `%sgrill-what/SKILL.md` says." % up]


FRONT = "disable-model-invocation: true\n---\n\n"
DECIDED = "- **I decided these:** <every choice you made, hard-to-undo picks first and marked ⚠, or \"none\">"
GROUND_OLD = "found by a sub-agent."
GROUND_NEW = "found by looking them up."


def _top(up):
    return (FRONT, FRONT + "\n\n".join(head(up)) + "\n\n")


CLARIFY_DESC_OLD = "description: Apply when the request is not yet sharp, or when the user says explain, elaborate, give options, \"get in the weeds\", asks a direct question or says \"I don't understand\", and you are about to answer, recommend or move on."
CLARIFY_DESC_NEW = "description: Apply when the request is not yet sharp, a question is too broad, the user lacks background or doesn't understand, or a recommendation would be a guess, and you are about to answer, recommend or move on."
CLARIFY_OLD = """Offer research in the same reply whenever the user says "explain", "elaborate", "come up with options", "get in the weeds", asks a direct question or says "I don't understand", and when the request is not sharp. Options and recommendations that no research backs are guesses wobbling in the air, so the offer comes before the recommendation: ask a follow-up, then "Want me to research X? (yes/no)".

Research never runs without the user's yes. Offer it, name what it would look into, and wait. A no, or no answer, means you answer from what you already know and say so."""
CLARIFY_NEW = """When a question is too broad, or the user says so or answers it vaguely, split it into smaller questions in the next round, each with a recommendation, without being asked. When the user lacks background for a question, explain it with a picture and ask the same question again. When they don't understand the same topic a second time, explain it a different way and offer to look for a good outside explanation: a second confusion usually means information you are not giving them.

Offer research when outside facts would help, or when your recommendation is only a guess, and say that it is a guess. Do not offer it just because you are explaining something. When you are not sure what a professional would do, read one or two trusted pages yourself, without asking, and name the page in one line. A bigger search runs only on the user's yes. A no, or no answer, means you answer from what you already know and say so."""
GET_SPECIFIC_ANCHOR = "Keep asking on that statement until it is concrete.\n\n"
GET_SPECIFIC_NEW = "Do not ask about a word the project's `GLOSSARY.md` defines when the user uses it in that sense. Ask only if they seem to mean something else. When the user says a word has no specific meaning, keep it as they said it and move on."

EXPLAIN_OLD = "- **Explain with a visual, offer research** (`principle-prefer-visual-explanation`, `principle-clarify-first`): when the user says \"explain\", \"elaborate\", asks for options, says \"get in the weeds\", asks you a direct question or says \"I don't understand\", reply with a visual whenever one can be made (a table, an ASCII sketch or flow, a before/after, an HTML sketch as in **Sketches**), plus text that says what it shows. In the same reply, offer research: name what it would look into and ask \"Want me to research <X>? (yes/no)\". Never run research without the user's yes; on a no, answer from what you already know and say so."
EXPLAIN_NEW = "- **Explain with a visual** (`principle-prefer-visual-explanation`, `principle-clarify-first`): when the user says \"explain\", \"elaborate\", asks for options, says \"get in the weeds\", asks you a direct question or says \"I don't understand\", reply with a visual whenever one can be made (a table, an ASCII sketch or flow, a before/after, an HTML sketch as in **Sketches**), plus text that says what it shows, then ask the same question again. Offer research only as `principle-clarify-first` says."

NN_STEP3_OLD = "For each one, grill the user on whether they have a preference and whether it is a non-negotiable."
NN_STEP3_NEW = "For each one the user would notice (`principle-ask-only-real-choices`), grill the user on whether they have a preference and whether it is a non-negotiable. Decide the rest yourself and list them under **I decided these**."
NN_ASSUMED_OLD = "- **Never leave a choice silently assumed**: every undecided choice in the input is put to the user."
NN_ASSUMED_NEW = "- **Never leave a choice silently assumed**: every undecided choice the user would notice is put to them, and every other one is decided and listed under **I decided these**. A choice you decided is never recorded as a non-negotiable."

CP_EXPLAIN_OLD = "* **Explain with a visual, and offer research.** Whenever the user asks you to explain, elaborate, give options or \"get in the weeds\", asks a direct question or says \"I don't understand\", apply `principle-clarify-first` and `principle-prefer-visual-explanation`: the reply has a visual whenever one can be made, plus text, and offers research in the same reply. Research never runs without the user's yes. Until `/cross-research` exists, research is a `general-purpose` sub-agent doing web research."
CP_EXPLAIN_NEW = "* **Explain with a visual.** Whenever the user asks you to explain, elaborate, give options or \"get in the weeds\", asks a direct question or says \"I don't understand\", apply `principle-clarify-first` and `principle-prefer-visual-explanation`: the reply has a visual whenever one can be made, plus text, and offers research only as `principle-clarify-first` says. Until `/cross-research` exists, research is a `general-purpose` sub-agent doing web research."
CP_CLARIFY_OLD = "Ask the follow-up rather than guess, and offer research before recommending; research runs only on the user's yes."
CP_CLARIFY_NEW = "Ask the follow-up rather than guess, split broad questions, explain with a picture and ask again, and offer research only when outside facts would help or a recommendation is a guess; a bigger search runs only on the user's yes."
CP_STEP31_OLD = "Run the **`/" + REMOVED_SKILLS[1] + "`** skill to get"
CP_STEP31_NEW = "Run the **`/grill-how`** skill, with **`domain-modeling`**, to get"

DM_GLOSSARY_OLD = """### Update GLOSSARY.md inline

When a term is resolved, update `GLOSSARY.md` right there. Don't batch these up: capture them as they happen. Use the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md)."""
DM_GLOSSARY_NEW = """### Record words where they wait

When a term is resolved, write its exact entry right there, in the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). Don't batch these up. Where it goes depends on whether a plan is being written:

- **While a plan is written** (in `/cross-plan`, or any interview inside it): add the entry to the plan's `## New Words And Decisions` section, under `### Glossary: <Term> (new)` or `(changed)`. If the term is already there, replace it, so only the newest text is left. Never change `GLOSSARY.md` itself. Before saving, read the same section of every other plan in `plan/` whose status is not `done` or `discarded`, and if one of them defines the term differently or has a decision that clashes, ask the user which is right first.
- **With no plan:** keep the exact text. At the end of the session, show every new or changed entry and ask whether to add them: all, none, or only some. Write only those the user says yes to, to `GLOSSARY.md`, without committing. On a no, write nothing and don't ask again."""
DM_ADR_OLD = "Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md)."
DM_ADR_NEW = "Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md), and record it where it waits, as for words: while a plan is written, in full under `### Decision record (new)` in the plan's `## New Words And Decisions`, with no number; with no plan, in the list shown at the end, written to `docs/adr/` only on the user's yes."

TEMPLATE_SECTION = """

## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
"""
EXECUTE_ANCHOR = "   * Any other action the run needs, such as a code change that belongs to no Task but is required by the plan.\n"
EXECUTE_STOPGAP = "   * If the plan's `New Words And Decisions` section is not empty, one entry that adds its glossary entries to `GLOSSARY.md` and its decision records to `docs/adr/`, each record with the next free number, on the Plan Branch. Its file list is those files.\n"

EDITS = {
    "skills/principle-get-specific/SKILL.md": [
        ("26.1", GET_SPECIFIC_ANCHOR, GET_SPECIFIC_ANCHOR + GET_SPECIFIC_NEW + "\n\n")],
    "skills/principle-clarify-first/SKILL.md": [
        ("26.1", CLARIFY_DESC_OLD, CLARIFY_DESC_NEW), ("26.1", CLARIFY_OLD, CLARIFY_NEW)],
    "skills/grill-what/SKILL.md": [
        ("26.1", "`principle-work-like-a-professional`.\n\nBefore the first round",
         "`principle-work-like-a-professional`, `principle-ask-only-real-choices`.\n\nBefore the first round"),
        ("26.1", FACTS_OLD, FACTS_NEW), ("26.1", EXPLAIN_OLD, EXPLAIN_NEW),
        ("26.1", "stopped the interview, or \"none\">\n", "stopped the interview, or \"none\">\n" + DECIDED + "\n")],
    "skills/grill-how/SKILL.md": [
        ("26.1",) + _top("../"), ("26.1", FACTS_OLD, FACTS_NEW), ("26.1", GROUND_OLD, GROUND_NEW),
        ("26.1", "would change `what`, or \"none\">\n", "would change `what`, or \"none\">\n" + DECIDED + "\n")],
    "skills/grill-non-negotiables/SKILL.md": [
        ("26.1",) + _top("../"), ("26.1", FACTS_OLD, FACTS_NEW), ("26.1", NN_STEP3_OLD, NN_STEP3_NEW),
        ("26.1", NN_ASSUMED_OLD, NN_ASSUMED_NEW),
        ("26.1", "confirmed from the input\n\nEnd with **Files updated**",
         "confirmed from the input\n" + DECIDED + "\n\nEnd with **Files updated**")],
    "skills/third-party/matt_pocock/grilling/SKILL.md": [
        ("26.1",) + _top("../../../"), ("26.1", FACTS_OLD, FACTS_NEW)],
    "skills/cross-plan/SKILL.md": [
        ("26.1", CP_EXPLAIN_OLD, CP_EXPLAIN_NEW), ("26.1", CP_CLARIFY_OLD, CP_CLARIFY_NEW),
        ("26.3", CP_STEP31_OLD, CP_STEP31_NEW)],
    "skills/domain-modeling/SKILL.md": [
        ("26.2", DM_GLOSSARY_OLD, DM_GLOSSARY_NEW), ("26.2", DM_ADR_OLD, DM_ADR_NEW)],
    "skills/cross-plan/templates/plan.md": [
        ("26.2", "### Road map evolution\n", "### Road map evolution\n" + TEMPLATE_SECTION)],
    "skills/cross-execute/SKILL.md": [
        ("26.2", EXECUTE_ANCHOR, EXECUTE_ANCHOR + EXECUTE_STOPGAP)],
}


def baseline_text(rel):
    with open(os.path.join(BASELINE, rel), encoding="utf-8") as handle:
        return handle.read()


def expected_text(rel):
    """The file as the plan's Other Specs leave it: the pre-build text with exactly the named passages replaced."""
    text = baseline_text(rel)
    for _task, old, new in EDITS[rel]:
        if text.count(old) != 1:
            raise AssertionError("%s: the passage to replace is not in the baseline exactly once: %r" % (rel, old[:70]))
        text = text.replace(old, new)
    return text


def as_built(rel):
    """rel as plan 26 left it. Altered for plan 28 (plan/plan-28.md What Changes From Before): plan 28 changes
    /cross-plan and its templates after plan 26, so for those files this is plan 28's pre-build copy, and
    test/plan_28 checks that plan 28 changed only its own lines."""
    if rel in PLAN_28_DELTA:
        with open(os.path.join(FIXTURES, "plan-28", "baseline", rel), encoding="utf-8") as handle:
            return handle.read()
    return read(rel)


def files_of(task):
    return sorted(rel for rel, edits in EDITS.items() if any(t == task for t, _o, _n in edits))


def changed_lines(rel, task=None):
    """(lines plan 26 removes from rel, lines it adds), optionally only for the edits of one task."""
    text = baseline_text(rel)
    for t, old, new in EDITS[rel]:
        if task is None or t == task:
            text = text.replace(old, new)
    before, after = baseline_text(rel).splitlines(), text.splitlines()
    return [l for l in before if l not in after], [l for l in after if l not in before]
