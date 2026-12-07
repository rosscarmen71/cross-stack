
# Plan: Cross-verification v2: a visible layer, pstack decisions, tests at the seams

**id:** 9  ·  **Date:** 2026-12-02  ·  **Status:** discarded

**depends-on plans:** 6, 7, 8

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
Make the Verification Layer visible. `/cross-verification` produces a visual of the whole layer, across every plan, that shows at a glance what passes and what fails for the current state of the code. An overview heat map of areas sits above a tree grouped by area of the codebase (area ▸ feature ▸ requirement ▸ Check), with six states per Check, and a detail panel for every Check. A snapshot of the view goes into every PR, and the full view opens as a local page. Alongside this, `/cross-verification` makes its decisions with a light pstack-style option skill and builds Checks at the seams of deep modules, so the layer is "pretty good" by five named rules.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Today there is no way to get a general understanding of what is going on inside the Verification Layer without reading piles and piles of files: nothing shows which requirements and categories live where in the layer, or what passes and what fails. The user also wants more faith that the layer is well built, which is why its decisions should go through pstack-style option weighing, and why testing at the seams matters so much here: the Verification Layer is the testing.
- **Why this result:** The user wants to see "all the stuff relating to this area" together, so the tree is grouped by area of the codebase. A snapshot goes into every PR so the reviewer (the user) sees the layer's health without opening anything.
- **Why this approach:** pstack-style option weighing gives the user more faith in how the layer is built. Testing at the seams matters most here because the Verification Layer *is* the testing.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- A by-plan view or a toggle between groupings (the view is grouped by area only; filtering to one plan or Task is still in scope).
- A seam-map view (modules as boxes, seams as lines); it would need plan 8's named modules first.
- A re-run button in the page; the page shows a copyable command instead.
- The view opening on its own after a run.
- Where the snapshot sits in the PR template, and whether a PR is opened when Checks fail: both belong to plan 7 and the Execution Agent's Run Settings.
- Plan 7's "verification walkthrough".
- Wiring `/maintain-verification-skill` into `/cross-verification` (a later plan).
- Rewriting existing Checks from plans 1–5 to test at seams.
- Changing `/best-options`, `/arena` or `/interrogate`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Task 9.5: always stop and ask the user before changing `skills/cross-execute/SKILL.md`.
- Verification may open one test PR on GitHub (from a scratch branch, closed and its branch deleted afterwards) only after asking the user first.
- Task 9.1: may add the link `~/.claude/skills/weigh-options → <project>/skills/weigh-options`, like the other cross skills' links there.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-verification` builds a Verification Layer that meets five "pretty good" rules (Checks at the seams, plain-words failures, no hidden gaps, no false passes, Tasks standing alone), and makes the whole layer visible: a local page with an overview heat map of areas above an area tree (area ▸ feature ▸ requirement ▸ Check), six states decided by a fixed rule, a detail panel for every Check, a plan/Task filter and a stale banner; plus, for every PR, a snapshot image of the whole view and a folded list of the failing and erroring Checks, which plan 7's PR template can include.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
**Demos** (each with its `.spec.md`, whose Behaviors, Rules and Examples are all part of this list):
1. `plan/plan-9/demos/01-layer-view.html` + `01-layer-view.spec.md`: the local page of the whole layer: overview heat map, area tree with bad branches open, detail panel (why, Evidence, quoted requirement, copyable command), plan/Task filter, stale banner, shared Checks counted once. *(interactive-prototype)*
2. `plan/plan-9/demos/02-check-states.html` + `02-check-states.spec.md`: the 10 paths that decide a Check's state: stale? → has a Check? → ran to the end? → passed? → is the work it checks done? *(decision-tree)*
3. `plan/plan-9/demos/03-pr-snapshot.html` + `03-pr-snapshot.spec.md`: the block a PR gets: total line, snapshot image of the whole view, "Open the full view →" link, folded list of failing and erroring Checks. *(interactive-prototype)*
4. `plan/plan-9/demos/04-pretty-good.slides.html` + `04-pretty-good.spec.md`: the five "pretty good" rules, each as a broken example beside a good one, and how a Judge tells. *(slides)*

