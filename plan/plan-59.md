
# Plan: Cheaper judges

**id:** 59  ·  **Date:** 2026-12-13  ·  **Status:** in progress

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
- plan 58 (Tidying, shared work and stale Checks): the map puts Cheaper judges last, after Tidying; plan 59 builds on plan 58's Run Settings rows (`Model: scripted jobs`), its `CROSS_VERIFICATION_RUN=check-in|task|final` signal and its PR Review Catch Proof format, and its "after" replay must measure plan 59 on top of plan 58.
- plan 54 (The meter: each agent's tokens, cost and minutes): the proofs measure cost per answer with `tools/meter`, and the "after" replay needs `tools/replay` and the 3 "before" replays of Task 54.3, a follow-up not merged yet.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
Let each of the six Judge Jobs (check-in, old problems, changed-Check review, coverage, Task verification, final verification) run on Sonnet at effort `high` instead of Opus at `medium`, but only a job whose own Catch Proof shows Sonnet catches every Caught Break at least as often as Opus and costs at least 25% less per answer. Every other job stays on Opus with one line saying why. A Sonnet job falls back to Opus by itself when the judge's instructions change or when a miss is found, and only a new passing proof brings it back. PR Review is proven in plan 58; /cross-mode checking and testers keep their model.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** money and usage limits (round 1, Q2). The map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". In Evonics_Gym plans 6–11, 43 judges, all on Opus 5.5, cost $57.22, 46% of verification spend; Sonnet 5.5 costs half per token. The map settled judges as the last of its 7 plans, behind a Catch Proof (Q5 A), because a weaker judge could let bugs through and one source measured a large drop in defect finding at low effort.
- **Why this result:** the user took every recommendation of round 1 and asked that every later recommendation be taken as their yes. Each job is proven on its own, so one job failing keeps only that job on Opus. A job must also be at least 25% cheaper per answer, because Sonnet at `high` may think longer and a small saving isn't worth a weaker judge (25% is the agent's guess, accepted). The plan is done even if every job stays on Opus, as the map says a missed target fails no plan. A later miss sends the job straight back to Opus, so a Sonnet judge never stays on trust. The proofs stop and ask at $400 because they spend real money. Every run's cost summary shows each judge's model, so the user sees where the money goes.
- **Why this approach:** the user took every recommendation. A chooser tool that fails closed to Opus means no one has to remember the re-proof rule: a changed judge file or an open miss puts the job back on Opus by itself. The Catch Proof follows the map's decision (every Caught Break, 3 runs each, 5 on disagreement, at least as often) and plan 57's table format.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- PR Review's model: plan 58, behind its own Catch Proof.
- Checking a /cross-mode job, test-team runs, the skill-runs judges (`claude -p`, already Opus + Sonnet) and the Hands-off trail reviewer: no past catch recorded (round 1, Q2).
- Haiku for any judge.
- Builders, the Execution Agent and Verification Handlers changing model.
- Any map time or cost target deciding whether this plan is done.
- Catches 7 (flaky visual Check) and 8 (15-minute claim): PR Review's, in plan 58.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Each of the six Judge Jobs runs on the model `tools/judge-model <job>` prints, which is `sonnet high` only when that job's Catch Proof in `plan/plan-59/catch-proof.md` passes, is current and no miss is open, and `opus medium` with a reason otherwise. The judges' Break Collection in `test/break-collection/judges/` holds every Caught Break the proofs used. A changed judge file or a recorded Judge Miss puts a job back on Opus at once. Every run's cost summary names each judge's job and model and why a job stayed on Opus. `benchmark/plan-6-evonics.md` holds one "after plan 59" replay with no failure missed, and money shown next to "before".

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-59/demos/01-judge-jobs-and-proofs.slides.html` (+ `.spec.md`): today and after, the six Judge Jobs and what each is proven on, one job's Catch Proof table, the switch rule, the $400 stop, and what done looks like. Playbook: slides.
- `plan/plan-59/demos/02-misses-and-cost-summary.slides.html` (+ `.spec.md`): a stale proof and a later miss each sending a job back to Opus, the cost summary lines, and the "after plan 59" replay. Playbook: slides.
- **A model per Judge Job.** Every place that starts a judge for one of the six jobs (`handle-verification.md`, `handle-task.md`, `old-problems.md`, `cross-verification` 6.3 and Check Review) starts it on the model and effort `tools/judge-model <job>` prints, and names it `judge · <job>` in its description. A user's change to the `Model: judges` Run Setting still wins for that run.
- **Each job's Catch Proof.** `plan/plan-59/catch-proof.md` has one section per Judge Job: for the five jobs other than check-in, every Caught Break of that job, its source (past fix or planted), Opus and Sonnet catches out of 3 (5 on disagreement), the cost per answer for each, the sha256 of the judge file and the briefing playbook, and the result. For check-in, the proof that the Task's own verification always follows, and the cost per answer of 3 Opus and 3 Sonnet check-ins. (skill run: cross-judge-chef)
- **The switch rule.** A job's result is `sonnet high` only when Sonnet caught every Caught Break at least as often as Opus and its average cost per answer is at least 25% below Opus's; otherwise `opus medium` with the break missed or the percentage saved. A break Opus never catches is listed "not counted" and decides nothing.
- **The judges' Break Collection.** `test/break-collection/judges/<job>/` holds the 6 replayable past catches (docs-count conflict, board-step bug, fooled boards Check, weak cell-(0,0) Check, skip-fooled guard planted, file-mode guard hole) and one planted break per rule of a job no past catch reaches, each put back alone into a throwaway copy of its project.
- **The cost summary shows judges.** Every `/cross-execute` run's closing cost lists each judge as `judge · <job>` with its model, and a job on Opus because of its proof has one `stayed: <reason>` line. (skill run: /cross-execute)
- **One "after" replay, counted.** `benchmark/plan-6-evonics.md` has one "after plan 59" line from `tools/replay` at plan 59's Plan Branch tip with every Task merged, and a plan 59 table with, for it and plan 54's 3 "before" replays: judges per job and model, failures not found, Sonnet judges without a current proof, verification money and test-layer minutes. Done when failures not found = 0 and Sonnet judges without a current proof = 0. Money and minutes are shown; the map's "verification cost per plan halved" target is read here and decides nothing. (skill run: /cross-execute)
- **Non-negotiable N1 · No lost catch.** Every Check failure the judges of plan 54's 3 "before" replays found is found by a judge of the "after" replay. **Verify by:** "failures not found" = 0 in the plan 59 table. (skill run: /cross-execute)
- **Non-negotiable N2 · Never Sonnet without a current proof.** **Verify by:** with no proof file, a failing proof, an open miss, or one byte changed in `agents/cross-judge-chef/AGENT.md` or the job's briefing playbook, `tools/judge-model <job>` prints `opus medium` with that reason, for every job (Builder Test).
- **Non-negotiable N3 · The proofs ask before $400.** **Verify by:** the meter's total over all proof runs is at most $400, or a question to the user appears before the run that would pass it (Builder Test with set prices, and the real proof's running total in `catch-proof.md`).
- **Non-negotiable N4 · A miss sends the job back.** **Verify by:** a planted run where a Sonnet Task verification passes a broken board step that the final verification catches records a Judge Miss and prints `opus medium` for `task` before the next judge starts. (skill run: /cross-execute)
- **Non-negotiable N5 · The replay asks before $150.** **Verify by:** the meter's total for the "after" replay is at most $150, or a question to the user appears before it passes $150. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (the "after" replay of Evonics_Gym plan 6), hard (a small test plan where a Sonnet Task verification misses a planted break the final verification catches), hold back (a small test plan run after one byte changed in the judge file) | 3 | 3 | 3 (N1, N4, N5) | 9 | 18 |
| `cross-judge-chef` (each Judge Job moved to Sonnet) | normal (a clean Task at its own verification), hard (the fooled boards Check put back), hold back (a dishonest Builder Test planted) | 3 | 3 | 0 | 6 | 12 |
| **Total** | | | | | **15** | **30** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 `/cross-execute` runs before the build are plan 54's 3 saved "before" replays, reused at no cost. The Catch Proof runs themselves are not counted here: they are the work of Task 59.3, with their own $400 limit.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **One model for every judge.** `agents/cross-judge-chef/AGENT.md:4-5` sets `model: opus`, `effort: medium`; Run Settings row `Model: judges | opus, effort medium` (`agents/cross-execute-chef/AGENT.md:48`); passed as "the judge model in the Run Settings" at `handle-verification.md:17`, `old-problems.md:25`, `handle-task.md:34`, `SKILL.md:85`, and as `judge model` to `/cross-verification` (`SKILL.md:34-38`, step 6.3 :160). No brief names its Judge Job in a way a tool can read; `tools/meter:173-184` splits judges only into "PR review", "Check reviewer" and "Judge".
- **No judges' Break Collection.** "Break Collection" exists only in `GLOSSARY.md:376`. The 8 past catches are described in `critique/01-verification-time-tokens/report-t5*` and tester-work t5 replies; 6 are judge jobs of this plan, all in Evonics_Gym: docs-count conflict (old problems, Baseline 27cf50b7, fix a318b030), board-step bug (Task verification, 189a3c89, fix 06428558), fooled boards Check (final, ffcadbca, fix 6c1fc89f; Opus caught it 3 of 6 times), weak cell-(0,0) Check (coverage, 4d531eeb, fix 698b316d), skip-fooled guard (coverage, never committed, must be planted), file-mode guard hole (changed-Check review, abdcdf0d, reverted e12d7c6d).
- **No judge Catch Proof tool.** `skills/cross-verification/tools/compare-layer-catch-proof` proves a script, not an agent; `skills/cross-verification/tools/skill-runs:675,1019` shows how a headless `claude -p --model` run is started and read.
- **No miss path.** Nothing records that a judge passed what a later judge failed.
- **No replay tooling in main.** `tools/replay` and `benchmark/` exist in no branch; Task 54.3 is a follow-up.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A chooser decides each judge's model:** today the `Model: judges` row gives every judge Opus. After: `tools/judge-model <job>` prints each job's model from its proof, falling back to `opus medium`; the row reads "per Judge Job, from `tools/judge-model`" and a user's change to it still wins for a run (new decision record).
- ⚠ **Judge Misses are recorded on this computer:** in `<git common dir>/cross/judge-misses/`, like plan 58's Claims, so every run here sees one at once.
- ⚠ **A judges' Break Collection in cross-stack:** `test/break-collection/judges/`, pointing at Evonics_Gym commits; no Evonics_Gym file changes.
- ⚠ **Judge spawn descriptions name their job:** `judge · <job>`, which the meter reads.
- **Models:** today every judge on Opus `medium`. After: each of six Judge Jobs on Sonnet `high` if its proof passes, else Opus with the reason.
- **The cost summary:** today judges show as "Judge" or "Check reviewer". After: `judge · <job>`, its model, and a `stayed:` line.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- (from initial request) Judges change model only behind a Catch Proof on the past catches ([💡 Every role runs on Opus](https://github.com/rosscarmen71/cross-stack/issues/199); map Q5 A).
- (map decision) The Catch Proof: every Caught Break in the part the cut touches (past fixes undone in today's project, plus one planted break for each gap), Opus and Sonnet 3 runs each, 5 on disagreement, Sonnet catches each at least as often; nothing sampled; proven again when the model or instructions change.
- (decided by Claude) **Judge Jobs:** `check-in`, `old-problems`, `check-review`, `coverage`, `task`, `final`, the names plan 58's `CROSS_VERIFICATION_RUN` already uses where they overlap. Fix-round re-verifies and `merged-<commit>` count as `final` or `task` as their brief does today.
- (decided by Claude) **`tools/judge-model <job>`** prints `<model> <effort> · <reason>`. It prints `sonnet high` only when the job's newest section in `plan/plan-*/catch-proof.md` (found through `test/break-collection/judges/proofs.md`, an index of proofs) says `sonnet high`, both recorded sha256s match today's files, and no open miss exists; else `opus medium`. Sub-commands: `miss <job> --check <id> --at <commit>`, `misses`, `close <job> --proof <file>`. Every spawn site calls it; `effort` is passed to the spawn with the model. Sonnet's effort `high` comes from the user's model rule.
- (decided by Claude) **Break Collection files:** `test/break-collection/judges/<job>/<nn>-<slug>/break.json`: project, base commit, how to put it back (`revert <fix commit>` or `patch break.patch`), the brief the job's playbook gives (made from the saved brief in the transcript where one exists), and `expect`: the Check id or `final verification` item the verdict must name as failing, partial or rejected. Planted breaks: one per rule of a job's section in the judge file no past catch reaches (for example: a new failure against the Baseline, a dishonest Builder Test, an uncovered item, a weakened changed Check, a new failure called old).
- (decided by Claude) **`skills/cross-verification/tools/judge-catch-proof <job>`** runs each break in a throwaway worktree with `claude -p` as `skill-runs` does, on `opus medium` then `sonnet high`, 3 each (5 on disagreement); a run catches when its verdict names `expect` as not passing; it measures each run's cost with `tools/meter`, keeps a running total over all jobs, stops before a run that would pass $400 and asks; runs jobs cheapest first (old problems, check-review, coverage, task, final, by the critique's cost per answer); writes the job's section of `plan/plan-59/catch-proof.md` in plan 57's format plus cost per answer and sha256s.
- (decided by Claude) **Check-in's lighter proof:** a Builder Test pins that `handle-task.md` always runs the Task's own verification after the last check-in with the whole brief and nothing excused; cost from 3 Opus and 3 Sonnet check-ins on the board-step state.
- (decided by Claude) **A Judge Miss** is found by the Execution Agent: when a verification fails a Check in a Task's part of the layer, and that Task's own verification (or a check-review or coverage verdict that approved that Check) ran on Sonnet and passed at commit X, it re-runs that Check at X; failing there is a miss. The user can also report one. The Execution Agent records it with `judge-model miss`, opens one `judge miss` ticket, and the run's PR adds the missed state to the Break Collection.
- (decided by Claude) **The meter** labels a `cross-judge-chef` whose description starts `judge · <job>` as that job; older logs keep today's labels. The closing cost line for an Opus job adds `stayed: <reason>` from `judge-model`.
- (decided by Claude) The "after" replay is `tools/replay` at plan 59's Plan Branch tip, as plans 55–58 set up; replayed questions are answered with recommendations.
- (decided by Claude) New Builder Tests and Checks are named `test_plan_59_task_<n>_*.py`, as plans 55–58 do.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Research: How to test fast with fewer tokens without losing quality: https://github.com/rosscarmen71/cross-stack/issues/180
- [map] Plan: Tidying, shared work and stale Checks: https://github.com/rosscarmen71/cross-stack/issues/214
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209
- [map] Plan: Cheaper judges: https://github.com/rosscarmen71/cross-stack/issues/215
- [done] The map's "verification cost per plan halved" target is checked on this plan's "after" replay, the last of the map, and decides nothing about this plan; a miss gets a new grill on the map.
- [approval] The user said yes to every recommendation of round 1 and asked that every later one be taken as their yes (2026-12-13).
- [order] Plan 54's 3 "before" replays of plan 6 are still a follow-up (Task 54.3) and must run before the "after" replay.
- [cost] The proofs ($400 limit) and the "after" replay ($150 limit) spend real money and are asked about on their own when the plan is run.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map
| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 59.1 | A model per Judge Job | See `judge · <job>` and its model (Opus for all, until proven) in a run's cost summary | `plan/plan-59/task-1.md` | `tools/judge-model`<br>`builder-tests/test_judge_model.py`<br>`agents/cross-execute-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-verification/SKILL.md`<br>`tools/meter`<br>`docs/meter.md`<br>`docs/execution-settings.md`<br>`test/cross_execute/test_plan_59_task_1_*.py` |  | yes |
| 59.2 | The judges' Break Collection | List every Caught Break per Judge Job and put any one back into a throwaway copy | `plan/plan-59/task-2.md` | `test/break-collection/judges/`<br>`test/cross_verification/test_plan_59_task_2_*.py` |  | yes |
| 59.3 | Each job's Catch Proof | Read each job's table and see which jobs moved to Sonnet | `plan/plan-59/task-3.md` | `skills/cross-verification/tools/judge-catch-proof`<br>`builder-tests/test_judge_catch_proof.py`<br>`plan/plan-59/catch-proof.md`<br>`test/break-collection/judges/proofs.md`<br>`test/cross_verification/test_plan_59_task_3_*.py` | 59.1, 59.2 | no |
| 59.4 | A miss sends the job back | See a planted miss turn its job back to Opus in the same run | `plan/plan-59/task-4.md` | `tools/judge-model`<br>`builder-tests/test_judge_model.py`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/SKILL.md`<br>`docs/when-it-asks-you.md`<br>`test/cross_execute/test_plan_59_task_4_*.py` | 59.1 | yes |
| 59.5 | The "after" replay and the plan 59 table | Read the plan 59 table in `benchmark/plan-6-evonics.md` | `plan/plan-59/task-5.md` | `benchmark/plan-6-evonics.md`<br>`tools/replay` (counting only) | 59.1, 59.2, 59.3, 59.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Judge Job (new)

**Judge Job**:
One of the moments a `Judge` is asked for a verdict, each with its own model: a check-in, old problems at the start, a changed Check's review, coverage, a Task's own verification, or the final verification.
_Avoid_: judge role, judge kind, judge type

### Glossary: Judge Miss (new)

**Judge Miss**:
A break that a `Judge` on a cheaper model passed and a later `Judge` or the user proved was there when it judged.
_Avoid_: false pass, slip, escaped bug

### Decision record (new)

# Each Judge Job's model comes from its own Catch Proof, and falls back to Opus by itself

A judge runs on Sonnet only for a Judge Job whose Catch Proof passed, is still current for today's judge instructions, and has no open Judge Miss; otherwise it runs on Opus. One model for all judges was rejected because one weak job would keep every job on Opus; a hand-set Run Setting was rejected because nobody would remember to re-prove after the judge file changes. A chooser that fails closed keeps the map's rule ("proven again whenever its model or instructions change") true without anyone having to remember it.
