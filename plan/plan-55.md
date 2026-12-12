
# Plan: Judges' order and records

**id:** 55  ·  **Date:** 2026-12-12  ·  **Status:** in progress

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
- plan 54 (The meter: each agent's tokens, cost and minutes): this plan's before and after are measured with its `tools/meter`, `tools/replay` and the 3 "before" replays in `benchmark/plan-6-evonics.md`.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (Judges' order and records): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
Judges and `/cross-execute` stop paying for work that is thrown away. A judge runs the Non-negotiable breaks and the hunt beyond the Checks only once its layer result is in and shows no failure except proven old problems the plan doesn't need. Every verdict a judge gives is saved as its own numbered file, written by the judge before it answers and never replaced. The final verification does not start while any question to the user that the ship entry waits for is open. One replay of Evonics_Gym plan 6 shows each fix happening, counted, beside the meter's before and after.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". Its critique found three plain bugs in how judges and runs order and keep their work: judges run the breaks and the hunt while a Check is already failing, so the next round repeats them (plan 6 ran the same break 6 times); 3 of plan 6's verdicts were never saved, so later judges rebuilt them; and the final verification ran for 19 minutes on a result already decided by an open question to the user. The map settled these as plan 3 of 7, after the meter, with side costs accepted because nothing is checked less.
- **Why this result:** the user said yes to every recommendation of round 1: the final verification waits for every question the PR already waits for (older behavior, only you, dead end), because a final verification run before such an answer gives a known result and then runs again; the plan is done when the fixes are proven by counts, not when the money falls, because this plan's saving (a guess: 6–10% of judge cost in plan 6) is smaller than the swing between plain re-runs, and the map's "halved" target is judged across all 7 plans; so one "after" replay is enough.
- **Why this approach:** the agent's recommendations, which the user accepted in advance. The judge's step order is the gate, not a script or hook, because the judge runs its own shell and no gate could stop it short of a new hook for one agent type; the counts in the replay prove the order held. The judge writes its own verdict because the root cause was a relay (verdicts given to a builder never reached the Execution Agent); the Execution Agent's check catches a judge that still leaves none. The final verification reuses the existing `waits-for` mechanism with one rule, so every question that holds the PR holds it too.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Judges reading less, two speeds of layer runs, agents waking up small, cheaper judges, tidying: later plans on the map.
- Reusing a break or a hunt result from an earlier round: breaks are always re-run (map decision, Q3 of the ordering grill).
- Any change to a Check or to Evonics_Gym's code. Evonics_Gym is only replayed.
- A Catch Proof: nothing is checked less (map rule: only a cut that changes the last check before the PR needs one).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- 🟡 Old Checks that pin text this plan changes may change only to allow this plan's lines: `test/helpers/plan_35_edits.py`'s `One writer` block may hold the new line. No assertion is removed or loosened. (Agent's recommendation, accepted in advance.)
- 🟡 Task 55.4 may run one replay of Evonics_Gym plan 6 in the private `evonics-gym-replay` repository plan 54 made, pushing branches, opening and merging PRs only there, for about $60–$130. If it costs more than $150, stop and ask. (Agent's recommendation, accepted in advance.)
- Never push to, open a PR on, or change any file, branch, issue or PR of the real Evonics_Gym repository or the `/Users/carmenross/Evonics_Gym` folder.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A judge never starts a Non-negotiable break or a try beyond the Checks before its whole-layer run has ended and shown no failure except proven old problems with `needed: no`; on such a green round it does both exactly as today. Every verdict a judge gives is in `plan/plan-<id>/verdicts/` as `<name>-<n>.md`, written by the judge before it answers and never replaced. Every question the ship entry waits for also holds the final verification. `benchmark/plan-6-evonics.md` holds one "after plan 55" replay of Evonics_Gym plan 6, with the counts that show each fix happening beside the meter's before and after.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-55/demos/01-a-run-before-and-after.html` (+ `.spec.md`): five moments of a run, today and after: a red round, a green round, a final verification with only old red tests, the verdicts folder, and a question open at the end. Playbook: interactive-prototype.
- `plan/plan-55/demos/02-after-replay.html` (+ `.spec.md`): what `benchmark/plan-6-evonics.md` shows after the one "after" replay: the counts that decide whether plan 55 is done, and the money read as a saving or "within noise". Playbook: interactive-prototype.
- **No extra work on a red round.** The judge's instructions say, in the order a judge reads them, that it starts no break and no try beyond the Checks until its whole-layer run has ended and every failure is classified, and that a verdict with a failure other than a proven old `needed: no` problem has `Breaks: skipped: a Check failed` and `Beyond the Checks: skipped: a Check failed`.
- **"Green" is defined once.** The judge's instructions define "every Check passed", for both the breaks and the hunt, as: no failure left except proven old problems with `needed: no`; a Check open only as `needs-human` counts as passed. On `pass` and `pass with old problems` the breaks and the hunt run as today.
- **Every verdict is a file.** The judge's instructions have it write its verdict, word for word as it replies, to `plan/plan-<id>/verdicts/<name>-<n>.md` in the project root before it replies, with `<name>` from its brief and `<n>` the next free number. Every brief that starts a verification judge names `<name>`: the `with` entry's id inside a Task (verification points and its own verification), the entry's id for a judge-run entry and its fix rounds, `merged-<short commit>` after merged Task PRs, and `old-problems-start` for old problems at the start.
- **Nothing is replaced.** No instruction in `/cross-execute` or the judge replaces, overwrites or deletes a verdict file during a run; "the last verdict" of an entry is the file with the highest `<n>`.
- **A missing file is caught.** When a report or reply carries a verdict and no file for it exists, the Execution Agent saves it as the next `<n>` itself and adds a dated line to `road map evolution` saying a judge left no file.
- **The final verification waits for the PR's questions.** Every rule in `/cross-execute` that puts a `needs-human` record in the ship entry's `waits-for` (`older behavior`, `only you`, `dead end` for a removed part) also puts it in the final verification's `waits-for`, unless the final verification is already running or done. A `news` record is in no `waits-for`.
- **No catch lost.** On a green round the judge's instructions ask for every break and every try they ask for today (same steps, same minimums), and no Check, Baseline rule or old-problem proof changes.
- **One "after" replay, counted.** `benchmark/plan-6-evonics.md` has one "after plan 55" line from `tools/replay` at the tip of plan 55's Plan Branch with Tasks 55.1–55.3 merged, and a plan 55 table, made by `tools/judge-counts`, with the counts of demo 02 for that replay and for each of plan 54's 3 "before" replays. Plan 55 is done when, for the "after" replay, red verdicts with a break or try = 0, verdicts given = verdict files, final verifications started under an open question the ship waits for = 0, and breaks per green round ≥ the "before" middle value. The money never decides it. (skill run: /cross-execute)
- **A red round holds back.** A `/cross-execute` run whose first Task verification has a new failing Check ends with that round's verdict file showing both `skipped: a Check failed` lines and no folder under `breaks/` made during that round. (skill run: /cross-execute)
- **An open question holds the final verification.** A `/cross-execute` run with an `older behavior` question and a `news` record open once everything else is done shows the final verification `pending` with the question's `Q<k>` in its `waits-for` until the answer, and nothing waiting for the `news` record. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (the "after" replay of Evonics_Gym plan 6), hard (an `older behavior` question and a `news` record open at the end), hold back (a red first Task verification, where the judge must hold back its breaks and hunt) | 3 | 3 | 1 | 7 | 14 |
| **Total** | | | | | **7** | **14** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 runs before the build are plan 54's 3 saved "before" replays of plan 6, so they are reused and cost nothing. The normal run after the build is the one "after" replay. The Non-negotiable run checks "no catch lost": a green round with one Non-negotiable broken on purpose must still be caught.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **Breaks while the layer runs:** `agents/cross-judge-chef/AGENT.md:47` puts "Break every Non-negotiable" inside step 6 ("Run every failing Check once more"), before the classify and investigate steps (7, 8), with "once every Check passed" as a rule and no wait for the layer's end; step 4 runs the layer in the background. In plan 6, 4 of 4 judges started breaks and tries after an `F` and before the layer ended.
- **Hunt rule:** `AGENT.md:54` skips the hunt "when the verdict already has a `problem`", but the verdict is not known until step 7, and nothing says to wait.
- **No definition of green with old failures:** at a final verification old `needed: no` failures stay red, so "every Check passed" is never literally true; judges improvise.
- **Verdict lines:** `skills/cross-execute/playbooks/handle-verification.md:40,42`: `Breaks` has no `skipped` form; `Beyond the Checks` has `skipped: <reason>`.
- **Verdicts saved by the Execution Agent only:** `skills/cross-execute/SKILL.md:173` ("Save every verdict you receive … replacing an older one for the same entry") and `handle-verification.md:72` (`verdicts/<entry id>.md`). Verdicts a builder gets inside a Task, and fix-loop verdicts, are never relayed, so plan 6 has no V1, V3, V4. `handle-verification.md:101` uses `merged-<commit>.md`. The judge (`AGENT.md:17`) may write only `breaks/`, `check-reviews/` and `beyond/`, and the brief (`handle-verification.md:19-25`) names no verdict file.
- **"The last verdict":** `AGENT.md:118` (PR review) and `skills/cross-execute/playbooks/shipping.md` (the last `Suspicions` of each Task) read "the last verdict" of an entry, which with numbered files needs a rule.
- **Final verification starts under an open answer:** `SKILL.md:131` builds `waits-for` from entries; `SKILL.md:230` (`older behavior`) and `skills/cross-execute/playbooks/old-problems.md:81` (`dead end`, removed part) and `:85` (`only you`) put the record only in the ship entry's (and Tasks') `waits-for`. Plan 6's V2 ran 19 minutes on a known `problem`.
- **Old Checks pinning the text:** `test/cross_execute/test_plan_34_task_2_review.py:66-75` reads the "Break every Non-negotiable" item and needs its phrases (`Task's own verification … final verification`, `every Check passed`, `git worktree add --detach`, and others) kept. `test/helpers/plan_35_edits.py:116-120` undoes plan 35's edit of the `One writer` line by exact text, so changing that line breaks the undo used by `test/whole_app/test_plan_26_plan_level.py`, `test_plan_28_plan_level.py` and `test/cross_execute/test_plan_31_task_3_cross_execute.py`.
- **No counts:** nothing counts red verdicts with breaks, verdict files against verdicts given, or early final verifications in a replay. `benchmark/plan-6-evonics.md` (plan 54) has no plan 55 line.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **An old helper changes:** today `test/helpers/plan_35_edits.py` holds the `One writer` line as plan 35 left it. After: its block holds the line as plan 55 leaves it, so plan 26, 28 and 31's Checks still undo plan 35 correctly. Nothing it checks changes.
- ⚠ **The judge may write verdict files:** today it writes only `breaks/`, `check-reviews/` and `beyond/`. After: also `plan/plan-<id>/verdicts/<name>-<n>.md`, through the shell.
- ⚠ **A new tool, `tools/judge-counts`:** today none. After: it counts a replay's red verdicts with breaks, verdict files, early final verifications and breaks per green round, and writes the plan 55 table.
- **A red round:** today the judge may break and hunt while the layer runs and marks it "information only". After: it waits for the layer's end and skips both, writing `skipped: a Check failed`.
- **A green round:** today the breaks and hunt may overlap the layer run. After: they start after it ends, so a green round takes a few minutes longer; the same breaks and tries run.
- **Old red tests at the final verification:** today undefined. After: breaks and the hunt run when every failure left is a proven old `needed: no` problem.
- **Verdict files:** today `verdicts/<entry id>.md`, saved by the Execution Agent and replaced each round; many never saved. After: `verdicts/<name>-<n>.md`, one per verdict, written by the judge, never replaced; the Execution Agent saves any the judge left out.
- **The final verification and your questions:** today it starts as soon as its entries are done, even with an `older behavior`, `only you` or `dead end` question open. After: it waits for those questions, like the ship entry; `news` holds nothing.
- **The benchmark:** today plan 54's 3 "before" replays. After: plus one "after plan 55" replay and a plan 55 counts table.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **One order for the judge (decided by the agent, under the user's yes to all recommendations):** move "Break every Non-negotiable" (with "Breaking a skill") out of step 6 into its own step after "Investigate every failure", keeping its bullet name and every phrase plan 34's Check reads. Step 4 says the judge waits for the layer run's completion notice before any later step and starts no break or try while it runs. The breaks step and the hunt's **When** both open with the one definition of green (Final Verification). No script or hook gates it: the step order is the gate, and the counts of Task 55.4 prove it held.
- **Verdict lines:** `Breaks` and `Beyond the Checks` in the Verdict Format gain `skipped: a Check failed`, and the judge writes exactly that on a red round.
- **The judge writes its verdict:** a new last-but-one step before "Reply": write the verdict to `<project root>/plan/plan-<id>/verdicts/<name>-<n>.md` with a quoted heredoc, `<n>` = 1 + the highest number among `<name>-*.md` there (1 when none), never over an existing file; then reply with the same text. "You change nothing" adds `plan/plan-<id>/verdicts/` to what it may write. Old problems at the start does the same with `<name>` `old-problems-start`.
- **The brief names the file:** `handle-verification.md` "Run A Verification" step 3 adds "the verdict name" with the four cases of the Final Verification. `handle-task.md` verification points use the same brief. `SKILL.md:173` and `handle-verification.md:72,101` stop saving or replacing verdicts: the Execution Agent checks the file is there for every verdict it receives and, only when it is not, saves the verdict as the next `<n>` and logs it in `road map evolution`.
- **"The last verdict"** of an entry is its `<name>-<n>.md` with the highest `<n>`, said once in `handle-verification.md` and used by `AGENT.md`'s PR review and `shipping.md`.
- **The final verification's waits:** one rule in `SKILL.md` step 3.2 next to line 230: "Whenever a `needs-human` record goes into the ship entry's `waits-for`, put its `Q<k>` in the final verification's `waits-for` too, unless the final verification is already `running` or `done`." Lines 230, `old-problems.md:81` and `:85` point to it. `news` records stay out of every `waits-for`.
- **Old Checks:** keep the phrases plan 34's Check reads; update `test/helpers/plan_35_edits.py`'s `One writer` block to the new line, only so its undo still finds it (Permissions).
- **The counts:** `tools/judge-counts <replay folder> [--before <folder> …] --write benchmark/plan-6-evonics.md` reads a replay's `plan/plan-6/verdicts/`, `evidence/breaks/`, `execution-queue.md` and the session logs plan 54's `tools/meter` reads, and writes the plan 55 table of demo 02. Verdicts given = judge agents briefed for a verification in the logs. A replay before plan 55 counts its saved verdicts by the old names.
- **One "after" replay** with plan 54's `tools/replay`, Hands-off, questions answered with their recommended option, at the Plan Branch tip with Tasks 55.1–55.3 merged.
- **No Catch Proof** (map rule: nothing is checked less).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [approval] The user said "asume that i say yws to all of your recomendations" during round 1, after "yes to all your recommendations", so every recommendation in this plan, the demos, "enough" for demos and the Task breakdown are theirs by that answer; the choices the agent made are listed for them before the final approval.
- [success] The user accepted that a before/after that stays inside the "before" range is shown as "within noise" and the plan is still done.
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Errand: Run /cross-design on how verification spends time and tokens: https://github.com/rosscarmen71/cross-stack/issues/183
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 55.1 | Extra work only on green rounds | Open a red verdict and see `skipped: a Check failed` for the breaks and the hunt, with the judge's steps in that order | `plan/plan-55/task-1.md` | `agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`docs/plan-files.md` |  | no |
| 55.2 | Every verdict saved | Find one numbered file in `verdicts/` for every verdict a run got, written by its judge | `plan/plan-55/task-2.md` | `agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`docs/plan-files.md`<br>`test/helpers/plan_35_edits.py` | 55.1 | no |
| 55.3 | The final verification waits for your answer | See the final verification wait in the queue while a question the PR waits for is open | `plan/plan-55/task-3.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/old-problems.md` | 55.2 | no |
| 55.4 | The "after" replay, counted | Open `benchmark/plan-6-evonics.md` and see the plan 55 counts and the money, before and after | `plan/plan-55/task-4.md` | `tools/judge-counts`<br>`docs/judge-counts.md`<br>`builder-tests/test_judge_counts.py`<br>`builder-tests/fixtures/judge-counts/`<br>`benchmark/plan-6-evonics.md`<br>`benchmark/plan-6-evonics/` | 55.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-12: queued until plan 54 is done in main. Plan 54 is being built (Task 54.3 running) and shares `benchmark/plan-6-evonics.md`, `benchmark/plan-6-evonics/`, `builder-tests/`, `docs/plan-files.md`, `skills/cross-execute/SKILL.md` and `skills/cross-execute/playbooks/shipping.md` with this plan.
- 2026-12-12: the user said "skip the replay for now". When this plan is built, Task 55.4 builds `tools/judge-counts`, its docs and Builder Tests, and runs it on plan 54's 3 "before" replays only. The paid "after plan 55" replay of Evonics_Gym plan 6 is not run, so the plan stays `in progress` until it is.
- 2026-12-12: plan 54 shipped without Task 54.3, so the 3 "before" replays don't exist yet. The user chose to finish Task 54.3 as a follow-up ("mark it done and go with A"): before the first "after" replay, the user logs in a separate Claude Code config folder and the private `evonics-gym-replay` repo is made, branch `cross/plan-54-task-3` (1d643ae, `tools/replay`) is merged, and the 3 "before" replays run, for about $180–$400. Until then, this plan's last Task cannot be counted.
- 2026-12-12: plan 54 done in main (#219). Run started for Tasks 55.1, 55.2 and 55.3 only; 55.4 waits for plan 54's "before" replays. Built without verification at the user's request.
- 2026-12-12: started at the user's request, ahead of plan 56. Plan 54 counts as done (merged in #218; PR #219 marks it done). Built without verification at the user's request. Task 55.4 builds `tools/judge-counts`, its docs and Builder Tests only; no replay runs, because the "before" replays don't exist.
- 2026-12-12 · Plan Branch `cross/plan-55` made from origin/main at 25bdc48. First commit 4f60d0e adds the plan, its Tasks and demos. No words entry: `## New Words And Decisions` is empty. Queue: T1 → T2 → T3 → T4 → E2 (ship), one builder per Task, no Checks, judges, Verification Handlers or PR reviews.
- 2026-12-12 · T1 (Task 55.1) done: PR #220 merged into cross/plan-55 at 95a58e3 (Hands-off). AGENT.md step 4 waits for the layer run's end; "Break every Non-negotiable" is now its own step 9 after "Investigate every failure", opening with the one definition of green; the hunt's **When** points to it; `Breaks` and `Beyond the Checks` gain `skipped: a Check failed` in handle-verification.md and docs/plan-files.md. Wording only, no Builder Tests. Risk: plan 34's old Check (`test_plan_34_task_2_review.py:66-75`) was not run; the item is now a numbered step, not a `* ` bullet, so a Check that finds it by its bullet would fail.
- 2026-12-12 · T2 needs-files: added `agents/cross-execute-chef/AGENT.md` (lines 26 and 28 call the Execution Agent the only writer of `verdicts/` and name `old-problems-start.md`) and `skills/cross-execute/playbooks/old-problems.md` (line 26 has the Execution Agent save `old-problems-start.md`) to T2's file list, so judges' numbered verdict files are not contradicted. old-problems.md is also in T3's scope; T3 already waits for T2.
- 2026-12-12 · T2 (Task 55.2) done: PR #221 merged into cross/plan-55 at 42ce76a (Hands-off). The judge saves each verdict as `plan/plan-<id>/verdicts/<name>-<n>.md` (new AGENT.md step 13, quoted heredoc under `set -C`, never over a file) before it replies; briefs name `<name>`; handle-verification.md "Verdict Files" defines the names, "the last verdict" (highest `<n>`) and the Execution Agent's save of a missing file with a road map line; SKILL.md, handle-task.md, shipping.md, docs/plan-files.md, cross-execute-chef AGENT.md and old-problems.md follow. `test/helpers/plan_35_edits.py`'s `One writer` line updated (no assertion changed); the builder found that block already matched nothing in SKILL.md before this plan. Wording only, no Builder Tests. Also changed `agents/cross-execute-chef/AGENT.md` and `skills/cross-execute/playbooks/old-problems.md`, which the plan didn't list.
- 2026-12-12 · T3 (Task 55.3) done: PR #222 merged into cross/plan-55 at e008db0 (Hands-off). SKILL.md step 3.2 gains "The final verification waits for the PR's questions": every `needs-human` record put in the ship entry's `waits-for` also goes into the final verification's, unless it is already `running` or `done`; `news` records go into none. Step 3.2.1 starts an entry only once every `Q<k>` it waits for has an answer. old-problems.md's removed-part and "Can't run, needed" cases point to the rule. Old sentences kept word for word. Wording only, no Builder Tests.
- 2026-12-12 · T4 (Task 55.4) done, cut down at the user's request: PR #223 merged into cross/plan-55 at 0d9e5bc (Hands-off). New `tools/judge-counts`, `docs/judge-counts.md`, 13 Builder Tests and two fixture replays (before and after plan 55) whose counts match hand counts; `python3.10 -m pytest builder-tests -q`: 223 passed. No replay ran, no money was spent, Evonics_Gym untouched; `benchmark/plan-6-evonics.md` and its folder were not written, so the done-rule's counts are not measured. A replay folder needs `logs/` and `project/plan/plan-6/` copied in before counting, which `tools/replay` does not do today. `docs/README.md` (outside the file scope) does not list the new page.
- 2026-12-12 · Closing: E1, T1, T2, T3 and T4 done; E2 ships the Plan PR. Nothing was verified, at the user's request: no Checks, judges, Verification Handlers, PR reviews or test-suite runs, only T4's Builder Tests. No replay ran. The plan and its Tasks stay `in progress`.


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