**The view**
5. Opening the view on a real layer (plans 1, 2, 3 and 5 as they are at the time) shows every Check in that layer: the number of Check rows in the view (each counted once) equals the number of Checks the layer's runner finds, and every `final verification` item of every verified plan appears as a requirement row. **Verify by:** drive the real page in headless Chrome; compare counts with the runner's list and the Coverage Maps; screenshot as Evidence.
6. At a glance: the overview strip is visible without scrolling at 1280×800, and from it alone a person can tell whether anything fails or errors and in which area. **Verify by:** screenshot at 1280×800 shows the whole strip with every red/orange box naming its area; 🟡 the "within 5 seconds" part is judged by eye.
7. The tree is grouped only by area of the codebase (area ▸ feature ▸ requirement ▸ Check); there is no by-plan grouping. Guard Checks of no single feature sit in an area named `Guards`, and a Check with no Coverage Map row sits in an area named `Unmapped`, so no Check is hidden. A Check covering two areas appears under both, tagged shared, counted once.
8. Each Check shows exactly one of the states pass, expected red, fail, error, uncovered, with stale as a faded overlay, decided as `02-check-states.spec.md` says; a Check that crashed, was skipped, timed out or was not run is never shown as pass. **Verify by:** run the view on a fixture layer with one Check per path of demo 02 and compare each state with the spec.
9. Clicking a Check shows: why it is in its state in plain words, its Evidence (files; the demo beside the real screenshot for visual Checks), the requirement it proves quoted with its plan file and item, and a copyable command that re-runs only that Check. The command, run in a terminal, runs exactly that one Check.
10. The view never runs Checks itself (no re-run button) and never opens on its own; one command opens it, and the PR's link opens it.
11. When a project file changed after the last run, the view shows the stale banner (number of changed files, time of the run) and fades every state.
12. 🟡 The page shows the overview strip within 2 s for a layer of 1,000 Checks.

**The PR block**
13. Every run that comes before a PR produces the PR block of demo 03 as files (image + Markdown): the total line with date, time and commit; a snapshot image of the whole view; the link to the full view; and a folded entry for every fail and error. **Verify by:** run it on the real layer; the image matches the page (screenshot comparison) and the Markdown has one folded entry per fail and error.

**The layer's quality** (`04-pretty-good.spec.md`)
14. Rule 1, seams: renaming or moving a file inside a module, in a scratch copy, without changing behavior at its seam, changes no Check's state in a layer `/cross-verification` builds.
15. Rule 2, plain words: every failing Check's message names what was expected and what was found; no traceback is shown in the view or the PR block.
16. Rule 3, no hidden gaps: every `final verification` item is a Check or ⚠ uncovered with a reason.
17. Rule 4, no false passes: with Chrome removed or a fixture broken, the affected Checks show error, not pass.
18. Rule 5, Tasks stand alone: each Task's command from the Coverage Map, run alone in a fresh checkout, gives the same states as the whole run.

**Non-negotiables (what)**
19. **NN · No false pass.** A Check that crashed, was skipped, timed out or was not run is never shown as pass, in the view or a PR. **Verify by:** a fixture layer with one Check per path of demo 02; each shows its spec'd state.
20. **NN · Expected red ≠ fail.** A failing Check whose work is not done is expected red; one whose work is done (or a guard) is fail; never the other way round. **Verify by:** the same fixture, Task `draft` vs `done`.
21. **NN · Every Check, once.** The view shows every Check in the layer, each counted once. **Verify by:** item 5.
22. **NN · Passive view.** The view never runs Checks and never opens on its own. **Verify by:** the tool has no command that runs a test; a full `/cross-verification` run opens no browser.
23. **NN · Every PR has the Layer Snapshot.** Every PR `/cross-execute` opens includes it, with the image committed at `.cross/layer-snapshots/<task-id>.png` on the PR's branch and linked by its GitHub URL so it renders. **Verify by:** a test PR's body shows the rendered image and the total line.
24. **NN · Readable without color.** Every state has its own shape (✓ pass, ✗ fail, ◆ error, ○ expected red, ⬚ uncovered) as well as its color, in the view and the snapshot. **Verify by:** a grayscale screenshot where every state is identifiable.
25. **NN · Nothing private in a PR.** The Layer Snapshot holds only what the view shows; never Evidence file contents and never an absolute path from the user's machine (`/Users/…`). The repository is public. **Verify by:** scan the generated Markdown and image text for `/Users/` and for Evidence contents.
26. **NN · Worst first.** Areas, in the strip and the tree, are ordered fail, error, uncovered, expected red, pass; ties alphabetical. **Verify by:** a fixture with known worst states; compare the rendered order.
27. **NN · Exact words.** The totals line reads exactly `<n> failing · <n> erroring of <total> Checks · <n> not built yet · <n> uncovered` (plus run time and commit in a PR) or `Nothing failing · <total> Checks …`; the state names are exactly pass · expected red · fail · error · uncovered · stale. **Verify by:** string match on the page and the PR Markdown.
28. **NN · Legible snapshot.** Area and Check names in the snapshot are legible at 900 px wide without zoom. **Verify by:** render at 900 px; text height ≥ 11 px.

