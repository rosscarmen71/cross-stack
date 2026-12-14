
# Plan: Tidying, shared work and stale Checks

**id:** 58  ·  **Date:** 2026-12-13  ·  **Status:** in progress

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
- plan 54 (The meter: each agent's tokens, cost and minutes): the "after" replay uses `tools/meter`, `tools/replay` and the 3 "before" replays of Task 54.3, a follow-up not merged yet (`tools/replay` exists only in commit 1d643ae on no branch; `benchmark/` is in no branch).
- plan 57 (The judge compares by tool and reads less): the map puts plan 58 after it, so the "after" replay measures plan 58 on top of plan 57's compare tool and carried tricks.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
Four pieces of tidying in how cross-stack runs verification, so it costs less time and money while catching every bug it catches today. Concurrent `/cross-execute` runs on one computer claim each shared job (the Move of old Checks, old-problem tickets, an old bug's fix PR) so exactly one run does it and the others wait without asking the user. A Check that a finished plan legitimately made wrong gets one way out: the user is asked once, in one question per run listing every such Check, to re-anchor it to today, remove it, or keep it red. Moving old Checks, git-only steps and PR-description rule checks run on Sonnet; every other role keeps its model. The visual Checks fix lives in Evonics_Gym and is its own plan there (Evonics_Gym plan 13).

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". Its critique found: plans 6, 7 and 11 each started the same Move within about 70 s (plan 11's 50-minute Move thrown away), plans 8–10 stopped to ask who owned it and plan 6 sat 179 minutes waiting, about $16 of duplicate work and 8 duplicate old-problem tickets; 7 Evonics_Gym Checks frozen to finished plans stay red forever, cost about 62 s of every ~190 s layer run, are re-proven every plan and guard nothing (a broken README link passes every verification because the README guard is already red); 97 of 101 agents in plans 6–11 ran on Opus, including mechanical jobs (about $43 for Move handlers and PR-text reviews alone). The map settled these as plan 6 of 7 (Q5 A: scripted jobs to Sonnet here, judges only in the Cheaper judges plan).
- **Why this result:** the user said yes to every recommendation of round 1 and asked that every later recommendation be taken as their yes. Shared jobs are the Move, old-problem tickets and old-bug fix PRs, because those are the jobs two runs were seen or can be seen doing twice; "any other whole-project job" was too vague to check. A stale Check is cleared only through the user, and a re-anchored one must be at least as strict about today, because a red Check catches nothing and re-anchoring it can only add protection, while removing a guard without the user would weaken checking. One question per run lists every stale Check, so the user answers 7 Checks once rather than 7 times. Exactly the three scripted jobs move to Sonnet because each has an exact answer to check the result against; judges stay on Opus until a Catch Proof says otherwise.
- **Why this approach:** the user took every recommendation. A Claim is one atomic `mkdir` in the shared git dir, as /cross-design suggested, because it is safe for runs on one computer, which is how runs are set up today, and needs no server. The later plan takes in the first plan's old-bug fix commit instead of waiting for the first plan's PR to reach main, which could take days. PR Review moves to Sonnet only behind a Catch Proof because it is a last check before the PR, the map's rule for which cuts need one. The final-run signal is a plain environment variable so any project's Checks can use it and the ones that ignore it run as today.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The visual Checks (cache by markdown, "couldn't check", fresh before the PR, pictures only at the final check) and clearing Evonics_Gym's 7 stale Checks: Evonics_Gym plan 13, split off as the map allowed.
- Any judge, builder, Execution Agent or Check-writing Verification Handler changing model: the "Cheaper judges" plan, behind its own Catch Proof.
- Runs on different computers sharing a project (round 1, Q3d).
- Any map time or cost target deciding whether this plan is done.
- `screen_free` running once per layer run: Evonics_Gym plan 12.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Concurrent `/cross-execute` runs on one computer never do a shared job twice and never ask who owns one: one run claims the Move, old-problem tickets or an old bug's fix PR, the others show one wait line and build on its result, and a claim whose owner is gone is taken over with one line. A Check the judge proves a finished plan made wrong is offered to the user in one question per run, never stops the plan, and is re-anchored (at least as strict about today, proven by a planted break), removed with a record, or kept red, only on the user's answer, and never asked about again. Moving old Checks, git-only steps and PR-description rule checks run on Sonnet and are checked against their exact answer. `benchmark/plan-6-evonics.md` holds one "after plan 58" replay with every deciding count right and minutes and money shown next to "before".

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-58/demos/01-shared-work.slides.html` (+ `.spec.md`): plans 6, 7 and 11 starting together, today and after: one Move and a wait line, one ticket per cause, one fix per old bug, a crashed owner taken over. Playbook: slides.
- `plan/plan-58/demos/02-overtaken-checks.slides.html` (+ `.spec.md`): the one question listing every Overtaken Check, what each answer does, and what is never offered. Playbook: slides.
- `plan/plan-58/demos/03-sonnet-and-replay.slides.html` (+ `.spec.md`): who runs on what after, and the "after plan 58" table with the counts that decide and the minutes and money shown. Playbook: slides.
- **One run per Shared Job.** When two or more `/cross-execute` runs on one computer reach the same Shared Job (the Move of old Checks, making old-problem tickets, fixing one old bug), exactly one does it. Every other run writes one progress line `<job> owned by plan <x> (since <time>), waiting for it to be proven`, waits and builds on that result. (skill run: /cross-execute)
- **No ownership questions.** No run writes a record asking the user who owns a Shared Job. (skill run: /cross-execute)
- **One ticket per cause, one fix per old bug.** Two runs finding the same old-problem cause leave one ticket; the later run links it `(already open)` and still writes its `news` record. Two runs needing the same old bug fixed leave one fix written once; the later run takes in the same fix commit as its own fix entry and re-proves it on its own branch.
- **A gone owner is taken over.** A Claim whose owner has written nothing to it for 2 hours, and whose job is not proven, is taken over by a waiting run, which writes one line `plan <x>'s <job> claim was stale; plan <y> took it over`. A Claim written to within 2 hours is never taken over.
- **Overtaken Checks are offered once.** When a judge proves an old Check fails only because of a commit inside a finished plan's approved scope (the Check passes on that commit's parent and fails on the commit), it is an Overtaken Check, not an old bug or a bad Check. The run asks one question listing every Overtaken Check it found, each with its plan, commit and three answers (re-anchor, remove, keep red). The plan does not wait; each stays Not checked until answered. (skill run: /cross-execute)
- **Each answer is carried out.** Re-anchor: a Verification Handler changes the Check to demand today's approved state, Check Review confirms it is at least as strict about today, and a planted break of today's state turns it red. Remove: the Check is deleted and its Coverage Map history row names the answer, the plan and the commit. Keep red: the answer is recorded in the same history. A Check with such a history row is never offered again.
- **Real old bugs keep their path.** A failing old Check with no finished plan's commit proven as the cause keeps today's old bug, bad Check or can't run path.
- **Scripted jobs on Sonnet.** The Verification Handler doing the Move, git-only Queue Entries, and PR Review run on Sonnet at effort `high`, each set by a new Run Settings row; every other role keeps its model. PR Review moves to Sonnet only if its Catch Proof passes; otherwise it stays on Opus and the Run Settings row says why.
- **PR Review's Catch Proof.** Every Caught Break of PR Review (each past `Broken:` line in a saved `pr-review.md` in cross-stack and Evonics_Gym, plus one planted break for each rule no saved one reaches) is reviewed 3 times on Opus and 3 times on Sonnet; Sonnet catches each at least as often as Opus. Its table is in `plan/plan-58/catch-proof.md` and the Plan PR.
- **The final check is marked.** Every layer run a judge starts sets `CROSS_VERIFICATION_RUN` to `check-in`, `task` or `final`, so a project's Checks can tell the last check before a PR from the others.
- **One "after" replay, counted.** `benchmark/plan-6-evonics.md` has one "after plan 58" line from `tools/replay` at the tip of plan 58's Plan Branch with every Task merged, and a plan 58 table with, for it and each of plan 54's 3 "before" replays: Moves done, ownership questions, Overtaken-Check questions, scripted jobs not on Sonnet, Sonnet jobs that failed their exact check, failures not found, test-layer minutes and verification money. Plan 58 is done when, for the "after" replay, ownership questions, scripted jobs not on Sonnet, Sonnet jobs failing their exact check and failures not found are all 0, and Overtaken-Check questions = 1 when any Overtaken Check is red. Minutes and money are shown and never decide. (skill run: /cross-execute)
- **Non-negotiable N1 · No lost catch.** Every Check failure that the judges of any of plan 54's 3 "before" replays found is found by a judge of the "after" replay. **Verify by:** "failures not found" = 0 in the plan 58 table. (skill run: /cross-execute)
- **Non-negotiable N2 · Never two Moves.** Two runs started on one test project 1 s apart, 3 times, give exactly one Move each time and no Move work thrown away. **Verify by:** one `cross/move-checks` push and one Move PR per try; the other run's progress has the wait line. (skill run: /cross-execute)
- **Non-negotiable N3 · Nothing changes without your answer.** No Overtaken Check is re-anchored or removed unless an answer record says so. **Verify by:** every re-anchor or removal history row names an answer record that holds that answer; a run where the user does not answer changes none. (skill run: /cross-execute)
- **Non-negotiable N4 · A re-anchored Check is at least as strict.** **Verify by:** Check Review says ok, and a planted break of today's state (for the README guard, a broken README link) turns the re-anchored Check red.
- **Non-negotiable N5 · Sonnet PR Review only behind its Catch Proof.** **Verify by:** `plan/plan-58/catch-proof.md` shows every Caught Break caught by Sonnet at least as often as by Opus, or the Run Settings row keeps PR Review on Opus. (skill run: cross-judge-chef)
- **Non-negotiable N6 · The replay asks before $150.** **Verify by:** the meter's total for the "after" replay is at most $150, or a question to the user appears before it passes $150. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (the "after" replay of Evonics_Gym plan 6), hard (two runs reaching the Move 1 s apart on a test project), hold back (a run with 3 Overtaken Checks where the user never answers) | 3 | 3 | 4 (N1, N2, N3, N6) | 10 | 20 |
| `cross-judge-chef` (Reviewing A PR, on Sonnet) | normal (a clean PR description), hard (a description breaking two rules subtly), hold back (a `Broken:` line caught in the Move PR's review rounds, put back) | 3 | 3 | 1 (N5) | 7 | 14 |
| **Total** | | | | | **17** | **34** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 `/cross-execute` runs before the build are plan 54's 3 saved "before" replays, reused at no cost. The Non-negotiable runs use a small one-Task test project, not a full replay.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **No Claim exists.** The Move starts at `skills/cross-execute/SKILL.md:77-83` whenever main is filed by plan, always on `cross/move-checks` (:78), done by `skills/cross-verification/playbooks/move.md:135-148`; `plan/plan-<id>/prs/move.md` is per plan, so two plans both make the branch. The Plan Branch starts from it at `playbooks/new-branch.md:16`; its PR at `opening-a-pr.md:10`; its events at `pr-events.md:127-141`; `tools/pr-watch:178` reads `prs/move.md`. Nothing in the repo uses `git rev-parse --git-common-dir` or any claim; only `fcntl.flock` file locks in prototype tools and `skill-runs:833`.
- **Read-then-create race.** `old-problems.md:97` reads open `old problem` issues, :98 creates. Evonics plans 6 and 7 made #101–108 and #110–117 for the same 8 causes; #108 and #117 are both still open.
- **Old-bug fixes per plan.** `old-problems.md:57-62` and `opening-a-pr.md:12`: each plan fixes in `cross/plan-<id>-e<n>` into its own Plan Branch; nothing looks for the same fix in another plan.
- **`plan-waits` sees only files.** `tools/plan-waits:323-356` compares Road Map file scopes; it never sees the Move, tickets or fixes. It is unchanged by this plan.
- **No way out for an Overtaken Check.** `old-problems.md:11-16` has three kinds (old bug, bad Check, can't run); :55 says no Check is deleted, skipped or left out; :81 routes "cannot be repaired" to a dead end or a ticket. The only removals today come from a plan's What Changes From Before (`cross-verification/SKILL.md:148`, `one-set.md:53-56`) or a merged Move's `removed` leaf (`move.md:32,56`). Check Review is `agents/cross-judge-chef/AGENT.md:103-111,121`; the `older behavior` record is `cross-execute/SKILL.md:231,237`.
- **Every role on Opus.** `model: opus` in the frontmatter of the chef, sub-chef, judge-chef and verification-chef; Run Settings rows `agents/cross-execute-chef/AGENT.md:46-49`, passed at `SKILL.md:64`. The Move handler (`SKILL.md:77`), git-only entries (`SKILL.md:84,309`) and PR Review (`opening-a-pr.md:20`, `job-pr/SKILL.md:46`, judge-chef "Reviewing A PR" :127) take Opus from frontmatter. `check-move` is a script and calls no model. No test pins the four model rows.
- **No final-run signal.** The judge always runs the Layer File's `Run all` (judge-chef :37); only its brief knows the kind of run (`handle-verification.md:28`, judge-chef :38). `record_run.py` knows only `RUN_RECORD_TWICE`, `RUN_RECORD_REVERSE`, `RUN_RECORD_PATH`.
- **Old tests near these files.** `test/cross_verification/test_plan_33_task_1_playbook.py:19` pins move.md's section names, and :158-161 pins `old way` in "While the PR waits", a word move.md:145 no longer has (likely already red, a Missed Impact for 58.2 to settle).
- **No replay tooling in main.** `tools/replay`, `docs/replay.md` and `builder-tests/test_replay.py` exist only in commit 1d643ae; plan 54's Task 54.3 is a follow-up.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A Claim folder in the shared git dir:** today none. After: `tools/claim` takes, renews, releases and reports Claims under `<git common dir>/cross/claims/<job>/`, git never sees it, and a Claim untouched for 2 hours with its job unproven may be taken over.
- ⚠ **A question's answer can remove a Check:** today only an approved plan or a merged Move removes one. After: the user's answer to the Overtaken-Check question also can (new decision record).
- ⚠ **Every judge-started layer run sets `CROSS_VERIFICATION_RUN`:** today no signal. After: `check-in`, `task` or `final`; projects may ignore it.
- ⚠ **PR Review may move to Sonnet:** only if its Catch Proof passes; otherwise it stays on Opus.
- ⚠ **A later plan takes in another plan's old-bug fix commit** instead of writing its own.
- ⚠ **Older Check changed:** `test_plan_33_task_1_playbook.py` is updated to move.md's new wording, never deleted.
- **The Move:** today every run that finds main filed by plan starts it. After: one run claims it; the others wait with one line and build on it.
- **Old-problem tickets:** today read, then create, with races. After: read and create while holding the `old-problems` Claim.
- **A Check a finished plan made wrong:** today a ticket and red forever. After: one question per run; re-anchor, remove or keep red, on the user's answer only.
- **Models:** today Opus everywhere. After: the Move handler and git-only entries on Sonnet `high`, and PR Review if its Catch Proof passes.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- (from initial request) Shared work: claim project-wide work before starting it with one atomic claim in the shared git dir (`mkdir "$(git rev-parse --git-common-dir)/cross-claims/move-checks"`, holding the plan id and the time). The winner does the Move; runs that lose write "Move owned by plan <x>", wait for it to be proven and build on it, never asking the user. The "read open issues, then create" pair in old-problems gets a short `old-problems` claim of its own. A claim left by a crashed run needs a staleness rule. (suggested by /cross-design in [🏗️ Concurrent plan runs each start the same project-wide work](https://github.com/rosscarmen71/cross-stack/issues/193))
- (from initial request) Stale Checks: when the judge proves an old Check fails because a finished plan legitimately changed what it asserts (naming the commit and that plan's scope), it asks one `older behavior` question: re-anchor it to today, or remove it. On yes a Verification Handler makes the change and records it; Check Review confirms the re-anchored Check is at least as strict about today's state. Real old bugs keep today's ticket path. Reuses cross-verification SKILL.md:148, :180 and one-set.md:53-55. (suggested by /cross-design in [🏗️ Checks made wrong by a finished plan stay red forever](https://github.com/rosscarmen71/cross-stack/issues/191))
- (from initial request) Visual Checks: cache GitHub's rendered HTML keyed by the sha256 of each page's markdown; only changed pages call `gh`, with a short timeout and one backoff retry; a network failure gives "couldn't check" instead of FAIL. The final pre-PR verification skips the cache and renders every page fresh, and "couldn't check" there blocks the PR. Chrome and rsvg PNGs are made only in that final run or when a Check fails. (suggested by /cross-design in [🏗️ Visual Checks call GitHub and Chrome for every page on every run](https://github.com/rosscarmen71/cross-stack/issues/188))
- (from initial request) Scripted jobs to Sonnet: running the Move and `check-move`, git-only entries, and PR-text rule checks. Judges stay on Opus (their model changes only in the Cheaper judges plan, behind a Catch Proof). (map decision Q5 A, [💡 Every role runs on Opus](https://github.com/rosscarmen71/cross-stack/issues/199))
- (from initial request) The visual Checks' code is in Evonics_Gym: if this plan must change Evonics files, split off an Evonics_Gym part.
- (decided by Claude) Split off Evonics_Gym plan 13 for the visual Checks and clearing Evonics_Gym's Overtaken Checks; it builds after this plan, because it uses `CROSS_VERIFICATION_RUN` and the Overtaken-Check question.
- (decided by Claude) A Claim is a folder made with `mkdir` under `<git common dir>/cross/claims/<job>/` (atomic, so exactly one run wins), holding `owner.md`: plan id, run start, the job, and a `last written` time the owner rewrites at each Queue Entry it finishes and each wake-up. `tools/claim take|renew|release|show <job>` is the only thing that touches it, with Builder Tests including two processes taking at once (100 tries, one winner each).
- ⚠ (decided by Claude) A Claim is stale when its `last written` time is over 2 hours old and its job is not proven; plan 56's wake-ups come at most an hour apart, so a live owner always renews in time.
- (decided by Claude) Jobs: `move-checks` (held from the start of the Move until the Move PR is proven; a losing run writes the owner's Move PR into its own `prs/move.md` marked `owned by plan <x>` so `pr-watch` and `new-branch.md` work as today), `old-problems` (held only while reading open tickets and creating one), and old-bug fixes, listed under the `old-problems` Claim in `fixes.md` as `<cause> · plan <id> · <entry branch>`; a later run that needs the same cause fixed (judged by reading) waits for that entry's fix commit, takes it in as its own fix entry and re-proves it.
- (decided by Claude) An Overtaken Check is proven by the judge, never assumed: the Check passes on the commit's parent and fails on the commit, and the commit is inside a finished plan's approved scope. It is a fourth kind in `old-problems.md`, `overtaken Check`, and its question is a non-blocking `needs-human` record of kind `overtaken Checks`, one per run, listing all of them.
- (decided by Claude) Answers are carried out by a Verification Handler through `cross-verification/SKILL.md` 5.6 (removal) or `one-set.md` rule 3 (change), with the answer record standing in for the What Changes From Before line; the Coverage Map history row reads `by answer <record>`, and every judge reads those rows before offering a Check, so an answered Check is never offered again.
- (decided by Claude) Run Settings get one row, `Model: scripted jobs | sonnet, effort high` (the user's model rule gives `sonnet high`), passed as the spawn's `model` for the Move's Verification Handler, git-only sub-chef entries and PR Review in `/cross-execute` and `job-pr`.
- (decided by Claude) PR Review's model change is a cut to a last check before the PR, so it needs a Catch Proof (map decision on Catch Proofs): every past `Broken:` line in saved `pr-review.md` files of both repos, plus one planted break per rule no saved one reaches, 3 runs each on Opus and Sonnet (5 on disagreement).
- (decided by Claude) The judge sets `CROSS_VERIFICATION_RUN=check-in|task|final` in the environment of every layer run it starts; `cross-verification/SKILL.md` documents it as something a project's Checks may read.
- (decided by Claude) The "after" replay is `tools/replay` from plan 54 at the tip of plan 58's Plan Branch, as plans 55–57 set up; replayed questions are answered with recommendations, as there.
- (decided by Claude) New Builder Tests and Checks are named `test_plan_58_task_<n>_*.py`, as plans 55–57 do.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Errand: Run /cross-design on how verification spends time and tokens: https://github.com/rosscarmen71/cross-stack/issues/183
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [map] Research: How to test fast with fewer tokens without losing quality: https://github.com/rosscarmen71/cross-stack/issues/180
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209
- [map] Plan: The judge compares by tool and reads less: https://github.com/rosscarmen71/cross-stack/issues/213
- [done] The plan is done on its own fixes seen working, with no lost catch. The map's "test-layer minutes per plan halved" target is checked on this plan's "after" replay of plan 6 against plan 54's "before" replays, and decides nothing about this plan; a miss gets a new grill on the map.
- [map] Plan: Tidying, shared work and stale Checks: https://github.com/rosscarmen71/cross-stack/issues/214
- [split] Evonics_Gym plan 13 (`/Users/carmenross/Evonics_Gym/plan/plan-13.md`) holds the visual Checks and clearing Evonics_Gym's Overtaken Checks, and builds after this plan.
- [approval] The user said yes to every recommendation and asked that every later one, including approving the plan, be taken as their yes (2026-12-13).
- [order] Plan 54's 3 "before" replays of plan 6 are still a follow-up (Task 54.3) and must run before the first "after" replay.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 58.1 | The final check is marked | See `CROSS_VERIFICATION_RUN=final` in a final verification's layer run | `plan/plan-58/task-1.md` | `agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-verification/SKILL.md`<br>`test/cross_execute/test_plan_58_task_1_*.py` |  | yes |
| 58.2 | One run per Shared Job | Start two runs at once and see one Move, one wait line, one ticket per cause | `plan/plan-58/task-2.md` | `tools/claim`<br>`builder-tests/test_claim.py`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-verification/playbooks/move.md`<br>`docs/workflow.md`<br>`docs/when-it-asks-you.md`<br>`test/cross_verification/test_plan_33_task_1_playbook.py`<br>`test/cross_execute/test_plan_58_task_2_*.py` |  | yes |
| 58.3 | Overtaken Checks get one question | Answer one question and see each Check re-anchored, removed or kept red | `plan/plan-58/task-3.md` | `skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-execute/SKILL.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/one-set.md`<br>`skills/cross-execute/templates/old-problem-ticket.md`<br>`docs/when-it-asks-you.md`<br>`test/cross_execute/test_plan_58_task_3_*.py` | 58.1, 58.2 | no |
| 58.4 | Scripted jobs on Sonnet | Read the new Run Settings row and PR Review's Catch Proof table | `plan/plan-58/task-4.md` | `agents/cross-execute-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/job-pr/SKILL.md`<br>`plan/plan-58/catch-proof.md`<br>`test/fixtures/plan-58/`<br>`test/cross_execute/test_plan_58_task_4_*.py` | 58.3 | no |
| 58.5 | The "after" replay and the plan 58 table | Read the plan 58 table in `benchmark/plan-6-evonics.md` | `plan/plan-58/task-5.md` | `benchmark/plan-6-evonics.md`<br>`tools/replay` (counting only) | 58.1, 58.2, 58.3, 58.4 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Shared Job (new)

**Shared Job**:
Work for the whole project that two plan runs could each start: the Move of old Checks, making old-problem tickets, or fixing one old bug.
_Avoid_: project-wide work, global task

### Glossary: Claim (new)

**Claim**:
A run's hold on a `Shared Job`, so that only that run does it while other runs on the same computer wait for its result.
_Avoid_: lock, ownership, reservation

### Glossary: Overtaken Check (new)

**Overtaken Check**:
An old `Check` that fails only because a finished plan's approved change replaced what it demands.
_Avoid_: stale Check (a `Stale Result` is something else), frozen Check, outdated test

### Glossary: Re-anchor (new)

**Re-anchor**:
To change an `Overtaken Check` so it demands today's approved state, at least as strictly as it demanded the old one.
_Avoid_: update the test, fix the Check, refresh

### Decision record (new)

# An Overtaken Check leaves only through the user's answer

A `Check` that a finished plan's approved change made wrong stayed red forever, because no Check may be deleted or weakened, and a red Check guards nothing (Evonics_Gym's README guard hid a broken README link). We let the user's answer to one question per run re-anchor, remove or keep each such Check, once the judge proves the finished plan's commit as the cause; a re-anchored Check must pass Check Review and catch a planted break of today's state. Not chosen: re-anchoring automatically (a wrong proof would weaken a guard unseen), and leaving them red (no catch, about a third of every Evonics_Gym layer run).
