
# Plan: Keep one living Verification Layer as plans change it

**id:** 14  ·  **Date:** 2026-12-03  ·  **Status:** discarded

**depends-on plans:** 9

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
Replace the per-plan Verification Layer (`test/plan_<n>/` and `test/plan-<n>-coverage.md`) with one living layer that always describes the project's current behavior, and change the cross skills so that every later plan edits, retires or reconciles existing Checks in a recorded, red-first way, while every plan's items stay traceable. The design follows researched standards and best practices for organizing and maintaining a verification layer, and the existing `plan_1`, `plan_2`, `plan_3`, `plan_5` and `hooks` Checks are moved into it. Other projects that use the old layout are moved the next time a plan runs in them.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Checks are not written once and left alone: they get edited mid-plan, and later plans need to change or retire older plans' Checks. With Checks filed per plan, the user does not know how to manage them going stale, and suspects per-plan organization was a mistake (research-01 supports this: grouping tests by ticket is a known anti-pattern).
- **Why this result:** Work on the layer is not linear: Checks are edited during the plan that made them, and later plans change Checks from older plans. The result has to say what happens in each of those cases, not only when one plan creates Checks that are never touched again. The user asked for it to rest on research and standard practice rather than opinion.
- **Why this approach:** The user chose to build on the plans already approved rather than rework them, and to follow the researched practices. No further reasons were given.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Making the Verification Layer run faster (`plan_3` takes about 10 minutes; plan 10, which tried this, was discarded).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Nothing in `test/` is deleted except by the move (Task 14.9), or as one of the changes listed in "Existing Checks This Plan Changes".
- Nothing is installed. The new tools use only what Python already includes.
- `cross-skills-trial` and the user's other projects are not touched. Moves are tested on sample projects made for that.
- No other plan's files are edited, except to add a `record.md` for a finished or discarded plan.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
The project has one Verification Layer on `main` that describes how the project behaves today, grouped by what each Check checks and not by the plan that asked for it. Every Check shows which plan made it, which later plans changed or cited it, and why. A plan that changes or retires an older Check lists it while the plan is being written, the user approves it, and the list is compared with every other unfinished plan. While a plan runs, its Checks stay on its own branch and reach `main` together with the work they check. When a Check goes red, the Judge says which kind of red it is, and someone always owns it. The Checks that exist today have been moved over, with every one accounted for.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (each with its `.spec.md`, whose Behaviors, Rules and Examples are all part of this list). Plans A to F in the demos are invented, and so is their data. The real plans 15 and 16 are unrelated.
1. `plan/plan-14/demos/01-plan-touches-a-check.html`: what happens when a plan's requirement meets an existing Check: cite, add, fix, change, retire or repair it, and who approves. *(decision-tree)*
2. `plan/plan-14/demos/02-an-old-check-goes-red.html`: what a red Check means and who owns it: could not run, flaky, red on `main`, listed change, missed impact, regression or unclear. *(decision-tree)*
3. `plan/plan-14/demos/03-a-plan-ends.html`: what happens to a plan's Checks when it is done, paused or discarded. *(decision-tree)*
4. `plan/plan-14/demos/04-layer-view-history.html`: plan 9's Layer View with each Check's history, the plan filter, plan records, retired items, quarantined Checks, the red-on-main banner, and `main` beside a running plan's branch. *(interactive-prototype)*
5. `plan/plan-14/demos/05-before-after.slides.html`: today's per-plan layout, the one suite, what happens to today's Checks, and the rules on one page. *(slides)*
6. `plan/plan-14/demos/06-migration-report.html`: the report that accounts for every existing Check, shown with plan 2's real 69 Checks. *(interactive-prototype)*
7. `plan/plan-14/demos/07-plan-review-check-changes.html`: the user approving a plan's changes to existing Checks, in plan review and for missed impacts during the run. *(interactive-prototype)*
8. `plan/plan-14/demos/08-missed-impact-trend.html`: missed impacts per plan, so the user can see whether plans find the Checks they touch. *(interactive-prototype)*
9. `plan/plan-14/demos/09-judge-verdicts.html`: what the Judge writes for each kind of red Check. *(interactive-prototype)*
10. `plan/plan-14/demos/10-two-plans-collide.html`: two unfinished plans changing the same Check: they contradict, they fit together, or the clash is found only at merge. *(interactive-prototype)*
11. `plan/plan-14/demos/11-two-plans-collide.webm`: a 75-second recording of demo 10. *(video)*
12. `plan/plan-14/demos/12-discarded-plan.slides.html`: a discarded plan's Checks in three cases: nothing merged, one Task merged, merged code taken out. *(slides)*

