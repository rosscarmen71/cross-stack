# Plan: One set of tests

**id:** 32  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
`/cross-verification` keeps one set of Checks that describes how a project works today. The Checks are grouped by `Area`, and each Area has one Coverage Map of a fixed shape, with what each Check requires today, the plans and other sources as labels, and a history that is only ever added to. A plan's What Changes From Before list decides which old Checks are reused, changed or deleted. Tests added by hand are sorted into an Area, Checks that only matter during a build are deleted when it finishes, and a dropped plan's Checks follow the user's choice. A small checker proves that the maps match the real Checks, and answers "what became of plan 12?" and "why does this Check work this way?". Projects still filed by plan keep the old way, untouched, until they are moved.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Checks get edited during a plan and by later plans, and filed per plan they go stale with no way to manage them. The user wants to see everything about one part of the project together, to trace each plan's items, and to have this rest on standard practice (goal 8 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)).
- **Why this result:** from [How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41): one set that describes today, with the plan as a label. The user wants to catch an unwanted change before it is built without approving every line, so the plan's list of changes, surprises first, is approved with one yes. A Check nobody needs is deleted, not left skipped forever, and its history stays.
- **Why this approach:** a fixed Markdown shape is something the Layer View can read (ADR 0013) and a person can read without opening code (ADR 0023). A map can drift from its Checks, so a checker must confirm they match (ADR 0023). Old projects must not end up half moved (the ticket), and moving them is two later plans. The user accepted every recommendation in this plan without adding reasons ("asume that i asy yes to every single one of your recmendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Moving any existing Checks into the one set: this project's in [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82), and other projects' in [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88). This plan only makes sure an old project is never half moved.
- How Checks are chosen and made trustworthy (sabotage, strictness, `needs-human`, a second agent reviewing changed Checks): [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83).
- Writing Checks Task by Task, and the builder's own tests: [Plan: Tests one Task at a time](https://github.com/rosscarmen71/cross-stack/issues/85).
- The Layer View, the Layer Snapshot and the Run Record: [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92). This plan only fixes the Coverage Map shape it reads.
- PRs made without a plan, and `/cross-mode`'s own jobs: [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) and [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96). This plan only fixes the label and history line their Checks get.
- Comparing a plan being written with every other unfinished plan. That is `/cross-plan`'s, not `/cross-verification`'s.
- Taking a dropped plan's work back out of the project. This plan only says what happens to its Checks.
- The copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/` and `test/hooks/`) may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a project that uses the one set, `/cross-verification` files every Check by Area, keeps one Coverage Map of the fixed shape per Area plus one Layer File, and lands every case in demo 01 on the outcome shown. A plan's What Changes From Before decides what is reused, changed and deleted; anything else that would change an old Check is asked about as a Missed Impact. Every change adds a history row, and no row is ever edited. `check-coverage-maps` passes only when the maps and the real Checks match and history was only added to, and it answers questions from a plan, a Task or a Check. `/cross-execute` and the judge find a Task's Checks through it. A project still filed by plan is worked the old way, and nothing in it is half moved.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-32/demos/01-what-happens-to-a-check.html` (+ `.spec.md`): every case a Check can be in, from a plan asking for something new to a dropped or paused plan, each with what happens to the Check and the history row it leaves. Made with the decision-tree playbook.
- `plan/plan-32/demos/02-one-project-over-three-plans.slides.html` (+ `.spec.md`): today's folders next to the one set, a Coverage Map, the Layer File, a plan's list of changes becoming history rows, tracing a plan and a Check, the checker catching a drift, an old project left alone, and every file that changes. Made with the slides playbook.
- A new project's first Checks go in `<verification home>/<area>/`, with `<verification home>/coverage/layer.md` and one `<verification home>/coverage/<area>.md` per Area. No `plan-<id>-coverage.md` is written.
- Every Coverage Map has exactly the shape of `skills/cross-verification/templates/coverage-map.md`: a title, an `Area` line, a `Run` line, a `Checks` table (`Check`, `Requires today`, `Run`, `Evidence`, `Labels`) and a `History` table (`Date`, `Check`, `What happened`, `By`, `Why`).
- A label is `plan <id>` or `plan <id> · <task id>` for a plan's Check, `by hand` for a test someone added, `<skill> · <date>` for one a skill made without a plan, and `run-only · plan <id>` for one that only matters while that plan is built.
- `What happened` is one of `added`, `reused`, `changed`, `repaired`, `removed`, `sorted in`, `moved in`, `kept after drop`, `last result`.
- Something a plan asks for that a Check already proves gets the plan's label and a `reused` row, and no new Check.
- An old Check changes or is deleted only when the plan's What Changes From Before lists it. A repair that still demands the same is made without asking and leaves a `repaired` row. Any other change is reported as a Missed Impact for the user to decide, and the rest is still written.
- A deleted Check loses its Checks row, its file and its test, and keeps every history row plus a `removed` row with the plan and the reason.
- A test found in an Area folder or the project's test folder that no map lists is left unchanged, labelled `by hand`, and gets a `sorted in` row in the Area it tests, the next time `/cross-verification` runs.
- A run-only Check is deleted on the Plan Branch as the plan wraps up, before its final PR into main, and its Area keeps a `last result` row with the result. It never reaches main.
- When a plan is dropped with work already in main, the user is asked to keep or take out that work, with a recommendation. Kept: the Checks stay, each with a `kept after drop` row. Taken out: each of its Checks is deleted with a `removed` row in the same change that takes the work out. Checks of its Tasks that are not in main never reach main. A paused plan changes nothing and asks nothing.
- `check-coverage-maps <verification home>` exits 0 only when every listed Check exists, every Check in the layer is listed exactly once, every map has the fixed shape, and no history row was changed or removed since the base commit, by default where the current branch left the project's main branch (`git merge-base`). Otherwise it names each problem in plain words and exits 1.
- `check-coverage-maps --plan <id>`, `--task <task id>` and `--check <check>` print what became of a plan, the run commands for a Task, and the full history of a Check.
- In a project whose verification home has `plan-<id>-coverage.md` files and no `coverage/layer.md`, `/cross-verification` runs the old playbook and creates nothing of the new layout. With both, it stops and tells the user the project is half moved.
- **Must-have 1 · No Check disappears without a trace.** **Verify by:** in practice runs 1 and 3, every Check missing from a later map has a `removed` or `last result` row naming the plan and the reason, and the checker fails on a sample map where a Check was deleted without one.
- **Must-have 2 · History is only added to.** **Verify by:** the checker fails on sample maps where an old history row was edited, reordered or deleted, and passes where rows were only added.
- **Must-have 3 · An old project is never half moved.** **Verify by:** in practice run 2, the only files that change are the plan's own per-plan Checks and its `plan-<id>-coverage.md`, and no `coverage/` folder appears.
- **Must-have 4 · The maps match the real Checks.** **Verify by:** the checker fails on a sample layer with a listed Check that does not exist and on one with a test no map lists, and passes on the layers left by practice runs 1 and 3.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plan 28 first.** This plan follows the What Changes From Before section that plan 28 adds to `/cross-plan`. Plan 28 is approved, not built.
- **Filed by plan.** `skills/cross-verification/SKILL.md` L38–44: the output is `plan-<id>-coverage.md` and Checks "grouped by Task", Evidence in `plan-<id>/<task-n or plan>/<check>/`. Step 4 makes "one batch per Task" (L101), step 5 records `new`, `guard`, `existing-cited`, `altered` or `removed` in the plan's map (L117–118), step 6 runs each Task from "the per-Task commands in the Coverage Map" (L128), and step 7 returns one map path (L143).
- **Playbooks.** `playbooks/from-scratch.md` L15 creates `plan-<id>-coverage.md` with a header and one table per Task. `playbooks/from-existing.md` L15 opens or creates the plan's map, and L40–44 decide `alter` and `remove` from the plan's `final verification` and `current delta`, with no What Changes From Before.
- **Run-scoped guards go quiet.** SKILL.md L22: a guard that holds only while its plan runs "goes quiet once its plan is `done`". In this project 25 Checks are switched off this way (count on 2026-12-08).
- **No history, no labels, no checker.** No map has a history, nothing records `by hand` or no-plan Checks, nothing sorts a hand-added test, nothing handles a dropped plan, and nothing checks a map against its Checks.
- **Readers of the per-plan map.** `skills/cross-execute/SKILL.md` L70–71, L91–92, `playbooks/handle-verification.md` L20 and L34–36, `playbooks/handle-task.md` L11, `agents/cross-judge-chef/AGENT.md` L26–28, `agents/cross-verification-chef/AGENT.md` L18–21, `agents/hooks/guard-verification-layer.py` L22 and L91–93 (layer paths from `plan/*/verification-layer-paths.txt`), `skills/principle-incremental-verification/SKILL.md` L11, `skills/principle-never-weaken-a-check/SKILL.md` L11.
- **Guides.** `docs/plan-files.md` L26, L41, L45, L53, `README.md` L28, `docs/picking-a-skill.md` L16, `docs/skill-catalogue.md` L10, `docs/principles.md` L239, `.claude/skills/verify-cross-skills/SKILL.md` L47 and L60.
- **Words ahead of the skills.** `GLOSSARY.md` already says the layer is grouped by `Area` and that a Coverage Map lists one Area's Checks with their history (L52–53, L84–85, L92–93), as ADRs 0023 and 0027 do. The word `Part` already means a kind of skill (L400–402), so the plan says Area.
- **This project and two others are filed by plan:** this one (`test/plan_1/` to `test/plan_5/`, `test/plan-1-coverage.md` to `plan-5-coverage.md`), Evonics_Gym and cross-skills-trial (found 2026-12-08).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A brand-new project's first Checks are filed by Area.** Today `from-scratch.md` writes `plan-<id>-coverage.md` and one table per Task. After: `coverage/layer.md`, one map per Area, Checks in Area folders. You didn't ask for this directly: it follows from "one set", because a new project has nothing to move.
- ⚠ **Checks that only matter during a build are deleted when it finishes.** Today they stay and go quiet once the plan is `done`. After: deleted, with a `last result` row.
- ⚠ **`/cross-execute` and the judge find a Task's Checks through `check-coverage-maps --task`** in a project that uses the one set. Today they read the plan's own map.
- ⚠ **A failing checker fails the layer.** In a one-set project, the whole-layer run ends with `check-coverage-maps`, so a drifted map is a failure, not a note.
- ⚠ **Evidence lands in `<evidence folder>/<area>/<check>/`** in a one-set project. Today `plan-<id>/<task-n or plan>/<check>/`.
- **The old statuses become history words.** `existing-cited`, `altered` and `removed` become `reused`, `changed` and `removed` rows. `alter` and `remove` need a line of What Changes From Before, not only a `final verification` item.
- **Old projects keep the old way.** This project, Evonics_Gym and cross-skills-trial work exactly as today until their move plans run. `from-existing.md` gains one line saying it is for them.
- **The return summary** lists every Coverage Map it changed, instead of one path.
- **Older guards that freeze the text** of `/cross-verification`, `/cross-execute`, the two agents, the hook and the two principles allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Where things live, in a one-set project.** Checks that `/cross-verification` writes go in `<verification home>/<area>/`, named in the project's framework. Maps go in `<verification home>/coverage/<area>.md`, Checks for several Areas in `whole-app`. The project's ordinary tests stay where they are and are listed in the map of the Area they test.
- **The Layer File, `coverage/layer.md`,** holds what the old map header held, once for the whole layer: the framework, the whole-layer run command, a command that lists every Check one per line, the verify skill, and the Evidence folder. Its presence is what says a project uses the one set.
- **The fixed shape** is `templates/coverage-map.md` and `templates/layer.md`, as in demo 02 slides 3 and 4. Every row of the `Checks` table is one Check. History rows go at the bottom, oldest first, and are never edited.
- **Areas** follow the project's `Design` when it has one, otherwise the agent names them from what a user would call the parts, as few as make sense. A new Area is a new map with an `added` row for each Check. When from scratch finds tests the project already had, each is listed in its Area as `by hand` with a `sorted in` row, unchanged.
- **`check-coverage-maps`** is one Python script with the standard library only, like `tools/show-plan`, in `skills/cross-verification/tools/`. It reads the Layer File's list command for the real Checks, so it works with any framework. It compares history with the version at a base commit (`--base`, default the merge-base of the current branch with the project's main branch), so an edit already committed on a Plan Branch is still caught. It also answers `--plan`, `--task` and `--check`.
- **The one-set playbook,** `playbooks/one-set.md`, replaces `from-existing.md` for one-set projects. Its steps: read the Layer File and run the checker; sort tests no map lists; list the Checks the plan needs; match each against the maps (reuse, change or delete only from What Changes From Before, repair without asking, anything else a Missed Impact); return the Check list. Two short sections, **When a plan finishes** and **When a plan is dropped**, are read by `/cross-execute` at those moments.
- **Choosing the playbook** in step 3 adds the layout test first: a Layer File means one set; `plan-<id>-coverage.md` files and no Layer File mean the old way; both mean stop and tell the user. No verification at all means from scratch, which now builds the one set.
- **No plan.** A Check made without a plan gets the label `<skill> · <date>`, and its PR link in `Why` when there is one.
- **This plan's own Checks** are filed the old way, in `test/plan_32/` and `test/plan-32-coverage.md`, because this project is still filed by plan. [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) moves them.
- **Proof.** The checker gets ordinary Checks on sample layers, broken on purpose for each must-have. The skill gets 3 practice runs with a scripted user, in a test home that installed the stack from the README, on throwaway projects: (1) a tiny new project gets its first plan, then a second plan whose What Changes From Before reuses, changes and deletes Checks, with one test added by hand in between and one run-only guard; (2) a copy of an old per-plan project gets a new plan; (3) a plan is dropped after one Task is in main and the scripted user keeps it, and a Check labelled `cross-mode · <date>` already sits in the layer. Two judges on different models score each run against demo 01, and the user reads the results.
- **New words, waiting in this plan until it is merged:** **Layer File** (the one file that holds a one-set layer's framework, commands, verify skill and Evidence folder) and **Run-only Check** (a Check that matters only while its plan is built, deleted when it finishes). **Coverage Map** gains "in the fixed shape of the template". **Guard Check** loses "run-scoped". A decision record, "A project filed by plan keeps the old way until it is moved", waits here too.
- **Task 32.3 updates every guide**, because the guides describe the whole flow, which only exists once all three Tasks are built.
- **Must-have 5 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 6 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] What does the picture of the layer look like?: https://github.com/rosscarmen71/cross-stack/issues/42
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run this plan and asume that i asy yes to every single one of your recmendetions". No demo, Task or choice was shown to them before approval. ("asy" probably means "say", "recmendetions" means "recommendations".)
- [order] Built once plan 28 (Plan: /cross-plan) is in main. Plans 25–30 name per-plan test paths, and moving Checks is left to the move plans, so they stay valid.
- [id] This plan was started as plan 31, and moved to 32 because the chat writing [Plan: Plans that wait for each other](https://github.com/rosscarmen71/cross-stack/issues/80) already took 31.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 32.1 | The Coverage Map and its checker | run `check-coverage-maps` on sample layers, watch it catch a missing Check, an unlisted test and an edited history row, and ask it what became of a plan | `plan/plan-32/task-1.md` | `skills/cross-verification/templates/coverage-map.md`<br>`skills/cross-verification/templates/layer.md`<br>`skills/cross-verification/tools/check-coverage-maps`<br>`test/plan_32/`<br>`test/fixtures/plan-32/` |  | no |
| 32.2 | `/cross-verification` keeps one set | run `/cross-verification` on a new project and on a second plan, and see Area maps with labels and history, a hand-added test sorted in, and an old project left the old way | `plan/plan-32/task-2.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/cross-verification/playbooks/from-existing.md`<br>`skills/cross-verification/playbooks/one-set.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`skills/principle-incremental-verification/SKILL.md`<br>`skills/principle-never-weaken-a-check/SKILL.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/fixtures/plan-32/` | 32.1 | no |
| 32.3 | Builds and judges read the one set | build a plan on a one-set project, and see the judge find each Task's Checks, run-only Checks deleted at the end, and a dropped plan's Checks follow your choice | `plan/plan-32/task-3.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/hooks/guard-verification-layer.py`<br>`docs/plan-files.md`<br>`README.md`<br>`docs/picking-a-skill.md`<br>`docs/skill-catalogue.md`<br>`docs/principles.md`<br>`.claude/skills/verify-cross-skills/SKILL.md`<br>`test/hooks/`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_32/`<br>`test/fixtures/plan-32/` | 32.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-09: Plan 32 built on branch `worktree-plan-32`, which holds main and the unmerged `worktree-plan-28` (What Changes From Before). Tasks run one after another, one commit each.
- 2026-12-09: Task 32.1 built. The `Check` cells of a History table hold the full Check id: the `…::` in demo 02's slide 3 is a shortening for the slide, and a shortened id could not be matched with `List all`. `--plan` prints full Check names where slide 6 cuts one with `…`. As part of "the fixed shape", the checker also refuses a `What happened` word or a label that is not one of the plan's forms.
- 2026-12-09: Task 32.2 built. An old project is sent to `from-existing.md` even when its plan says to start from scratch, because from scratch now builds the one set and would leave the project half moved. `from-scratch.md` keeps the per-plan map text as an "only when `./from-existing.md` sends you here" sentence, since `from-existing.md` still points to its step 1.3. The Verification Handler gains one bullet for the two `one-set.md` sections that `/cross-execute` hands it.
- 2026-12-09: Task 32.3 built. The guard hook's code is unchanged: it still reads `verification-layer-paths.txt`, and only its docstring and refusal message name the one set. `/cross-execute` deletes run-only Checks through a fixed queue entry run by a Verification Handler between the final verification and the ship entry, because the ship entry's Execution Sub-agent may not open the layer. `docs/principles.md` L239 and `.claude/skills/verify-cross-skills/SKILL.md` L47 are left as they are: the first speaks of "the Coverage Map" in a way true of both layouts, and the second describes this project, which is still filed by plan. `skills/cross-execute/SKILL.md` L92 and L148 are left as they are for the same reason.
- 2026-12-09: `docs/plan-files.md` is left unchanged. Plan 28's `test_must_have_1_untouched_lines_stay_word_for_word_in_order` freezes that file against plan 28's own baseline, so any edit to it fails that guard. Plan 32's Permissions allow changing only the old Checks in `test/plan_1/`, `test/plan_2/`, `test/plan_3/` and `test/hooks/`, and Must-have 5 says old guards pass. Open for the user: allow that guard to accept plan 32's lines, or add them once plan 28's guard no longer runs. The held-back text replaces the `plan-7-coverage.md` tree line with `coverage/`, says "Coverage Maps" on L41 and L45, says "the Verification Handler says so" on L53, and adds one paragraph on the one set after L34.
- 2026-12-09: Practice runs. The test home was built from the README, but it cannot sign in to Claude Code (`claude -p` there says "Not logged in · Please run /login"), and only the user can sign in. So each run was a fresh sub-agent of the building chat that followed only the stack installed in the test home, on its own throwaway project, with the scripted user's answers fixed in its brief (`plan/plan-32/evidence/README.md`). Runs 1, 2 and 3 were done, plus run 2b (a half-moved project). Judges on sonnet and haiku scored them: sonnet passed all four; haiku failed run 1, because its plan 2 agent corrected the `By` cell of a history row it had just written, before committing, and because the run left 3 maps and 5 `changed` rows where the spec's Example shows 2 and 1. Paths 5, 6, 11 and 12 of demo 01 were not reached by any run.
- 2026-12-09: Must-have 6. `~/.claude`'s skills, agents, rules, hooks and settings hash the same before and after, and cross-skills-trial and Evonics_Gym are unchanged. The folder check still reads FAIL, because the user's other chats wrote plans 37 to 40 into this project's main checkout during the runs. The transcripts of every run agent show no write outside its test home and throwaway project (`plan/plan-32/evidence/must-have-6.txt`).
