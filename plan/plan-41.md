# Plan: Move your other projects' tests

**id:** 41  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 33 (Move this project's tests): this plan extends its `move.md` playbook, its `check-move` tool and its eight outcomes, and needs this project to have moved so its own Checks go in the one set.
- plan 38 (Merges): the Move PR is watched, merged only by the user, built on and closed the way plan 38's `Mode`, PR Watcher, `pr-events.md` and stacked PRs work.
- 🟡 plan 39 (The picture of your tests): `check-move` reads Run Records, and the runner format and the unittest runner come from plan 39's Task 39.1.

## Goal
Any project whose Checks are filed by plan moves into the one set the first time the user builds or continues a plan there after this plan, using plan 33's method, with none lost or weakened. In a project whose main is filed by plan, such as Evonics_Gym, `/cross-execute` moves the whole project first, before the plan's first Task, in a Move PR that holds only the move and that only the user merges, then keeps building the plan on top of it while it waits. In a project whose main has no such Checks but whose half-built plan has them on its own branch, such as cross-skills-trial, the move is the first commit of that plan's branch and the Plan PR shows it first. The method works in any framework (`unittest`, `pytest` and `node:test` ship with it, through Run Records), wherever the project keeps its Checks, and gains one outcome, Expected Red, for Checks of a plan not built yet. This plan builds and proves the method and the trigger; it does not move Evonics_Gym or cross-skills-trial itself.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them, with no way to manage them, and the user wants one set that describes each project today (goal 8 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33): "existing Checks move over"). Their other projects are filed the old way too.
- **Why this result:** from [Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64): any other project moves when the user next builds a plan there, before that plan's work starts, all at once and never half, and a project they don't touch stays as it is. The move is one PR with only the move, real bugs and removed Checks first, the numbers adding up with 0 missing, and merging it is their yes; until then main keeps the old Checks. The plan they started keeps building on top while the PR waits, and its PRs say to merge the move first. From [What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48): nothing reaches main until the user has looked at its PR, and the build keeps going while a PR waits.
- **Why this approach:** the method is written once, in plan 33, and reused ([Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82)); this plan adds only what another project needs. Results are read from Run Records, the one standard file between a layer in any framework and the tools that read it (decision record 0013), so `check-move` stays one tool for every framework. Existing skill text changes as little as possible (the map's Notes). These are the agent's recommendations, taken as approved with the user's yes in advance ("assume that i say yes to every singele one of your recomendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Moving Evonics_Gym or cross-skills-trial during this plan's build. Each moves when the user next builds or continues a plan there, with what this plan builds.
- Moving this project, and the method's core (counting, the eight outcomes, repairs, the fresh agent, the PR order): [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) (plan 33).
- The one-set layout, the Layer File, Coverage Maps and `check-coverage-maps`: plan 32. The Run Record's format and the unittest runner: plan 39.
- How merges, comments and closed PRs are noticed, branches deleted and stacked PRs moved: plan 38. This plan adds only the Move PR's own section.
- Fixing a real bug a move finds. It stays red and is listed first. Who fixes it: [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91).
- Moving a project when `/cross-verification` is used on its own, outside a build. It keeps the old way there, as plan 32 says, except as the first step of better tests, which [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) (plan 43) adds with this plan's method.
- Adding a project's own tests that its old layer run never collected (such as Evonics_Gym's `tests/`) to the layer.
- Correcting approved plans in another project that name old paths. The Move PR lists them, and each is corrected before it is built, as the map's rules say.
- Anything about why cross-skills-trial's plan 1 stopped on 2026-12-01 (its guard hook bug is already fixed in `agents/hooks/guard-verification-layer.py`).
- The pstack plugin, and the copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- This plan's build never changes, commits in, pushes from or runs the Checks of the real Evonics_Gym (`~/Evonics_Gym`) or cross-skills-trial (`~/Desktop/cross-skills-trial`) folders or their GitHub repos. It may only read them, and make local copies with `git clone --no-hardlinks`, whose `origin` is removed before anything runs in them.
- Copies of the user's projects never leave their computer. Practice runs on GitHub use only the public `cross-pr-sandbox` repo that plan 36 makes, with made-up projects.
- Practice runs happen only in a test home folder, throwaway copies and `cross-pr-sandbox`. The user's real `~/.claude` and this project are never touched by them.
- Old Checks that freeze the text of a skill, agent, playbook, template, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.



## Final State
The first time the user builds or continues a plan in a project filed by plan, its Checks move into the one set before any of that plan's work, with `check-move` proving 0 missing and nothing weakened in the project's own framework. When main was filed by plan, the move waits in a Move PR that only the user merges, while the plan is built on top of it and every one of its PRs says to merge the move first; merging it, asking for changes, main moving and closing it each lead to what demo 02 shows. When only a half-built plan's branch was filed by plan, the move is that branch's first commit and the Plan PR shows it first. `/cross-verification` ships runners for `pytest` and `node:test`, and `move.md` covers another project, a plan's branch only, Expected Red and building on top.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-41/demos/01-when-a-project-moves.html` (+ `.spec.md`): what a build does about a project's Checks before its first Task, in each of 7 cases, from Evonics_Gym (Move PR, build on top) to cross-skills-trial (move on the plan's branch) to nothing to move. Made with the decision-tree playbook.
- `plan/plan-41/demos/02-while-the-move-pr-waits.html` (+ `.spec.md`): everything that can happen to an open Move PR, 10 paths, one behavior each. Made with the decision-tree playbook.
- `plan/plan-41/demos/03-your-two-projects.slides.html` (+ `.spec.md`): Evonics_Gym and cross-skills-trial before and after, the Move PR, plan 5 built on top, the trial's move with no Move PR and Expected Red, the proof in any framework, what must never happen, and what done looks like. Made with the slides playbook. The spec's rules and examples are each a requirement.
- **Done when:**
  1. `check-move` gives the exit code and output of every row of `plan/plan-41/task-1-demos/02-check-move-any-framework.spec.md`, and plan 33's sample moves still give theirs.
  2. `skills/cross-verification/templates/runners/` holds a `pytest` runner and a `node:test` runner that write the Run Record format of plan 39 on sample projects with one Check per result, without changing how any Check runs.
  3. `skills/cross-verification/playbooks/move.md` has, besides plan 33's sections, **Another project**, **A plan's branch only** and **Started by a build**, its **While the PR waits** and **If the PR is closed without merging** say what demo 02 says, and its outcomes are the nine leaves of `plan/plan-41/task-1-demos/01-which-outcome.html`.
  4. `skills/cross-execute/SKILL.md` checks, before step 2 of every run, which case of demo 01 the project is in, and does what that path says. `skills/cross-execute/playbooks/pr-events.md` has a section **The Move PR** that does what every path of demo 02 says.
  5. A dry run of the move on a local copy of each real project (made with `git clone --no-hardlinks`, `origin` removed) ends with `check-move` printing `0 missing` and every Check that passed still passing, and its sorting table and Move PR text are saved as Evidence for the user to read.
- **Practice runs.** Four runs with a scripted user, in a test home that installed the stack from the README, in `cross-pr-sandbox` with made-up projects shaped like the user's: Run 1, Hands-on, `docs-site` (pytest, Checks in `verification/plan-1/` on main, plan 2 approved): demo 01 path 1, then demo 02 "you ask a removed Check back", "main moves", and "you merge it" with a git-ignored verify skill naming old paths (answer yes). Run 2, Hands-on, `todo-cli` (node:test, main has only an ordinary test, plan 1 half-built with its Checks only on `cross/plan-1`): demo 01 path 6 to a merged Plan PR. Run 3, Hands-on, `docs-site-2` (main filed by plan, plan 2 half-built with its own `verification/plan-2/` on its branch): demo 01 path 2, then the Move PR closed and "keep the old way". Run 4, Hands-off, a copy of run 1's start: "you ask for another change", "the Plan PR is merged first", then a second Move PR closed with "pause the plan", a third closed with "change the move", and a fourth closed with no answer and the chat reopened. Demo 01 paths 3, 4, 5 and 7 are walked by ordinary Checks on fixture repos with a bare `origin` and a fake `gh`. A fresh judge reads every transcript and the GitHub state after each step against the paths, and the user reads the results.
- **Must-have 1 · Main keeps its old Checks until the user merges the Move PR.** **Verify by:** in runs 1, 3 and 4, before the Move PR is merged, every old Check file is at its old path on the sandbox's `main`; in run 4 (Hands-off) the Move PR is merged only by the scripted user; and plan 38's `guard-main.py` refuses an agent's `gh pr merge` of a Move PR.
- **Must-have 2 · No Check is lost, in any framework.** **Verify by:** `check-move` passes on every real move of the practice runs and both dry runs, and fails on `pytest-dropped`, `node-renamed` and a removed row with no reason.
- **Must-have 3 · No Check is weakened, in any framework.** **Verify by:** `check-move` fails on `node-weakened`, `node-edited-body` and `pytest-not-run-lie`, and in each practice run the fresh agent's break Evidence exists for every repaired Check.
- **Must-have 4 · The plan's work never starts before the move is proven.** **Verify by:** in runs 1, 2 and 3, the first Task Branch's first commit has the move's commit as an ancestor, and `check-move` passed on that commit before the Task Branch was made (times in the run log).
- **Must-have 5 · Expected Red is never reported as a bug, and a bug is never hidden as Expected Red.** **Verify by:** in run 2, plan 1's red Checks are counted as expected red and listed under no "Real bugs"; `check-move` fails on a sample that calls a `guard` Check Expected Red.



## Current Delta
Line numbers are from today's text. Plans 32, 33, 38 and 39 are approved and not built, and each changes files this plan changes; this plan works from the text they leave.
- **The method is written for this project only.** Plan 33's `check-move` lists the old Checks by running "the old whole-layer command" of this project (`python3 -m unittest discover -s test -t .`) and its diff rule allows `python3 -m test.<module>` commands (plan 33 How, and its `task-1-demos/01-check-move.spec.md`). Nothing lists, runs or reads the results of `pytest` or `node:test` Checks, and nothing allows a JavaScript `import … from` line to change.
- **Plan 33's naming rules are Python's:** `test_plan_<n>_<old name>.py`, Area folders with `__init__.py`, helpers from `__init__.py` to `test/helpers/plan_<n>.py`, and Evidence moved to `test/evidence/<area>/` by one change in `test/helpers/base.py` (plan 33 demo 02 spec, Rules).
- **Run Records exist only for unittest.** Plan 39 adds `templates/run-record.md` and `templates/runners/unittest-record-run.py`, and says the Verification Handler writes a runner "for any other framework". There is no `pytest` or `node:test` runner.
- **No Expected Red outcome.** Plan 33's eight outcomes assume every plan filed by plan is built. The glossary's `Expected Red` exists, but no outcome uses it.
- **Nothing starts a move.** `skills/cross-execute/SKILL.md` step 2 (L60–71) goes straight to a Verification Handler with `/cross-verification`, and plan 32 makes `/cross-verification` work a project filed by plan the old way. Nothing checks what main holds before a build, opens a Move PR, or starts the Plan Branch on top of one. `new-branch.md` (as plan 38 leaves it) makes the Plan Branch from `origin/<default branch>`.
- **Plan 33's "While the PR waits"** says plans built meanwhile file their Checks the old way and the move catches up before merge. Ticket 64 rule 8 and this plan's ticket say the plan keeps building on top of the move.
- **No PR event for a Move PR.** Plan 38's `pr-events.md` has sections for Task PRs and the Plan PR only.
- **Evonics_Gym** (`~/Evonics_Gym`, GitHub `rosscarmen71/Evonics_Basic_Grid_World`, read on 2026-12-09, nothing run): main holds plan 1's Checks in `verification/plan-1/` (pytest with markers `task1`–`task8`, `plan`, `visual`, `guard`; 9 Check files, 72 test functions, `test_common.py` run once per Task; helpers `docslib.py`, `visual.py`, `codefacts.py`, `runners.py`, `envprobe.py` imported by name through `conftest.py`'s `sys.path`; `fixtures/` with `baseline.json`, `plan-3.json`, `plan-4.json`, `gate-circuits.json`), `verification/pytest.ini` (`testpaths = plan-1`) and `verification/plan-1-coverage.md`, whose sections "Updated for plan 3" and "Updated for plan 4" record how those plans changed the Checks. The whole-layer command is `PY -m pytest -c verification/pytest.ini verification/plan-1` in the conda env `evonics_gym`. Visual Checks need `gh api /markdown` and headless Chrome. `docs/_tools/` and `.claude/` are git-ignored, and `.claude/skills/verify-evonics-gym/` names the layer's paths. The project's own `tests/` (about 1,300 tests) is outside the layer. `plan/plan-1.md` is no longer in the folder; plans 3 and 4 are `done`, plan 5 is `writing in progress`.
- **cross-skills-trial** (`~/Desktop/cross-skills-trial`, GitHub `rosscarmen71/cross-skills-trial`): main is one commit with `src/todos.js`, `src/cli.js` and `tests/todos.test.js` (3 tests). Plan 1 is `in progress` on `cross/plan-1`, whose commit "test(plan-1): build the Verification Layer" adds `tests/plan-1/task-1/`–`task-3/` (node:test, 6 files, about 31 named Checks such as `T1-B1`), `tests/plan-1/helpers/check.js` and `project.js`, and `tests/plan-1-coverage.md`. Its Tasks 1.1 and 1.2 are `needs-human` and 1.3 `pending`, so most of its Checks are red because the work is not done. Checks import `../../../.claude/skills/verify-todo-cli/drive.mjs` by a path that depends on folder depth. `.cross-worktrees/` holds two Task worktrees.
- **Guides:** `docs/workflow.md`, `docs/branches.md` and `docs/when-it-asks-you.md` (as plans 36 and 38 leave them) say nothing about a Move PR.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **The first build in a project filed by plan opens one extra PR first, the Move PR,** and every PR of that plan starts with "Merge the move first" until you merge it. You didn't ask for this directly: it follows from "a PR of its own" and "keeps building on top".
- ⚠ **`check-move` now runs Checks through the project's Run Record runner, in this project too.** It no longer runs unittest itself. Plan 33's sample moves still give the same results.
- ⚠ **In a project like cross-skills-trial, where main has none of the stack's Checks, there is no Move PR:** the move is the first commit of the plan's own branch, and you approve it with the Plan PR.
- ⚠ **Evonics_Gym's own `tests/` folder is not added to the one set.** Only what the old layer run collected moves or is sorted in.
- ⚠ **Moved Checks in other projects keep their Evidence folders** (`verification/evidence/plan-1/…`), unlike this project's, so their helpers need no logic change.
- ⚠ **Closing the Move PR is a question with three answers:** change the move, keep the old way (the plan's own Checks are then filed by plan again, and its PRs redone), or pause the plan.
- ⚠ **After you merge a Move PR, you may be asked once** whether to update files in your folder that git ignores and that name old test paths, such as `.claude/skills/verify-evonics-gym/`.
- ⚠ **Plan 33's "While the PR waits" changes for every later move:** plans are built on top of the move, in the one set, instead of filing the old way.
- `/cross-verification` ships a `pytest` runner and a `node:test` runner next to plan 39's unittest one.
- A ninth outcome, **Expected Red**, for a red Check of a plan not built yet. "Moved, not run" now says what was missing.
- A run that continues a half-built plan whose branch still holds per-plan Checks moves them first, also when main has none.

>Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Three Tasks, one after another.** 41.1 makes the method work in any project and framework, proven on sample moves and on dry runs of local copies of the two real projects. 41.2 makes a build move a project first, with the Move PR and the plan on top. 41.3 handles what happens to a waiting Move PR. Settled Work: the smallest change in each file, plan 33's method kept whole.
- **Results through Run Records.** `check-move` keeps its command line (`check-move <verification home> --before <commit> --table <sorting table> [--plan <n>]`) and its `✓`/`✗` output, and reads results only from Run Records. The sorting table gains two header lines, `Old run: <old whole-layer command>` and `Runner: <runner file>`. The before runs copy the runner into the throwaway worktree of `<commit>` and run twice (`--twice`); the after run is the Layer File's `Run all`. Plan 33's own unittest path is replaced by this, so there is one way.
- **Runners.** `skills/cross-verification/templates/runners/pytest-record-run.py` is a pytest plugin (loaded with `-p`; Python standard library plus pytest); `node-test-record-run.mjs` is a `node:test` reporter (loaded with `--test-reporter`; Node 20+, no dependency). Both follow plan 39's `templates/run-record.md` exactly, listen only, and support `--twice`. A project gets its runner copied in by the move, as plan 39 says for a one-set project with none, and its Layer File's `Run all` uses it.
- **`move.md` gains three sections and changes two.** **Another project:** finding the verification home from the per-plan map; the old whole-layer command from the map; adding the runner first; the naming, helper, fixture, config and Evidence rules of demo 03's spec; labels from a map's "Updated for plan <n>" sections; listing git-ignored files and unbuilt plans that name old paths. **A plan's branch only:** cross-skills-trial's case, a Layer File made on the Plan Branch and the move committed there. **Started by a build:** the brief of Task 41.2's spec and what the Verification Handler returns. **While the PR waits** and **If the PR is closed without merging** are rewritten to say what demo 02 says, and point to `pr-events.md` for what the build does. The eight outcomes gain Expected Red, and "moved, not run" names what was missing (Task 41.1's tree).
- **The diff rule,** in `check-move` and `move.md`: a moved file may change its import lines (Python `import` and `from … import`, JavaScript `import … from` and `require(`), and lines where swapping every moved path for its new one in the old line gives the new line exactly. Anything else is a repair.
- **The trigger** is one new step at the start of `skills/cross-execute/SKILL.md` step 2, "Move old Checks first", that reads what main on GitHub and the plan's branch hold, follows demo 01, and points to `move.md`. The Move PR is opened by the Execution Agent like its other PRs (`opening-a-pr.md`), on `cross/move-checks`, with the body order of Task 41.2's spec. The Plan Branch starts from the move's last commit while the Move PR is open (`new-branch.md`). Plan 36's `templates/pr.md` gains the first line `Merge the move first: #<n>`, before plan 38's first lines.
- **The Move PR's events** are one section, **The Move PR**, in plan 38's `pr-events.md`, which reuses its "Deleting A Branch", "Building On A Waiting PR" and "A PR Closed Without Merging" and copies none of their text. `tools/pr-watch` changes only if it does not already report a PR the run recorded in `prs/`.
- **No plan file is edited by a build.** The Verification Handlers of the plan on top get the sorting table and read any old path their plan names as the new one. The Move PR lists the unbuilt plans that name old paths.
- **Proof.** 41.1: ordinary Checks on the sample moves of `task-1-demos/02-check-move-any-framework.spec.md` and on the two runners (sample projects with one Check per result), then a dry run of `move.md` on a local copy of each real project made with `git clone --no-hardlinks`, `origin` removed, never pushed. 41.2 and 41.3: the four practice runs of `Final Verification`, plus ordinary Checks on fixture repos with a bare `origin` and a fake `gh` for demo 01's other paths. One fresh judge reads every run, because each path has one right answer, and the user reads the results.
- **This plan's own Checks** go in the one set, as plan 33 leaves this project: Areas `cross-verification` (41.1) and `cross-execute` (41.2, 41.3), maps `test/coverage/cross-verification.md` and `test/coverage/cross-execute.md`, fixtures in `test/fixtures/plan-41/`.
- **Guides.** Each Task changes only the part of the guides that describes what it changes: 41.2 `docs/workflow.md` and `docs/branches.md` (the Move PR at the start of a build), 41.3 `docs/when-it-asks-you.md` (the question when the Move PR is closed, and the offer after it is merged).
- **Must-have 6 · The real projects are never touched by this plan's build.** **Verify by:** before and after the build, `git -C <project> status --porcelain`, `git -C <project> for-each-ref` and `git ls-remote origin` give the same output for `~/Evonics_Gym` and `~/Desktop/cross-skills-trial`.
- **Must-have 7 · Copies of the user's projects never leave their computer.** **Verify by:** each dry-run copy has no remote after it is made, and `cross-pr-sandbox` holds only the made-up projects of the practice runs.
- **Must-have 8 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Move your other projects' tests: https://github.com/rosscarmen71/cross-stack/issues/88
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: Move this project's tests: https://github.com/rosscarmen71/cross-stack/issues/82
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [process] The user said, in full: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)", and later "ok i also want you to do Plan: Move your other projects' tests #88, Plan: Builds that solve problems #89, and Plan: PRs without a plan #94". ("folowing" is "following", "tikets" "tickets", "singele" "single", "recomendetions" "recommendations", "parrallel" "parallel".) Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "Move your other projects' tests" (the ticket's name).
- [auto-yes] Does this plan's build move Evonics_Gym and cross-skills-trial? → no: it builds and proves the method and the trigger, and each project moves when the user next builds or continues a plan there (ticket 64 rule 1: "a project they don't touch stays as it is").
- [auto-yes] 🟡 How does `check-move` work for `pytest` and `node:test`? → it reads only Run Records, written by a runner per framework, with `pytest` and `node:test` runners shipped next to plan 39's unittest one; plan 39 joins `Depends-on Plans` (rejected: a parser per framework inside `check-move`, which duplicates what runners already do; running each Check alone and reading its exit code, which is slow and cannot tell a crash from a failure). Guess, no research.
- [auto-yes] 🟡 What happens when main has none of the stack's Checks but a half-built plan's branch has them (cross-skills-trial)? → they move in the first commit of that plan's branch, with no Move PR, and the Plan PR shows the move first (a Move PR exists to keep main's old Checks until a yes, and main has none).
- [auto-yes] 🟡 Which ordinary tests are sorted in? → only those the old whole-layer command collected; Evonics_Gym's own `tests/` stays outside the layer (it was never part of it, and sorting 1,300 tests in is a large extra nobody asked for).
- [auto-yes] 🟡 Where does a moved Check's Evidence go in another project? → it stays where it was, written in the map (moving it would change shared helper logic in code the user doesn't maintain here, for nothing the user sees).
- [auto-yes] How are files, folders and helpers named in other frameworks? → the framework's file pattern plus the plan (`test_plan_1_task1_hub.py`, `plan-1-task-1-filter.test.js`), Area folders with `_`, helpers in `<home>/helpers/plan_<n>/`, fixtures in `<home>/fixtures/plan-<n>/`, and one root `conftest.py` in pytest so the Check files' imports stay as they are.
- [auto-yes] 🟡 What labels do Checks get that a later plan updated (Evonics_Gym plans 3 and 4)? → that plan's label too, with the `moved in` row linking the old map's "Updated for plan <n>" section.
- [auto-yes] Is a red Check of a plan not built yet a bug? → no: a ninth outcome, Expected Red, moved unchanged and counted apart, decided from the plan's baseline (`new`, Task not verified).
- [auto-yes] 🟡 Where are Checks run during a move? → only in throwaway worktrees, before and after, never in the user's folder; a Check that cannot run there because a tool, the network or a git-ignored file is missing is "moved, not run" with the reason (the user's folder may have other changes, plan 38).
- [auto-yes] While the Move PR waits, how is the plan built? → on top of the move, its Checks in the one set, every PR starting "Merge the move first: #<n>" (ticket 64 rule 8 and ticket 88), replacing plan 33's "file the old way" for every later move.
- [auto-yes] 🟡 What is the Plan PR's base while the Move PR is open, and what if it is merged first? → `cross/move-checks`; merged first, it lands in the Move PR, which then holds both, and the chat says so (as plan 38 does for Task PRs on top).
- [auto-yes] 🟡 What does closing the Move PR without merging ask? → change the move, keep the old way (the plan's own Checks filed by plan on a new branch from main, its PRs redone as drafts), or pause the plan; nothing deleted until answered, asked again at the next `/cross-execute` (ticket 64 rule 7, plan 38 rule 17).
- [auto-yes] 🟡 What about git-ignored files in the user's folder that name old paths (`.claude/skills/verify-evonics-gym/`)? → listed in the Move PR, and after the merge the user is asked once whether to update only those path lines in their folder.
- [auto-yes] 🟡 What about approved plans in that project that name old paths? → listed in the Move PR to be corrected before they are built; the plan built on top reads its old paths through the sorting table, so no plan file is edited by a build.
- [auto-yes] Who does the move and who opens the Move PR? → a fresh Verification Handler with `move.md` does the move (only it changes the layer, ADR 0005); the Execution Agent opens the PR as it opens the run's other PRs.
- [auto-yes] Branch and title? → `cross/move-checks`, "Move <project>'s Checks into one set".
- [auto-yes] What if the move cannot be proven? → no Move PR and no Task: the run asks the user, as a dead end, with what failed.
- [auto-yes] 🟡 Does `/cross-verification` used on its own move a project? → no, only a build or a continued plan starts a move (ticket 64: "when the user next builds a plan there"); on its own it keeps the old way, as plan 32 says, except as the first step of better tests in plan 43 (settled after both plans were written in parallel; the user said yes to every recommendation).
- [auto-yes] Hands-off? → the Move PR goes into main, so only the user merges it in both modes (ADR 0039, plan 38's guard).
- [auto-yes] How are the real projects used to prove it? → dry runs on local copies made with `git clone --no-hardlinks`, `origin` removed, never pushed; GitHub practice runs use made-up projects shaped like them in `cross-pr-sandbox`, because Evonics_Gym's code may be private.
- [auto-yes] 🟡 How is it judged? → one fresh judge on the four practice runs and two dry runs, and the user reads the results; no two-judge scoring, because each path has one right answer (as plan 38).
- [auto-yes] Demo menu? → built: a decision tree of when a project moves, a decision tree of what happens while the Move PR waits, and a slide deck of the two real projects before and after, each with its spec; then "enough". Not built: a clickable mock of the Move PR on GitHub (slide 3 already draws it) and a video of a run (there is nothing built to film).
- [auto-yes] Global demos approved as built.
- [auto-yes] Task breakdown? → three Tasks, one after another because they share `move.md` and `skills/cross-execute/SKILL.md`: 41.1 the move works anywhere, 41.2 a build moves the project first, 41.3 while the Move PR waits.
- [auto-yes] Each Task, its demos (a decision tree of the nine outcomes and a spec of `check-move` in 41.1, a spec in 41.2 and in 41.3), and the whole plan approved.
- [auto-yes] Which plans go on `Depends-on Plans`? → 33, 38 and 🟡 39, whose output this plan uses. Plans that only edit the same files go in `[order]`.
- [auto-yes] Permissions? → read-only for the real projects and their repos, copies never leave the computer, practice runs only in the sandbox and a test home, old Checks freezing changed text may be updated.
- [auto-yes] New words? → `Move PR` (new), waiting in `New Words And Decisions`. No new decision record: ADRs 0027, 0039 and 0013 already say it.
- [auto-yes] Plan layout? → the sections of plans 33 and 38 (`Depends-on Plans`, `What Changes From Before`, `New Words And Decisions`), which approved plans 28, 31 and 26 add to the template.
- [demos] The decision-tree pages were filled only in their data block and their paths checked by a script against each tree; the page's own counter was not looked at in a browser, because no browser was opened while writing this plan.
- [facts] Ticket 64 found Evonics_Gym with plans 3 and 4 "marked approved"; on 2026-12-09 both are `done`, `plan/plan-1.md` is gone from the folder and plan 5 is being written. cross-skills-trial's plan 1 Checks exist only on `cross/plan-1`, not on main.
- [order] Built once plans 33, 38 and 39 are in main, and after plans 26, 28, 31, 32, 34, 35, 36 and 40, which change `skills/cross-execute/` or `skills/cross-verification/` files this plan changes. Count each project again when it moves.
- [conflict] Plan 33's answer says this plan "reuses `move.md` and `check-move` as they are". They cannot run `pytest` or `node:test` Checks or allow a JavaScript import line, so this plan extends both, and plan 33's own sample moves must still pass.
- [parallel] Plans for [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) and [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) were written at the same time and may change `skills/cross-execute/` files too; any clash is settled when it is next read, as plan 31 says.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 41.1 | The move works in any project | run `check-move` on pytest and node:test sample moves and watch it catch a lost, renamed or weakened Check, and read the dry-run Move PRs of local copies of Evonics_Gym and cross-skills-trial, each with 0 missing | `plan/plan-41/task-1.md` | `skills/cross-verification/tools/check-move`<br>`skills/cross-verification/playbooks/move.md`<br>`skills/cross-verification/templates/runners/pytest-record-run.py`<br>`skills/cross-verification/templates/runners/node-test-record-run.mjs`<br>`skills/cross-verification/SKILL.md`<br>`test/cross_verification/`<br>`test/coverage/cross-verification.md`<br>`test/fixtures/plan-41/`<br>the Check files that freeze the text of a file above |  | no |
| 41.2 | A build moves the project first | start a build in a project filed by plan and see the Move PR open before any Task, with the plan built on top and its PRs saying "Merge the move first"; and continue a half-built plan whose branch holds old Checks and see them moved in its first commit | `plan/plan-41/task-2.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/cross-execute/templates/pr.md`<br>`skills/cross-verification/playbooks/move.md`<br>`docs/workflow.md`<br>`docs/branches.md`<br>`test/cross_execute/`<br>`test/coverage/cross-execute.md`<br>`test/fixtures/plan-41/`<br>the Check files that freeze the text of a file above | 41.1 | no |
| 41.3 | While the Move PR waits | merge the Move PR, comment on it, move main or close it, say nothing else, and see the plan on top catch up, wait as drafts, or the question asked, with nothing deleted before you answer | `plan/plan-41/task-3.md` | `skills/cross-execute/playbooks/pr-events.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-verification/playbooks/move.md`<br>`tools/pr-watch` (only if it does not report a PR recorded in `prs/`)<br>`docs/when-it-asks-you.md`<br>`test/cross_execute/`<br>`test/coverage/cross-execute.md`<br>`test/fixtures/plan-41/`<br>the Check files that freeze the text of a file above | 41.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution



## New Words And Decisions

### Glossary: Move PR (new)

**Move PR**:
The PR that moves a project's `Checks` filed by plan into the one set, holding only the move. A plan is built on top of it while it waits, and only the user merges it.
_Avoid_: migration PR, test move, layer PR
