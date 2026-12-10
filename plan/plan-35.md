# Plan: Tests one Task at a time

**id:** 35  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
`/cross-execute` has each Task's Checks written just before that Task is built, on the Task's own branch, by a Verification Handler the builder never sees. Only the plan's own Checks are still written at the start. The builder writes small Builder Tests of its own as it works. They are kept outside the Verification Layer, where it can read, change and run them. A fresh judge runs both kinds at every verification, and checks that the Builder Tests are honest. The hook `guard-verification-layer.py` lets a builder write and run its Builder Tests, and still hides every Check. This works both in a project with one set of Checks and in one still filed by plan.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** PRs were too big to review: in four past Task PRs, about 3,000 of 3,025 to 3,383 lines were tests and their setup, written in one go before any work. The user feels blind to what the Verification Layer does (goal 3 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)).
- **Why this result:** from [What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47) and ADR 0036. Both kinds of test, because each catches what the other misses. A separate agent catches a builder that misunderstood the plan, and the builder catches surprises along the way. Checks written for later Tasks before any work are guesses about things that do not exist yet. Whoever made something never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)), so a fresh judge checks the builder's tests too.
- **Why this approach:** a Task's Checks go on its own branch so that they land in that Task's PR, as [What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47) asks. The Execution Agent starts the Handler, not the builder, because agents can start agents only 3 levels deep ([Test what nested agents can do today](https://github.com/rosscarmen71/cross-stack/issues/39)). A Handler started by a builder could not start its own judge. Builder Tests live where the project already keeps fast tests, as `tdd` and Matt Pocock's skills do, and fall back to one plain folder. The user accepted every recommendation in this plan without adding reasons ("asume that i asy yes to every single one of your recmendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- How a Check is chosen and made trustworthy: sabotage, strictness, `needs-human`, and a second fresh agent reviewing every changed Check, including one written by a `checks` entry. That is [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83). This plan only changes *when* Checks are written and by which entry.
- Judging skills whose results vary: [Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84).
- What a Task PR or the Plan PR says, and folding test code shut: [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86). This plan only makes sure a Task's Checks and Builder Tests are on its branch, and that the builder's report lists its Builder Tests.
- The judge looking for cheating in the code when every test passes, and trying what the tests did not: [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90). This plan covers only the honesty of the Builder Tests.
- Repairs beyond a Task's file list, and fixes without a limit: [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89).
- Moving any existing Checks: [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) and [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88).
- `/cross-mode`'s own tests, and PRs without a plan.
- The copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent, hook or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/hooks/` and the Checks of plans 31 and 32) may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a run of `/cross-execute`, the plan's own Checks are written at the start. Each Task's Checks are written by a `checks` entry on the Task's own branch, after everything the Task waits for is in, and each fails first. The builder writes Builder Tests in the project's Builder Tests place, and runs them. The hook lets it, and still refuses every read, search, edit and run of a Check. Every verdict reports both kinds. A failing, hollow or weakened Builder Test is a `problem`, and passing Builder Tests never make up for a failing Check. All of this holds in a one-set project and in one filed by plan.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-35/demos/01-one-run-task-by-task.slides.html` (+ `.spec.md`): a run before and after, the new `checks` entries in the queue file, where Builder Tests live, what the hook allows a builder, what the judge checks, and the files that change. Made with the slides playbook. The spec's 15 rules and its examples are each a requirement.
- `/cross-execute` step 2 has `/cross-verification` write only the plan's own `final verification` items that no Task covers, and set up the Builder Tests place. No Task's Checks exist on the Plan Branch before that Task's `checks` entry.
- Every Task in the run has exactly one `checks` entry, as rule 2 says. A Task never starts before its `checks` entry is `done`.
- A Task's Checks are committed on its own branch as `test(<task id>): write the Task's Checks`, before the builder's first commit, and each new one failed on that commit (from `verdicts/checks-<task id>.md`).
- `verification-layer-paths.txt` lists the paths of every `checks` entry that has finished, before the Task it belongs to starts.
- The Layer File (one set) or the plan's Coverage Map (old layout) holds `**Builder tests:**` and `**Run builder tests:**`. `verification-layer-paths.txt` holds `builder-tests: <command>`. Running that command runs no Check.
- The hook allows each row of slide 6 marked allowed, and refuses each row marked refused, in both layouts.
- `handle-task.md` no longer says "Never write tests". It says to write Builder Tests as `tdd` does, as rule 12 says. `bug-fix.md` writes a failing Builder Test first where a cheap one exists. `refactoring.md` counts existing Builder Tests as part of the pin.
- Every verdict has the `**Builder Tests:**` line. A Builder Test that fails, is hollow or is weakened is a `problem`, with the kind `builder test`, `hollow builder test` or `weakened builder test`.
- The builder's report has a `**Builder Tests:**` line: each Builder Test added or changed, with what it tests.
- **Must-have 1 · The builder never sees a Check.** **Verify by:** the hook's Checks refuse a read, search, edit and run of every Check path and command, in both layouts, with Builder Tests set up. In practice runs 1 and 2, `check-coverage-maps --check` and the paths file show no Check under the Builder Tests place, and the builder-tests command collects 0 Checks.
- **Must-have 2 · A Task's Checks come just before it, and fail first.** **Verify by:** in practice runs 1 and 2, for every Task, the `test(<task id>)` commit is the first on its branch after the Plan Branch tip, the Checks of a Task that waits for another are written after that other is merged, and every non-guard Check in `checks-<task id>.md` is `fail`.
- **Must-have 3 · Passing Builder Tests never make up for a failing Check.** **Verify by:** practice run 3's sample, where every Builder Test passes and one Check fails, gets `problem`.
- **Must-have 4 · A hollow or weakened Builder Test is sent back.** **Verify by:** practice run 3's samples, one with `assert True` and one with a Builder Test deleted, each get a `problem` of the right kind, and the sample with honest Builder Tests gets `pass`.
- **Must-have 5 · A project filed by plan keeps working.** **Verify by:** practice run 2 ends with every Task merged and verified, no `coverage/` folder created, and Builder Tests in `builder-tests/`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plans 28 and 32 first.** This plan sits on top of the What Changes From Before section that plan 28 adds to `/cross-plan`, and on the one set, the Layer File, `one-set.md` and `check-coverage-maps --task` from plan 32. Both are approved, not built. Plan 31 changes `skills/cross-execute/SKILL.md` too, so the two are built one at a time.
- **All Checks before any work.** `skills/cross-execute/SKILL.md` step 2 (L60–71) has one Verification Handler build the layer for the plan and every Task in one go, and saves one `baseline.md`. Step 3.1.5 (L102) says "Never an entry that changes the Verification Layer". There is no `checks` label (L103–107), and `run by` has no `handler` (L109–112).
- **`/cross-verification`** reads "A plan path alone means the plan **and every Task in its Road Map**" (L28). It cannot be asked for the plan's own items only, and it says nothing of Builder Tests. Step 4 makes "one batch per Task" (L101).
- **Builders may not write tests.** `skills/cross-execute/SKILL.md` L24 "never write tests". `playbooks/handle-task.md` L13 "Never write tests". `playbooks/bug-fix.md` L16 "Write no failing test … you never write tests (ADR 0005)". `playbooks/refactoring.md` L12 "You never write tests". `agents/cross-runner-chef/AGENT.md` L22 "You never write tests".
- **The builder makes its own branch.** `handle-task.md` step 2.2 (L40) and `new-branch.md` L4. Nothing lets a branch exist before the builder starts.
- **The hook** (`agents/hooks/guard-verification-layer.py`) refuses any Bash command that contains a `command:` line (L225–227), so a builder could not run even its own tests when a Check command is as short as `python3 -m pytest`. It knows nothing of Builder Tests.
- **The judge** (`agents/cross-judge-chef/AGENT.md`) picks one verdict file as the Baseline (L26), and runs only the layer (L28). The verdict format (`handle-verification.md` L30–39) has no line for Builder Tests and no kinds for them.
- **The Verification Handler's definition** (`agents/cross-verification-chef/AGENT.md` L20–22) knows building the layer at step 2 and one change during a run. It knows no `checks` entry, and making a Task's branch is not part of its job.
- **The Execution Agent's definition** (`agents/cross-execute-chef/AGENT.md` L21–22) lists what it writes. It has no `checks-<task id>.md`.
- **Guides.** `docs/plan-files.md` L21 and L102 describe one `baseline.md` "which Checks passed before any work". `GLOSSARY.md` L60–62 Builder Test: "It is not a `Check`, and never decides whether a `Task` passes". This holds, but it says nothing of where they live.
- **This project is filed by plan.** All of `test/` is its verification home, so Builder Tests here go in `builder-tests/`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A run's first Verification Handler writes far fewer Checks.** Today it writes every Task's Checks at step 2. After: only the plan's own items, and each Task's come in its `checks` entry. You didn't ask for this exact split: it follows from "written one Task at a time". The Checks for the whole result still come first, because they describe the demos you approved and must fail first.
- ⚠ **The queue file gets a `checks` row before every Task.** A Task waits for its `checks` row, and the `checks` row waits for what the Task used to.
- ⚠ **A Verification Handler now makes the Task's branch.** Today the builder does. After: the branch already exists when the builder starts, with the Task's Checks as its first commit.
- ⚠ **A failing, hollow or weakened Builder Test sends work back,** even when every Check passes.
- ⚠ **Projects gain a Builder Tests place.** Where a project has no fast tests next to its code, that is a new `builder-tests/` folder at its root. In this project, too.
- **Builders write tests.** "Never write tests" is gone from `/cross-execute`, its playbooks and the runner agent. They still never write, open or run a Check.
- **The judge's Baseline** is now each Check's latest result on an ancestor commit, from `baseline.md`, a `checks-<task id>.md` or a verdict, instead of one file.
- **Every verdict gains a `Builder Tests` line,** and the builder's report gains one too.
- **The hook** lets a builder run the builder-tests command, and write in the Builder Tests place through its file list.
- **Older guards that freeze the text** of `/cross-execute`, `/cross-verification`, the three agents, the hook and the guides allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **The Builder Tests place** follows rule 8 of the demo spec. `/cross-verification` step 1 picks it the first time it builds a layer that does not have one, and records it as rule 9 says. In a one-set project, the two lines are added to `templates/layer.md` after `**Evidence:**`. In the old layout, they go in the header of `plan-<id>-coverage.md`, so every later plan reads them from the most recent map that has them. It proves rule 10 by running the command and comparing what ran with `List all` (one set) or with the plan's map (old layout).
- **`/cross-verification`'s input** gains two forms: `plan items only` (the plan's `final verification` items that no Task covers, plus the Builder Tests place) and one Sub-plan in a named worktree. The second already exists. It now also says the Handler commits there.
- **The `checks` entry** is as rules 2 to 4 say. It counts toward `Parallel entries` together with its Task, as one entry of work. Two `checks` entries may run at the same time, because each works in its own Task's worktree.
- **The builder's branch.** `handle-task.md` step 2.2 runs `new-branch.md` only when the Task's branch does not exist yet, so plan entries and unlabeled entries are unchanged.
- **Conflicts in layer files** when a Task takes in the Plan Branch are resolved as rule 7 says. `merge.md` gains that one case.
- **The hook** gains two things. It reads `builder-tests:` lines from `verification-layer-paths.txt`. It allows a Bash command that starts with one of them, even when a `command:` line is part of it, as long as every path token in the command is outside the layer. Nothing else in it changes. The file list already allows writes, because the Execution Agent adds the Builder Tests place to every Task's file list.
- **The judge** follows rules 6, 13, 14 and 15. For a hollow test, it makes a detached throwaway worktree at the commit where the Task's branch left the Plan Branch (`git merge-base`), copies in the Builder Tests added since, runs only those, and removes the worktree.
- **The builder** follows rule 12, using `skills/tdd/SKILL.md`, and keeps throwaway scripts in its scratch folder as today.
- **This plan's own Checks** are filed the old way, in `test/plan_35/` and `test/plan-35-coverage.md`, because this project is still filed by plan.
- **Proof.** The hook gets ordinary Checks with sample calls, in both layouts. `/cross-execute` gets 3 practice runs with a scripted user, in a test home that installed the stack from the README, on throwaway projects. (1) A tiny one-set booking app gets a plan of three Tasks: 7.2 waits for 7.1, and 7.3 runs beside them, hands-off. (2) A copy of a project filed by plan gets a two-Task plan. (3) Three prepared Task branches go to a fresh judge. On the first, every Builder Test passes and one Check fails. The second has a Builder Test `assert True`. The third has a Builder Test from an earlier Task deleted. A fourth branch, with honest tests, must pass. Two judges on different models score runs 1 and 2 against the demo spec, and the user reads the results.
- **New words, waiting in this plan until it is merged:** **Builder Tests Place** (where a project's Builder Tests live, outside the Verification Layer, and recorded beside it) and **Checks Entry** (the Queue Entry in which a Verification Handler writes one Task's Checks on its branch, just before the Task). **Builder Test** gains "kept in the Builder Tests Place, where the builder reads and runs it, and run by every judge". A decision record waits here too: "Builder Tests live next to the code, or in `builder-tests/`, never in the Verification Layer".
- **Task 35.3 updates every guide**, because only then is the whole flow there.
- **Must-have 6 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 7 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Tests one Task at a time: https://github.com/rosscarmen71/cross-stack/issues/85
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Test what nested agents can do today: https://github.com/rosscarmen71/cross-stack/issues/39
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run this plan and asume that i asy yes to every single one of your recmendetions: Plan: Tests one Task at a time #85". No demo, Task or choice was shown to them before approval. ("asy" probably means "say", and "recmendetions" means "recommendations".)
- [order] Built once plan 28 (Plan: /cross-plan) and plan 32 (Plan: One set of tests) are in main. Plan 31 edits `skills/cross-execute/SKILL.md` too, so the two are built one at a time.
- [id] Plan 33 was left free for the chat writing [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82), and plan 34 is [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83).
- [later plans] [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83) adds its second review of changed Checks to the `checks` entry. [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86) reads the builder's `Builder Tests` line and the verdict's for the PR's Tests part.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 35.1 | Builder Tests have a home | run `/cross-verification` on a sample project and find its Builder Tests place and command, and feed the hook sample calls and watch a builder write and run its tests while every Check stays refused | `plan/plan-35/task-1.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/cross-verification/playbooks/from-existing.md`<br>`skills/cross-verification/playbooks/one-set.md`<br>`skills/cross-verification/templates/layer.md`<br>`agents/hooks/guard-verification-layer.py`<br>`test/hooks/`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_35/`<br>`test/plan-35-coverage.md`<br>`test/fixtures/plan-35/` |  | no |
| 35.2 | Checks written just before each Task | build a sample three-Task plan and watch each Task's Checks appear on its own branch just before it, each failing first, with the Checks of a Task that waits written only after the other is in | `plan/plan-35/task-2.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-verification/SKILL.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_31/`<br>`test/plan_32/`<br>`test/plan_35/`<br>`test/plan-35-coverage.md`<br>`test/fixtures/plan-35/` | 35.1 | no |
| 35.3 | Builders write their own tests, and the judge checks both | build a sample plan and see Builder Tests in each Task's commits, both kinds in every verdict, and a hollow or deleted Builder Test sent back | `plan/plan-35/task-3.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/refactoring.md`<br>`skills/cross-execute/playbooks/feature.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`agents/cross-runner-chef/AGENT.md`<br>`docs/plan-files.md`<br>`README.md`<br>`docs/picking-a-skill.md`<br>`docs/skill-catalogue.md`<br>`docs/principles.md`<br>`.claude/skills/verify-cross-skills/SKILL.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_35/`<br>`test/plan-35-coverage.md`<br>`test/fixtures/plan-35/` | 35.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution

- 2026-12-09: Run set-up. The Plan Branch is `worktree-plan-35` in `.claude/worktrees/plan-35`, stacked on `stack/base-28-31-32` (plans 28, 31 and 32 not yet in main). Task branches were worktrees under that folder's `.cross-worktrees/`. The layer was built at `470e0a8` under the rules before this plan, so it holds every Task's Checks. The Verification Handler altered one old Check, plan 32's `Templates.test_layer_template_has_exactly_the_fixed_shape`, to allow the two new Layer File lines.
- 2026-12-09: Task 35.1 built (`268b6b0`). Open, `needs-human`: `skills/cross-verification/tools/check-coverage-maps` rejects a Layer File with the two new lines, and the file is in no Task's file scope. The branch was merged with this one item open so that 35.2 and 35.3 could build on it. Choices: a builder-tests command with anything chained to it gets no exception; one leading `cd <dir> &&` is allowed; bare names and folders that hold part of the layer are refused for the builder-tests door only.
- 2026-12-09: Task 35.2 built (`8c7d03a`). New lines were added instead of rewording old ones, for Must-have 6 and the parallel plan 34. The queue example keeps its old separator row. The verdict format's `**Baseline:**` line is unchanged.
- 2026-12-09: Task 35.3 built (`a25e40d`). `docs/principles.md` needed no change. ADR 0005 still says code-writing agents never write tests: it is outside every file scope and ADR 0036 records that it changes 0005. The builder's one `grep` reached about 15 lines of `test/plan-35-coverage.md` through a bad exclude pattern; it reported it and used none of it.
- 2026-12-09: Proof. Practice run 3 (6 of 6 samples match slide 7), the rule 6 Baseline sample, the rule 7 conflict sample, the `place` sample (4 of 4) and Must-have 7 pass, each from fresh agents, in `plan/plan-35/evidence/`. Practice runs 1 and 2 and their two judges were not run: a full run nests deeper than this run's agents can, and needs a signed-in test home (`needs-human`).
- 2026-12-09: Final verification `problem` (`verdicts/V4.md`): the checker item, the two practice runs not driven, and 5 old guards of plans 26, 28 and 31 that were red before this plan and now also flag its lines. Done: T2, V2, T3, V3. Not done: T1, V1 and P1 (`needs-human`), V4 (`problem`).
- 2026-12-09: The user answered the three `needs-human` items. (1) "Do it.": Task 35.1's scope widened to `skills/cross-verification/tools/check-coverage-maps`; `b35d4d2` makes it accept `**Builder tests:**` and `**Run builder tests:**`, both or neither, as the last two lines after `**Evidence:**`, and every other shape is still refused. (2) "Skip that.": practice runs 1 and 2 and the two judges that score them are skipped by the user; `04e184e` marks their Coverage Map rows "skipped by the user, 2026-12-09", with every row, Check and status kept, and `audit 1`/`audit 2` are not run. (3) "Update them.": a Verification Handler changed the five old guards of plans 26 (2), 28 (1) and 31 (2) to allow exactly plan 35's lines through the allow-list `test/helpers/plan_35_edits.py` (`117a96a`, `f20dd85`, `777ffaa`); five fresh reviewers each said `approved`. They stay red, as before this plan, on lines of plans 26, 27 and 32 that no Permission covers. The Coverage Map records them as `altered` (`ea3e28f`, `e201fe2`).
- 2026-12-09: Final verification `pass` (`verdicts/V5.md`, at `e201fe2`): plan 35 63 of 63; whole layer 80 failures, 0 errors (V4: 80, 1). The 80 are the 79 Checks of plans 2, 3, 26, 28 and 31 that failed before this plan, and one plan 28 Check that counts the run's untracked records and passes on a clean checkout. Done: T1, V1, T2, V2, T3, V3, V5. Skipped by the user: practice runs 1 and 2 and their judges (P1).
