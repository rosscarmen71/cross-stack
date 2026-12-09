
# Plan: Interviews

**id:** 26  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Goal
Make every interview (`grill-what`, `grill-how`, `grill-non-negotiables` and `grilling`, including those `/cross-plan` and `/cross-map` run) chase vague words, split broad questions, explain with a picture, draw its questions, offer research only when outside facts would help, look up quick facts itself, and show only good, clearly different choices. The user decides what they would notice and the agent decides the rest, listed with hard-to-undo picks first. New words and big decisions wait in the plan until the user merges it, or are written only on the user's yes when there is no plan. `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and `grill_me` are removed.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the user should not have to keep asking for questions to be broken down, or "rant" to be understood. Asking about every vague word is fine, because "the user can always tell you that there isn't like a specific definition for that". Not understanding the same thing twice is "typically a good sign that they're looking for like information that you're just not providing them". Pictures help every time: "every time I don't understand something it should try to create a visual to help. I think that should apply to all." There are endless possible options, and only the best and most relevant should reach the user. The docs should be reversible, approved by merging, and a refused plan must leave no mess behind.
- **Why this result:** `grilling` gets the same rules because it runs every `/cross-map` ticket chat. Hard-to-undo picks go first on the agent's list because "plenty of things I don't notice are still extremely important", while the user is never asked about things they can't picture. New words and decisions are read with the rest of the plan and approved with it.
- **Why this approach:** each rule is written once and pointed to, as the user chose for the sketches rule and for the shared rules of plan 24, and existing skill text changes as little as possible. Three Tasks, so the rules and the waiting words can be built side by side, and the removal comes last, once nothing points to the removed skills.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- How questions are worded and drawn in detail. That belongs to [Map: Interview questions that are clear the first time](https://github.com/rosscarmen71/cross-stack/issues/58), which comes after these plans.
- Everything else in `/cross-plan`, including the demo minimums, gaps and `principle-exhaust-the-design-space`. That is [Plan: /cross-plan](https://github.com/rosscarmen71/cross-stack/issues/79).
- Which PR carries a plan's waiting words, and how two plans avoid the same record number. That is [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86), which replaces this plan's stopgap.
- Every file under `skills/cross-map/` and `agents/`, every pstack skill, the pstack plugin, and `improve-codebase-architecture`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- The build may delete `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and the folder `grill_me` in `~/.claude/skills/`, only after `plan/plan-26/your-grill_me/SKILL.md` exists, and nothing else in `~/.claude/skills/`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
The four interviews (`grill-what`, `grill-how`, `grill-non-negotiables` and `grilling`) behave as demo 01's "After" chats wherever they run: chasing vague words, splitting broad questions, explaining with a picture, drawing their questions, offering research only when outside facts would help, reading one or two trusted pages and quick facts themselves, and showing 2 to 4 good choices. The user decides what they would notice, and each interview lists the rest under "I decided these", hard-to-undo picks first. While a plan is written, new words and big decisions wait in full in its `New Words And Decisions` section and reach `GLOSSARY.md` and `docs/adr/` only through the built plan's branch; with no plan, they are written only on the user's yes. `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and `grill_me` are gone from the project and the user's skills folder, with a copy of the user's own `grill_me` kept in this plan's folder.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-26/demos/01-today-and-after.html` (+ `.spec.md`). 12 pretend chats with the calendar-colors example, today next to after, one per behavior. Made with the interactive-prototype playbook.
- `plan/plan-26/demos/02-waiting-words.html` (+ `.spec.md`). A plan's `New Words And Decisions` section in the Plan View, what happens to `GLOSSARY.md` and `docs/adr/` while it's written, merged or dropped, and the yes / no / only-some ending of an interview with no plan. Made with the interactive-prototype playbook.
- `plan/plan-26/demos/03-every-file-it-changes.slides.html` (+ `.spec.md`). Every file removed or changed, today next to after, and what does not change. Made with the slides playbook.
- `plan/plan-26/demos/04-tricky-cases.html` (+ `.spec.md`). Six tricky cases on the side the user agreed, and the 12 ways the interviews can fail. Made with the interactive-prototype playbook.
- **Done when** (agreed with `/grill-what`, every coverage area ✅):
  1. `grill-what`, `grill-how`, `grill-non-negotiables` and `grilling` all behave as demo 01's "After" chats, and none of the 12 failures in demo 04 happens.
  2. Every one of them draws its questions when they can be drawn.
  3. The user decides what they would notice. The agent decides the rest and lists it in its read-back, with hard-to-undo picks first.
  4. While a plan is written, new words and big decisions wait in full in a `New Words And Decisions` section at its end, and nothing else changes. With no plan, they are written only on the user's yes (all, none or some).
  5. `/cross-plan` reads the waiting words of other unfinished plans, and asks the user when two clash.
  6. `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and `grill_me` are gone, from this project and from the user's skills folder, with a copy of the user's own `grill_me` kept in this plan's folder.
  7. The six tricky cases in demo 04 land on the green side.
- Until Plan: PRs you can review replaces it, a built plan's `New Words And Decisions` reach `GLOSSARY.md` and `docs/adr/` on its Plan Branch, so they arrive when the user merges.
- **Live proof:** each of the four interviews is run for real on the calendar-colors request ("give each event in my calendar a color"). A fresh agent reads the four transcripts against demo 01's "After" chats and demo 04's 12 failures, and the user reads them too.
- **Must-have 1:** lines that no rule in `How` touches stay word for word. **Verify by:** every line of each changed skill file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 2:** writing a plan never changes `GLOSSARY.md` or `docs/adr/`. **Verify by:** a real `/cross-plan` run that settles a new word and a big decision leaves both byte for byte unchanged, and the plan's `New Words And Decisions` holds both.
- **Must-have 3:** the user's own `grill_me` is copied, unchanged, before it is deleted. **Verify by:** `plan/plan-26/your-grill_me/SKILL.md` matches the original byte for byte (checked against a hash taken before the build).
- **Must-have 4:** nothing in `skills/cross-map/`, `agents/` or any pstack skill changes, and `skills/cross-execute/` gains only the stopgap entry. **Verify by:** the list of changed files, and the diff of `skills/cross-execute/SKILL.md`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Vague words, broad questions, explaining:** `principle-get-specific` asks about vague words but has no rule for words the glossary defines or for "no specific meaning". Nothing tells an interview to split a broad question, to explain with a picture and re-ask, or what to do when the user is lost a second time. `grilling` names no principle at all.
- **Research:** `principle-clarify-first` (lines 11–13), `grill-what` (non-negotiable "Explain with a visual, offer research", line 77) and `/cross-plan` (non-negotiable line 25, and its `principle-clarify-first` entry, line 430) offer research with every explanation and never read anything without a yes. `docs/principles.md` and `docs/images/principle-clarify-first.svg` describe that rule.
- **Quick facts:** `grill-what` (line 32), `grill-how` (line 28), `grill-non-negotiables` (line 28) and `grilling` (line 28) send a sub-agent for every fact.
- **Drawing:** only `grill-what` has a `## Sketches` section and names `principle-prefer-visual-explanation`. `grill-how`, `grill-non-negotiables` and `grilling` don't.
- **Choices:** no interview limits how many options it shows. `principle-exhaust-the-design-space` asks for several candidates side by side.
- **Who decides:** every interview says "The decisions are the user's: put each to them and wait." `grill-non-negotiables` puts every undecided choice to the user (Process step 3, and "Never leave a choice silently assumed"). No interview's Return lists choices the agent made.
- **Docs:** `domain-modeling` updates `GLOSSARY.md` "right there" and writes ADRs at once ("Update GLOSSARY.md inline", "Offer ADRs sparingly"). `skills/cross-plan/templates/plan.md` has no place for waiting words. Nothing reads other unfinished plans. `/cross-execute` never writes `GLOSSARY.md` or `docs/adr/`. `/cross-map`'s `playbooks/grill.md` step 4 writes up "as `domain-modeling` says", so it needs no change.
- **To remove:** `skills/grill-what-with-docs/`, `skills/grill-how-with-docs/`, `skills/grill-with-docs/` (with `agents/openai.yaml`), `skills/third-party/matt_pocock/grill_me/`; in `~/.claude/skills/`, the links `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and the user's own folder `grill_me` (different from the project's copy); `/cross-plan` step 3.1 runs `/grill-how-with-docs` (line 188).
- **Guides naming them:** `docs/skill-catalogue.md` (lines 22–24, which also call `grilling` "unchanged"), `docs/picking-a-skill.md` (line 21), `docs/images/build.py` (lines 412 and 429), `docs/images/calls.svg`, `docs/images/pick-a-skill.svg`.
- **Old tests that this plan changes:** `test/plan_1/test_plan_level.py` (`test_guard_cross_plan_and_the_grill_skills_unchanged`) holds `cross-plan` and the grill skills to fixed fingerprints. `test/plan_2/test_plan_level.py` (`test_guard_grill_how_files_gain_only_principles_lines`) lets `grill-how` and `grill-how-with-docs` gain only `Principles:` lines. `test/plan_2/test_task_3_grill_what.py` checks `grill-what`'s research offer. Plan 23's test that every skill reads `principle-work-like-a-professional` lists the removed wrappers among its 41 skills.
- **Built before this plan:** plans 21, 23 and 24 change some of the same lines (plan 21 how the wrappers and step 3.1 start other skills; plan 23 a line at the start of every skill; plan 24 a `Principles:` line in `grill-how`). This plan works from the text as those plans leave it.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **Each rule is written once**, in a principle that every interview names at its start, as `grill-what` already does with its `**Principles:**` line:
  - `principle-get-specific` gains: a word the glossary defines is not asked about unless the user seems to mean something else, and a word the user says has no specific meaning is kept as given.
  - `principle-clarify-first` gains: split a broad question, or one answered vaguely, in the next round; explain with a picture and ask the same question again; a second confusion on one topic gets a different explanation and an offer of an outside one. Its research rule becomes: offer research only when outside facts would help or the recommendation is a guess, and say so; reading one or two trusted pages needs no yes and is named in one line; a bigger search runs only on a yes.
  - A new `principle-ask-only-real-choices`: multiple choice has 2 to 4 good, clearly different options, never more than 5, no filler, one recommended with why, and with one good answer it says so and asks. The user decides what they would notice (what they see, wait for, pay, lose or have to do). The agent decides the rest and lists it under "I decided these" in the read-back, every hard-to-undo pick first, marked ⚠. Nothing is silently assumed.
  - Sketches stay in `grill-what`'s `## Sketches` section. `grill-how`, `grill-non-negotiables` and `grilling` say to draw as that section says, without copying it.
- `grill-how`, `grill-non-negotiables` and `grilling` each get a `**Principles:**` line and the "read each in full and print 📖" line, as `grill-what` has, naming `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation` and `principle-ask-only-real-choices`. `grill-what` adds the new one to its list.
- In each of the four interviews, the "dispatch a sub-agent" sentence becomes: look quick facts up yourself, and hand a big search to a helper (`principle-use-helpers-on-purpose`). "The _decisions_ are the user's: put each to them and wait" becomes: the decisions the user would notice are theirs; decide the rest as `principle-ask-only-real-choices` says.
- `grill-what`'s research non-negotiable (line 77) follows the new `principle-clarify-first`. Each interview's Return gains **I decided these**.
- `grill-non-negotiables`: Process step 3 and "Never leave a choice silently assumed" follow `principle-ask-only-real-choices`. A choice the agent decided is never recorded as a non-negotiable.
- `grilling` is edited in place, as ADR 0021 does for pstack, and `docs/skill-catalogue.md` no longer calls it unchanged.
- `domain-modeling`: "Update GLOSSARY.md inline" and "Offer ADRs sparingly" keep their tests for what counts, and change where the text goes. While a plan is written, it goes into the plan's `New Words And Decisions` section, after reading that section in every other plan that isn't `approved` or later and asking the user about any clash. With no plan, it is shown in full at the end and written only on the user's yes (all, none or some).
- `skills/cross-plan/templates/plan.md` gains `## New Words And Decisions` as its last section, with a note: exact glossary entries marked `(new)` or `(changed)`, and full decision records in `ADR-FORMAT.md` form with no number. The Plan View shows it with no change.
- `/cross-plan`: step 3.1 runs `grill-how` and `domain-modeling`; its "Explain with a visual, and offer research" non-negotiable and its `principle-clarify-first` entry follow the new rule. Nothing else in `/cross-plan` changes.
- **Stopgap in `/cross-execute`**, step 3.1 "List the entries": a plan whose `New Words And Decisions` is not empty gets one unlabeled entry that adds them to `GLOSSARY.md` and `docs/adr/` on the Plan Branch, numbering each record then, and the ship entry waits for it. Plan: PRs you can review replaces it.
- Removal: the user's `~/.claude/skills/grill_me/SKILL.md` is copied to `plan/plan-26/your-grill_me/SKILL.md` before anything in `~/.claude/skills/` is deleted.
- Lines that no rule above touches stay word for word.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] How does /cross-plan pick the options it shows?: https://github.com/rosscarmen71/cross-stack/issues/44
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [order] This plan is built once Plan: Work like a professional (plan 23) and Plan: The other shared rules (plan 24) are in main.
- [scope] How questions are worded and drawn belongs to Map: Interview questions that are clear the first time (https://github.com/rosscarmen71/cross-stack/issues/58), which comes after these plans.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 26.1 | The interview rules | `plan/plan-26/task-1.md` | `skills/principle-get-specific/SKILL.md`<br>`skills/principle-clarify-first/SKILL.md`<br>`skills/principle-ask-only-real-choices/SKILL.md` (new)<br>`skills/grill-what/SKILL.md`<br>`skills/grill-how/SKILL.md`<br>`skills/grill-non-negotiables/SKILL.md`<br>`skills/third-party/matt_pocock/grilling/SKILL.md`<br>`skills/cross-plan/SKILL.md`<br>`docs/principles.md`<br>`docs/images/principle-clarify-first.svg`<br>`docs/images/principle-ask-only-real-choices.svg` (new)<br>`docs/skill-catalogue.md`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`test/plan_2/test_task_3_grill_what.py`<br>`rules/cross-doors.md` (only if it exists) |  | yes, with 26.2 |
| 26.2 | Words wait in the plan | `plan/plan-26/task-2.md` | `skills/domain-modeling/SKILL.md`<br>`skills/cross-plan/templates/plan.md`<br>`skills/cross-execute/SKILL.md` |  | yes, with 26.1 |
| 26.3 | Remove the old interviews | `plan/plan-26/task-3.md` | `skills/grill-what-with-docs/` (delete)<br>`skills/grill-how-with-docs/` (delete)<br>`skills/grill-with-docs/` (delete)<br>`skills/third-party/matt_pocock/grill_me/` (delete)<br>`~/.claude/skills/grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs`, `grill_me` (delete)<br>`plan/plan-26/your-grill_me/SKILL.md` (new)<br>`skills/cross-plan/SKILL.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/images/build.py`<br>`docs/images/calls.svg`<br>`docs/images/pick-a-skill.svg`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>the test from plan 23 that lists every skill<br>`rules/cross-doors.md` (only if it exists) | 26.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