**One suite**
13. No `test/plan_<n>/` folder and no `plan-<n>-coverage.md` is left on `main`, and `/cross-verification` no longer creates either. **Verify by:** list the files on `main`; run `/cross-verification` on a fixture plan and list what it created.
14. Every Check that exists when the migration starts is moved, removed as a run-scoped guard, merged or retired, each with a reason. The counts add up to the number the runner found before, with 0 unaccounted for. On 2026-12-03 that number was 292 (267 to move, 25 run-scoped guards); plans that finish first will add to it. **Verify by:** compare the report with the runner's list from before and after.
15. No migrated Check is weakened. **Verify by:** a Judge compares what each Check asserts before and after the move.
16. The suite on `main` has 0 skipped Checks and 0 run-scoped guards. **Verify by:** the runner's output on `main`.

**Changing older Checks**
17. No requirement is proven by two Checks that assert the same thing. An exactly equivalent requirement cites the existing Check, and a stricter or broader one edits it. **Verify by:** a fixture plan with one of each.
18. A plan being written lists every older Check whose requirement is about behavior it touches, whether or not that Check would go red. **Verify by:** a fixture plan that touches one Check that would go red and one that would stay green; both are listed.
19. A plan cannot be approved while a listed change in meaning or a retirement is not approved by the user. A missed impact found during a run needs the user's approval before the plan is marked `done`. A fix that keeps the requirement is recorded and needs no approval.
20. Every change to a Check records the plan, the date, the requirement before and after, and a one-line why. A retired item stays visible in its plan's history. **Verify by:** change and retire a fixture Check, then read its history in the Layer View.
21. Every new Check, and every Check whose requirement changed, fails before the work and passes after it. Guards are the one exception, as today.
22. The list is compared with that of every other plan that is not `done` or `discarded`. A contradiction is put to the user while the plan is being written, and changes that fit together do not interrupt them. The comparison with `main` at merge always runs as well.
23. When the user picks a winner, the losing plan drops its item. If that plan is already running, the item is marked replaced and no longer has to be built.

**Where a plan's Checks live**
24. While a plan is unfinished, its new and changed Checks are only on its own branch. `main` never holds a Check for work that is not built. **Verify by:** run a sample plan partway and compare the Checks on `main` before and during it.
25. When only some Tasks of a plan are merged, only those Tasks' Check changes reach `main`.

**Red Checks**
26. Every failure in a verdict is exactly one of the nine kinds in `09-judge-verdicts.spec.md`. **Verify by:** one fixture failure per kind.
27. A plan is not marked `done` while a regression it caused is red, while a Check for one of its own items is red or quarantined, or while any Check could not run.
28. A quarantined Check has a reason and a deadline, is shown as quarantined, and never counts as a pass.
29. When a Check on `main` is red and no running plan caused it, the user is told when it is found, with the Judge's read of the cause. No new plan run starts until the user decides, and a plan already running is not blocked by it. The user chooses between fixing it first, changing or retiring an outdated Check, and starting anyway for that one run.

**Seeing it**
30. For any plan, the user can see every item it asked for, the Check that proves it today, and which later plans changed or retired it and why. This includes plans 1, 2, 3 and 5. **Verify by:** for each, compare the plan filter in the Layer View with the items of its old Coverage Map; none is missing.
31. Every finished or discarded plan has a record as in demos 04 and 12. Missed impacts are counted from those records and never entered by hand.

**Research**
32. The plan's `how` names the practice from `plan/plan-14/research-01-test-organization.md` behind each main choice, and gives the reason wherever it departs from one.

