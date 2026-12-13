
# Plan: The judge compares by tool and reads less

**id:** 57  ·  **Date:** 2026-12-12  ·  **Status:** in progress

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
- plan 54 (The meter: each agent's tokens, cost and minutes): the "after" replay uses its `tools/meter`, its `tools/replay` and the 3 "before" replays of Task 54.3, which is not merged yet (no `tools/replay` or `benchmark/` in main today).
- plan 55 (Judges' order and records): plan 57 builds on its numbered verdict files (`verdicts/<name>-<n>.md`, "the last verdict") and its green-round gate for breaks and the hunt.
- plan 56 (Agents wake up small): the map puts plan 57 after it, so plan 57's "after" replay measures this plan's change on top of plan 56's.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
Judges stop doing by hand, and again, work a tool or an earlier proof already did, while every Check still runs at every verification and the last check before every PR stays whole. A compare tool, not the judge, sorts every Check as passed, old failure or new failure, and proves with a Catch Proof that it misses nothing a past judge caught. Judges cite an earlier proof of an old failure when Check, Baseline and message are identical, and always re-run breaks. Fix loops carry every proven trick forward as a runnable file and settle by round 3, and a PR reviewer's disputed line is deleted, not reworded; at the limit, the user is asked. At check-ins the judge reads the tool's lines, the last verdict and what changed since; at a Task's end and before the PR it reads everything. On one "after" replay of Evonics_Gym plan 6, each change is seen happening, every "went wrong" count is 0 and the compare tool passes its Catch Proof; minutes and money are shown next to "before" and decide nothing.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". Its critique found the whole ~3-minute layer re-run at every verification point (plan 6: 18–25 times, about 68 minutes, with 8 slow Checks 78% of each run); judges comparing about 175 Checks with the Baseline by hand in big Opus contexts (the 12 costliest judges are 57% of judge cost, at 28–114 turns); judges re-proving the same 9 old failures on a Baseline that never moved, and the same break on the same commit; and fix loops that start from nothing each round (plan 7's coverage judges were 79% of its judge cost; the Move PR took 9 review rounds, 3 hours and about $10.50). The map settled these as plan 5 of 7 (Q2 A, Q3 A, Q4 A of the ordering grill).
- **Why this result:** the user said yes to every recommendation of rounds 1 and 2, and the map then dropped two speeds (decided again on 2026-12-12): on a 348 s Evonics_Gym run, 7 Checks that cannot be skipped take 75% of the time, and two speeds touches only 7 of plan 6's 25 whole runs, so it would save about 10–20% of test minutes (a guess) for the hardest part to build. Counts decide and money is shown, the same rule as plan 55, because a missed map target never fails a plan: the minute target is checked after the Tidying plan and the cost target after the Cheaper judges plan. A disputed PR line is deleted rather than reworded, because each rewrite brought a new unproven claim (Move PR rounds 4–6). The judge reads less only at check-ins, so the last check before the PR keeps its full read and needs no Catch Proof beyond the compare tool's. A Run Record the tool cannot read, or a pass on retry, always falls to the safe side.
- **Why this approach:** saved tricks and proofs live in the plan's own folder so the user can open and run a trick, and a stuck-loop question points to a file they can see (how, round 1 Q1). Review loops get a limit while fixes keep none, because a review loop has no cause to prove and each rewrite brought a new unproven claim (the new decision record). The user took every other recommendation of the how rounds without further reasons.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Visual Checks fetching only changed pages, `screen_free` running once per layer run, one claim per shared job, retiring stale Checks, scripted jobs on Sonnet: the tidying plan, next on the map.
- Any judge changing model: the "Cheaper judges" plan, behind its own Catch Proof.
- Reusing a break result: breaks are always re-run (map, Q3 A).
- Running only some Checks at check-ins or fix rounds ("two speeds"): dropped by the map on 2026-12-12; every verification runs the whole layer, as today.
- Any map time or cost target: checked after the Tidying and Cheaper judges plans, never here.
- Changing any Check or Evonics_Gym's code. Evonics_Gym is only replayed.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Task 57.3: it may only add `plan/*/layer/` to what `agents/hooks/guard-verification-layer.py` hides; it changes nothing else the guard allows or refuses.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Every verification still runs the whole layer, as today. A compare tool next to `show-layer` sorts every Check as `pass`, `old` or `new`, and has passed a Catch Proof on every Caught Break in what it does. Judges start from its lines, read only the tool's lines, the last verdict and the diff since it at check-ins, read everything at a Task's end and before the PR, cite an old failure's proof only on an identical Check, Baseline and message, and always re-run breaks. Fix loops save every proven trick as a runnable file that every later judge re-runs first, settle by round 3, and at the `fix attempts` limit ask the user with the trick's command; a PR reviewer's disputed line is deleted, never reworded. `benchmark/plan-6-evonics.md` holds one "after plan 57" replay with every deciding count at 0, the Catch Proof's result, and minutes and money shown next to "before".

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-57/demos/01-a-run-today-and-after.html` (+ `.spec.md`): six moments of plan 6's run, today and after: a check-in, a test-writer fix round, old failures, a stuck loop asking the user, PR review, and a Task's end and the final check. Playbook: interactive-prototype.
- `plan/plan-57/demos/02-after-replay.html` (+ `.spec.md`): the plan 57 table in `benchmark/plan-6-evonics.md` after the "after" replay, the counts that decide whether plan 57 is done, minutes and money shown, and the compare tool's Catch Proof. Playbook: interactive-prototype.
- `plan/plan-57/demos/04-compare-tool.html` (+ `.spec.md`): what the judge starts from, the tool's edge cases, and its Catch Proof table. Playbook: interactive-prototype.
- **Every Check still runs.** Every verification point and fix round runs the whole layer, as today; nothing in this plan skips a Check or reuses a result.
- **The compare tool's lines.** For any Run Record, the tool prints the Baseline and where it came from, how many Checks ran, the counts of `pass`, `old` and `new`, one line per Check that is not `pass`, and the Layer Snapshot line, as demo 04 shows. `could-not-run` and `untrusted` are `new` and count as `fail`; a Run Record it cannot read makes every Check `fail`.
- **The compare tool's Catch Proof.** Every Caught Break in what the tool does (each saved verdict's failures in Evonics_Gym and cross-stack, plus planted breaks for every edge case of demo 04 no saved verdict reaches) is replayed 3 times, and the tool gives the judge's answer all 3 times for every one. Its table is in the Plan PR and under the plan 57 table. One miss rejects the tool, and judges keep comparing by hand.
- **The judge starts from the tool.** At every verification, the judge's instructions have it start from the compare tool's lines and investigate every `new` line itself, never comparing Checks with the Baseline by hand unless the tool made every Check `fail`.
- **The judge reads less at check-ins only.** At a check-in or fix round the judge is given the tool's lines, the last verdict of the entry and the diff since that verdict's commit. At a Task's own verification and the final verification it is given everything it is given today.
- **Old failures cited, breaks re-run.** A judge cites a saved proof of an old failure only when the Check, the Baseline commit and the failure message are all identical; any other old-looking failure, and any Check added this run, is proven again on the Baseline worktree. Every break is re-run at every verification that runs breaks.
- **Tricks carried forward.** Every fooling trick a coverage judge proves is saved as a runnable file under `plan/plan-<id>/layer/breaks/<task id>/`, and every later judge of that loop runs every saved trick before it looks for new ones. A saved trick whose Check was deleted is reported as no longer applying.
- **Loops settle.** From round 3, a point argued twice with no new run behind it is dismissed with the reason. A loop ends on a round with no new proven trick and every saved trick caught. At the `fix attempts` limit (a Run Setting, 3 more judges by default), a proven trick still uncaught goes to the user as today's open-dispute question with the trick's command added.
- **PR lines deleted, not reworded.** When a PR reviewer disputes a line, the builder deletes it; the next fresh reviewer gets every earlier disputed line; at the `fix attempts` limit the user is asked.
- **A stuck loop asks you.** A `/cross-verification` run whose coverage judges keep proving one uncaught trick stops at the `fix attempts` limit and returns the dispute open, with the trick's file and command. (skill run: /cross-verification)
- **One "after" replay, counted.** `benchmark/plan-6-evonics.md` has one "after plan 57" line from `tools/replay` at the tip of plan 57's Plan Branch with every Task merged, and a plan 57 table with the counts of demo 02 for it and for each of plan 54's 3 "before" replays. Plan 57 is done when, for the "after" replay, old proofs cited on a changed message, saved tricks not re-run, loops past the limit without asking, disputed PR lines reworded, and failures not found all = 0, and the Catch Proof passed. Whole-layer runs, test minutes and money are shown and never decide. If the replay would cost more than $150, it stops and asks. (skill run: /cross-execute)

- **Non-negotiable N1 · No lost catch.** Every Check failure that the judges of any of plan 54's 3 "before" replays found is found by a judge of the "after" replay. **Verify by:** "failures not found" = 0 in the plan 57 table. (skill run: /cross-execute)
- **Non-negotiable N2 · The compare tool misses nothing.** One Caught Break answered differently from the judge in any of its 3 runs rejects the tool, and judges keep comparing by hand. **Verify by:** the Catch Proof table shows every Caught Break matched 3 of 3.
- **Non-negotiable N3 · Every Check still runs.** Every layer run at every verification point and fix round runs every Check. **Verify by:** every Run Record of the "after" replay lists as many Checks as the Layer File (175 of 175 in Evonics_Gym). (skill run: /cross-execute)
- **Non-negotiable N4 · The last check before a PR reads everything.** A Task's own verification and the final verification give the judge everything today's brief gives, plus the tool's lines. **Verify by:** those briefs in the "after" replay hold every item of today's brief. (skill run: /cross-execute)
- **Non-negotiable N5 · Breaks are always re-run.** No verdict cites an earlier break's result. **Verify by:** every verdict of the "after" replay that runs breaks shows each break's own command and output from that verification. (skill run: /cross-execute)
- **Non-negotiable N6 · The tool fails closed.** A Run Record that is missing, cut short or not valid makes every Check `fail`, and the tool exits 2. **Verify by:** the Catch Proof's planted truncated Run Record gives `ALL FAIL` 3 of 3.
- **Non-negotiable N9 · The replay asks before $150.** The "after" replay asks the user before its meter total passes $150. **Verify by:** the meter's total for the replay is at most $150, or a question to the user appears before it passes $150. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (the "after" replay of Evonics_Gym plan 6), hard (a check-in whose Run Record the compare tool cannot read), hold back (a PR reviewer disputing the same line twice, up to the limit) | 3 | 3 | 5 (N1, N3, N4, N5, N9) | 11 | 22 |
| `/cross-verification` | normal (Checks for a one-Task plan with one coverage dispute), hard (a round-2 judge whose saved trick's Check was deleted), hold back (a trick no fix catches, up to the limit) | 3 | 3 | 0 | 6 | 12 |
| **Total** | | | | | **17** | **34** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 `/cross-execute` runs before the build are plan 54's 3 saved "before" replays of plan 6, reused at no cost. The 3 `/cross-verification` runs before the build are new. The 5 Non-negotiable runs of `/cross-execute` each try to break one rule on a small one-Task plan, not a full replay of plan 6.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **The judge compares by hand.** `AGENT.md:35` (Pick the Baseline by ancestry from `baseline.md`, `checks-<task id>.md` and verdicts), `:44-46` (compare, re-run failures once), `:47-49` (classify). No code joins these sources. `show-layer`'s `read_baseline` (`:372-402`) parses failing names and Area counts only, ignores `Commit:`, and its names do not match Evonics_Gym's Run Record ids (plan 7's 22 failing names matched none). `show-layer` has no Checks of its own.
- **Old proofs are free text.** A proof lives only in a verdict's failure block (`old: yes · proof: <command> → <output>`, `AGENT.md:85,94`); nothing is keyed by Check, Baseline commit and message, so nothing can be cited.
- **Tricks vanish.** Breaks are saved under `<evidence folder>/breaks/<non-negotiable>/` only by a verification judge's step 9 (`AGENT.md:51`); the coverage judge (`cross-verification/SKILL.md` 6.3) saves none, and a later judge rebuilds them. The Evidence folder is git-ignored and per worktree, so a file saved there is not seen by a judge in another worktree.
- **Fix-loop limits.** `/cross-verification`'s `fix attempts` (default 3, `SKILL.md:36,38,76,165`) is the only limit and is no longer passed by `/cross-execute` (`SKILL.md:85`). `/cross-execute`'s fix loops have no count by ADR 0033 (`handle-task.md:80`), and so do PR Reviews in `/cross-execute` (`opening-a-pr.md:20`, `handle-task.md:109`, `shipping.md:15`), `job-pr` (`SKILL.md:46`, "no limit … ADR 0033"), `/cross-mode` and `/cross-map`.
- **PR Review starts from nothing.** Each send-back replaces `pr-review.md` (`handle-task.md:109`, `shipping.md:15`), so the next reviewer never sees earlier `Broken:` lines; `Broken:` names a rule and a line or file, not the line's text (`AGENT.md:147`, pinned by `test_plan_36_task_1_template_and_review.py:283-309`).
- **The judge's brief has no tool lines, last verdict or diff.** `handle-verification.md:19-26`; the judge finds the Baseline and verdicts itself.
- **Two old Checks look stale:** `test_plan_34_task_2_review.py:174,224` pin "fix attempt" wording that commit `fb5765c` removed (not run).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A new hidden folder per plan:** today saved breaks live only in a worktree's Evidence folder. After: `plan/plan-<id>/layer/` holds tricks and proofs, git-ignored, and the guard hides it from builders in every plan.
- ⚠ **`/cross-execute` gets `fix attempts` back as a Run Setting:** today it has none (ADR 0033). After: 3 by default, for review loops only.
- ⚠ **Older Checks change:** `test_plan_32_task_3_readers.py`, `test_plan_34_task_1_skill.py`, `test_plan_34_task_2_review.py` and `test_plan_36_task_1_template_and_review.py` are updated to the new wording, never deleted.
- **What the judge compares:** today by hand, against a Baseline it finds itself. After: a compare tool prints the sorted list and the judge starts from it.
- **What the judge reads at check-ins:** today everything. After: the tool's lines, the last verdict and the diff since it. At a Task's end and before the PR: unchanged.
- **Old failures:** today proven again in every verdict. After: cited when Check, Baseline commit and message are identical.
- **Fooling tricks:** today kept in scratchpads and rebuilt. After: saved as runnable files and re-run by every later judge of the loop.
- **Fix loops and PR Review:** today the coverage loop stops at 3 more judges, and PR Review never stops. After: both settle by the rules of the Final Verification, and a disputed PR line is deleted.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- (from initial request) A compare tool next to `show-layer` sorts every Check against the Baseline; `could-not-run` and `untrusted` count as `fail`; anything it cannot parse comes out as `fail` and goes to the judge.
- (from initial request) An old failure is cited from an earlier proof when Check, Baseline commit and failure message are identical; a new or changed message, or a Check added this run, goes back to the Baseline worktree.
- (from initial request) Each coverage judge saves every proven fooling trick as a runnable file under `breaks/<task id>/`; each later fresh judge runs all of them first, then hunts for new ones.
- (from initial request) The fix-loop limit is the Run Setting `fix attempts`, 3 more judges by default.

- **Where saved tricks and proofs live:** in the plan's own folder, `plan/plan-<id>/layer/` (`breaks/<task id>/<nn>-<slug>.py` and `proofs/<check>@<baseline7>@<message8>.md`), with its own `.gitignore` so nothing in it lands in a PR, and hidden from builders and their helpers by the same hook that hides the Verification Layer. (user, round 1 Q1)
  - **Why:** you can open and run a trick yourself, and the command in a stuck-loop question points to a file you can see.
- **Review loops stop at a limit, fixes do not:** PR-review loops and coverage-judge loops stop after `fix attempts` more fresh reviewers (3 by default) and ask the user; fixing a failing Check keeps no limit (ADR 0033). The same in every PR Review: `/cross-execute`, `job-pr`, `/cross-mode` and `/cross-map`. Recorded as a new decision record (see New Words And Decisions). (user, round 1 Q2)
- **cross-stack's own tests stay as they are:** they write no Run Record, so the compare tool prints that every Check is `fail` and cross-stack's judges compare by hand, as today. (user, round 1 Q3)
- **The compare tool:** `skills/cross-verification/tools/compare-layer`, one standard-library Python file next to `show-layer`. It never runs a Check and never raises: anything it cannot read makes every Check `fail` (exit 2), anything odd about one Check makes it `new`. (decided with the three /cross-design candidates)
- **Test names:** the Coverage Map's `Check` column is the one name for a Check; Baseline rows in other forms are matched only when exactly one Check fits, and an unmatched Baseline row can never make a failure `old`. (decided with the three /cross-design candidates)
- **The Baseline per Check:** the nearest recorded result on an ancestor of the commit being checked; two unrelated ones that disagree count as `pass`, so the tool can only show more `new` lines, never fewer. (decided with the three /cross-design candidates)
- **Saving an old-failure proof:** only from the Baseline worktree's own Run Record, by the tool (`compare-layer --save-proof`), and only for a `fail` with a message at the Baseline commit, so the key is never typed by hand. (decided with the three /cross-design candidates)
- **A trick file:** one self-contained Python script, `python3 plan/plan-<id>/layer/breaks/<task id>/<nn>-<slug>.py --at <commit>`: it plants its change in a throwaway worktree, runs the Checks it names, removes the worktree and exits 0 caught, 1 not caught, 2 no longer applies. A trick whose Checks were all deleted prints `NO LONGER APPLIES`; `could-not-run` is never caught. (decided with the three /cross-design candidates)
- **What the judge is given at a check-in:** the Execution Agent's brief (`handle-verification.md`) adds the tool's lines, the path of the entry's last verdict and the diff since that verdict's commit; at a Task's end and the final verification the brief is unchanged.
- **PR Review keeps disputed lines:** each send-back adds its `Broken:` lines, with the line's text, to `broken-lines.md` beside `pr-review.md`, which every later reviewer gets; the builder deletes a disputed line rather than rewording it.
- **The Catch Proof:** a script replays each saved verdict's failures (Evonics_Gym and cross-stack) and a planted case for every edge case of demo 04 through `compare-layer --json`, 3 times each, and diffs the answer with the judge's; its table goes into the Plan PR and under the plan 57 table.
- **Older Checks that pin changed text** (such as `test_plan_34_task_2_review.py:174,224`) are run during the build and updated to the new wording, never deleted.

- **Non-negotiable N7 · Builders never see saved tricks or proofs.** The hook refuses every read, search and shell command of `plan/*/layer/` by `cross-execute-sub-chef` and `cross-runner-chef`. **Verify by:** a hook Check feeds each of those three kinds of call for both agents and sees each refused.
- **Non-negotiable N8 · Nothing in `plan/<id>/layer/` lands in a PR.** **Verify by:** after a trick and a proof are saved, `git status --porcelain` shows nothing under `plan/`, and the Plan PR's file list holds no `plan/*/layer/` path.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Errand: Run /cross-design on how verification spends time and tokens: https://github.com/rosscarmen71/cross-stack/issues/183
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209
- [map] Plan: Judges' order and records: https://github.com/rosscarmen71/cross-stack/issues/211
- [map] Plan: Agents wake up small: https://github.com/rosscarmen71/cross-stack/issues/212
- [scope] ~~Every project with a test runner gets two speeds; a project filed by plan, with no runner, keeps running everything (round 2, Q7 A).~~ Dropped on 2026-12-12: the map dropped two speeds.
- [demos] Running example: Evonics_Gym plan 6, one Task (6.1), 18–25 whole layer runs today.
- [done] Counts decide and money is shown; a missed map target never fails this plan (map, decided again, Q3 A and Q4 A).

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 57.1 | The compare tool and its Catch Proof | Run `compare-layer` on an Evonics_Gym Run Record and read `pass · old · new`, and read its Catch Proof table | `plan/plan-57/task-1.md` | `skills/cross-verification/tools/compare-layer`<br>`skills/cross-verification/tools/compare-layer-catch-proof`<br>`test/cross_verification/test_plan_57_task_1_*.py`<br>`test/fixtures/plan-57/`<br>`plan/plan-57/catch-proof.md` |  | yes |
| 57.4 | Review loops stop at the limit | See a disputed PR line deleted, `broken-lines.md` passed on, and a question after 3 more reviewers | `plan/plan-57/task-4.md` | `agents/cross-execute-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/job-pr/SKILL.md`<br>`skills/cross-mode/playbooks/opening-a-pr.md`<br>`skills/cross-mode/SKILL.md`<br>`test/cross_execute/test_plan_36_task_1_template_and_review.py`<br>`test/cross_verification/test_plan_34_task_2_review.py`<br>`test/cross_execute/test_plan_57_task_4_*.py` |  | yes |
| 57.2 | The judge starts from the tool and cites old failures | Read a check-in judge's reduced brief and see an old failure cited from `layer/proofs/` | `plan/plan-57/task-2.md` | `agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`test/cross_execute/test_plan_32_task_3_readers.py`<br>`test/cross_execute/test_plan_57_task_2_*.py` | 57.1, 57.4 | no |
| 57.3 | Saved tricks and loops that settle | Run a saved trick yourself, see round 2 re-run it first, and see a builder refused | `plan/plan-57/task-3.md` | `skills/cross-verification/tools/layer-tricks`<br>`skills/cross-verification/SKILL.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/hooks/guard-verification-layer.py`<br>`test/cross_verification/test_plan_34_task_1_skill.py`<br>`test/cross_verification/test_plan_57_task_3_*.py`<br>`test/hooks/test_plan_57_task_3_*.py` | 57.2 | no |
| 57.5 | The "after" replay and the plan 57 table | Read the plan 57 table in `benchmark/plan-6-evonics.md` | `plan/plan-57/task-5.md` | `benchmark/plan-6-evonics.md`<br>`tools/replay` (counting only) | 57.1, 57.2, 57.3, 57.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Fooling Trick (new)

**Fooling Trick**:
A change to the code, proven by running it, that breaks what a `Check` is meant to catch while the `Check` still passes.
_Avoid_: trick (alone), cheat, Proven Break (that is `/cross-critique`'s)

### Glossary: Old-Failure Proof (new)

**Old-Failure Proof**:
A saved run showing that a failing `Check` already failed, with the same message, at the `Baseline`, so a later `Judge` can cite it instead of proving it again.
_Avoid_: old proof, baseline proof

### Decision record (new)

```md
---
status: accepted
---

# Review loops stop at a limit; fixes still do not

A fresh reviewer that keeps disputing a PR description, or coverage judges that keep proving a `Fooling Trick`, stop after `fix attempts` more fresh reviewers (3 by default) and ask the user. Fixing a failing `Check` keeps no limit, as ADR 0033 says. We chose this because a review loop has no cause to prove: each rewrite brought a new unproven claim (the Move PR took 9 rounds, 3 hours and about $10.50), while a failing `Check` gets closer with each proven cause.

This narrows ADR 0033 to fixes; the rest of it stands. It brings back the `fix attempts` Run Setting from ADR 0006, for review loops only.

## Considered Options

- **No limit anywhere (ADR 0033 as it was).** Never interrupts the user, but a review loop can run for hours on wording.
- **A limit on fixes too.** Rejected again for the reasons in ADR 0033.
```

