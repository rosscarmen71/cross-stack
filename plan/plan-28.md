
# Plan: The research report page

**id:** 28  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
Make `/cross-plan` show only good, clearly different choices (the demo menu included: 1 to 4 good ideas, and "nothing new to show" instead of filler), give every gap a decision before the plan is finished, list what the plan changes from before with surprises first, cut the work into narrow Tasks that each end with something the user can use or see, offer `/cross-design` as soon as a big design choice shows up and start from its sketch, run `how` before planning changes to code it has not studied, mark Tasks where attackers could help, check facts with throwaway code, and have the agent the user talked to write every Task itself.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** there are endless possible options, and only the best and most relevant should reach the user. The user should not have to keep asking for questions to be broken down. PRs were too big to review, because of how plans were cut. A plan that is refused must leave no mess behind.
- **Why this result:** the menu shows only good ideas, because a third idea that shows nothing new is filler, and only the user's "enough" still ends the demos. `/cross-design` is offered as soon as a big design choice shows up, not at one fixed moment, because it can turn up while a Task is written. Three short practice runs prove it, each hitting a different case, as earlier plans were proven.
- **Why this approach:** each rule is written once and pointed to, and existing skill text changes as little as possible. Four Tasks, each ending with something the user can try, built one after another because they all change `/cross-plan`'s one file.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Plans that wait for each other, reading other unfinished plans, and dropped or paused plans. That is [Plan: Plans that wait for each other](https://github.com/rosscarmen71/cross-stack/issues/80).
- Keeping, reusing, changing and deleting Checks in one set. That is [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81). This plan only writes the list a plan makes.
- The PRs a build makes. That is [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86).
- How questions are worded and drawn, and how research finds the best guide: the two related maps, which come after these plans.
- Every file outside `skills/cross-plan/`, the tests named in this plan and the guides named in this plan. The principle files, `/cross-design`, `/cross-execute` and `/cross-verification` don't change.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- None beyond the defaults: this plan deletes nothing, and the practice runs work only in a test home folder and a throwaway copy of this project.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-plan` behaves as demo 01's "After" chats and lands every case in demo 03 on the side shown. Its demo menu and new demo ideas hold only good, clearly different ideas, 1 to 4, and only the user's "enough" ends the demos. It runs `how` before planning a change to code it has not studied, writes What Changes From Before with surprises first, offers `/cross-design` as soon as a big design choice shows up and starts from its sketch, checks facts with throwaway code outside the project, cannot leave a gap without a decision, and shows the user a Task list of what they can do after each Task, with Worth attacking hints. The agent the user talked to writes every Sub-plan itself.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-28/demos/01-today-and-after.html` (+ `.spec.md`). 9 pretend chats with the calendar-colors example, today next to after: the menu, new ideas, a big and a small design choice, `how`, throwaway code, gaps, What Changes From Before and the Task list. Made with the interactive-prototype playbook.
- `plan/plan-28/demos/02-every-file-it-changes.slides.html` (+ `.spec.md`). Every file and step that changes, today next to after, and what does not change. Made with the slides playbook.
- `plan/plan-28/demos/03-tricky-cases.html` (+ `.spec.md`). 8 pairs of close calls on the side the user agreed, and the 11 ways the plan can fail. Made with the interactive-prototype playbook.
- **Done when:**
  1. `/cross-plan` behaves as demo 01's "After" chats, every case in demo 03 lands on its side, and none of demo 03's 11 failures happens.
  2. The demo menu and new demo ideas hold 1 to 4 good, clearly different ideas, never filler, and the demos end only on the user's "enough".
  3. Every changed step names the rule it follows, as plan 24 asks.
  4. Every old test this plan changes is listed in its own What Changes From Before, and every test passes.