**Non-negotiables** (confirmed by the user; items 14, 15, 24 and 28 are non-negotiable too)
33. **NN · No approval, no change in meaning.** No older Check changes meaning or is retired without the user's yes. **Verify by:** every such change in the history of a fixture run has an approval.
34. **NN · A quarantined Check never counts as a pass.** **Verify by:** a sample plan with one of its own Checks quarantined cannot reach `done`.
35. **NN · The move is all or nothing.** It does not merge until every moved Check gives the same result as before and the counts add up. Until then `main` keeps the old layout. **Verify by:** a fixture move with one Check that turns red, and one with a count that is off; neither merges.
36. **Other projects are moved too.** The next time a plan runs in a project with the old layout, its Checks are moved first, with the same report and 0 unaccounted for, and the user approves the report before the plan continues. **Verify by:** run a plan in a fixture project that has the old layout.
37. **A paused plan does not bring the old layout back.** Its Checks are moved to the new layout when it resumes, before any other work. **Verify by:** resume a fixture plan whose branch has the old layout, then list the files on its branch.
38. **NN · The user approves the move.** In every project, the move does not reach `main` until the user has approved its report. **Verify by:** a fixture move whose report is not approved does not merge.
39. **A broken environment quarantines nothing.** A Check that could not run is never a pass, the user is told what is broken, and it runs again once that is fixed. **Verify by:** run a fixture layer with Chrome missing.
40. **A no to a missed impact keeps the old requirement.** The failure becomes a regression, and the plan drops its conflicting item with the user's answer as the reason. **Verify by:** a fixture run where the user says no.
41. **A test made outside any plan is taken in, not refused.** It never turns the layer red for lack of a map row, and the next plan that runs files it under its area. **Verify by:** add a test by hand to a fixture project, run the layer, then run a plan.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
**What already works.** `/cross-verification` already reuses an exact match, edits a near match or a contradicting Check in place, and removes a Check whose behavior is gone, citing the plan (`skills/cross-verification/playbooks/from-existing.md`, step 4). New Checks are proven red first (ADR 0001), only a Verification Handler changes Checks (ADR 0005), and `principle-never-weaken-a-check` governs every edit. A plan's layer is built and committed on its Plan Branch (`skills/cross-execute/SKILL.md`, step 2), so items 21 and 24 mostly hold today. This plan adds to these rules and does not replace them.

- **Gap 1 · Checks and maps are filed by plan (items 13, 30).** `test/plan_1`, `plan_2`, `plan_3` and `plan_5`, plus four `test/plan-<n>-coverage.md` files. `/cross-verification` prescribes it: the Output section names `plan-<id>-coverage.md` and "checks, grouped by Task", and step 5.3 writes Evidence to `plan-<id>/<task>/`. The plan id is also wired into `test/helpers/base.py` (`PLAN`, `GROUP`, `baseline(plan_id, …)`, the Evidence path), `test/fixtures/plan-<n>/` and the run commands in every map.
- **Gap 2 · No history on a Check (items 20, 30, 31).** A change is noted as `altered` or `removed` only in the map of the plan that made it. Nothing updates the older plan's map, so it goes on describing the old requirement. No file holds a plan's record.
- **Gap 3 · The user never approves a change to an older Check (items 18, 19).** `/cross-plan` has no step or field for it. Plans 6, 8 and 9 each wrote a "Verification Layer conflicts" paragraph by hand in their `current delta`. `/cross-verification` finds the real list only when the run has started, and asks nobody.
- **Gap 4 · Unfinished plans are not compared (items 22, 23).** Plan 6 (approved, not run) makes `/cross-execute` queue a plan whose file scopes overlap a running plan's. That compares files, not requirements, and only once a plan is run.
- **Gap 5 · Run-scoped guards stay forever (item 16).** `run_scoped` in `test/helpers/base.py` skips them once their plan is `done`: 25 on 2026-12-03. Plans 6, 8 and 9 each also plan to narrow old guards, including some that are already skipped.
- **Gap 6 · The verdict has four kinds of failure (items 26, 27).** `expected: unfinished work`, `problem`, `moved code` and `flaky Check` (`agents/cross-judge-chef/AGENT.md`, step 7; `skills/cross-execute/playbooks/handle-verification.md`, Verdict Format). `problem` does not separate a regression from a missed impact or an unclear case.
- **Gap 7 · No quarantine (item 28).** A flaky Check goes to a Verification Handler to be made reliable, which uses a fix attempt (`handle-task.md` step 4.5, `handle-verification.md` step 5). Nothing says what happens if that does not work.
- **Gap 8 · Nobody owns a red `main` (item 29).** `/cross-execute` records which Checks already fail in `verdicts/baseline.md` and goes on. It does not tell the user or wait.
- **Gap 9 · Paused and discarded plans (items 3, 25).** No skill says what happens to their Checks. `discarded` is set by hand.
- **Gap 10 · The Layer View does not exist yet (items 4, 8, 30).** Plan 9 (approved, not run) builds it, with the Run Record and the Seam Map that names the areas. Plan 9 allows exactly six states and has no `quarantined`. It also keeps and reshapes the per-plan Coverage Maps, which this plan removes.
- **Gap 11 · Docs and glossary (all items).** `GLOSSARY.md` defines `Coverage Map` per plan and has no term for a missed impact, a quarantined Check or a plan's record. `docs/plan-files.md`, `docs/judge-decision.md`, two diagrams in `docs/images/build.py` and `.claude/skills/verify-cross-skills/SKILL.md` describe today's layout.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## Existing Checks This Plan Changes
This plan follows its own rule. The list was made on 2026-12-06 from the Checks on `main` and the requirements of every unfinished plan. The Checks of plans 6 to 9 do not exist yet, so those rows name the requirement. The user approved every row on 2026-12-06. The list is checked again before this plan runs.

