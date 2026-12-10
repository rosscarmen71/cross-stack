# Plan: Move this project's tests

**id:** 33  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
This project's own Checks, filed by plan today, move into the one set that plan 32 builds, all at once, with none lost or weakened. Every old Check is matched by name to its new place in an Area, or to a row saying why it was removed. Every Check that passed before still passes. The 67 broken ones are repaired, removed with a reason, or kept and flagged, and real bugs stay red. The move reaches main in one PR that holds only the move, and merging it is the user's yes. The method is written once, as `/cross-verification`'s `move.md` playbook and the `check-move` tool, so [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88) can use it again, and it also moves a late plan's Checks into a project that has already moved.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.



## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them, with no way to manage them. The user wants one set that describes the project today, and wants this project, the stack itself, to use it first (goal 8 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)).
- **Why this result:** from [Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64): this project moves once its own skills know the new way, all at once and never half. The user sees one PR with only the move, real bugs and removed Checks first, and the numbers adding up with 0 missing. Merging is their yes, and until then main keeps the old Checks. They know nothing was lost or weakened because every old Check is matched by name, everything that passed still passes, and a fresh agent that did not do the move compares old and new, breaking the project on purpose for any Check whose code changed.
- **Why this approach:** files move whole, so a reviewer sees a rename with only import lines changed, and `git log --follow` keeps each Check's history. A tool, not an agent's word, proves the numbers and the results, because whoever made something never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)). The method lives in `/cross-verification`, because the other projects' move reuses it. The user accepted every recommendation in this plan without adding reasons ("asume that i asy yes to every single one of your recmendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.



## Out of scope
- Moving other projects' Checks (Evonics_Gym, cross-skills-trial), and when that happens: [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88). This plan only writes the method it reuses.
- Fixing any real bug the move finds. It stays red and is listed first in the PR. Who fixes it belongs to [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91).
- Improving a Check that works. It moves demanding exactly the same, and is improved only when a later plan changes that part.
- Splitting a Check file between Areas.
- The one-set layout itself, the Coverage Map shape and `check-coverage-maps`: plan 32 ([Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81)).
- A second reviewer for every changed Check: [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83) (plan 34). If it is in main first, its review applies to the repaired Checks too.
- Correcting approved plans that still name `test/plan_<n>/` paths. The move's PR lists them, and each is corrected before it is built, as the map's rules say.
- Plan files, `bug-report.md` and the copies in `.claude/worktrees/`. They are records or other branches, and keep their old paths.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.



## Permissions
- A moved file may change only its `import` lines (at any indent), the `python3 -m test.<module>` commands in its text, and path text that names a moved file or its Evidence folder. Any other change to a Check is a repair, needs a reason in its history, and is broken on purpose by the fresh agent.
- No Check that passes before the move may be loosened, switched off or removed, except a run-only guard of a finished plan.
- A real bug in the project is never fixed in this plan.
- Old Checks that freeze the text of a skill or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
This project's Checks live in one set: `test/coverage/layer.md`, one Coverage Map per Area, and Check files in Area folders, with ordinary tests sorted in where they are. Every old Check has a `moved in`, `sorted in`, `repaired`, `removed` or `last result` row, so `check-coverage-maps --plan <n>` answers "what became of plan <n>?" for every old plan. `check-move` and `check-coverage-maps` both pass. The move reached main in one PR holding only the move, and nothing changed on main before it was merged. `/cross-verification` has a `move.md` playbook and a `check-move` tool that do the same for any project filed by plan, and for a late plan joining a project that has already moved.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.



