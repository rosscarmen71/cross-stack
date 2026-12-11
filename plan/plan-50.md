# Plan: The cross-survey skill

**id:** 50  ·  **Date:** 2026-12-11  ·  **Status:** done

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `queued`: the user asked to run it, and it has to wait for a plan it needs or for a plan being built that edits the same file.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Depends-on Plans
- none

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
The cross-survey skill itself: its `SKILL.md`; its five playbooks `generate`, `change`, `add-question`, `combine` and `save`; the way a map ticket calls for a survey; and its line in `rules/cross-doors.md` saying it is never offered and only the user or a map ticket opens it.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." It opens only when the user asks for it or a map ticket calls for it.
- **Why this result:** Surveys are "purely a tool for the user, just an easy way for them to create something to send off to other people", so no ticket ever waits on one. No verification: "I will just be using the skill and I'll basically just report back to you if I ever find any problems with it".
- **Why this approach:** the user gave no reason beyond the choices themselves (one file per survey, opened with the edit tool, so their own edits and Claude's land in the same file).

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The three tools that run without Claude (make a new blank survey, open a saved survey to edit, open a saved survey as the email reads). Each has its own plan on [Map: cross-survey skill](https://github.com/rosscarmen71/cross-stack/issues/156).
- 🟡 (agreed, but unsure) Replies. The skill stops once the survey is sent, and the user reads the replies themselves.
- Claude sending the email. The user copies the email text and sends it themselves.
- Any other skill offering or creating a survey on its own.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`skills/cross-survey/` holds a written `SKILL.md` and five playbooks (`generate`, `change`, `add-question`, `combine`, `save`) that do exactly what the demos show: a survey is written only with checked facts, fitted to its readers, and opened in the editor; every change says what changed; a saved survey is never overwritten without a yes; private details need a yes each. `/cross-map` knows a `Survey:` ticket type that only the user adds and that nothing ever waits for. `rules/cross-doors.md` lists `/cross-survey` as a door that is never offered and that only the user or a `Survey:` ticket opens.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-50/demos/01-a-day-with-cross-survey.slides.html` (slides, with `01-a-day-with-cross-survey.spec.md`): one slide per job, as a chat with the login example: Generate, facts, fair questions and readers, private details, Change, Add a question, Combine, Save, the `Survey:` ticket, the `cross-doors.md` line, and what done looks like.
- `plan/plan-50/demos/02-how-it-decides.html` (decision tree, with `02-how-it-decides.spec.md`): the 11 paths from what the user asked for to what they get, including research yes/no, `[needs a source]`, and overwrite or new copy.
- `plan/plan-50/demos/03-private-details.html` (decision tree, with `03-private-details.spec.md`): every private detail is listed before writing and needs a yes, or is written as `[left out: private]`.
- Generate asks exactly three things first: who will answer, what the user will decide from the answers, how long it may take them. Then the draft opens in the editor.
- A survey is as long as the topic needs. Its opening always says how long it takes. Claude never warns about length.
- Never a made-up fact or source: every source was opened. A fact not checked gets a `/cross-research` offer, and without a yes, `[needs a source]`.
- A topic that is really a fact still gets a survey, and its Background says the fact is not known.
- Never a leading question. Two questions in one is allowed.
- Experts and users get the same steps and parts, with words fitted to the readers.
- Change and Add a question end with the survey in the editor and a list of every change. Add a question writes one question in full (elaboration, background, options, "Why?", follow-ups, sources).
- Combine: Claude ticks parts with reasons, the user changes the ticks or names parts, Claude offers merges and asks which to keep where two ask the same thing, adapts the picked questions to the new readers without being asked and lists every change, then the user edits as with Change.
- Save keeps the survey as sent, with the date sent, never who it went to.
- A saved survey is overwritten only on the user's yes to "Overwrite it, or save the change as a new copy?", asked every time.
- Private details: one list before anything is written, yes or no for each, `[left out: private]` without a yes.
- `/cross-map` has a `Survey:` ticket type. Only the user adds one. No agent ever makes a ticket wait for it or depend on it. When it names a decision, that decision's options are the options to tick and its background is the Background. It closes once its survey is saved.
- `rules/cross-doors.md` lists `/cross-survey` in the doors table, with a rule that it is never offered, only the user or a `Survey:` ticket opens it, and no other skill creates a survey.
- **Non-negotiable:** never a made-up fact or source. Every source in a survey was opened, and anything unchecked is `[needs a source]`. **Verify by:** the user's own use.
- **Non-negotiable:** a saved survey is never overwritten without the user's yes to "Overwrite it, or save the change as a new copy?". **Verify by:** the user's own use.
- **Non-negotiable:** no private detail goes into a survey without the user's yes for that detail. **Verify by:** the user's own use.
- **Non-negotiable:** only the user, or a `Survey:` ticket the user added, opens `/cross-survey`. Nothing offers it, no other skill makes a survey, and nothing waits for a `Survey:` ticket. **Verify by:** the user's own use.
- **Non-negotiable:** Claude never sends the email. **Verify by:** the user's own use.
- No Checks or skill runs: the user's call. The user uses the skill and reports problems.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
none

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- `skills/cross-survey/SKILL.md` is empty (0 bytes): no frontmatter, no lock, no steps. Because of it, `test/test_doors.py` fails today: `skills/cross-survey` is neither a door nor a part in `rules/cross-doors.md`.
- `skills/cross-survey/playbooks/generate.md`, `change.md`, `add-question.md`, `combine.md` and `save.md` are all empty.
- `skills/cross-survey/templates/survey.html` (the editor) exists and stays as it is. The skill fills its `SURVEY CONTENT` block.
- `rules/cross-doors.md` has no `/cross-survey` row in "The doors" and no rule that it is never offered.
- `skills/cross-map/` knows 5 ticket types (grill, prototype, research, plan, errand): `SKILL.md` "Ticket Types", its naming rule (`Grill: `, `Prototype: `…), `trackers/github.md` (labels table and "create each of the six labels"), `trackers/local.md` (`**Type:**` line). There is no survey type and no `playbooks/survey.md`.
- `README.md` (doors table and folder tree), `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/architecture.md` list every door, and none lists `/cross-survey`.
- `GLOSSARY.md` "Ticket" lists the five types, without survey.
- Install needs no change: the README's loop links every `skills/*/` folder that has a `SKILL.md`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Docs list the new door:** today `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/architecture.md` list every door but not `/cross-survey`. After: each lists it, saying it is never offered.
- ⚠ **Glossary "Ticket":** today it is "a grill, prototype, research, plan or `Errand` ticket". After: survey is one of the types too.
- ⚠ **The doors test passes again:** today `test/test_doors.py` fails, because the empty `skills/cross-survey` folder is in no list. After: it is a locked door and the test passes. No test is changed.
- **`/cross-survey` works:** today typing it opens an empty skill. After: it generates, changes, adds a question to, combines and saves surveys as the demos show.
- **Maps have a Survey ticket:** today a map has 5 ticket types. After: 6. A `Survey:` ticket is added only by the user, and nothing waits for one.
- **The doors list:** today `rules/cross-doors.md` has no `/cross-survey`. After: it is listed as a door that is never offered.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- `skills/cross-survey/templates/survey.html` is the edit mode, and the template stays unchanged. (from initial request)
- Claude always opens a survey for the user with the edit tool (the plan for "Tool to open a saved survey for editing"), and reads the survey's file before any change, so it sees the user's own edits. If plan 49 decides that edits are not saved into the file as the user types, this item is asked again.
- One file per survey from the start. Generate makes it with plan 49's blank-survey tool and fills it in. Save marks that same file as sent, with the date. From then on, any change asks "Overwrite it, or save the change as a new copy?".
- The rules every job shares (checked facts only, private details, overwrite or new copy, fair questions, words for the readers, saying how long it takes) are written once in `SKILL.md`, and each playbook points to them. (decided by Claude)
- `SKILL.md` matches the request to one of the five playbooks, and asks when it cannot tell which. (decided by Claude)
- The `/cross-research` offer follows `rules/cross-doors.md` "Offers": one message, ending with (yes/no). (decided by Claude)
- A survey from a stuck decision in a plan: the user names the plan, and Claude reads that decision's options from it. (decided by Claude)
- `/cross-map` gets a sixth ticket type, `Survey: ` with label `cross-map:survey`, and `playbooks/survey.md`, which opens `/cross-survey`'s `SKILL.md` and closes the ticket once the survey is saved. Charting never makes a Survey ticket: only the user asks for one. No step ever adds a "waits for" to or from one.
- `/cross-map` with no ticket named skips Survey tickets, and works one only when the user names it.
- A map finishes even with Survey tickets open. Its summary lists them as still open, for the user to use any time.
- `rules/cross-doors.md` gets a `/cross-survey` row in "The doors", and a rule under "Offers" that it is never offered: only the user or a `Survey:` ticket opens it, and no other skill creates a survey.
- **Non-negotiable:** `skills/cross-survey/templates/survey.html` stays byte-for-byte unchanged, and grill, prototype, research, plan and errand tickets work as they do today. **Verify by:** the user's own use.
- `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `docs/architecture.md` list `/cross-survey` as a door that is never offered. The glossary's "Ticket" adds survey (see New Words And Decisions).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Map: cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/156
- [map] Plan: The cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/160
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157
- [map] Plan: Tool to open a saved survey for editing: https://github.com/rosscarmen71/cross-stack/issues/158
- [what] Anyone can answer a survey: experts, or people who use the user's work. The skill works the same for both.
- [what] The question a survey asks comes from a topic the user names in chat, or from a stuck decision in a map or plan.
- [combine] Combine builds one survey from parts of two or more surveys that already exist, as written to send out, never from filled-in replies.
- [save] Save keeps the survey that was sent out, not the answers that come back.
- [how] `skills/cross-survey/templates/survey.html` is the edit mode.
- [words] "Survey" means the thing sent out, never the replies.
- [verification] No verification for this plan: "I will just be using the skill and I'll basically just report back to you if I ever find any problems with it and we can fix it so no verification".
- [map] Surveys are "purely a tool for the user". No agent ever makes a ticket wait for a Survey ticket; only the user may, by hand on GitHub.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 50.1 | The cross-survey skill | Type `/cross-survey` and generate, change, add a question to, combine and save a survey | `plan/plan-50/task-1.md` | `skills/cross-survey/SKILL.md`<br>`skills/cross-survey/playbooks/generate.md`<br>`skills/cross-survey/playbooks/change.md`<br>`skills/cross-survey/playbooks/add-question.md`<br>`skills/cross-survey/playbooks/combine.md`<br>`skills/cross-survey/playbooks/save.md` | | no |
| 50.2 | /cross-survey listed as a door | See it in `rules/cross-doors.md` as never offered, and in the four docs pages; the doors test passes | `plan/plan-50/task-2.md` | `rules/cross-doors.md`<br>`README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/architecture.md` | 50.1 | yes |
| 50.3 | Survey tickets on maps | Ask cross-map for a `Survey:` ticket that nothing waits for, skipped unless named | `plan/plan-50/task-3.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/survey.md`<br>`skills/cross-map/trackers/github.md`<br>`skills/cross-map/trackers/local.md`<br>`GLOSSARY.md` | 50.1 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-11 · Plan Branch `cross/plan-50` made from origin/main at 1c2934f. No verification in this run, at the user's request: no Checks, no judges, no `checks` or `verification` entries.
- 2026-12-11 · Queue: E1 copies the editor template onto the Plan Branch, E2 writes the glossary change before Task 50.3, which also lists `GLOSSARY.md`, so they don't clash.
- 2026-12-11 · E1 done: `skills/cross-survey/templates/survey.html` copied byte-for-byte (cmp passed) at e6cadb2.
- 2026-12-11 · E2 done: glossary "Ticket" now lists survey, word for word from the plan, at f71b330. No decision records.
- 2026-12-11 · T1 done: Task 50.1's SKILL.md and five playbooks, PR #162 merged into the Plan Branch at c0927fa (Hands-off, unverified). Surveys work today without plan 49 and the edit tool (files in `survey/<name>.html`, edits read from the editor's "Save draft to file" download); SKILL.md names those tools as the way once they exist. The change example deletes Q5, not "Remember me", which clashed with slides 7 and 8.
- 2026-12-11 · T2 done: `/cross-survey` listed as a never-offered door in `rules/cross-doors.md` (main's copy; the user's uncommitted light-offer line not taken in) and the four docs pages, PR #163 merged at 57d2b2e (Hands-off, unverified).
- 2026-12-11 · T3: added `agents/hooks/guard-cross-map.py` and `test/hooks/test_guard_cross_map.py` to its file list. The `/cross-map` hook only allows maps/, plan/, research/, prototypes/, the glossary and docs/adr/, so a `Survey:` ticket's chat could never write its survey to `survey/<name>.html`; the fix lets that one folder through.
- 2026-12-11 · the Execution Agent handed over after T2
- 2026-12-11 · T3 needs-human (Q1): branch `cross/plan-50-task-3` at 18aeee3 holds all of Task 50.3's skill text (cross-map SKILL.md, playbooks/survey.md, trackers/github.md, trackers/local.md) with the Plan Branch 57d2b2e taken in; no PR yet. The change to `agents/hooks/guard-cross-map.py` letting `survey/` through was refused by Claude Code's auto-mode safety check as loosening a safety hook, so nothing was written there. E3 waits for T3.
- 2026-12-11 · Q1 answered "Allow survey/ (Recommended)". The approved hook change was made in the main chat on `cross/plan-50-task-3` at 6fbca2a (ALLOWED_PATHS and NOT_CODE take `survey/`; the test's allowed list gains `survey/login.html`, its refused list `src/survey/s.html` and `surveys/s.html`), not run. A fresh T3 builder finishes step 5.3 from there.
- 2026-12-11 · T3 done: Task 50.3's Survey ticket type in `/cross-map` (SKILL.md, playbooks/survey.md, both trackers) and the hook change, PR #164 merged into the Plan Branch at 4875679 (Hands-off, unverified). The PR Review sent it back once; 4875679 fixed two wording mistakes in playbooks/survey.md ("When To Use" covers "Make One"; a saved survey adds nothing to Decisions so far). Reviewer notes left for the user: SKILL.md step 3.7's rows and step 3.9's "close any ticket the answer made pointless" don't name Survey tickets, line 59 reads clipped, step 3.4 says "survey" in lowercase.
- 2026-12-11 · Closing: E1, E2, T1, T2, T3 done; E3 ships the Plan PR, never merged by the run. Nothing was verified, at the user's request, and plan and Task statuses stay `in progress` in the Plan PR. The decision log's sonnet review raised 8 flags (one, that NOT_CODE lacks survey/, was wrong: guard-cross-map.py:68 names it).
- 2026-12-11 · E3 done: Plan PR #165 opened from `cross/plan-50` (tip 248e445, records commit) into main, not merged. Statuses stay `in progress`.


## New Words And Decisions

### Glossary: Ticket (changed)

**Ticket**:
One question on a `Map`, sized to be settled in one chat. It is a grill, prototype, research, plan, survey or `Errand` ticket. Nothing ever waits for a survey ticket.
_Avoid_: task (that is a `Task` of a plan), issue, story

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