| Kind | Made by | Requirement today | After this plan | Why |
|---|---|---|---|---|
| retired | plans 1, 2, 3, 5 | 25 run-scoped guards, such as "no other file changes", skipped since their plans finished | no Check; "passed throughout, removed" in each plan's record | zero forever-skipped Checks |
| retired | plans 6, 8 | older guards are "narrowed, never removed" (plan 6 NN, plan 8 NN) | the same as above, once plans 6 and 8 are done | those guards only froze files while their plan ran |
| changed | plan 9, items 8, 24 and 27 | exactly six states | seven: `quarantined` (⏸) is added | a quarantined Check must never look like a pass |
| changed | plan 9, item 27 | the totals line ends `· <n> not built yet · <n> uncovered` | it ends `· <n> not built yet · <n> uncovered · <n> quarantined · 0 skipped` | quarantined Checks stay visible |
| changed | plan 9, item 26 | areas in the order fail, error, uncovered, expected red, pass | quarantined comes between error and uncovered | the new state needs a place |
| changed | plan 9, Task 9.2 | a Coverage Map has one table for the plan and one per Task | one map per area, with a "Today" table and a history; the seven columns stay | ADR 0023 |
| changed | plan 9, item 18 | each Task's command comes from the Coverage Map | it comes from the summary `/cross-verification` returns | the maps are no longer per plan |
| changed | plan 7, Verification Layer PR body | gives the Coverage Map's path | gives the path of every area map the plan changes | there is more than one map |
| cited | plan 1 | `test_guard_build_py_regenerates_every_committed_svg_unchanged` | the same | Task 14.8 asks for exactly this |

Every other Check on `main` keeps its requirement and only moves.

**Compared with every other unfinished plan** (4, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17 and 18): no contradiction found apart from the rows above. This was a search of the plan files for everything this plan changes, not a full read of each one. Plan 7's separate PR for a plan's Checks goes into that plan's own branch, so item 24 holds. Plan 15 changes the same agents and skills, and its changes fit with these.