### Final Verification
- `plan/plan-33/demos/01-what-happens-to-each-check.html` (+ `.spec.md`): the eight things that can happen to an old Check, from an ordinary test sorted in to a broken one repaired, removed or kept as unclear, each with its history row. Made with the decision-tree playbook.
- `plan/plan-33/demos/02-the-move-of-this-project.slides.html` (+ `.spec.md`): this project's folders before and after, the Areas, the PR the user reviews, how nothing is lost or weakened, and a plan built after the move. Made with the slides playbook.
- Every old Check lands on exactly one leaf of demo 01. The old Checks are every test the old whole-layer run collects at the commit before the move, plus every proof-run Check: each `test.plan_5.research_run_checks` test, `test/plan_20/words_run.py`, `plan/plan-22/run/install_test.py`, and any other proof-run module under `test/plan_<n>/` or `plan/plan-<n>/run/` found at the count.
- After the move, `test/` has no `plan_<n>/` folder and no `plan-<n>-coverage.md`. It has `coverage/layer.md` and one `coverage/<area>.md` per Area, in plan 32's fixed shape, and `check-coverage-maps test` exits 0.
- `check-move test --before <commit before the move> --table plan/plan-33/sorting.md` exits 0, prints `0 missing`, and its numbers, one per leaf of demo 01, add up to the old count.
- Every Check that passed twice at the commit before the move passes after it. Every Check that was broken, or passed one run and failed the other, is repaired and passes, removed with a reason, or moved and flagged as a real bug or as unclear.
- A moved file differs from its old version only in `import` lines (at any indent), `python3 -m test.<module>` commands, and path text that names a moved file or its Evidence folder, unless it has a `repaired` row.
- For every repaired Check, a fresh agent's Evidence shows the thing it protects broken on purpose in a throwaway copy, and the Check failing.
- The move's PR starts with real bugs, then removed Checks with reasons, then unclear ones, then "moved, not run", then the numbers. It also lists every approved, unbuilt plan that names a `test/plan_<n>/` path or a `plan-<n>-coverage.md`.
- The move's PR, made as `move.md` says, holds only the move: Checks, their fixtures, helpers and maps, `plan/plan-33/sorting.md`, and in skills and guides only the lines that name moved paths.
- While the PR waits, plans built meanwhile file their Checks the old way and their PRs say to merge the move first. Before it is merged, the move catches up with main: it moves any new `test/plan_<n>/` the same way, counts again and runs `check-move` against the new base.
- `skills/cross-verification/playbooks/move.md` describes the whole method of demo 01 and demo 02's spec. `/cross-verification` step 3 sends a project with a Layer File plus a per-plan map, whose Checks are not in main, to its "one late plan" section instead of stopping.
- **Must-have 1 · No Check is lost.** **Verify by:** `check-move` passes on the real move, and fails on a sample move with one Check dropped, one renamed and one removed with no reason.
- **Must-have 2 · No Check is weakened.** **Verify by:** `check-move` fails on a sample move where a passing Check now fails or is skipped, and the fresh agent's break Evidence exists for every repaired Check.
- **Must-have 3 · Main keeps the old Checks until the PR is merged.** **Verify by:** before the merge, every old Check file is still in place on main. Plans built meanwhile may add their own.
- **Must-have 4 · Real bugs are not fixed in the move.** **Verify by:** outside `test/`, `plan/plan-33/` and the lines that name moved paths, the move's PR changes no file.
- **Must-have 5 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plan 32 first.** The one set, its templates and `check-coverage-maps` come from plan 32, which is approved and being built in `.claude/worktrees/plan-32`.
- **Counted on 2026-12-09** (commit `d1ab761` plus plan 32, in a throwaway copy): the whole-layer run has 475 Checks. 383 pass, 67 are broken (66 in `test/plan_3/`, 1 in `test/plan_2/test_task_2_plan_view.py`, KeyError `'h1'`), and 25 are switched off as run-scoped guards of finished plans 1, 2, 3 and 5. The 67 broken ones open plan 2 and 3 files deleted in commit `4e91c8f`, for example `plan/plan-3/task-1-demos/01-test-decision-tree.html`.
- **Not in that count:** the proof-run Checks: 105 in `test/plan_5/research_run_checks.py` (they need a real `/cross-research` run), `test/plan_20/words_run.py` (plan 20 has no map) and `plan/plan-22/run/install_test.py` (no map names it). So the old count is 582 on that day.
- **Filed by plan:** `test/plan_1/`, `plan_2/`, `plan_3/`, `plan_5/` with `test/plan-1-coverage.md`, `-2-`, `-3-`, `-5-`, and `test/plan_20/` with no map. Plans 25 to 32, now being built, each add a `test/plan_<n>/`, and approved plans 34 and 35 will too.
- **Ordinary tests:** `test/test_doors.py`, `test_prototype.py`, `test_show_plan.py`, `test_show_prototype.py`, `test_switcher.py`, `test_work_like_a_professional.py` (133 Checks), `test/hooks/` (56) and `plan/plan-22/run/install_test.py`. No map lists them. Most name their plan in a `PLAN` attribute, such as `PLAN = "19"` in `test_switcher.py`.
- **Shared code inside the plan folders:** `test/plan_1/__init__.py`, `plan_3/__init__.py` and `plan_5/__init__.py` hold helpers that other files import (`from test.plan_1 import AGENT, snapshot`, and `test/plan_1/test_plan_level.py` imports from `test.plan_3` and `test.plan_5`).
- **Evidence by plan:** `test/helpers/base.py` L126 writes Evidence to `test/evidence/plan-<PLAN>/<GROUP>/<check>/`. `test/plan_20/words_run.py` L32 and `test/plan_5/research_run.py` L38 build `test/evidence/plan-<n>/` paths themselves, and `words_run.py` L34 names `test/plan_20/fake_gh.py`.
- **Paths named in a skill and a guide:** `.claude/skills/verify-cross-skills/SKILL.md` names `test/plan_2/`, `test.plan_5.research_run` and the four per-plan maps (L8, L58, L60 today; plan 32 also edits this file). `README.md` L110 lists `/cross-verification`'s playbooks as "from scratch, or from existing tests".
- **No method:** `skills/cross-verification/` has nothing for moving Checks, and plan 32 makes a project with both layouts stop as "half moved".

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **About 57 Checks are deleted:** the 25 switched-off guards of finished plans, each with a `last result` row, and about 32 Checks about plan 3's deleted samples, each with a `removed` row and the reason. The real list is made when the move is built, and you can ask for any one back in the PR.
- ⚠ **The run commands for single Checks change.** `python3 -m unittest test.plan_1.test_task_2_skill` becomes `python3 -m unittest test.cross_research.test_plan_1_task_2_skill`. `check-coverage-maps --task` and `--check` print the new ones. The whole-layer command stays `python3 -m unittest discover -s test -t .`, followed by the checker.
- ⚠ **Evidence of a moved Check lands in `test/evidence/<area>/<check>/`** instead of `test/evidence/plan-<n>/<task>/<check>/`. Ordinary tests that stay where they are keep their Evidence path.
- ⚠ **A late plan no longer stops as "half moved".** When main has moved and a plan's branch still has its own `test/plan_<n>/`, `/cross-verification` moves that plan's Checks first, in a commit of their own, and carries on. A real half move, where main itself has both, still stops.
- ⚠ **Approved plans that are not built yet go out of date** where they name `test/plan_<n>/` or `plan-<n>-coverage.md` (today plans 34 and 35, and any of 25 to 32 not in main). The PR lists them, and each is corrected before it is built.
- **The broken Checks that still protect something are repaired.** They read copies of the deleted plan 2 and 3 files, restored from git into `test/fixtures/plan-2/` and `test/fixtures/plan-3/`.
- **Shared helpers move:** `test/plan_<n>/__init__.py` becomes `test/helpers/plan_<n>.py`.
- **The four per-plan maps are deleted.** What they said stays reachable: each `moved in` row links the old map at the commit before the move.
- **`verify-cross-skills`** names the new paths.
- **Older guards that freeze the text** of `/cross-verification` or the README, including plan 32's, allow this plan's lines.
- **The README** lists `/cross-verification`'s playbooks as from scratch, from existing tests, or moving old tests.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Three Tasks.** 33.1 writes the method and its tool, and is proven on sample projects. 33.2 sorts every old Check onto a leaf of demo 01 and repairs the broken ones that still protect something, in place. 33.3 does the move.
- **`move.md`,** a playbook of `/cross-verification`, has four sections. **The whole project:** count (the old whole-layer run, twice, plus the proof-run Checks); sort every Check onto a leaf of demo 01 into a sorting table; repair; move; write the Layer File and the maps; run `check-move` and `check-coverage-maps`; hand the fresh agent its brief; write the PR text in demo 02's order. **One late plan:** the same steps for one plan's Checks, joining existing Area maps, in a commit of its own on that plan's branch. **While the PR waits:** plans built meanwhile file the old way and say in their PRs to merge the move first. Before the merge, the move catches up with main, moves any new plan folder, counts again and runs `check-move` against the new base. **If the PR is closed without merging:** main keeps the old Checks, and the user is asked what they want instead.
- **The sorting table,** `plan/plan-<id>/sorting.md` for the plan that runs the move, has one row per old Check: old id, leaf, Area, new file, label and reason. `check-move` reads it with `--table`, and the PR text is made from it.
- **`check-move`** is one Python script with the standard library only, in `skills/cross-verification/tools/`, like `check-coverage-maps`. `check-move <verification home> --before <commit> --table <sorting table>` lists the old Checks at that commit (in a throwaway worktree: the old whole-layer command, plus the proof-run Checks the table lists), runs them twice there and once now, and checks that every old id has exactly one row in the table and a matching history row in a map, that every Check that passed both times before passes now, that a Check that passed only once has a `repaired` row, and that a moved file's diff touches only `import` lines, `python3 -m test.` commands and path text naming a moved file or its Evidence folder, unless it has a `repaired` row. It writes nothing in the project, prints the numbers and one `✗` line per problem, and exits 1 on any. With `--plan <n>` it checks only that plan's Checks, for a late plan.
- **Where things go:** demo 02's spec, Rules. Areas start from slide 3. A plan folder that exists when the move is built goes to the Area its Checks test, and a new Area is added only when none fits. Modules in a plan folder that are not Checks, such as `fake_gh.py` and `research_run.py`, go with the Checks that use them, renamed `plan_<n>_<name>.py` so that `discover` does not collect them.
- **Repairs** change only what is needed to reach what the Check protects again. A Check that opens a deleted file reads a copy of it restored from git (`git show 4e91c8f^:<path>`) into `test/fixtures/plan-<n>/`. A Check that is only red because of something deleted that it was about is removed, not repaired.
- **The fresh agent** is started with only the sorting table, the commit before the move, and the branch. It never did the move. For every repaired Check and every moved file whose diff goes beyond imports, it makes a throwaway worktree, breaks what the Check protects in the plainest way, runs the Check, saves the break and the failure as Evidence, and removes the worktree. It reports anything it disagrees with, and the move is not finished until each point is settled.
- **A real bug** is a Check that fails twice the same way and whose subject still exists, where the project, not the Check, is wrong. It moves unchanged and stays red.
- **The PR** holds only the move. Its text is the order of demo 02 slide 4, with the real numbers. A removed Check asked back in the PR is moved instead, with its rows changed before merge.
- **A flaky Check,** one that passes one run and fails the other, is broken: it is repaired, never run again until it passes ([Grill: What happens when a Check can't be trusted or fails on its own?](https://github.com/rosscarmen71/cross-stack/issues/65)).
- **This plan's own Checks:** those of 33.1 and 33.2 are filed the old way in `test/plan_33/` and `test/plan-33-coverage.md`, because the project has not moved yet, and 33.3 moves them like any other. The Checks of 33.3 are `run-only · plan 33` in `whole-app`.
- **Proof of the method.** `check-move` gets ordinary Checks on sample moves in `test/fixtures/plan-33/`, broken on purpose for Must-haves 1 and 2. The playbook gets 3 practice runs with a scripted user, in a test home that installed the stack from the README, on throwaway projects: (1) a small project filed by plan with one Check on each leaf of demo 01; (2) a project that has moved, with a late plan's branch still filed by plan; (3) run 1 again, where the scripted user asks for a removed Check back in the PR and then closes it without merging. Two judges on different models score each run against demos 01 and 02, and the user reads the results.
- **Must-have 6 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed skill or guide before the build is still there after it, in the same order, except the lines this plan names.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Move this project's tests: https://github.com/rosscarmen71/cross-stack/issues/82
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: Move your other projects' tests: https://github.com/rosscarmen71/cross-stack/issues/88
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run this plan and asume that i asy yes to every single one of your recmendetions". No demo, Task or choice was shown to them before approval. ("asy" probably means "say", "recmendetions" means "recommendations".)
- [order] Built once plan 32 (Plan: One set of tests) is in main. Count again then: plans 25 to 32 are being built now, and each adds a `test/plan_<n>/`.
- [id] Plan 33 was left free for this ticket by the chats that wrote plans 34 and 35.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map
| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 33.1 | The move method | run `check-move` on sample moves and watch it catch a lost, renamed or weakened Check, and read the practice runs where `/cross-verification` moves a sample project and a late plan | `plan/plan-33/task-1.md` | `skills/cross-verification/playbooks/move.md`<br>`skills/cross-verification/tools/check-move`<br>`skills/cross-verification/SKILL.md`<br>`README.md`<br>`test/plan_32/`<br>`test/hooks/`<br>`test/plan_33/__init__.py`<br>`test/plan_33/test_task_1_check_move.py`<br>`test/plan_33/test_task_1_playbook.py`<br>`test/plan_33/practice_run.py`<br>`test/plan-33-coverage.md`<br>`test/fixtures/plan-33/`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/` |  | no |
| 33.2 | Sort and repair the old Checks | read one table that says what happens to each of this project's Checks and why, and see the broken ones that still protect something pass again, each caught failing when what it protects is broken | `plan/plan-33/task-2.md` | `plan/plan-33/sorting.md`<br>every `test/plan_<n>/` file that holds a broken or flaky Check at the count<br>`test/fixtures/plan-<n>/` of those plans<br>`test/plan_33/test_task_2_sorting.py`<br>`test/plan-33-coverage.md` | 33.1 | no |
| 33.3 | The move | open one PR with only the move, real bugs and removed Checks first and 0 missing, and after merging it find every Check by Area with `check-coverage-maps` | `plan/plan-33/task-3.md` | `test/` (every file filed by plan, the new Area folders, `test/coverage/`, `test/helpers/base.py`, `test/helpers/plan_<n>.py`, unused fixtures)<br>`.claude/skills/verify-cross-skills/SKILL.md`<br>`plan/plan-33/sorting.md` | 33.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.



### Road map evolution
* 2026-12-10, finishing the late moves (#136), the user's decisions:
  1. "Update them": plan 37's README guard (`TheReadme.test_install_has_the_three_token_lines`) and plan 34's word-for-word guard (`WordForWord.test_guard_every_line_no_rule_names_is_kept_in_order`) allow exactly plan 33's lines ("Altered for plan 33", `test/helpers/plan_33_edits.py`, in the form of plan 35's `plan_35_edits.py`) and still protect every other line as strictly. Plan 34's guard keeps its red that plan 33 did not cause.
  2. "Yes do both": plan 33's own Checks pinned to the abc7828 table and counts follow the merged state: the sorting tables are `plan/plan-33/sorting.md` (abc7828) plus `plan/plan-33/sorting-base-32.md` (c303ea6), and counts and PR text follow the real merged numbers. A Check that passes now because plan 26 fixed its real bug records that bug row as fixed and stays. `docs/plan-files.md` gets plan 32's one-set lines back, which plan 37's merge of main had undone.
  3. "Fine": run-only guards of finished plans stay moved unchanged.