**Docs**
29. `docs/skill-catalogue.md` lists `/weigh-options`, and its `/cross-verification` row and `docs/picking-a-skill.md` name the Layer View and how to open it. **Verify by:** each file contains the named entry.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
**Gap 1 · No view of the layer (items 1, 5–12).** Nothing renders the layer. Today it is 4 Markdown Coverage Maps (`test/plan-{1,2,3,5}-coverage.md`, ~620 lines) whose tables list item, Check, command, Evidence and a *build* status (`new`, `guard`, `existing-cited`, …), never a *run* result; Python `unittest` Checks in `test/plan_N/`; and Evidence folders in `test/evidence/`. The closest existing tool is the Plan View (`skills/cross-plan/tools/serve-plan.py` + `plan-view.html`), a local page server the view can follow the pattern of.

**Gap 2 · No run results are kept (items 5, 8, 11, 13).** `unittest` prints to the terminal and keeps nothing; no file records which Check passed, failed or errored in the last run, when it ran, on which commit, or which files changed since. Each Check does write `log.txt` to its Evidence folder (`test/helpers/base.py`, class `Check`), which the detail panel can show.

**Gap 3 · No areas (item 7).** No Check or Coverage Map row says which area ▸ feature of the codebase it belongs to; the only grouping is plan ▸ Task (folder and class names). Guards are mixed into each plan's `test_plan_level.py`. Nothing marks a Check as covering two areas.

**Gap 4 · State rules need inputs that exist but are not joined (item 8).** "Is the work done" can be read from each Sub-plan's and plan's `status` field; "has a Check" from the Coverage Maps; "ran / passed" needs Gap 2. Nothing combines them into the six states.

**Gap 5 · Failure messages are written for programmers (items 9, 15).** Messages are `unittest` assertion text (e.g. `"%s does not exist"` in `base.py`, `assertEqual(missing, [], ...)` in `test/plan_5/test_research_run.py`), shown with a traceback.

**Gap 6 · Some "didn't run" cases show as fail, not error (items 8, 17).** A missing Chrome raises `RuntimeError` (`test/helpers/cdp.py:40`), which `unittest` already reports as an error. But plan 5's Evidence-run Checks *fail* when the Evidence run is missing (`test/plan_5/test_research_run.py`), where demo 02 says a missing input is an error.