## How 
- The plan is research based: built on the standards and best practices for organizing and maintaining a verification layer (test suite). (from initial request)
- **Runs after plan 9.** The Layer View, the Run Record and the Seam Map's areas exist by then, and this plan extends them. Per-plan folders that plans 4 and 6 to 9 add are migrated too. (gaps 1, 10)
- **One Coverage Map per area** (ADR 0023). It sits beside that area's Checks and holds what each Check requires today and its history. Plans are labels in it, not folders. Practice: organize by capability, and keep the ticket id as metadata. It departs from the research by keeping that metadata in the map instead of in tags on each test, so it works in any test framework and can be read without opening code. (gaps 1, 2)
- **"Existing Checks this plan changes" is a section of every plan**, in place of the hand-written "Verification Layer conflicts" paragraphs. `/cross-plan` fills it in right after the delta, the user approves it in plan review, and other plans' lists are read from it. Practice: impact analysis and suspect-link review. (gaps 3, 4)
- **Plan 9 stays as approved.** This plan adds `quarantined` as the Layer View's seventh state and changes plan 9's "exactly six states" Checks, listed and approved like any other change to older Checks. (gaps 7, 10)
- **A red `main` is found at the start of a plan run**, when the whole layer already runs. The user is told before anything is built. No automatic run on GitHub. (gap 8)
- **Quarantine: one try at fixing it first, then at most 14 days and at most 5 Checks at once.** When the deadline passes or a sixth is needed, it is handled like a red `main`: the next run waits for the user. Practice: quarantine only with a cap and a deadline. The research gives no numbers, so 14 and 5 are the agent's suggestion, accepted by the user. (gap 7)
- **The migration is the last piece of work**, after the skills know the new layout, so this plan's own Checks and every per-plan folder added before it are moved in one go. It gets its own PR, which holds only the move and the migration report. (gaps 1, 5)
- **The move uses this plan's own versions of the skills**, from the Plan Branch, because `main` does not have them yet during the run. This plan's own run-scoped guards are removed in the same move, with their last result kept in its record. (gaps 1, 5)
- **A discarded plan is noticed the next time `/cross-plan` or `/cross-execute` runs**, as in ADR 0012. Its record is written then, and the user is asked about any code it had already merged. No new command. (gap 9)
- **Area names come from the Seam Map**, with one folder per area in the verification home. (gap 1)
- **Every Check keeps its name** when it moves. (gap 1)
- **A Plan Record is one file in the plan's folder**, written when the run wraps up. The records of plans finished before this one are built from their old Coverage Maps and saved verdicts, and anything that was never recorded reads "not recorded". (gap 2)
- **The missed-impact chart is part of the Layer View**, not a separate page. (gap 10)
- **An unfinished plan without the "Existing Checks this plan changes" section** gets one before it runs, and the user approves it then. (gaps 3, 4)
- **A Check fails when a Coverage Map and its area's Checks do not match**: a row whose Check is missing, or an edited history line. (gap 2)
- **A test made outside any plan does not fail that Check.** It is shown as "not in a map yet", in plan 9's `Unmapped` group. The next plan that runs files it under its area, with the history line "made outside a plan". (gap 2)
- **Missed impacts are put to the user once, at the end of the run**: after the final verification and before anything merges to `main`, also when the run merges on its own. The exception is one that later work in the same plan builds on: the user is asked right away. (gap 3)
- **The move waits for running plans only.** A paused plan is moved when it resumes (item 37). (gaps 1, 9)
- **The move works in any project**, not only this one (item 36). (gap 1)
- **Run-scoped guards are removed after the plan's final verification passes and before it merges.** A Judge confirms that nothing else was removed, and their results stay in the Plan Record. (gap 5)
- **The last comparison with `main` happens just before a plan's PR is merged.** (gap 4)
- **History entries are only added, never edited or deleted.** Dates are written `YYYY-MM-DD`. (gap 2)
- **The new Layer View parts keep plan 9's look**, and every state has a word as well as a color. (gap 10)
- **Two agents look for the older Checks a plan touches**: the one writing the plan, and a second with a fresh view that gets only the finished *what* and every area's requirements. Their lists are combined before the user sees them. (gap 3)
- **A Check that could not run is shown as plan 9's `error` state**, so the Layer View gets no eighth state. (gaps 6, 10)
- **The migration report is a page in the project's `plan/` folder.** (gap 1)
- **Checks that share a name go in separate files or classes** (11 test names are used more than once on 2026-12-06), so none overwrites another. (gap 1)
- **The missed-impact chart starts with the first plan run under the new rules.** Older plans show "not recorded", never 0. (gap 10)
- **NN · Check names kept.** Every Check keeps its name in the move. **Verify by:** compare the names before and after, apart from those the report lists as removed, merged or retired.
- **NN · Code-writing agents never see Checks.** The new plan section shows requirements and Check names, never test code or file paths. **Verify by:** read the section of a fixture plan, and confirm the existing guard still blocks those agents.
- **NN · Only a Verification Handler changes Checks, including during the move.** **Verify by:** the existing guard still blocks every other agent.
- **NN · Minimal edits to existing skills.** Existing skill text is changed only where it conflicts with this plan. **Verify by:** a reviewer ties every changed line to an item in this plan.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [what] The user suspects organizing the Verification Layer per plan (`test/plan_<n>/`, `test/plan-<n>-coverage.md`) was a mistake.
- [what] Checks are not created once and left alone: they get edited, they need updating during the plan that made them, and later plans need to update Checks from older plans.
- [what] The user does not know how to handle Checks going stale, or whether Checks must be updated over time.
- [delta] On 2026-12-03 the whole layer is green: plan_1 58 Checks (11 skipped), plan_2 69 (8), plan_3 92 (2), plan_5 67 (4), hooks 6. All 25 skips are run-scoped guards of done plans (`test/helpers/base.py:112`).
- [delta] Plan 4's Checks are not on `main`: plan 4 is paused and they are on its branch `cross/plan-4`.
- [delta] Plans 6, 7, 8 and 9 are approved and wait for each other in that order, after plan 4. They change many of the same files as this plan. Plan 15 (being written) depends on 7 and 9 and changes the same agents.
- [how] Research report: `plan/plan-14/research-01-test-organization.md`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 14.1 | Record formats | `plan/plan-14/task-1.md` | `skills/cross-verification/references/coverage-map-shape.md`<br>`skills/cross-verification/references/plan-record.md`<br>`skills/cross-verification/tools/check-map.py` |  | yes |
| 14.2 | Layer View | `plan/plan-14/task-2.md` | `skills/cross-verification/tools/serve-layer.py`<br>`skills/cross-verification/tools/layer-view.html`<br>`skills/cross-verification/tools/snapshot.py`<br>`skills/cross-verification/references/run-record.md` | 14.1 | yes |
| 14.3 | `/cross-verification` keeps one suite | `plan/plan-14/task-3.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-existing.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/principle-extensive-verification/SKILL.md`<br>`skills/principle-never-weaken-a-check/SKILL.md` | 14.1 | yes |
| 14.4 | `/cross-plan` lists the older Checks a plan changes | `plan/plan-14/task-4.md` | `skills/cross-plan/SKILL.md`<br>`skills/cross-plan/templates/plan.md`<br>`skills/cross-plan/references/existing-checks.md` | 14.1 | yes |
| 14.5 | The Judge names each kind of red | `plan/plan-14/task-5.md` | `agents/cross-judge-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md` |  | yes |
| 14.6 | How to move a project | `plan/plan-14/task-6.md` | `skills/cross-verification/playbooks/move-to-areas.md`<br>`skills/cross-verification/templates/migration-report.html`<br>`skills/cross-verification/tools/check-move.py` | 14.1, 14.3 | yes |
| 14.7 | `/cross-execute` keeps the suite true during a run | `plan/plan-14/task-7.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`agents/cross-execute-chef/AGENT.md` | 14.3, 14.4, 14.5, 14.6 | yes |
| 14.8 | Docs and glossary | `plan/plan-14/task-8.md` | `GLOSSARY.md`<br>`README.md`<br>`docs/plan-files.md`<br>`docs/judge-decision.md`<br>`docs/when-it-asks-you.md`<br>`docs/picking-a-skill.md`<br>`docs/images/build.py`<br>`docs/images/*.svg` | 14.2, 14.7 | no |
| 14.9 | Move this project | `plan/plan-14/task-9.md` | `test/**`<br>`.claude/skills/verify-cross-skills/**`<br>`plan/migration-report.html`<br>`plan/plan-*/record.md` | 14.8 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