- **Must-have 1:** lines that no rule in `How` touches stay word for word. **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 2:** practice runs never touch the user's real setup or this project. **Verify by:** after each run, `~/.claude` and this project are unchanged.
- **Must-have 3:** throwaway code never lands in the project. **Verify by:** in practice run 3, every file the checking code writes is outside the project copy, and is gone by the end.
- **Must-have 4:** nothing outside `skills/cross-plan/`, the tests named in this plan and the guides named in this plan changes. **Verify by:** the list of changed files.
- **Live proof:** three practice runs of `/cross-plan`, each with a scripted user, up to the approved Task list (step 4.3): (1) a tiny request with one good demo idea; (2) a request with a big design choice, where the scripted user says yes to `/cross-design`; (3) a change to code the agent has not studied that also changes older behavior. Two judges on different models score each transcript against demo 01's "After" chats and demo 03's failures, and the user reads them too.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Demo menu:** `skills/cross-plan/SKILL.md` step 1.2 step 0 asks for "at least 3 demo ideas", and step 1.3 step 5 for "at least 2 new demo ideas" after each approved demo. The `principle-exhaust-the-design-space` entry in `## Principles` repeats both. That clashes with `principle-ask-only-real-choices` (plan 26).
- **`how`:** step 2 reads the code itself, and nothing runs `how` first.
- **What Changes From Before:** no step writes it, and `templates/plan.md` has no section for it. Step 6.2 shows the plan with no list of changes from before.
- **`/cross-design`:** nothing in `/cross-plan` offers it, asks it, or starts from its sketch. Plan 25 leaves its offer and the hand-off of the sketch to this plan.
- **Gaps:** step 3.1 can end while an item of the current delta has no decision, and shows no table of gaps and decisions.
- **Throwaway code:** nothing says the agent may check a fact with code, or where that code lives.
- **Tasks:** step 4.1 has no rule that a Task must end with something the user can use or see, that the first Task is the smallest that works, that bigger tidying goes first, or for a Worth attacking hint. Step 4.3 shows file scopes. `templates/plan.md`'s road map and `templates/sub-plan.md` have no place for what the user can do after a Task.
- **Who writes the Tasks:** step 4.4 doesn't say that the agent writes every Sub-plan itself.
- **Old tests this plan changes:** `test/plan_2/test_task_4_cross_plan.py` (`test_step_1_2_shows_a_demo_menu` and `test_step_1_3_loops_until_an_explicit_enough` demand "at least 3" and "at least 2"; `test_guard_step_numbering_kept_and_lines_only_added` and `test_guard_section_4_gains_only_principles_lines` freeze the text), `test/plan_3/test_task_3_samples.py` ("Offer at least 2 new demo ideas"), `test/plan_1/test_plan_level.py` and `test/plan_2/test_plan_level.py` (guards on `/cross-plan`'s text).
- **Guides:** `docs/workflow.md` (the steps table says Tasks come "each with the files it may touch", and the approvals table says "The list of Tasks with their file scopes"), `docs/plan-files.md` (the plan sections table), `docs/principles.md` ("at least 3 ideas" in demonstrate-understanding and exhaust-the-design-space), and `docs/images/build.py`, which draws "Demo menu: at least 3 ideas" in `docs/images/principle-demonstrate-understanding.svg`.
- **Built before this plan:** plans 23, 24, 25 and 26 change some lines of `/cross-plan` and its plan template first. This plan works from the text as they leave it.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **The demo menu no longer always has 3 ideas, and no longer always offers 2 more.** Old tests demand "at least 3" and "at least 2" (`test/plan_2/test_task_4_cross_plan.py`, `test/plan_3/test_task_3_samples.py`). After: only good ideas, 1 to 4, and "nothing new to show" when there are none. You didn't ask to change the tests directly: it follows from "no filler".
- ⚠ **The Task list you approve no longer shows file scopes.** `test/plan_2/test_task_4_cross_plan.py` freezes section 4's text. After: what you can do after each Task, and what it waits for.
- **Older guards that freeze `/cross-plan`'s text** (`test/plan_1/test_plan_level.py`, `test/plan_2/test_plan_level.py`, and the line-order guard in `test/plan_2/test_task_4_cross_plan.py`) allow this plan's lines. Plan 26's guards (`test/plan_26/__init__.py`, `test/plan_26/test_plan_level.py`, `test/plan_26/test_task_1_rules.py`, `test/plan_26/test_task_2_words.py`, `test/plan_26/test_task_3_removal.py`) check `/cross-plan` and its plan template as plan 26 left them, and `test/plan_28` checks this plan's lines on top.

## How 
- Each change edits only the lines `02-every-file-it-changes` names, working from the text plans 23–26 leave. Every other line stays word for word.
- **Demo menu (1.2 step 0, 1.3 step 5):** worded as slide 2 of demo 02, naming `principle-ask-only-real-choices`. The `principle-exhaust-the-design-space` entry in `## Principles` is worded as slide 8. 1.3 step 6 ("only 'enough' ends the loop") stays.
- **Step 2** gains step 0 (`how` for unstudied code the change touches) and adds What Changes From Before to step 3, as slide 3. It names `principle-shaping-or-settled-work`.
- **New step 3.0, Design first?**, worded as slide 4: the one-line `/cross-design` offer for a big design choice, starting from its sketch on a yes or when a session already ran in this chat, and asking `/cross-design` itself for a small one. Step 4.4 points back to it for a big choice that turns up there. The offer follows plan 21's rules for doors: a yes opens `/cross-design` by reading its `SKILL.md`.
- **Throwaway code** is one line in step 3: it checks a fact, or a choice the user would not notice, in the system's temp folder, deleted when the check is done. A choice the user would notice, shown by building versions, is still a prototype and needs their yes.
- **Step 3.1** gains: it cannot end while an item of `current delta` has no decision, and it shows the table of gap, decision and who decided, the agent's hard-to-undo picks first, marked ⚠.
- **Step 4.1** gains the rules **Usable** and **Worth attacking**, as slide 5, and names `principle-shaping-or-settled-work` (less is more while making Tasks).
- **Step 4.3** shows what the user can do after each Task, what it waits for and any Worth attacking line, says it is also the list of PRs plus one last PR, and leaves file scopes in the road map.
- **Step 4.4** says the agent writes every Sub-plan itself, naming `principle-use-helpers-on-purpose`.
- **Step 6.2** shows What Changes From Before first, ⚠ items on top.
- **Templates:** `templates/plan.md` gains `## What Changes From Before` after `## Current Delta`, with a note, and an `After this you can` column in the road map after `Title`. `templates/sub-plan.md` gains `**After this you can:**` and an optional `**Worth attacking:**` line under `depends-on`.
- **Live runs** happen in a test home folder that installed the stack from the README, on a throwaway copy of this project, as Plan: Work like a professional does. The user's real `~/.claude` and this project are never touched.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 28.1 | A demo menu with no filler | `plan/plan-28/task-1.md` | `skills/cross-plan/SKILL.md`<br>`test/plan_2/test_task_4_cross_plan.py`<br>`test/plan_3/test_task_3_samples.py`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`docs/principles.md`<br>`docs/images/build.py`<br>`docs/images/principle-demonstrate-understanding.svg` |  | no |
| 28.2 | Nothing left undecided | `plan/plan-28/task-2.md` | `skills/cross-plan/SKILL.md`<br>`skills/cross-plan/templates/plan.md`<br>`test/plan_2/test_task_4_cross_plan.py`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`docs/plan-files.md` | 28.1 | no |
| 28.3 | Design first | `plan/plan-28/task-3.md` | `skills/cross-plan/SKILL.md`<br>`test/plan_2/test_task_4_cross_plan.py`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`docs/workflow.md` | 28.2 | no |
| 28.4 | Tasks you can use | `plan/plan-28/task-4.md` | `skills/cross-plan/SKILL.md`<br>`skills/cross-plan/templates/plan.md`<br>`skills/cross-plan/templates/sub-plan.md`<br>`test/plan_2/test_task_4_cross_plan.py`<br>`test/plan_1/test_plan_level.py`<br>`test/plan_2/test_plan_level.py`<br>`docs/workflow.md`<br>`docs/plan-files.md` | 28.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
