# Plan: Plans that wait for each other

**id:** 31  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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

## Depends-on Plans
- plan 28 (/cross-plan): this plan reads the list of what a plan changes from before, which plan 28 adds to every plan.
- plan 26 (Interviews): this plan's check of other unfinished plans sits next to the read of their `New Words And Decisions`, which plan 26 adds.

## Goal
Make plans know about each other. `/cross-plan` writes a `Depends-on Plans` list, with a reason for each, at the top of every plan, catches two plans that would wait for each other, and settles a contradiction with another unfinished plan while the second plan is written. `/cross-execute` checks before it builds anything: a plan run before the plans it needs are in main offers to build the needed one first or wait (there is no "start anyway"); a plan that edits a file a plan being built also edits cannot start; a paused plan gives up its turn; an older plan without the list gets one the first time it is run; a dropped plan leads to questions about every plan that needed it; and after "not now" the user is reminded the next time they use `/cross-execute`. One small read-only command, `tools/plan-waits`, works all of this out, so both skills ask the same questions from the same facts.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** from the goal "Cross-plan v2": "a plan cannot run before the plans it depends on", and "a plan that is refused must leave no mess behind". A plan built on one the user has not approved may have to be redone, and two plans editing the same file at once always leave edits to fit together ([How does a plan wait for another plan?](https://github.com/rosscarmen71/cross-stack/issues/46), ADR 0032).
- **Why this result:** no "start anyway", because the user prefers to wait, and a wrong list is corrected instead ([What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48)). A paused plan gives up its turn, so one forgotten plan cannot hold up every plan that edits the same file. Contradictions are settled while the second plan is written, because that is when both are still cheap to change ([How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41)).
- **Why this approach:** the facts (which plans are done in main, which are being built, which files overlap, which lists loop) are worked out by one tested command instead of by each skill's agent reading files by hand, so the answer is the same every time and can be checked. The questions and what each answer does are written once, in one rules file both skills point to. Existing skill text changes as little as possible. (Agent's recommendation, accepted with the user's blanket yes.)

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Noticing a merge, asking right after it whether to start a waiting plan, and starting a waiting plan by itself in a `Hands-off` run. That is [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87). This plan only gives the reminder the next time `/cross-execute` is used.
- What happens to a dropped plan's Checks, and keeping or taking out the part of a dropped plan already in the project. That is [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81).
- Closing a plan's last PR without merging. [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) decides that; when it drops the plan, the questions in this plan are asked.
- New words and big decisions waiting in other unfinished plans. Plan 26 already reads and compares them.
- Waiting for only the one Task of a needed plan, and a setting for starting early. 🟡 The user may want either later.
- `/cross-map`, `agents/`, the Plan View, `/cross-verification` and every principle file.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Live runs happen only in a throwaway project in a temporary folder. No plan file in this project changes, except plan 31's own.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Every plan carries a `Depends-on Plans` list that its approval approves. `/cross-plan` works the list out, refuses a loop and settles contradictions with other unfinished plans before the plan is approved. `/cross-execute` runs `tools/plan-waits` before anything else, and follows demo 01's tree exactly: it never builds a plan before the plans it needs are in main, never runs two plans that edit the same file at once, and always asks about a plan that needed a dropped one. A plan that has to wait is `queued`, and the user is reminded of it once its wait is over.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-31/demos/01-running-a-plan.html` (+ `.spec.md`). Every situation when the user runs a plan with `/cross-execute`, from a dropped needed plan to a free start, with one behavior per path. Made with the decision-tree playbook.
- `plan/plan-31/demos/02-writing-a-plan.html` (+ `.spec.md`). What `/cross-plan` does with other unfinished plans while it writes one: contradictions, needed plans, loops. Made with the decision-tree playbook.
- `plan/plan-31/demos/03-tricky-cases.spec.md`. The facts `tools/plan-waits` works out, its rules and 14 tricky cases. Made with the spec playbook, because the command has nothing to see beyond its printed lines.
- **Done when:**
  1. `/cross-execute` behaves as every path of demo 01, and `/cross-plan` as every path of demo 02.
  2. `tools/plan-waits` gives the answer in every row of demo 03's Examples, and never writes a file.
  3. `skills/cross-plan/templates/plan.md` has a `## Depends-on Plans` section above `## Goal` and the status `queued`.
  4. No skill offers to start a plan anyway. The words "start anyway" appear in no skill, except in "There is no start anyway".
  5. `docs/workflow.md` tells the user what happens when a plan needs another, shares a file, or needed a dropped plan.
- **Live proof:** 8 runs in a throwaway project with four tiny plans, a local git repo and a bare repo as its `origin`: `/cross-execute` for a plan that needs an unfinished one in a chain, one that shares a file with a plan `in progress`, one that shares a file with a `paused` plan, an older plan with no list, a plan whose needed plan was set to `discarded` by hand, and the start of `/cross-execute` after "not now" once the wait is over; `/cross-plan` writing a plan that contradicts an unfinished one, and one that would make a loop. Each run stops at the check, before anything is built. A fresh agent reads the 8 transcripts against the paths of demos 01 and 02, and the user reads them too.
- **Must-have 1:** a plan is never built while a plan it needs is not `done` in main. **Verify by:** in the live run and in the checker's tests, the plan is reported as waiting, and no Plan Branch is made.
- **Must-have 2:** two plans whose file scopes overlap are never `in progress` at once. **Verify by:** the checker's tests for every overlap kind in demo 03, and the live run with a plan `in progress`.
- **Must-have 3:** `tools/plan-waits` changes nothing but `origin`'s remote-tracking refs, through its fetch. **Verify by:** a test hashes every file of a fixture project and lists its other git refs before and after each command, and finds no change.
- **Must-have 4:** lines that no rule in `How` touches stay word for word. **Verify by:** every line of `skills/cross-plan/SKILL.md`, `skills/cross-execute/SKILL.md`, `skills/cross-plan/templates/plan.md` and `docs/workflow.md` before the build is still there after it, in the same order.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **No list.** `skills/cross-plan/templates/plan.md` has no place for the plans a plan needs, and no `queued` status. Its Road Map only has `depends-on` between Tasks of one plan.
- **`/cross-plan` reads no other plan.** Step 0.1 scans the plan folder only for a free id. Step 2 compares the project with the demos, never with other unfinished plans. Nothing looks for loops. After plan 26, `domain-modeling` reads other plans' `New Words And Decisions`, and nothing else in them.
- **`/cross-execute` checks no other plan.** Step 1 confirms the plan id and checks `git status`, and step 3.1 only orders Tasks inside one plan. Nothing stops a plan whose needed plan is unfinished, or two plans with overlapping file scopes running at once (each runs in its own worktree, `.cross-worktrees/cross-plan-<id>`, on `cross/plan-<id>`). Non-negotiable 8 lets a run change only statuses, `road map evolution` and `Current Delta`, so it cannot add a list to an older plan.
- **Dropped plans.** Nothing asks about the plans that needed a plan when it is set to `discarded`, by a skill or by hand.
- **A file found during a build.** Step 3.2 makes a file outside an entry's file scope `needs-human`, and does not say when another running plan holds that file.
- **Guides.** `docs/workflow.md`'s table "Coming back to a plan" has no row for a plan that has to wait.
- **Words already right.** ADR 0032 and the `GLOSSARY.md` terms `Depends-on Plans` and `Queued` already describe this result and need no change.
- **Built before this plan:** plans 26 and 28 change `skills/cross-plan/SKILL.md` and its template. This plan works from the text as they leave it.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **One command works out the facts.** `tools/plan-waits`, Python 3 standard library only, like `tools/show-plan`, run from inside a project. It reads, and never writes:
  - every `plan/plan-<id>.md`: its status, its `Depends-on Plans` list and its Road Map file scopes, plus `plan/plan-<id>/file-scopes/*.txt` for files a running plan has added;
  - the latest main: it fetches `origin` quietly and reads each plan file from its default branch. With no remote, or when the fetch fails, it reads the local default branch and says so in one line;
  - open PRs, with `gh pr list --head cross/plan-<id> --state open`. When `gh` is missing or not logged in, it says it could not check, and treats nothing as being built because of a PR.
- **Its words.** A plan is **done in main** when its file on the latest main says `done`. A plan is **being built** when its status is `in progress`, or its Plan Branch has an open PR. Two file scopes **overlap** when they name the same path, one is a folder holding the other, or two patterns could match one path (compared by their fixed start before the first `*`, `?` or `[`). When unsure, they overlap.
- **Its commands.** `plan-waits check <id> [--tasks <task ids>]` reports, for that plan or those Tasks: a missing list, each needed plan not done in main (with the front of the chain), each needed plan that is `discarded` with no answer, loops, plans being built that share files (with the files), and `paused` plans that share files. `plan-waits reminders` reports every `queued` plan whose wait is over, and every unanswered question about a dropped plan. Each has `--json`. Exit code 0 means nothing stands in the way (a paused plan that shares files does not), 1 means something does, 2 means it could not read the project.
- **The list.** `## Depends-on Plans` sits right under the status line, one line per plan: `- plan <id> (<title>): <why it is needed>`, or `- none`. It holds plans whose output this plan uses, and plans the user names. Plans that only edit the same files never go on it. The template's status list gains `queued`: the user asked to run it, and it has to wait.
- **The rules, written once,** in `skills/cross-plan/plans-that-wait.md`. Both skills point to it at the steps below, and copy none of it:
  - **Run too early.** Name each needed plan and why. Offer: build the needed one first (recommended; in a chain, the front plan), or not now. If the user says the list is wrong, correct the list with them and check again. There is no start anyway.
  - **Queued.** Set the status to `queued`, and add a dated line to `road map evolution` naming what it waits for.
  - **A plan being built shares a file.** Say which plan and which files. It cannot start, and it is `queued`. There is no start anyway.
  - **A paused plan shares a file.** Say so. The new plan starts. Add a dated line to the paused plan's `road map evolution`: it gave up its turn to plan `<id>`. When it is resumed, it is checked like any start, so it waits while that plan is being built. Once it may resume, its Plan Branch takes in the latest main and its Checks run again before anything is built.
  - **A needed plan was dropped.** For each unfinished plan that needs it, ask: change this plan to work without it (recommended), move the missing part into this plan, or drop this plan too. The first two set the plan to `draft`, to be changed with `/cross-plan`. Dropping it too asks the same about the plans that need it. The answer strikes the line through, as `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` The plan cannot be built until it is answered.
  - **Reminder.** One line for each queued plan whose wait is over: "Plan `<id>` can start now: `<why>`. Start it?" "Not now" keeps it queued, and it is reminded again next time.
- **`/cross-plan`, lines added only:**
  - Step 0 gains a step after the Plan View opens: run `plan-waits reminders`, and ask the questions for every plan that needed a dropped plan, as the rules file says.
  - Step 2 gains two steps. Read every other plan that is not `done` or `discarded`: its goal, final verification, `How`, the list of what it changes from before, and its Road Map. When the two cannot both be true, ask the user which wins, with a recommendation. The loser is corrected before this plan is approved, with a dated line in its `road map evolution`. A plan being built is never changed: if it loses, this plan waits for it and changes that part back. Plans that touch the same thing but fit together raise no question. Then work out the `Depends-on Plans` list with a reason for each, and run `plan-waits check <id>`. A loop is shown to the user, who picks which plan gives way.
  - Step 6.5: when the user drops the plan instead of approving it, it is set to `discarded`, and the questions are asked about every plan that needed it.
- **`/cross-execute`, lines added only:**
  - Step 1 gains, first, `plan-waits reminders`, and, after the plan id is confirmed, `plan-waits check <id>` (with `--tasks` when Tasks were picked, including the ones added because they depend on them). A plan with no list gets one: the main agent works it out as `/cross-plan` would and the user confirms it. Then follow the rules file. Hand over to the Execution Agent only on exit code 0, or once the user chose to build a needed plan first, which then runs instead.
  - Non-negotiable 8 also allows: writing a confirmed `Depends-on Plans` list, setting `queued`, and the dated line in another plan's `road map evolution` when it gives up its turn.
  - Step 3.2: when a file outside an entry's file scope is in the file scope of another plan being built, its `needs-human` record says so, and that entry can go on only once that plan is done. The rest keeps building.
  - When the user drops a plan during a run, the questions are asked about every plan that needed it.
- `docs/workflow.md` gains three rows in "Coming back to a plan": a plan needs one that isn't in main, a plan shares a file with one being built or paused, and a plan needed one that was dropped.
- Tests go in `test/plan_31/`: the checker against fixture projects, one test per row of demo 03's Examples and per path of demos 01 and 02 it decides; and text tests for the skills, the template and the guide.
- Lines that no rule above touches stay word for word.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Plans that wait for each other: https://github.com/rosscarmen71/cross-stack/issues/80
- [map] How does a plan wait for another plan?: https://github.com/rosscarmen71/cross-stack/issues/46
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [decisions] The user said: "run this plan and asume that i asy yes to every single one of your recmendetions". Every choice in this plan that the map had not settled is the agent's recommendation, taken as approved, and so is the plan itself.
- [scope] 🟡 A plan waits for the whole plan it needs, not only the piece it needs. The user agreed, but "maybe I will want to change this later".
- [scope] 🟡 No setting for starting early. The user may change this later and add settings.
- [order] Built once plans 26 and 28 are in main. Their file paths are checked against main first.
- [id] The chat writing [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81) also started as plan 31 and moved to plan 32. Its move took this plan's first file with it, and this file was written again.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 31.1 | The checker and the rules | `plan/plan-31/task-1.md` | `tools/plan-waits`<br>`skills/cross-plan/plans-that-wait.md`<br>`skills/cross-plan/templates/plan.md`<br>`test/plan_31/__init__.py`<br>`test/plan_31/test_task_1_checker.py`<br>`test/fixtures/plan-31/` |  | no |
| 31.2 | /cross-plan reads the other plans | `plan/plan-31/task-2.md` | `skills/cross-plan/SKILL.md`<br>`test/plan_31/test_task_2_cross_plan.py` | 31.1 | yes |
| 31.3 | /cross-execute checks before it builds | `plan/plan-31/task-3.md` | `skills/cross-execute/SKILL.md`<br>`docs/workflow.md`<br>`test/plan_31/test_task_3_cross_execute.py` | 31.1 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution

- 2026-12-09: Task 31.1 built. `plan-waits reminders` exits 1 when it has a line to tell and 0 when it has none; the plan gives exit codes only for `check`. `gh` is asked `gh pr list --head cross/plan-<id> --state open --json number`, only for plans that share files. Outside a git repo the plan folder's statuses are read, with one line saying so. Fixture projects are `test/fixtures/plan-31/cases/<case>/`, each holding `plan/`, `main/plan/` for the files on origin's main, and `open-prs.txt` for the fake `gh`; the pre-build text is in `test/fixtures/plan-31/baseline/`.
- 2026-12-09: Task 31.2 built. The step 0 line is a bullet under step 0.7, so that step 0.8 keeps its number and text. A three-plan loop fixture (`19-long-loop`) was added to 31.1's fixture folder for demo 02's "through any number of plans".
- 2026-12-09: Task 31.3 built. The reminders are step 1.0, and the check is a bullet under step 1.2, so that every old line keeps its number and text. The non-negotiable 8 line is a continuation under item 8. The `needs-human` line follows the record's format block.
- 2026-12-09: Older Checks given narrow allowances for plan 31's added lines, each marked "Altered for plan 31": plan 28's step 2 item count and its must-have 1, and plan 26's cross-execute stopgap Check.
- 2026-12-09: Live proof. The 8 runs used `claude -p` with the real login and `--no-session-persistence`, because a separate test home could not log in. Each turn got the chat so far in its prompt. The Agent and Skill tools were off, so no Execution Agent could start. The two /cross-plan runs resumed at step 2, with steps 0 and 1 already done. A judge on sonnet failed run 1 on one sentence: "not now" claimed to queue the plans in the chain. The rules file now says that only the plan asked for is queued, and the rerun passed. See `plan/plan-31/evidence/verdict.md`.
