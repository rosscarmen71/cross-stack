
# Plan: The picture of your tests

**id:** 39  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
One page, the `Layer View`, shows the user at a glance how every thing they approved is tested in a project: what needs them on top, then a map of how the parts fit together, then a table of what is tested in each part, down to a short card for one thing. Four signs say how each thing stands: ✓ Works, ✗ Broken, ? Don't know (with the reason) and ◉ Needs your eye. It opens when the user asks ("show me my tests") and from a link in the last message of a finished build, and never runs the tests itself. It reads only one standard results file, the `Run Record` (decision record 0013), which every run of the layer leaves behind, in new projects and in projects that already have Checks. Every Task PR and the Plan PR carry a smaller picture, the `Layer Snapshot`: one row per part with its counts and what changed, plus the problems that were already there, under the Tests part of the description, without repeating it.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** today the Verification Layer "can only be understood by reading piles of files". The user wants "to see everything about one area together", "to have more faith that the layer is well built", and feels blind to what the layer does (goals 3 and 5 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). They also "kinda wanna know the make up of the verification layer": which things they approved have Checks, part by part, and which don't ([What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42)).
- **Why this result:** from [What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42). Only "Works" counts as passed, because a Check that couldn't run, can't be trusted or doesn't exist proves nothing ([Grill: What happens when a Check can't be trusted or fails on its own?](https://github.com/rosscarmen71/cross-stack/issues/65)), and a plan can finish while an unrelated Check is like this, so the picture is not always all green. It opens only when asked, with a link after a build, because nothing should pop up. The user decides PRs from the description and its pictures, and wants nothing folded and nothing repeated ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)), so the snapshot counts what the Tests part does not: how all the tests stand after the PR.
- **Why this approach:** decision record 0013: one standard file between a layer in any framework and a view that ships with the skill, with the part and requirement kept only in the Coverage Map so the two cannot drift. A page built on request, with no server, because looking must never run or change anything. The snapshot is Markdown, made by the judge like plan 36's Tests block, because the builder never sees a Check. The user accepted every recommendation in this plan in advance ("assume that i say yes to every singele one of your recomendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Fixing the problems the picture shows, such as the Checks that crash because files they read were deleted. Who fixes an old bug or a bad Check, and when, is [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91) and plan 33's move.
- Writing `Catches:` and `Misses:` lines into the Checks this project already has. New and changed Checks get them. The card says "not written down yet" for the rest.
- What counts as a needs-human Check and how the user's yes is recorded (plan 34), and the Tests part's own words, the PR's other parts and the PR Review (plan 36).
- The snapshot in PRs made without a plan, by `/cross-mode`, `/cross-map` or `/cross-verification`: [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) may reuse it.
- Moving the user's other projects into one set: [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88). Until then the page says those projects can't be drawn yet.
- Watching a build while it runs, and making the layer run faster (map, Out of scope).
- Running the tests from the page, or any button that changes the project.
- The copies of the skills in `.claude/worktrees/`, and the pstack plugin.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent, template, playbook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be changed or loosened.
- Practice runs happen only in a test home folder, throwaway copies, and the public sample repo `cross-pr-sandbox` that plan 36 makes, which holds only made-up sample projects. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a one-set project, every run of the layer leaves a Run Record, and saying "show me my tests" (or running `tools/show-layer`) opens the Layer View built from it and the Coverage Maps: what needs the user on top, the map of the parts, the table, each part's list and one card per thing, with the four signs, a plan filter and a warning when files changed since the run. This project has its runner and its page. Every Task PR's `## Tests` and the Plan PR's `## Checked together` hold the judge's Layer Snapshot, and a finished build's last message links the page.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-39/demos/01-the-layer-view.html` (+ `.spec.md`): the whole page, drawn with this project's real Checks of 2026-12-09 in plan 33's parts: what needs you, the map, the table, a part's list, the plan filter, the stale warning, and both versions of the first screen. Made with the interactive-prototype playbook. 🟡 The first screen is an unsure yes, for the user to look at.
- `plan/plan-39/demos/02-one-things-card.html` (+ `.spec.md`): the card for one thing in each state, from real Checks where one is in that state. Made with the interactive-prototype playbook. 🟡 The card is an unsure yes, for the user to look at.
- `plan/plan-39/demos/03-the-smaller-picture.html` (+ `.spec.md`): the Layer Snapshot as it reads on GitHub in a Task PR's `## Tests` and the Plan PR's `## Checked together`, and the exact Markdown the judge writes. Made with the interactive-prototype playbook. 🟡 What it shows was decided in this plan, on the user's yes in advance.
- `plan/plan-39/demos/04-which-sign.html` (+ `.spec.md`): which of the four signs each approved thing gets, from the Run Record and the maps. Made with the decision-tree playbook.
- `plan/plan-39/demos/05-the-run-record.spec.md`: the Run Record's format and every result it records. Made with the spec playbook, because a file format has no screen.
- Saying "show me my tests" in a fresh chat in a one-set project opens the Layer View and answers with one line holding the headline counts and the page's path. In a project filed by plan, or with no layer, no page opens and the chat says why in one line.
- The Layer File's `Run all` command, in this project and in every one-set project `/cross-verification` touches after this plan, writes a Run Record.
- **Non-negotiable 1 · Nothing unclear shows as working.** **Verify by:** on a sample layer with one Check each that passes, fails, crashes, is skipped, needs a missing tool, changes its result in a `--twice` run, waits for the user, and has no Check, plus one listed Check missing from the Run Record, the page and the snapshot show exactly one ✓ (two once the user's yes is recorded for the needs-human one), and every other thing has its sign and reason as `04-which-sign.spec.md` says.
- **Non-negotiable 2 · Looking never runs or changes anything.** **Verify by:** opening the page in a practice project leaves `git status --porcelain`, the Run Record's bytes and every tracked file unchanged, and no test process starts while it builds.
- **Non-negotiable 3 · A sign is never color alone.** **Verify by:** a DOM probe finds the shape and the word next to every sign on the page, and a grayscale headless-Chrome screenshot of the first screen still tells all four apart.
- **Non-negotiable 4 · The snapshot never repeats the Tests part.** **Verify by:** in practice run 1, no line of a Task PR's `Layer Snapshot` names a thing that its `Tests in plain words` block names, and neither holds `<details>`.
- **Non-negotiable 5 · The page always says when what it shows may be out of date.** **Verify by:** after a tracked file is edited, or a commit is made, following a run, the page's warning is there; after a fresh run, it is gone.
- Two judges on different models score the practice runs against demos 01 to 03, and the user reads the results and looks at the first screen and the card in this project's real page (🟡 items, as `needs-human`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plans 33, 34 and 36 first** (and so 32 and 35). All are approved and not built. This plan reads plan 32's Coverage Map and Layer File shapes and `check-coverage-maps`, plan 33's Areas for this project, plan 34's `needs-human` Checks, `could not run` rule and Verdict Format lines, plan 35's Builder Tests line, and plan 36's `templates/pr.md`, `Tests in plain words` block and PR Review.
- **No Run Record.** Nothing in the stack writes one. Decision record 0013 is accepted and `GLOSSARY.md` L88–102 already defines `Run Record`, `Layer View` and `Layer Snapshot`, but no skill, agent, template or tool names them (only plans 30 and 32 and records 0013, 0014 and 0030 do). The judge runs `python3 -m unittest discover -s test -t .` and reads its text output (`agents/cross-judge-chef/AGENT.md` step 4).
- **No page.** There is no `show-layer` tool, no `layer-view.html`, and nothing a user can say to see their tests. `tools/` has `show-plan` and `show-prototype` only. `rules/cross-doors.md` lists no part for it.
- **No place for an approved thing with no Check, or for how parts fit together.** Plan 32's Coverage Map has one `Checks` row per Check and a `History` table, and its Layer File holds the framework, commands, verify skill and Evidence folder. This project's old maps hold 19 `uncovered` rows (plans 1, 2, 3 and 5) that the move keeps only behind a link.
- **Nothing says what a Check catches and misses.** No Check here has `Catches:` or `Misses:` lines.
- **No snapshot in PRs.** Plan 36's Task PR has `## Tests` with only the judge's `Tests in plain words` block, and the Plan PR's `## Checked together` only the final verification's result and that block. The verdict format (`skills/cross-execute/playbooks/handle-verification.md` L30–39, plus plans 34, 35 and 36's lines) has no `Layer Snapshot`.
- **No link after a build.** `/cross-execute` step 4's report (`skills/cross-execute/SKILL.md` L196–204) lists the last verdict and the path to its Evidence, and ends with the PR link.
- **This project's tests today** (counted 2026-12-09 at `defd1e8`, in a throwaway copy, with `python3 -m unittest discover -s test -t .`): 475 Checks run; 383 pass, 66 fail (65 in plan 3's Tasks and plan-level Checks that assert samples deleted on 2026-12-08 still exist, and 1 that cannot click a tab on a deleted sample), 25 are skipped as run-scoped guards of finished plans, and 1 crashes (`KeyError: 'h1'` in `test/plan_2/test_task_2_plan_view.py`). The proof-run Checks of plan 5 are not run by it, and 19 approved items are `uncovered` in the old maps. In the picture that is 500 things: ✓ 383, ✗ 66, ? 43, ◉ 8 (demo 01). Plan 33 sorts them into 8 parts: `cross-plan`, `interviews`, `cross-research`, `cross-prototype`, `cross-map`, `cross-execute`, `guides` and `whole-app`.
- **Guides.** `README.md`, `docs/plan-files.md` (the verdict form) and `docs/skill-catalogue.md` say nothing about seeing the tests.
- **The verify skill** (`.claude/skills/verify-cross-skills/SKILL.md`) drives the Plan View and the docs drawings, not a Layer View.
- **Where this plan's own Checks go.** Once plan 33 is built this project uses the one set, so they go in a new part, `cross-verification`, in `test/cross_verification/` with `test/coverage/cross-verification.md`, labelled `plan 39 · 39.<n>`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **This project's whole-layer command changes** to `python3 test/record_run.py && check-coverage-maps test`. It runs the same Checks the same way, and also writes `test/evidence/run-record.json`. You didn't ask for this directly: the picture needs a file to read.
- ⚠ **`/cross-verification` adds a runner to every one-set project it touches** that has none, in the project's own framework, and changes its Layer File's `Run all` command to use it.
- ⚠ **Coverage Maps gain a `## Not tested` table** (what you approved that no Check covers, and why), and **the Layer File gains a `## Areas` table** (each part, what it is, what it uses). `check-coverage-maps` accepts both. This project's 19 old `uncovered` rows land in its `Not tested` tables.
- ⚠ **A new part skill, `show-tests`,** lets any chat open the page when you ask. It is listed as a part in `rules/cross-doors.md`.
- ⚠ **New and changed Checks carry two lines in their description,** `Catches:` and `Misses:`, which the card shows.
- **Every Task PR's `## Tests`** gains the Layer Snapshot under the judge's block, and **the Plan PR's `## Checked together`** gains the whole plan's.
- **The judge's verdict** gains a `Layer Snapshot` block, and the judge runs the layer through the runner.
- **A finished build's last message** ends with a link to the page.
- **The README and the guides** say how to see your tests.
- **Older guards that freeze the text** of the files above allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Three Tasks, each usable on its own:** 39.1 every run leaves a Run Record; 39.2 the page, opened when asked; 39.3 the snapshot in every PR and the link after a build. Settled Work: the smallest change in each file, and nothing reorganized.
- **The Run Record** follows `demos/05-the-run-record.spec.md`. Its format is written once in `skills/cross-verification/templates/run-record.md`. A reference runner for Python's `unittest`, standard library only, is `skills/cross-verification/templates/runners/unittest-record-run.py`; for any other framework the Verification Handler writes a runner that meets the format in that framework, as decision record 0013 says. The runner is a test runner wrapper: it collects with the project's own command, listens to results, and never changes how a Check runs.
- **This project's runner** is `test/record_run.py`, copied from the reference runner. The Layer File's `Run all` becomes `python3 test/record_run.py && check-coverage-maps test`. `--twice` runs a second time in reverse order (plan 34's any-order run uses it), and `--task <id>` runs only the Checks `check-coverage-maps --task` lists.
- **The Coverage Map template** gains, after `Checks`, a `## Not tested` table: `Requires today`, `Why not`, `Labels`. **The Layer File template** gains `## Areas`: `Area`, `What it is` (one plain line), `Uses` (Areas, comma separated, each with a few words, such as `interviews: asks you`). `/cross-verification` fills both whenever it names or changes Areas, and lists a `final verification` item it gives no Check under `Not tested`. `check-coverage-maps` checks their shape and that every Area in `Uses` exists.
- **Catches and misses** are the first two lines of a Check's description in the project's framework (the docstring in Python), `Catches: …` and `Misses: …`, one plain sentence each. `/cross-verification` writes them for every Check it adds or changes, from step 5's existing questions of what a Check catches.
- **The page** is built by one Python script, standard library only, `skills/cross-verification/tools/show-layer`, from one self-contained template, `skills/cross-verification/tools/layer-view.html` (the prototype in demo 01 is its starting point). It reads the Layer File, every Coverage Map and the latest Run Record, compares the Run Record's commit and fingerprint with now, writes `<evidence folder>/layer-view.html` and opens it with the system's browser. `--no-open`, `--out <path>`, `--record <path>`, `--plan <id>` and `--snapshot --since <verdict>` are its options. `tools/show-layer` at the stack's root starts it, as `tools/show-plan` does.
- **Opening when asked** is a new part skill, `skills/show-tests/SKILL.md`, whose description fires on asking to see, open or check the state of one's tests or what is tested. It runs `show-layer`, answers in one line with the headline counts and the path, and handles the three cases with no page (no Run Record yet, filed by plan, no layer). It is added to the parts in `rules/cross-doors.md`.
- **The snapshot** is printed by `show-layer --snapshot`, as `demos/03-the-smaller-picture.spec.md` says. The judge (`agents/cross-judge-chef/AGENT.md`) runs the whole layer through the Layer File's `Run all` (which writes the Run Record), then adds the `Layer Snapshot` block to its verdict at a Task's own verification and at the final verification. The Verdict Format in `handle-verification.md` gains the block. `skills/cross-execute/templates/pr.md` (plan 36) puts it under the `Tests in plain words` block in `## Tests`, and in `## Checked together` of the Plan PR.
- **The link after a build:** at wrap-up, before the Plan Branch's worktree is removed, the Execution Agent runs `show-layer --no-open --record <the final verification's Run Record> --out <evidence folder of the folder the build was started from>/layer-view/plan-<id>.html` in that worktree, and the report's last line is `See all your tests: <that path>`.
- **This plan's own Checks** go in the new part `cross-verification` (`test/cross_verification/`, `test/coverage/cross-verification.md`), labelled `plan 39 · 39.<n>`, with fixtures in `test/fixtures/plan-39/`. Visual Checks drive the real page in headless Chrome through `test/helpers/cdp.py`, as `verify-cross-skills` does, and that skill gains a short section on the Layer View.
- **Proof.** Ordinary Checks on the runner (a sample project with one Check per result), on `show-layer` (sample layers for each sign, a stale project, no Run Record, a filed-by-plan project, 2,000 things), on the page in headless Chrome, and on the skill, agent and template text. Then 3 practice runs with a scripted user, in a test home that installed the stack from the README: (1) a tiny web app in `cross-pr-sandbox` gets a two-Task plan, hands-off, with one older Check that crashes and one 🟡 item: both Task PRs and the Plan PR hold a snapshot, and the last message has the link; (2) in a fresh chat on that project, the scripted user asks "what's tested?", then edits a file and asks again; (3) the same question in a copy of a project filed by plan and in one with no layer. Two judges on different models score runs 1 and 2 against demos 01 to 03, and the user reads the results.
- **New words, waiting in this plan until it is merged:** **Layer Snapshot** becomes "The smaller version of the `Layer View` that goes into a PR: one row per `Area` with its counts and what changed, and the problems the PR did not cause. It never repeats the Tests part." **Run Record** gains "kept in the evidence folder, which git ignores". A decision record waits here too: "A PR shows how all the tests stand, by part, and leaves the Task's own tests to the Tests part".
- **Non-negotiable 6 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Non-negotiable 7 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged, and `cross-pr-sandbox` holds only made-up sample projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] What does the picture of the layer look like?: https://github.com/rosscarmen71/cross-stack/issues/42
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: Move this project's tests: https://github.com/rosscarmen71/cross-stack/issues/82
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [process] The user asked for this plan to be written with every recommendation accepted, in full: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)". No demo, Task or choice was shown to them before approval. Every choice made for them is an `[auto-yes]` line below; 🟡 marks the real judgment calls, for them to look over.
- [order] Built once plans 33 (Move this project's tests), 34 (Tests you can trust) and 36 (PRs you can review) are in main, and so plans 32 and 35. It reads plan 32's map and Layer File shapes, plan 33's parts, plan 34's needs-human Checks and plan 36's PR template and Tests block.
- [id] Plan 39 was given to this chat by the `/cross-map` chat that writes three plans at once.
- [research] Research is switched off for this map. Every 🟡 "guess, no research" below was decided on what the planning agent knew.
- [sketch] The clickable sketch linked from ticket 42 is gone: its branch no longer exists on GitHub. The demos were rebuilt from the ticket's words and this project's real Checks.
- [auto-yes] The plan's title? → "The picture of your tests" (the ticket's own name).
- [auto-yes] Who is it for? → the user, looking at one project at a time, on their own Mac (the map's goal 5; no team or sharing features).
- [auto-yes] 🟡 The first screen: problems, then the map, then the table (Version A), or drop the table and open each part's list from the map (Version B)? → A, with B one click away in demo 01 to compare (the table is the fastest way to compare parts side by side, and the map the fastest way to see where; guess, no research).
- [auto-yes] 🟡 The card for one thing: as agreed in ticket 42? → yes: what is wrong in one sentence, what you approved beside what it does now, what its Check catches and misses, and "More" for its history and technical details.
- [auto-yes] 🟡 What does the smaller picture in a PR show? → one row per part with its counts and what changed since the base, touched parts first, then the problems the PR did not cause (option A of 4 in `demos/sketch-01-what-the-smaller-picture-shows.html`; it answers "how do all my tests stand now", which the Tests part never says; guess, no research).
- [auto-yes] 🟡 Where in the PR does it go? → under the judge's block inside `## Tests`, and in the Plan PR's `## Checked together`, with no tenth part (plan 36's nine parts stay as approved).
- [auto-yes] A table or an image for the smaller picture? → a Markdown table (readable on GitHub, in email and by a screen reader, and no image to keep per PR).
- [auto-yes] 🟡 How does the user ask for the page? → a small part skill, `show-tests`, that fires on "show me my tests" in any chat, plus the `tools/show-layer` command (asking in plain words is what "opens when the user asks" means; it adds one skill).
- [auto-yes] A live server or a file rebuilt on request? → a file rebuilt on request (looking must never run or change anything, and nothing has to keep running).
- [auto-yes] Is a Check that crashes "broken" or "don't know"? → ? Don't know, "couldn't run", with the reason (ticket 42 defines Don't know that way; only an assertion that fails is ✗ Broken).
- [auto-yes] 🟡 Where does an approved thing with no Check live? → a `## Not tested` table in each Coverage Map, so it shows as "? no Check" (it changes plan 32's fixed shape; guess, no research).
- [auto-yes] 🟡 Where does the map of the parts come from? → an `## Areas` table in the Layer File, with what each part uses (the agent already names the parts there; guess, no research).
- [auto-yes] 🟡 Where do "catches" and "misses" come from? → two lines in each new or changed Check's description, which the Run Record copies; old Checks are not filled in, and their card says "not written down yet" (filling in all of this project's Checks is a large extra the user did not ask for).
- [auto-yes] Where is the Run Record kept? → JSON in the evidence folder, which git ignores: the latest as `run-record.json` and a copy per run in `runs/`.
- [auto-yes] A project still filed by plan? → no page, and one line saying why and which plan moves its tests.
- [auto-yes] A one-set project that has never been run with the runner? → the page opens with every thing "not run yet" and the command to run.
- [auto-yes] "run my tests" in a chat? → `show-tests` runs the layer and then opens the page (an explicit ask is the only thing that runs anything).
- [auto-yes] Many problems with one cause? → three or more in one part with the same reason become one row, such as "34 things couldn't run: the files they read in plan/plan-3/ were deleted" (otherwise one cause buries every other problem).
- [auto-yes] 🟡 How big must it cope with? → 2,000 approved things, written and drawn in under 2 seconds each (guess, no research).
- [auto-yes] 🟡 Its colors? → the Plan View's palette, with GitHub's green, red, amber and purple for the four signs, always with a shape and a word (guess, no research).
- [auto-yes] What does "since" compare with in the snapshot? → the Baseline verdict the judge already picks, so no extra file is kept.
- [auto-yes] The link after a build? → a page built from the final verification's Run Record, saved in the folder the build was started from, as the last line of the report.
- [auto-yes] The demo menu? → the page, the card, the PR snapshot, which sign a thing gets, and the Run Record; then "enough" (together they cover every requirement of the ticket).
- [auto-yes] The Task breakdown? → 39.1 Run Record, 39.2 the page, 39.3 PRs and the link, each waiting for the one before.
- [auto-yes] Task 39.1? → approved as written.
- [auto-yes] Task 39.2? → approved as written.
- [auto-yes] Task 39.3? → approved as written.
- [auto-yes] Rules for risky parts? → only the two rules of the other test plans (freezing Checks may allow this plan's lines; practice runs stay in throwaway places); nothing here deletes data or touches a service other than plan 36's sample repo.
- [auto-yes] The whole plan? → approved.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 39.1 | Every run leaves a Run Record | run this project's tests with `python3 test/record_run.py` and read in one file how each Check did and why, the commit and files it ran on, and see a crash, a skip and a Check that changed its result recorded as not passed | `plan/plan-39/task-1.md` | `skills/cross-verification/templates/run-record.md`<br>`skills/cross-verification/templates/runners/unittest-record-run.py`<br>`skills/cross-verification/templates/layer.md`<br>`skills/cross-verification/templates/coverage-map.md`<br>`skills/cross-verification/tools/check-coverage-maps`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/cross-verification/playbooks/one-set.md`<br>`test/record_run.py`<br>`test/coverage/layer.md`<br>`test/coverage/*.md` (only their new `Not tested` tables, and the new `cross-verification.md`)<br>`test/cross_verification/`<br>`test/fixtures/plan-39/`<br>the Check files that freeze the text of a file above |  | no |
| 39.2 | See all your tests on one page | say "show me my tests" and get this project's page: what needs you, the map, the table, each part's list, a card for every thing, the plan filter and the warning when files changed | `plan/plan-39/task-2.md` | `skills/cross-verification/tools/show-layer`<br>`skills/cross-verification/tools/layer-view.html`<br>`tools/show-layer`<br>`skills/show-tests/SKILL.md`<br>`rules/cross-doors.md`<br>`.claude/skills/verify-cross-skills/SKILL.md`<br>`test/cross_verification/`<br>`test/coverage/cross-verification.md`<br>`test/fixtures/plan-39/`<br>the Check files that freeze the text of a file above | 39.1 | no |
| 39.3 | Your tests in every PR and after every build | build a sample plan and see the snapshot in each Task PR's Tests part and in the Plan PR, and the link to the page in the build's last message | `plan/plan-39/task-3.md` | `skills/cross-verification/tools/show-layer`<br>`agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/templates/pr.md`<br>`skills/cross-execute/SKILL.md`<br>`README.md`<br>`docs/plan-files.md`<br>`docs/skill-catalogue.md`<br>`test/cross_verification/`<br>`test/coverage/cross-verification.md`<br>`test/fixtures/plan-39/`<br>the Check files that freeze the text of a file above | 39.2 | no |
> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: Built in `.claude/worktrees/plan-39` on `worktree-plan-39` from `origin/main` at 45e6298 (plans 31 to 37 in main), not in `.cross-worktrees/`. That branch is the Plan Branch; the Tasks are built on it one after another (39.1, then 39.2, then 39.3), and one PR goes to `main`. Plan 33 put this plan's Checks in the one set: `test/cross_verification/`, `test/coverage/cross-verification.md`, fixtures in `test/fixtures/plan-39/`.
- 2026-12-10: Drift: this base has 11 Areas with Coverage Maps, not demo 01's 8 (`cross-critique`, `cross-design` and `cross-verification` came after the demo). The Layer File's `## Areas` lists all 11.
- 2026-12-10: Undecided choices, hands-off: the runner's command line and outcome table, the two new tables' columns, `show-layer`'s options, exit codes, output lines, data block and DOM ids, and the snapshot's options are fixed in `plan/plan-39/run/contract.md`, which the layer and the builders both follow.
- 2026-12-10: Task 39.1's product side (run-record template, reference runner, the two tables, `check-coverage-maps`, `/cross-verification` text) was built by a general-purpose builder told not to open `test/`, because the installed hook lets `cross-execute-sub-chef` edit only under `.cross-worktrees/`. A Verification Handler wrote Task 39.1's Checks at 77bbfbc.
- 2026-12-10: The user stopped all verification to save tokens: no judges, Verification Handlers, whole-layer runs or new Checks from here on. Tasks 39.2 and 39.3 and the words entry were built by the Execution Agent itself and are unverified. No Checks exist for 39.2, 39.3 or the plan-level items.
- 2026-12-10: Not done, and left for a Verification Handler: applying the runner to this project (`test/record_run.py`, the Layer File's `Run all` and `## Areas`, and the 19 `Not tested` rows from the old maps of plans 1, 2, 3 and 5 at 450d44a^: 7 and 2 in `cross-research`, 6 and 4 in `cross-plan`). These are Verification Layer files, which only a Verification Handler changes.
- 2026-12-10: Choices made: the snapshot's options `--touched`, `--title` and `--marker`; parts the Baseline summed in one "other parts" row count as unchanged when their ✓ total is unchanged; a Not tested row counts as already there unless its part was touched; `show-layer` writes the evidence folder's `.gitignore` (`*`) when git does not ignore it, as the runner does; the decision record is 0044, the next free number on `origin/main`.
- 2026-12-10: Closing line. Built: Tasks 39.1 (product side), 39.2 and 39.3, and the words entry. Not verified: all three Tasks. Not done: the runner applied to this project, practice runs 1 to 3 and the two-judge scoring (no `cross-pr-sandbox` repo), the 🟡 looks at the first screen and the card.
