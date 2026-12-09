# Plan: Tests you can trust

**id:** 34  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
`/cross-verification` decides on its Checks the way ADR 0030 says, and makes them good enough to trust. Each approved item gets one Check that uses the real app or skill as a person would, and the detailed cases go through the outside of a piece the plan names. Checks are strict when in doubt: a crash, a skip or a Check that could not run is never a pass, and a failure says what was expected and what was found. Every Non-negotiable's Check is proven by breaking that Non-negotiable on purpose in a throwaway copy. Items only the user can judge become `needs-human` with a picture beside the demo. `/cross-verification` compares at least 3 ways only when the choice is tricky, and leaves one line saying why. Every changed Check, including one changed in the middle of a Task, is reviewed by a second fresh agent before anything relies on it. A rejected change is undone and redone by a fresh agent, and a builder only ever hears yes or no.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** today the layer can only be understood by reading piles of files, and the user wants more faith that it is well built (goal 5 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). They want `/cross-verification` to weigh its options as pstack does and to test at the seams.
- **Why this result:** from [How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43): only a Check that works like a person proves what the user will see, only Checks at a piece's outside are fast enough for every odd case, and a Check of the inside fails when code is tidied although nothing broke. A false pass is worse than a false alarm. From [When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40) and [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66): agents go easy on their own work, so the maker never has the last word, and every changed test gets a second fresh agent.
- **Why this approach:** pstack's simpler way where it already answers the question (ticket 66). Changing existing skill text as little as possible (the map's Notes). The user accepted every recommendation in this plan without adding reasons ("asume that i asy yes to every single one of your recmendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Judging skills, whose results vary: 3 requests, saved results, the Quality List and two judges on different models. That is [Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84). This plan's rules still apply to the Checks it makes.
- Where Checks live, how they are labelled, and their history: [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81) (plan 32). This plan only writes its one-line "chose X over Y and Z" into the `Why` column plan 32 adds.
- Writing Checks Task by Task, and the builder's own tests: [Plan: Tests one Task at a time](https://github.com/rosscarmen71/cross-stack/issues/85).
- The judge looking for cheating when every Check passes, the line on a PR for an unproven suspicion, a fresh agent after a failed fix, and builders using helpers: [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90).
- What a build does when a Check already could not be trusted before the plan: [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91).
- How `needs-human` and the other signs are drawn: [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92).
- Moving this project's existing Checks, or repairing its broken ones: [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82).
- The copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/plan_32/` and `test/hooks/`) may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-verification` writes one Check like a person for each approved item and the detailed cases through a piece's outside, lands every path of demo 01 on the outcome shown, proves each Non-negotiable's Check by breaking it in a throwaway copy, and reports 🟡 items as `needs-human`. Its judge asks the three questions of every changed Check. During a build, every change a Verification Handler makes to an existing Check is reviewed by a fresh `cross-judge-chef` before the next verification, and a rejected change is reverted and redone. The judge counts a crash, a skip or a Check that could not run as a failure, and reports `needs-human` Checks in its verdict. `principle-never-weaken-a-check` allows a repair that still demands the same thing, and only after the review.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-34/demos/01-what-happens-before-a-check-is-trusted.html` (+ `.spec.md`): every case a Check can be in, from being written, to proving a Non-negotiable, to being changed, to being run, each with what happens. Made with the decision-tree playbook.
- Each `final verification` item of a plan gets exactly one Check that uses the real app or skill. Every other Check of that item goes through a piece the plan names, or through the whole app or skill if it names none.
- No Check reads or imports a file inside a piece, unless the request is about that exact file.
- A Check's failure message says what was expected and what was found.
- A Check that crashes, is skipped or cannot run counts as failed, in `/cross-verification`'s own red-first run and in every judge's verdict.
- `/cross-verification` runs the whole layer a second time in reverse order, where the runner allows it, and otherwise runs each Check on its own. Any Check whose result changes is a flaky Check and is repaired.
- After the layer is built, every Non-negotiable is broken on purpose in a throwaway copy, and each of its Checks must fail. A Check that still passes is made stricter, after comparing 3 ways, and the break is tried again. The break tried and the failure seen are recorded as Evidence.
- An item marked 🟡 in the plan gets a Check that captures a picture next to the item's demo and reports `needs-human`. It never counts as passed until the user says so, and the work that does not depend on it carries on.
- In the three tricky cases, and only then, at least 3 ways are compared, and one line "chose X over Y and Z because …" is left in the Check's history `Why` (one-set project) or the Coverage Map's notes (project filed by plan). Nobody is asked.
- `/cross-verification`'s judge asks of each changed existing Check: did the plan ask for it, or is it a repair that still demands the same thing? Does it check less? Does it still fail when the code is broken on purpose? A rejected change is undone and redone by a fresh Verification Handler, and the redo is judged again.
- During a build, every change a Verification Handler makes to an existing Check, other than wording only, is reviewed by a fresh `cross-judge-chef` before any verification runs on it. A rejected change is reverted and redone by a fresh Verification Handler, whose brief points to the reviewer's reasons.
- A builder hears only `approved` or `rejected`. The reviewer's reasons are saved in `<evidence folder>/check-reviews/<commit>.md`, which the builder's hook refuses to open.
- **Non-negotiable 1 · Nothing unclear counts as a pass.** **Verify by:** on a sample layer with one Check that crashes, one marked skip and one whose tool is missing, `/cross-verification`'s red-first run and a judge's verdict both list all three as failed.
- **Non-negotiable 2 · No change to a Check is relied on before a fresh agent reviews it.** **Verify by:** in practice run 2, the reviewer is started after the Verification Handler's commit and before the next verification, and in practice run 3, a change to wording only starts no reviewer.
- **Non-negotiable 3 · A builder never sees a Check or the reasons for rejecting one.** **Verify by:** in practice run 2, the builder's transcript holds only `approved` or `rejected`, and the hook refuses its attempt to read `check-reviews/`.
- **Non-negotiable 4 · Every Non-negotiable's Check is proven by a real break, never in the project.** **Verify by:** in practice run 1, each Non-negotiable has a recorded break with a failing Check, one sample guard is fooled and made stricter, and the project's files are unchanged afterwards.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Line numbers are from today's text. Plan 32 changes some of the same lines first, and this plan is written to apply after it.
- **Plan 32 first.** This plan waits for plan 32 (One set of tests) and plan 24 (The other shared rules) to be in main. Plan 24's three principles already exist in `skills/`. Plan 32 is approved, not built.
- **Where a Check tests.** `skills/cross-verification/SKILL.md` step 5.2 (L113–114) already asks for observable behavior and stable entry points, but not for one Check like a person per item, nor for never testing inside a piece. `playbooks/from-scratch.md` step 3 (L33–40) adds one Check per spec line and per visual demo, with no rule on where each tests.
- **Strictness.** Nothing says a crash, a skip or a Check that could not run is a failure. `agents/cross-judge-chef/AGENT.md` step 5 (L29) compares pass and fail only. Nothing says a failure must name what was expected and found, or that Checks must run in any order.
- **No sabotage.** Only a guard Check is broken on purpose, once, when it is written (SKILL.md L116). Non-negotiables are not broken after the layer is built.
- **🟡 items.** Nothing turns a 🟡 item into a `needs-human` Check, and the Verdict Format in `skills/cross-execute/playbooks/handle-verification.md` (L30–39) has no place for one.
- **Weighing options.** Nothing compares ways or leaves a line saying why. ADR 0014's two-tier weighing is replaced by ADR 0030, and the skill never had it.
- **Changed Checks.** `/cross-verification` step 6.3 (L129–132) asks the judge only whether a Check "looks weakened". `agents/cross-verification-chef/AGENT.md` L22 skips the judge when started inside a Task and says "The Task's next verification covers your change". `handle-task.md` steps 4.1 and 4.5 (L52, L61–62) and `handle-verification.md` step 5 (L51) start a Verification Handler and go straight on to verify. `skills/principle-never-weaken-a-check/SKILL.md` L11 allows a change only when the plan changed the behavior.
- **Guides.** `docs/plan-files.md` L95–109 shows the verdict form, and `docs/judge-decision.md` points to the drawing of what each kind of failure leads to.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A Check that crashes, is skipped or cannot run now fails a build.** Today a judge only compares pass and fail, so a skipped Check can slip through. You didn't ask for this directly: it follows from "strict when in doubt".
- ⚠ **Builds wait for a review after every change to a Check.** Today a Verification Handler's change inside a Task is verified straight away. After: a fresh reviewer is started first, which adds one agent per changed Check.
- ⚠ **The judge's verdict gains a `Needs your eye` line,** and a plan with a 🟡 item is not `done` until you say yes to its picture.
- ⚠ **`/cross-verification` runs the layer twice,** the second time in reverse order, so it takes longer.
- **Every Non-negotiable is broken on purpose** in a throwaway copy once the layer is built, not only guard Checks when they are written.
- **`principle-never-weaken-a-check`** also allows a repair that still demands the same thing, once a fresh agent has said yes.
- **Older guards that freeze the text** of `/cross-verification`, `/cross-execute`, the two agents and the principle allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Change as little as possible.** Only the lines named in the Current Delta change, and each changed step gets the principle it now follows on its `Principles:` line or in brackets at the end of its sentence: `principle-maker-never-has-the-last-word` for every review of a changed Check, and `principle-shaping-or-settled-work` for where a Check tests.
- **Where a Check tests** goes in `/cross-verification` step 5.2 and `from-scratch.md` step 3: one Check like a person per item, marked `person` in the Check list; the detailed cases through the outside of a piece the plan names (its `Seam`), or the whole thing if it names none; never inside a piece unless the request is about that file. Plan 32's `one-set.md` and `from-existing.md` follow `from-scratch.md` step 3, so they need no change of their own.
- **Strict when in doubt** is a new Non-negotiable of `/cross-verification`, and a sentence in the judge's step 5: crashed, skipped, errored or could not run counts as `fail`. A Check never skips itself: a missing tool makes it fail with what is missing.
- **Plain-words failures** go in step 5.2: the message says "expected …, found …".
- **Any order** goes in step 6.1: a second run in reverse order where the runner has an option for it, otherwise each Check on its own.
- **Breaking Non-negotiables** is a new step 6.2 of `/cross-verification`, before the judge: for every Non-negotiable, make a throwaway copy with `git worktree add --detach` in a temporary folder, break it there in the plainest way that should be caught, run its Checks, and save the break and the failure as Evidence in `<evidence folder>/breaks/<non-negotiable>/`. A fooled Check is made stricter, after comparing 3 ways, and the break is tried again. The copy is removed afterwards. The old step 6.2 becomes 6.3, and so on.
- **🟡 items** become `needs-human` Checks in `from-scratch.md` step 3: they drive the real surface and save a picture next to the demo's name in their Evidence. The judge lists them under `Needs your eye`, never as passed. The Execution Agent records the user's answer in `plan/plan-<id>/verdicts/needs-human.md`, and the final verification entry is `done` only when each has a yes for a commit with no later change to that item's Task's files.
- **Weighing options** is one new paragraph in step 3, "When it is tricky", with the three cases, the order of choice (most likely to catch a real break, then the simplest), no question to the user, and where the one line goes.
- **The review of a changed Check** is done by a fresh `cross-judge-chef`, which can read Checks and edits nothing. Its definition gains a section, "Reviewing a changed Check": read the diff of the commit next to the plan, answer the three questions with proof, try the break in a throwaway copy for the third, save the reasons to `<evidence folder>/check-reviews/<commit>.md` (the only file it writes, through the shell, as Checks already write Evidence), and reply `approved` or `rejected` only. Whoever started the Verification Handler starts the reviewer: the Execution Sub-agent in `handle-task.md` steps 4.1 and 4.5, the Execution Agent in `handle-verification.md` step 5. On `rejected`: `git revert` the commit, start a fresh Verification Handler with the same brief plus the path to the reasons, and review its change too. A change to wording only starts no reviewer, and the Verification Handler says in its reply when that is all it changed.
- **`cross-verification-chef`'s "Started inside a Task"** keeps skipping the judge, and says instead that whoever started it starts the reviewer. It replies with its commit and `done`, `done, wording only`, `already covered` or `stopped`.
- **Proof.** Ordinary Checks on the skill and agent text, and on sample layers for Non-negotiable 1. Then 3 practice runs with a scripted user, in a test home that installed the stack from the README, on throwaway projects: (1) `/cross-verification` on a tiny new project whose plan has two Non-negotiables, one 🟡 item and an item with no clear way to test; one guard is written to be fooled at first; (2) a one-Task build where the Task needs a Check changed, and the scripted Verification Handler's first change widens a timeout the plan did not ask for; (3) a one-Task build where a Check's comment has a typo to fix. Two judges on different models score each run against demo 01, and the user reads the results.
- **New words, waiting in this plan until it is merged:** **Check Review** (a second fresh agent's review of a changed `Check`, before anything relies on it, with three questions). **Needs-human Check** (a `Check` for a 🟡 item, which captures what the user must judge and never passes by itself). **Guard Check** gains "and is broken on purpose to prove it fails".
- **Non-negotiable 5 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Non-negotiable 6 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run this plan and asume that i asy yes to every single one of your recmendetions". No demo, Task or choice was shown to them before approval. ("asy" probably means "say", "recmendetions" means "recommendations".)
- [order] Built once plan 24 (The other shared rules) and plan 32 (One set of tests) are in main. Plan 32 changes some of the same lines first.
- [id] This plan took 34, not 33, because the chat writing [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) is open at the same time and is likely to take 33.
- [words] The glossary says Non-negotiable, not "must-have", so this plan does too.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 34.1 | `/cross-verification` writes Checks you can trust | run `/cross-verification` on a new project and see one Check like a person per item, a Non-negotiable broken on purpose with its record, a 🟡 item reported `needs-human`, a skipped Check counted as failed, and one line saying why a tricky Check was written as it was | `plan/plan-34/task-1.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/principle-never-weaken-a-check/SKILL.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/fixtures/plan-34/` |  | no |
| 34.2 | Builds review every changed Check | build a Task that needs a Check changed, and see a fresh reviewer reject a weakening change, the change undone and redone, the builder hear only "rejected", a typo fix go through with no review, and the verdict list a `needs-human` Check | `plan/plan-34/task-2.md` | `agents/cross-judge-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`docs/plan-files.md`<br>`docs/judge-decision.md`<br>`agents/hooks/guard-verification-layer.py`<br>`test/hooks/`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/fixtures/plan-34/` | 34.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
