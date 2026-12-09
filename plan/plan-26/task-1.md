# Sub-plan: The interview rules

**plan-id:** 26  ·  **task-id:** 26.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:**

## Goal
Make `grill-what`, `grill-how`, `grill-non-negotiables` and `grilling` chase vague words, split broad questions, explain with a picture, draw their questions, offer research only when outside facts would help, look up quick facts themselves, show only good choices, and leave the user only the choices they would notice. Each rule is written once, in a principle every interview names at its start.

## Why
- **Why the user wants this:** the user should not have to keep asking for questions to be broken down, or "rant" to be understood. Pictures help every time: "every time I don't understand something it should try to create a visual to help. I think that should apply to all." Only the best and most relevant options should reach the user.
- **Why this result:** `grilling` gets the same rules because it runs every `/cross-map` ticket chat. Hard-to-undo picks go first on the agent's list because "plenty of things I don't notice are still extremely important".
- **Why this approach:** each rule written once and pointed to, as the user chose for the sketches rule. Existing skill text changes as little as possible.

## Out of scope
- Where new words and decisions go (Task 26.2), and removing the old interviews (Task 26.3).
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
The three principles hold the text in `Other Specs`, and the four interviews name them at their start, draw as `grill-what`'s `## Sketches` section says, look up quick facts themselves, and list the agent's choices under **I decided these**. `/cross-plan`'s two research lines follow the new rule. The guides describe it.

### Final Verification
- `plan/plan-26/task-1-demos/01-the-rule-text.slides.html` (+ `.spec.md`). Every changed line, today next to after, with the full text of the new principle. Made with the slides playbook.
- `plan/plan-26/demos/01-today-and-after.html` scenes 1 to 9: each of the four interviews behaves as the "After" chat shows.
- `plan/plan-26/demos/04-tricky-cases.html`: cases 1 and 6 land on the green side, and failures 1 to 9 never happen.
- **Try it:** `/grill-how` on "give each event in my calendar a color" draws its questions, asks nothing about file names, and ends with **I decided these**.
- Each principle's `SKILL.md` and each changed line match `Other Specs` word for word. `principle-ask-only-real-choices` has `disable-model-invocation: true`.
- Every other line of each changed file is still there, in the same order. (Must-have 1)
- `docs/principles.md` has an entry, with the six parts of the other entries, and an index row, for `principle-ask-only-real-choices`. Its `principle-clarify-first` entry and picture describe the new rule.
- `docs/skill-catalogue.md` lists the new principle in the table of my principles, with the count above it one higher, and no longer calls `grilling` "unchanged". No other line changes.
- The old tests in this Task's file scope pass after the change, and still fail on any change this Task doesn't make.

## Current Delta
- `skills/principle-get-specific/SKILL.md` has no rule for words the glossary defines, or for a word with no specific meaning.
- `skills/principle-clarify-first/SKILL.md` lines 11 to 13 offer research with every explanation and never read without a yes. Nothing says to split broad questions, explain and re-ask, or handle a second confusion.
- `skills/principle-ask-only-real-choices/` does not exist.
- `grill-what` line 32, `grill-how` line 28, `grill-non-negotiables` line 28 and `grilling` line 28 send a sub-agent for every fact and put every decision to the user.
- `grill-how`, `grill-non-negotiables` and `grilling` name no principle and don't draw. `grill-what` line 77 offers research with every explanation. `grill-how` line 37 finds conventions "by a sub-agent".
- `grill-non-negotiables` Process step 3 and the non-negotiable "Never leave a choice silently assumed" put every undecided choice to the user.
- No interview's Return lists choices the agent made.
- `skills/cross-plan/SKILL.md` line 25 ("Explain with a visual, and offer research") and line 430 (the `principle-clarify-first` entry) describe the old research rule.
- `test/plan_1/test_plan_level.py` (`test_guard_cross_plan_and_the_grill_skills_unchanged`), `test/plan_2/test_plan_level.py` (`test_guard_grill_how_files_gain_only_principles_lines`) and `test/plan_2/test_task_3_grill_what.py` (`test_explain_elaborate_options_get_a_visual_and_a_research_offer`) expect the old text.

## How
- Replace only the lines named in `Other Specs`. Keep every other line word for word.
- `grill-how` already has plan 24's `**Principles:**` line. The new `**Principles:**` line and the 📖 line go directly under the frontmatter, above it, and plan 24's line stays as it is. Plan 23's line, wherever it is, also stays.
- `grilling` is edited in place, as ADR 0021 does for pstack. Its paths go up three folders (`../../../principle-<name>/SKILL.md`, `../../../grill-what/SKILL.md`).
- The new principle's picture is drawn like the other principles' pictures in `docs/images/`.
- Each changed old test is narrowed to allow exactly this Task's lines, not loosened.
- If `rules/cross-doors.md` exists (plan 21), the new principle is listed there as a part.

### How out of scope
- Any wording change beyond the lines in `Other Specs`.

## Context
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] How does /cross-plan pick the options it shows?: https://github.com/rosscarmen71/cross-stack/issues/44
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66

## Other Specs

**`skills/principle-ask-only-real-choices/SKILL.md`** (new, whole file):

