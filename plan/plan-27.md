
# Plan: Research

**id:** 27  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
`/cross-research` gets two small skills of its own. `find-best-practice` does best and standard practice as one kind of research: each camp, how common it is, how good its reasons are, which it would follow, and official rules kept apart. `research-options` finds the 2 to 4 strongest, really different ways to do a thing and picks one. Both can be typed on their own and give the same report `/cross-research` would. `/cross-research` uses any mix of them and its other kinds in one report, and all three follow one set of rules for trusting sources.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user often has to decide what to build, and wants to compare their idea with what is normal, or learn what is normal while brainstorming. Many topics have a few approaches in common use, not one. Each camp needs its reasoning explained in text, because short fields alone do not say why it thinks what it does (goals 6 and 12). Best and standard practice were wanted for the same reasons, and their reports came out nearly the same. For choices, the user wants "a big emphasis" on "finding the resources", "looking at the holy Grail" and "the best top" choices, not a plain ratings table.
- **Why this result:** one report the user can act on: it says what it would follow, because being common is not a good enough reason to do something, and it shows every camp with its reasons, because many topics have a few approaches in common use. A small skill gives the same report as `/cross-research`, so the user can type the one they want without losing anything. Saved research stays on the user's computer, because only cross skills push work.
- **Why this approach:** the rules for trusting sources are written once, because two copies drift. A small skill and a piece of `/cross-research` run the same method through the same background agent, so they are equally thorough by construction. Existing text changes as little as possible. The tests check the text only, because research stays switched off until the user says it is ready.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- How the report is shown: the key points in the chat and the drawn page. They belong to [Plan: The research report page](https://github.com/rosscarmen71/cross-stack/issues/99). This plan writes everything the report says, in the agreed order, as text.
- Running research for real, in tests or anywhere else. The tests check the text only, until the user says research is ready.
- Switching research on, or offering it.
- How the best guide for a tool is found. That belongs to [Map: Research that finds the gold-standard guide](https://github.com/rosscarmen71/cross-stack/issues/60).
- How a map's research goes into its ticket. That belongs to [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- `skills/cross-research/playbooks/conjure-best-practices.md`, `conjure-standards.md` and `conjure-options.md` may be deleted without asking.
- Old tests that pin today's research text (`test/plan_1`, `test/plan_5`, `test/helpers/research_report.py`) may be changed to expect the new text without asking. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-research`, `find-best-practice` and `research-options` work as the five demos show. There are six kinds of research. Best and standard practice are one report with camps, how common each is, how good its reasons are, which one it would follow, and official rules kept apart. Options are the 2 to 4 strongest, really different ways with one pick. Both small skills are locked, can be typed on their own, and give the same report `/cross-research` would. The rules for trusting sources are written once. Saved reports stay in `research/`, which git skips on this computer only. Research stays switched off.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-27/demos/01-pretend-chats.html` (+ `.spec.md`): pretend chats with all three skills in 12 scenes, from a mixed question giving one report, to saving a report that git skips. Made with the interactive-prototype playbook.
- `plan/plan-27/demos/02-where-your-words-go.html` (+ `.spec.md`): a tree of which research runs for each kind of request, with 10 paths and one behavior each. Made with the decision-tree playbook.
- `plan/plan-27/demos/03-two-reports.slides.html` (+ `.spec.md`): everything a best-practice report and an options report say, in order, including comparing the user's plan and the cases with no camps. Made with the slides playbook.
- `plan/plan-27/demos/04-before-and-after.slides.html` (+ `.spec.md`): what changes from today's research, and what stays exactly the same. Made with the slides playbook.
- `plan/plan-27/demos/05-source-rules.spec.md`: the one set of rules for trusting sources that all three skills follow. Made with the spec playbook.
- The kinds of research are exactly `answer`, `options`, `best-practice`, `principles`, `explanation` and `examples`. `standards` and `best-practices` given in `Outputs:` are read as `best-practice`.
- `find-best-practice` and `research-options` are skills in `skills/`, each locked (`disable-model-invocation: true`, no "Use when…" line) and listed as a door with its one job in `rules/cross-doors.md` when that file exists, as plan 21 requires.
- The rules for trusting sources exist in exactly one file, and every research skill, playbook and agent that needs them points to it instead of copying them.
- No research file sets a word limit.
- A saved report goes to `research/<nn>-<slug>.md`, and `research/` is added to the project's `.git/info/exclude` if it is not there. No tracked file, such as `.gitignore`, is changed.
- Nothing runs or offers research. No test in this plan runs research for real.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Kinds of research.** `skills/cross-research/SKILL.md` lists 7 Output Types, with `best-practices` and `standards` separate, in its description, its step 3 list, the inference rules and the run order. `GLOSSARY.md` "Output Type" says seven.
- **Playbooks.** `playbooks/conjure-best-practices.md` (3 to 7 practices, "common vs. contested", no camps and no pick), `conjure-standards.md` and `conjure-options.md` (a criteria table of 1 to 5 options) are what `find-best-practice` and `research-options` replace. `conjure-answer.md`, `conjure-principles.md`, `conjure-explanation.md` and `conjure-examples.md` stay.
- **No camps.** Nothing in the playbooks finds Schools of Thought or runs the Camp Challenger of ADR 0016. Only the broad part ending names "Camps". The order agreed for a report (what it would follow, agreed, disagreements, official rules), the seven parts of a camp, comparing the user's idea, and the "nearly everyone agrees" and "hardly anyone wrote about it" cases do not exist.
- **Rules written twice.** `scope-narrow.md` and `scope-broad.md` repeat the same 17 steps and checklist, and differ only in the part ending, the source count (3–6 or 8–15) and the word cap (≤ 400 or ≤ 900). ADRs 0009, 0017 and 0020 say the rules are written once, the caps go, and each kind has a layout file under `playbooks/templates/`. None of that is built.
- **Asking.** `SKILL.md` step 2 asks a human until three gates are closed (decision served, Output Types, what is known), and "leans hard toward asking". The decided rule is one question, only when it is unclear what the research is for.
- **No small skills.** There is no `skills/find-best-practice/` or `skills/research-options/`. `/cross-research` runs only its own playbooks.
- **Saving.** A saved report is an ordinary file in `research/`, so `git add .` would commit it.
- **Description.** The skill's description lists the 7 types and has a "Use when…" line. Plan 21 removes that line and locks the skill. If plan 21 is not in main when this plan is built, `rules/cross-doors.md` does not exist yet.
- **The agent.** `agents/cross-research-chef/AGENT.md` describes the brief, the parts and "one section per Output Type per part". Plan 23 adds a line under its title.
- **Old tests that pin the old text:** `test/plan_1` (`OUTPUT_TYPES` with 7 types, the agent's rules and brief, the skill's steps), `test/plan_5` (`TYPES`, the conjure files, and a hash Check that `SKILL.md` and `AGENT.md` are byte-identical) and `test/helpers/research_report.py` (`TYPES`, and the report shape of parts, TL;DRs and word caps).
- **Guides:** `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/architecture.md` and `.claude/skills/verify-cross-skills/features/research-reports.md` describe the 7 types and today's report.
- **Glossary and ADRs:** "Output Type" (seven), "Kind" (a label no longer used, per ADR 0017's note) and "Research Scope" need to match. ADR 0020 leaves where the small skills' templates go to this plan, and ADR 0009 leaves where the shared rules go.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **The source rules** go in one new file, `skills/cross-research/source-rules.md`. `scope-narrow.md` and `scope-broad.md` keep only what differs: how a part ends, and how many distinct sources it needs. They point to the rules file for everything else.
- **The camp-hunter** (ADR 0016's Camp Challenger) is a step in `source-rules.md`. It runs when people could disagree about a part's topic, or when the Research Agent is unsure. It runs on Sonnet when the Research Agent runs on Opus, and on Opus otherwise. It sees only the researchers' claims, and its findings go through the Link Checker.
- **No word limits** anywhere in research.
- **Each small skill** is a folder in `skills/` holding `SKILL.md`, its method (`method.md`) and its layout (`template.md`). Typed alone, its `SKILL.md` checks only whether it is unclear what the research is for, offers a better-fitting skill once, and starts `cross-research-chef` in the background with a brief that lists its `method.md`, `template.md` and the rules file. `/cross-research` lists the same files in its brief for a piece of that kind. A piece and a typed skill therefore run the same method.
- **Layouts** for the four kinds that stay (`answer`, `principles`, `explanation`, `examples`) go in `skills/cross-research/playbooks/templates/<kind>.md`, and their `conjure-<kind>.md` points to it, as ADR 0020 says.
- **Saving:** before a run that saves, the skill adds the line `research/` to `.git/info/exclude` if it is not there yet, and only in a git project.
- **Locked doors:** both new skills set `disable-model-invocation: true`, have no "Use when…" line in their description, and are listed in `rules/cross-doors.md` with their one job, when that file exists. Each opens the other, and `/cross-research`, only by offering it to the user.
- **Shared lines from earlier plans:** each new `SKILL.md` has the line plan 23 adds to every skill. Steps that start researchers or a fresh checker name `principle-use-helpers-on-purpose` or `principle-maker-never-has-the-last-word`, as plan 24 does for the scope files.
- **Each Task updates its own part** of the guides, the glossary and the ADRs, and updates the old tests that pin the files it changes.
- **Must-have 1 · Research is not run or offered.** No test, Check or build step runs `/cross-research`, `find-best-practice` or `research-options`, and no changed text offers them before the user says research is ready. **Verify by:** a search of the build's tests and Checks finds no such call, and the build's transcripts show none.
- **Must-have 2 · Nothing on the "stays the same" slide is lost** (demo 4, slide 9). **Verify by:** one Check for each of its 9 lines, against the new text.
- **Must-have 3 · Saved research never reaches GitHub, and no tracked file changes to make that so.** **Verify by:** in a throwaway git project, following the save step leaves `research/` listed in `.git/info/exclude`, `git status --porcelain` lists nothing for it, and no tracked file changed.
- **Must-have 4 · Existing text changes as little as possible.** The method steps of `conjure-answer.md`, `conjure-principles.md`, `conjure-explanation.md` and `conjure-examples.md` stay word for word. Only their output shape, which becomes a pointer to their layout, and a camps line change. **Verify by:** a Check compares their `## Steps` with today's.
- **Must-have 5 · Each source rule exists once.** **Verify by:** a Check finds each rule's key sentence in exactly one file under `skills/cross-research/`, `skills/find-best-practice/` and `skills/research-options/`.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Research: https://github.com/rosscarmen71/cross-stack/issues/98
- [map] Are best and standard practice one thing?: https://github.com/rosscarmen71/cross-stack/issues/52
- [map] How do the small research skills work on their own?: https://github.com/rosscarmen71/cross-stack/issues/56
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] What does a research report with camps look like?: https://github.com/rosscarmen71/cross-stack/issues/53
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [verification] Real runs (3 requests per skill, two judges on different models, read by the user) happen once the user says research is ready, not in this plan's build.
- [scope] The research report page plan adds only the chat key points and the drawn page, because this plan already writes the whole report in its order.
- [order] This plan is built once Plan: Work like a professional (23) and Plan: The other shared rules (24) are in main.
- [doors] Each new skill is locked, and listed in `rules/cross-doors.md` if plan 21 is in main first. Otherwise plan 21 lists it, as its out of scope says.
- [tasks] 27.3 waits for 27.2, because both add a line to `rules/cross-doors.md`. Each Task updates the old tests that pin its own files, so every PR passes.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 27.1 | One set of source rules | `plan/plan-27/task-1.md` | `skills/cross-research/source-rules.md`<br>`skills/cross-research/playbooks/scope-narrow.md`<br>`skills/cross-research/playbooks/scope-broad.md`<br>`skills/cross-research/playbooks/conjure-answer.md`<br>`skills/cross-research/playbooks/conjure-principles.md`<br>`skills/cross-research/playbooks/conjure-explanation.md`<br>`skills/cross-research/playbooks/conjure-examples.md`<br>`skills/cross-research/playbooks/templates/`<br>`docs/adr/0009-research-rules-live-in-the-scope-playbooks-and-a-link-checker-verifies-citations.md`<br>`docs/adr/0020-output-templates-are-separate-files-the-brief-lists.md`<br>`test/plan_5/`<br>`test/helpers/research_report.py`<br>`.claude/skills/verify-cross-skills/features/research-reports.md` |  | no |
| 27.2 | find-best-practice | `plan/plan-27/task-2.md` | `skills/find-best-practice/`<br>`rules/cross-doors.md` (only if it exists) | 27.1 | no |
| 27.3 | research-options | `plan/plan-27/task-3.md` | `skills/research-options/`<br>`rules/cross-doors.md` (only if it exists) | 27.2 | no |
| 27.4 | /cross-research uses them | `plan/plan-27/task-4.md` | `skills/cross-research/SKILL.md`<br>`agents/cross-research-chef/AGENT.md`<br>`skills/cross-research/playbooks/conjure-best-practices.md`<br>`skills/cross-research/playbooks/conjure-standards.md`<br>`skills/cross-research/playbooks/conjure-options.md`<br>`test/plan_1/`<br>`test/plan_5/`<br>`test/helpers/research_report.py` | 27.3 | no |
| 27.5 | Guides and words | `plan/plan-27/task-5.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/architecture.md`<br>`GLOSSARY.md`<br>`docs/adr/0016-a-camp-challenger-on-a-different-model-looks-for-missed-schools-of-thought.md`<br>`docs/adr/0037-best-and-standard-practice-are-one-kind-of-research.md`<br>`test/plan_1/test_task_3_docs.py` | 27.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