**Gap 7 · No PR block (item 13).** `/cross-verification` step 7 returns a text summary only; nothing produces a snapshot image or a Markdown block. `/cross-execute` (plan 7's area) does not ask for one.

**Gap 8 · `/cross-verification` makes its decisions on its own first idea (how items).** `skills/cross-verification/SKILL.md` and `playbooks/from-scratch.md` / `from-existing.md` name no pstack skill. The decisions inside it are: which playbook (a fixed rule, step 3.1), which framework and layout (from-scratch), how to batch Checks (step 4), how each Check reaches the code (step 5.2), and how to fix a judge's dispute (step 6.4). The pstack skills in the repo are `skills/arena/`, `skills/architect/`, `skills/interrogate/`; plan 6 Task 6.3 adds `skills/best-options/` (not yet run).

**Gap 9 · No seams or deep modules (items 14, 18).** Step 5.2 already says to reach the code through stable entry points, never an internal file path "unless there is no other way". It names no module or seam, and no principle covers them; plan 6 Task 6.1 adds `principle-deep-modules` (not yet run). Many existing Checks read skill files directly (e.g. `self.require(rel)` in `base.py`), which suits guards and skill-text requirements but not behavior.

**Gap 10 · The view and the snapshot are new user-facing surfaces (items 1, 3).** The project's verify skill `.claude/skills/verify-cross-skills/` drives the Plan View and the docs diagrams with headless Chrome (`test/helpers/cdp.py`), but has no recipe for this view.

**Verification Layer conflicts.** Plan 5's guard `test_guard_only_the_nine_playbooks_change_outside_the_layer` (`test/plan_5/test_plan_level.py:79`) hashes every tracked file outside `plan/`, `test/` and the verify skill, so any change plan 9 makes to `skills/cross-verification/` (and anything outside `test/`) turns it red. Plan 1's `test_guard_no_new_file_outside_the_research_agent_definition` is already red for reasons outside plan 1. A Verification Handler will need to narrow such guards for plan 9's files, never remove them. Plans 6, 7 and 8 will add their own guards before plan 9 runs.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Whenever `/cross-verification`'s agent makes a decision (how to structure the layer, what to try), it uses a light pstack-style skill that comes up with several options, weighs them and picks the best, rather than going with its first idea. It is a simple skill, not a whole cross-skill process. (from initial request)
- Build the layer around deep modules and test at the seams; testing the seams is especially important, since the Verification Layer is the testing. (from initial request)
- **Two-tier decisions.** The big decisions are the layer's structure on a fresh project and the Seam Map: `/cross-verification` runs `/best-options` (plan 6, unchanged), then `/weigh-options` on what it returns. The light decisions are how each Check reaches the code and how a disputed Check is fixed: `/weigh-options` alone. Playbook choice and batching stay fixed rules. (ADR 0014)
- **`/weigh-options`** is a new, generic skill (`skills/weigh-options/SKILL.md`). Given a decision and a rubric, it writes 3 options, scores each one, picks one, and records "chose X over Y, Z because …" where the caller says. It spawns no sub-agents. `/cross-verification` records its decisions in a `Decisions` section of the Coverage Map, with the rubric: sits at a seam · catches the behavior breaking · survives a rename inside the module · cost to run (time, and whether it needs a model or Chrome).
- **Seam Map** at `<verification home>/seam-map.md`: one table of module · seam · how a Check reaches it · Checks. `/cross-verification` builds it on the first run and updates it on every run, and follows plan 8's `Design` once one exists. Its modules are the view's Areas, a feature is a seam or a sub-part, and `Guards` is the one extra Area. (ADR 0014)
- **Existing Checks** from plans 1–5 are brought up to rule 2 (plain-word messages) and rule 4 (honest errors) only, and are not rewritten to test at seams. No Check is weakened (`principle-never-weaken-a-check`).
- **Run Record** at `<evidence folder>/run-record.json` is the seam between any project's layer and the view (ADR 0013). The Verification Handler adds a small runner in the project's own framework; here that is `python3 -m test.run [plan-<id> | task-<id>]`, which becomes the layer's one entry point and replaces the bare `unittest` commands in the Coverage Maps. Per Check, the record holds its result, plain-words message and Evidence path. Per run, it holds the start time, the commit, and a hash of every project file outside the evidence folder, which the view compares with the current files to detect staleness.
- **Coverage Maps** stay Markdown, in one fixed table shape with `area ▸ feature` and `requirement` columns that the view reads. A Check fails when any map does not match the shape. The 4 existing maps are reshaped. (ADR 0013)
- **The view:** `skills/cross-verification/tools/serve-layer.py` plus `layer-view.html`, Python standard library only, following the Plan View's pattern (`skills/cross-plan/tools/serve-plan.py`). `serve-layer.py <project-root>` prints its URL, and `/cross-verification`'s return summary includes that line. `--snapshot <folder>` writes the Layer Snapshot image (headless Chrome) and its Markdown. Without Chrome, the Markdown gets one line saying the image could not be made.
- **PR wiring:** plan 9 makes a small edit to `/cross-execute`'s PR step and plan 7's PR template so every PR includes the Layer Snapshot. "Open the full view →" is a `localhost` link with the start command next to it.
- **Plain words and honest errors:** each project's base Check gets a helper that writes "expected X, found Y" sentences, and every assertion message is a full sentence. A missing tool or input raises a "cannot run" error, which the Run Record marks as `error`.
- **Verify skill:** add `.claude/skills/verify-cross-skills/features/layer-view.md` so Checks can drive the view.
- **Only a Verification Handler changes the layer** (ADR 0005): the backfill, the map reshaping, and this repo's first Seam Map.
- **Guards:** plan 5's file-pinning guard `test_guard_only_the_nine_playbooks_change_outside_the_layer`, and any similar guards from plans 6–8, are narrowed to allow plan 9's file scope, never removed.

- **NN · `/weigh-options` weighs for real.** It always writes exactly 3 options, and every decision leaves `chose X over Y, Z because …` in the Coverage Map's `Decisions` section. **Verify by:** run `/cross-verification` on a fixture plan; every `Decisions` line names 3 options and a reason.
- **NN · No Check weakened.** Not by the backfill, not by the Coverage Map reshaping. **Verify by:** the judge compares each altered Check before and after.
- **NN · No row lost.** Reshaping the 4 Coverage Maps keeps every item, Check, command and Evidence path. **Verify by:** a row-by-row diff of old and new maps.
- **NN · Check names kept.** Every existing Check keeps its name. **Verify by:** every test name in the layer before plan 9 exists after it.
- **NN · No install.** The view tool uses the Python standard library only, plus Chrome for the snapshot. **Verify by:** no new package file; no `import` outside the standard library.
- **NN · Offline page.** The view page makes no external requests. **Verify by:** load it with the network blocked; it renders fully.
- **NN · Any project.** The view reads only a Run Record and Coverage Maps. **Verify by:** a fixture project with a non-Python runner (a shell script) produces a Run Record and the view shows it correctly.
- **NN · pstack skills untouched.** `skills/best-options/`, `skills/arena/` and `skills/interrogate/` stay byte-for-byte unchanged. **Verify by:** file hashes before and after.
- **NN · Plan View untouched.** `skills/cross-plan/tools/` stays unchanged. **Verify by:** file hashes before and after.
- **NN · Core rules kept.** `/cross-verification`'s "only the Verification Layer", "red first" and "impartial judge" bullets stay word for word. **Verify by:** text comparison of its Non-Negotiables section.

- **This repo's layer work is not a Task.** The Verification Handler does it when it builds plan 9's layer at the start of the run, following this `how`: the runner `test/run.py` and its Run Record, the plain-words and "cannot run" helpers in `test/helpers/base.py`, reshaping the 4 Coverage Maps, the first `test/seam-map.md`, the backfill of rules 2 and 4 on old Checks, the verify recipe `features/layer-view.md`, and narrowing the file-pinning guards. Only a Verification Handler may change the layer (ADR 0005).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [quality bar] The Verification Layer only has to do its job, so it is a little less critical than product code: it need not be "built in the most beautiful possible way ever", but should still be pretty good.
- [pstack] The user is working through the queued plans to bring pstack-style decision making into every point where an agent makes a decision; this plan does the same for `/cross-verification`.
- [reference] Plan 6 (approved, not run) creates `principle-deep-modules` and a `/best-options` skill (an `/arena` + `/interrogate` style option filter), and lists "verification at the seams" and the verify skill under `/cross-verification` as later plans.
- [reference] Plan 7 (writing in progress) brings pstack skills (arena, architect, interrogate) into `/cross-execute` decisions and adds a "verification walkthrough".
- [scope] Plan 7's "verification walkthrough" is assumed separate from this plan's at-a-glance visual; check back with the user after plan 7 runs.
- [plan 7] The user wondered whether, with the snapshot in the PR, a PR could be opened even when not every Check passes; they are unsure and want it looked into. That decision belongs to plan 7 / the Execution Agent.
- [check-back] After plan 7 runs: (1) Did it create a light weighing skill that `/weigh-options` should become or reuse? (2) Does its verification walkthrough overlap the Layer View?
- [reference] Plan 8 (writing in progress) spreads deep modules everywhere and creates `/cross-design`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 9.1 | `/weigh-options` | `plan/plan-9/task-1.md` | `skills/weigh-options/SKILL.md` |  | yes |
| 9.2 | Layer View tool | `plan/plan-9/task-2.md` | `skills/cross-verification/tools/serve-layer.py`<br>`skills/cross-verification/tools/layer-view.html`<br>`skills/cross-verification/references/run-record.md`<br>`skills/cross-verification/references/coverage-map-shape.md` |  | yes |
| 9.3 | Layer Snapshot | `plan/plan-9/task-3.md` | `skills/cross-verification/tools/snapshot.py` | 9.2 | yes |
| 9.4 | `/cross-verification` v2 text | `plan/plan-9/task-4.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/cross-verification/playbooks/from-existing.md` | 9.1, 9.2 | yes |
| 9.5 | PR wiring | `plan/plan-9/task-5.md` | `skills/cross-execute/SKILL.md`<br>plan 7's PR template (exact path filled in once plan 7 has run) | 9.3 | no |
| 9.6 | Docs name the new skill and the view | `plan/plan-9/task-6.md` | `docs/skill-catalogue.md`<br>`docs/picking-a-skill.md` | 9.4, 9.5 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