```markdown
---
name: principle-ask-only-real-choices
description: Apply whenever you are about to give the user multiple choice, or a choice comes up that someone has to make.
disable-model-invocation: true
---

# Ask Only Real Choices

A list padded with near-copies or weak options makes the user do the filtering, and a question about something they will never see makes them guess. Put to the user only the choices they would notice, and only the options worth choosing between.

**Options.** Give 2 to 4 good, clearly different options, never more than 5. Leave out any option that is nearly the same as another, does not fit what was asked, cannot realistically be built, or has a serious problem. Do not list what you left out: the user can always ask for more. Say which option you would pick and why. If only one answer is good, say so and ask whether the user agrees, with no filler. Check your own list before asking, and start no extra agents to do it.

**Who decides.** A choice is the user's when they would notice the difference: in what they see, wait for, pay, lose or have to do. Put each of those to them. Decide every other choice yourself. Nothing is silently assumed: list every choice you made under **I decided these** in the read-back, so the user can object before they agree. Put first every pick that is hard to undo, marked ⚠, with one line on why. A choice you made is never recorded as something the user asked for.
```

**`skills/principle-get-specific/SKILL.md`**, one paragraph added after the second paragraph:

> Do not ask about a word the project's `GLOSSARY.md` defines when the user uses it in that sense. Ask only if they seem to mean something else. When the user says a word has no specific meaning, keep it as they said it and move on.

**`skills/principle-clarify-first/SKILL.md`**:
- `description:` becomes: `Apply when the request is not yet sharp, a question is too broad, the user lacks background or doesn't understand, or a recommendation would be a guess, and you are about to answer, recommend or move on.`
- Lines 11 to 13 become:

> When a question is too broad, or the user says so or answers it vaguely, split it into smaller questions in the next round, each with a recommendation, without being asked. When the user lacks background for a question, explain it with a picture and ask the same question again. When they don't understand the same topic a second time, explain it a different way and offer to look for a good outside explanation: a second confusion usually means information you are not giving them.
>
> Offer research when outside facts would help, or when your recommendation is only a guess, and say that it is a guess. Do not offer it just because you are explaining something. When you are not sure what a professional would do, read one or two trusted pages yourself, without asking, and name the page in one line. A bigger search runs only on the user's yes. A no, or no answer, means you answer from what you already know and say so.

**`grill-how`, `grill-non-negotiables` and `grilling`**, under the frontmatter:

> **Principles:** `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`.
>
> Before the first round, read each principle named above in full (`../principle-<name>/SKILL.md`) and print one line for each: `📖 Applying principle-<name>`. They hold in every round.
>
> Draw every question that can be drawn, as the `## Sketches` section of `../grill-what/SKILL.md` says.

**`grill-what`**: `principle-ask-only-real-choices` is added at the end of its `**Principles:**` list.

**All four interviews**, the paragraph "Finding _facts_ is your job…" becomes:

> Finding _facts_ is your job, never the user's: don't ask them for anything you could look up yourself. Look up a quick fact yourself, such as one or two files. Hand a big search to a helper with a fresh context window (`principle-use-helpers-on-purpose`), and don't block on it: a running search is an unsettled prerequisite, so only the questions downstream of it wait for its report; ask the rest of the frontier now. The _decisions_ the user would notice are theirs: put each to them and wait. Decide the rest yourself, as `principle-ask-only-real-choices` says.

**`grill-what`**, the non-negotiable "Explain with a visual, offer research" becomes:

> - **Explain with a visual** (`principle-prefer-visual-explanation`, `principle-clarify-first`): when the user says "explain", "elaborate", asks for options, says "get in the weeds", asks you a direct question or says "I don't understand", reply with a visual whenever one can be made (a table, an ASCII sketch or flow, a before/after, an HTML sketch as in **Sketches**), plus text that says what it shows, then ask the same question again. Offer research only as `principle-clarify-first` says.

**`grill-how`**, in "Ground recommendations in the codebase", "found by a sub-agent" becomes "found by looking them up".

**`grill-non-negotiables`**:
- Process step 3, the sentence "For each one, grill the user on whether they have a preference and whether it is a non-negotiable." becomes: "For each one the user would notice (`principle-ask-only-real-choices`), grill the user on whether they have a preference and whether it is a non-negotiable. Decide the rest yourself and list them under **I decided these**."
- "Never leave a choice silently assumed" becomes: "- **Never leave a choice silently assumed**: every undecided choice the user would notice is put to them, and every other one is decided and listed under **I decided these**. A choice you decided is never recorded as a non-negotiable."

**Returns.** `grill-what` and `grill-how` add, as the last item of their "Then:" list, and `grill-non-negotiables` adds before **Files updated**:

> - **I decided these:** <every choice you made, hard-to-undo picks first and marked ⚠, or "none">

**`skills/cross-plan/SKILL.md`**:
- Line 25 becomes: `* **Explain with a visual.** Whenever the user asks you to explain, elaborate, give options or "get in the weeds", asks a direct question or says "I don't understand", apply `principle-clarify-first` and `principle-prefer-visual-explanation`: the reply has a visual whenever one can be made, plus text, and offers research only as `principle-clarify-first` says. Until `/cross-research` exists, research is a `general-purpose` sub-agent doing web research.`
- In the `principle-clarify-first` entry of `## Principles`, "Ask the follow-up rather than guess, and offer research before recommending; research runs only on the user's yes." becomes "Ask the follow-up rather than guess, split broad questions, explain with a picture and ask again, and offer research only when outside facts would help or a recommendation is a guess; a bigger search runs only on the user's yes."
