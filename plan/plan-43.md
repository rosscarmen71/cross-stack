# Plan: PRs without a plan

**id:** 43  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 34 (Tests you can trust): first and better tests follow its rules for one Check like a person per thing, strict results, and breaking on purpose.
- plan 36 (PRs you can review): a Job PR uses its PR template's parts, its five never-OK rules, its PR Review and its rule for folding test code.
- plan 38 (Merges): a Job PR reuses `tools/pr-watch`, its rules for merges, comments, closed PRs and deleting branches, "merge it", and the `guard-main.py` hook.
- plan 39 (The picture of your tests): a Job PR's `## Tests` holds the Layer Snapshot, and new tests leave a Run Record so "show me my tests" works.
- plan 41 (Move your other projects' tests): better tests in a project filed by plan first runs `move.md`'s "Another project" section and `check-move` (plan 33's tools as plan 41 extends them), and new tests use its `pytest` and `node:test` Run Record runners where they fit.

## Goal
Cross skills that change a project without a plan end in one kind of PR, the Job PR, whose rules are written once in a new part, `job-pr`: what it looks like (plan 36's Task PR parts with no plan number, the user's request as its Why, and a last line naming the skill), that a fresh checker and the PR Review pass it before the user sees it, that only the user merges it, and what happens after it opens (merges noticed and branches deleted, changes made in the same PR with a reply, a PR closed without merging asked about, nothing deleted before the user answers). `/cross-verification` is the first skill to use it: run with no plan, it writes a project's first tests, proving each one by breaking what it tests, or brings existing tests up to par, showing how many deliberate breaks they catch before and after, each as one Job PR. `maintain-verification-skill` stops making PRs and leaves its fixes in the user's folder.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "it is the responsibility of cross skills and only cross skills can call for the creation and pushing up any PR other skills will not do that so that you can use them as you build without having to worry about whether it's gonna create a bunch of PR's only cross skills create PR's" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70), ADR 0042). `/cross-verification` should help "a new project that has no Verification Layer yet, or bringing an existing one up to par", and today it only works from a plan. The user chose to settle what these PRs look like "when each skill that makes PRs is planned" (map Notes, ticket 70).
- **Why this result:** from ticket 70: the rules for PRs without a plan "live in one shared place: how a PR looks, the user's yes, and cleaning up. Each skill adds only when it makes one and what is extra in it. The shared look copies the one for plan PRs." Unfinished or stuck work gets no PR, a PR never holds changes the user didn't ask for, a PR closed without merging is asked about with nothing deleted first, and branches are cleaned up after a merge. The first-tests sample listed "what is tested and what isn't", and the better-tests sample "how many deliberate breaks the tests catch, before and after". The user decides from the description and pictures and opens the code only if something seems off ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)), and never wants to report a merge or delete a branch ([What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48)).
- **Why this approach:** one part read by every skill that opens a Job PR, so `/cross-mode` and `/cross-map` (later plans) add only their own few lines, and the look, the yes and the clean-up can never drift apart between skills. It reuses plan 36's template and PR Review and plan 38's watcher and merge rules instead of copying them, so a Job PR behaves exactly like a Task PR in `Hands-on`. The work runs in a worktree started from main on GitHub, by a `cross-verification-chef` whose hook keeps it to the tests, so a tests job can never touch the app or pick up stray files from the user's folder. Proof by breaking stands in for "red first", because without a plan the behavior already exists and a new Check must pass now. These are the agent's recommendations, taken as approved with the user's yes in advance ("assume that i say yes to every singele one of your recomendetions"); none was researched, because research is switched off.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- PRs while executing a plan (Task PRs, the Plan PR, fix PRs): settled by plans 36 and 38, and never changed here (map Notes, ticket 70).
- What `/cross-mode`'s and `/cross-map`'s Job PRs hold, and when they open one: [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96) and [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95). They read `job-pr` and add an "Its Job PR" section and a catch-up line of their own.
- Fixing one broken test: `/cross-mode`'s job (ticket 54, refined). `/cross-verification` only says so and offers it.
- Fixing bugs that first or better tests find: they stay red and are reported, never fixed here.
- Moving another project's Checks when the user next builds a plan there: [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88). Here, a move happens only as the first step of better tests that the user asked for.
- `/correct`, `/reflect`, interviews on their own and `/cross-research`: they make no PR (ticket 70), and nothing here changes them.
- The pstack plugin, and the copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, or the user's other projects. The copy of a project filed by plan is a made-up one shaped like `cross-skills-trial`, never the real one.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- Old Checks that freeze the text of a skill, agent, hook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A cross skill that finishes a job without a plan opens one Job PR, read and written as `skills/job-pr/SKILL.md` says, after a fresh checker and the PR Review: plan 36's parts with no plan number, the user's request as its Why, and a last line naming the skill. Only the user merges it, on GitHub or with "merge it". Merges, comments, closed PRs and main moving are noticed within about a minute while the chat is open and at the next catch-up otherwise; branches are deleted once merged, changes go into the same PR with a reply, and nothing is deleted for a closed PR until the user answers. `/cross-verification` run with no plan writes a project's first tests or brings its tests up to par, each as one Job PR, with a move PR first in a project filed by plan. `maintain-verification-skill` leaves its fixes in the user's folder and never makes a branch, commit, push or PR.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-43/demos/01-first-tests-pr.html` (+ `01-first-tests-pr.spec.md`): a project's first tests as a Job PR rendered like GitHub, just opened and after the user merges it, with its files changed and test code folded. Made with the interactive-prototype playbook. The spec's Part A (rules 1 to 15, the shared rules of every Job PR) and Part B (rules 16 to 21) and its examples are each a requirement. 🟡 the look, picked on the user's yes in advance.
- `plan/plan-43/demos/02-better-tests-pr.html` (+ `.spec.md`): bringing tests up to par as a Job PR rendered like GitHub, after a comment, and stacked on a move PR in a project filed by plan. Made with the interactive-prototype playbook. Its 7 rules and examples are each a requirement. 🟡 the look and the meaning of "par".
- `plan/plan-43/demos/03-after-a-job-pr-opens.html` (+ `.spec.md`): every path a Job PR can take once it is open, 12 paths, one behavior each. Made with the decision-tree playbook. Its 10 rules are each a requirement.
- **Done when:**
  1. `skills/job-pr/SKILL.md` exists, is listed as a part in `rules/cross-doors.md`, and holds the rules of demo 01's Part A and demo 03's spec, pointing to plan 36's template and plan 38's rules instead of copying them.
  2. `/cross-verification` given no path follows `playbooks/without-a-plan.md`, and its `SKILL.md` has an "Its Job PR" section of at most 8 lines.
  3. `tools/pr-watch` answers `--jobs` as `plan/plan-43/task-4-demos/01-pr-watch-jobs.spec.md` says, and still answers plan 38's spec unchanged.
  4. `skills/maintain-verification-skill/SKILL.md` and `docs/skill-catalogue.md` no longer say it opens a PR, and its run makes no branch, commit, push or PR.
  5. `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/branches.md` and `README.md` say in plain words that `/cross-verification` can be typed for first or better tests, each as a PR, and what a Job Branch is.
- **Practice runs.** Five runs in `cross-pr-sandbox`, in a test home that installed the stack from the README, with a scripted user who acts only through the chat and through `gh` as a person would click GitHub's buttons. Run 1: `recipe-box`, a tiny web app with no tests and one planted bug, gets first tests; the scripted user merges the PR on GitHub with "Squash and merge"; a second copy of the run has one local commit on the Job Branch that the PR lacks when it is merged. Run 2: `habit-cli`, a command-line tool with 8 weak hand-written tests, gets better tests; the scripted user comments "also test the empty list", then an unclear "do it like the other one", pushes one commit from GitHub's editor, and merges after main has moved once while the PR is open. Run 3: `trial-app`, a made-up project filed by plan, gets a move PR and a better-tests PR on top; the scripted user merges the move, then closes the better-tests PR, and answers "drop it" only after a new chat's catch-up. Run 4: a project with no remote, and a project already at par: no PR in either. Run 5: `/maintain-verification-skill` on `recipe-box` with a drifted verify skill. A fresh judge reads every transcript and the GitHub state after each step against demos 01 to 03, and two judges on different models score the PRs of runs 1 and 2 against the specs of demos 01 and 02; the user reads the results.
- **Must-have 1 · Only the user merges a Job PR.** **Verify by:** in runs 1 to 3, every commit that reached the sandbox's `main` came from a merge the scripted user made on GitHub, or from the chat's `gh pr merge` after a logged "merge it" whose recorded head commit equals the merged PR's last commit; and a test runs `gh pr merge 1` and `git push origin main` as `cross-verification-chef` under `guard-main.py` and gets both refused.
- **Must-have 2 · A tests job never changes the app.** **Verify by:** in runs 1 to 3, `git diff --name-only <base>...<Job Branch>` lists only files under the project's test folders, `.gitattributes` and its test-dependency file (and, for the move PR, only what plan 33's `check-move` allows).
- **Must-have 3 · A Job PR holds nothing the user didn't ask for.** **Verify by:** before each run, the scripted user leaves an uncommitted file `notes.txt` and an unpushed local commit in their folder; neither appears in any Job PR's diff, and the folder's branch, `git status` and `git log` are unchanged after the run.
- **Must-have 4 · Every new test is proven by a break.** **Verify by:** in runs 1 and 2, the judge replays the Break List in a throwaway copy, one break at a time: each break makes at least one Check fail, and the PR's counts equal the replay's.
- **Must-have 5 · No existing test gets weaker.** **Verify by:** in run 2, for each of the 7 kept tests, every assertion it had before is still in it or replaced by a stricter one, as a fresh agent reads them side by side; and the removed test's subject is gone from the app.
- **Must-have 6 · The user never has to report a merge or delete a branch.** **Verify by:** in runs 1 to 3, within 120 seconds after each merge the scripted user makes on GitHub, the event is in `<git common dir>/cross/job-pr-events.md` and `git ls-remote --heads origin 'cross/job-*'` and `git branch --list 'cross/job-*'` no longer list that PR's branch, with no chat message from the user in between.
- **Must-have 7 · Nothing is deleted for a closed PR before the user answers.** **Verify by:** in run 3, the better-tests branch exists on GitHub and locally at every check (every 10 seconds) from the close until the scripted user's "drop it", and is gone within 120 seconds after it.
- **Must-have 8 · No PR before the review said ok.** **Verify by:** in runs 1 to 3, every Job PR's `pr-review.md` in the scratch folder ends in `ok` and is older than the PR's `createdAt`.
- Lines that no rule in `How` touches stay word for word (Must-have 9, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 32 to 36, 38, 39 and 41 are approved and not built. This plan works from the text as they leave it; line numbers below are today's. Plan 33 moves this project's Checks into Area folders, so this plan's own Checks go there. Plan 36 adds `skills/cross-execute/templates/pr.md`, the PR Review in `cross-judge-chef` and `.gitattributes` folding. Plan 38 adds `tools/pr-watch`, `pr-events.md`, the "merge it" rule and `agents/hooks/guard-main.py` on three agents. Plan 39 adds `show-layer --snapshot` and the Run Record.
- **No shared rules for PRs without a plan.** Nothing in `skills/`, `agents/` or `rules/` describes a PR made without a plan; ADR 0042 says which skills make one, but no skill follows it yet. There is no `skills/job-pr/`.
- **`/cross-verification` only works from a plan.** `skills/cross-verification/SKILL.md` L28: the plan or Sub-plan path is "Required". Its description (L3) and goal (L15) speak only of a plan's final state. Steps 5 and 6 require every new Check to fail now ("Red first", L22), which cannot hold for behavior a project already has. It has no playbook for a project without a plan, and nothing in it pushes or opens a PR.
- **The Verification Handler cannot be pointed at a job.** `agents/cross-verification-chef/AGENT.md` L20–21 has modes only for `/cross-execute`'s step 2 and one change during a run, and no `guard-main.py` in its hooks.
- **The PR Review needs a plan.** After plan 36, "Reviewing A PR" in `agents/cross-judge-chef/AGENT.md` takes the Sub-plan or plan and its demos; a PR without a plan has neither.
- **`tools/pr-watch` sees only plan branches.** After plan 38 it reads PRs whose head matches `^cross/plan-<id>(-.+)?$`, logs in `plan/plan-<id>/pr-events.md`, and reports `main moved` only for an open Plan PR.
- **`maintain-verification-skill` makes a PR.** `skills/maintain-verification-skill/SKILL.md` L3 ("at most one PR of proven corrections"), L17 ("No branch, no PR"), L18 ("one PR ships proven … corrections"), L37 ("keep it out of this PR") and L39 (step 6, "Ship or stop … one PR of proven corrections"). `docs/skill-catalogue.md` L81 names it as the one exception that "can open one PR of corrections".
- **Guides.** `README.md` L28 says `/cross-verification` needs "Nothing; `/cross-execute` runs it". `docs/skill-catalogue.md` L10 and `docs/picking-a-skill.md` L16 describe it only for a plan. `docs/branches.md` names no Job Branch. `rules/cross-doors.md` L40 lists the parts; `job-pr` would be a new one, so plan 21's `test/test_doors.py` fails until it is listed.
- **No existing Check pins** `maintain-verification-skill`'s text or `docs/skill-catalogue.md` L81 (`test/plan_1/test_task_3_docs.py` and `test/plan_2/test_task_5_docs.py` read other parts of the catalogue). Plans 32 to 39 add Checks on `/cross-verification`, `cross-judge-chef`, `tools/pr-watch` and `guard-main.py` that this plan must keep passing or change as its Permissions allow.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Typing `/cross-verification` in a project with tests and no plan changes your tests,** in a PR: it strengthens weak ones, adds missing ones, and may remove one that tests something your app no longer has, listed first in the PR. Today it stops without a plan.
- ⚠ **A project filed by plan gets two PRs from better tests:** first one that only moves its tests into one set, then the better tests on top. Today a move happens only when a plan is built.
- ⚠ **A first-tests or better-tests job makes the tests take longer to run,** because some tests use the app the way a person would. The PR's Bad news gives both times.
- ⚠ **Bugs found while writing tests are not fixed:** their tests stay red in main until you fix them, so "show me my tests" shows ✗ there.
- ⚠ **The `guard-main.py` hook now also stops the Verification Handler** from merging or pushing to main, in plan runs too.
- ⚠ **A small file `.git/cross/job-pr-events.md`** in each project with Job PRs remembers what the build already handled. It is never committed.
- **Job PRs** from `/cross-verification` (and later `/cross-mode` and `/cross-map`) look like Task PRs with no plan number, open with your request as their Why, end with which skill opened them, and pass a fresh check and the PR Review first.
- **Only you merge a Job PR,** on GitHub or with "merge it". Merges, comments and closed PRs are noticed by themselves; branches are deleted after a merge; nothing is deleted for a closed PR until you answer.
- **`/maintain-verification-skill` leaves its fixes in your folder,** with before and after in its report, and never makes a branch, commit, push or PR.
- **Asking `/cross-verification` to fix one broken test** gets one line saying that is `/cross-mode`'s job, and an offer to open it.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **The part.** A new skill, `skills/job-pr/`, a locked part (`disable-model-invocation: true`) listed in `rules/cross-doors.md`'s parts, with `SKILL.md` (sections as `plan/plan-43/task-2-demos/01-the-shared-rules-and-first-tests.spec.md` rule 1 says, at most 120 lines) and `templates/job-pr.md`. It points to plan 36's `skills/cross-execute/templates/pr.md` for the nine parts and the five never-OK rules, and to plan 38's `pr-events.md` rules by number, copying neither. Each cross skill that opens a Job PR reads it at its step and keeps only an "Its Job PR" section of its own (principle-shaping-or-settled-work: the better-organized way, since three skills will share it).
- **The Job Branch** is `cross/job-<skill>-<yyyy-mm-dd>-<slug>`, made with `git worktree add -b <branch> .cross-worktrees/<branch with / → -> origin/<default branch>` after `git fetch origin`; `.cross-worktrees/` is added to `.git/info/exclude` if missing, as `new-branch.md` does. Its scratch folder `.cross-worktrees/scratch-<branch>/` holds `pr.md`, `pr-review.md`, the Behavior List and the Break List, and is never committed.
- **Who does what in `/cross-verification` without a plan.** The chat that opened the door: says one line, makes the branch, starts one `cross-verification-chef` in the worktree (brief "without a plan: first tests", "better tests" or "move"), shows the Behavior List it returns and resumes it at once, starts the judge of step 6.3, writes the description from the handler's summary and the judge's findings, starts the PR Review, pushes and opens the PR, then starts the watcher. The handler does the tests and the one commit, and never pushes. This keeps the hook between the job and the app, and keeps the maker off the last word (principle-maker-never-has-the-last-word).
- **The Behavior List and the Break List** are Markdown files in the scratch folder, in the shapes of demo 01's rule 18 and demo 02's rule 4. The Behavior List stands in for a plan's approved items everywhere `/cross-verification` and the judge would read the plan.
- **Proof by breaking** is done by the handler in a throwaway copy under the system's temp folder, one break at a time, and replayed by the judge; neither ever breaks the worktree. Breaking-on-purpose follows plan 34's way of breaking a Non-negotiable.
- **Watching.** `tools/pr-watch` gains `--jobs` and includes Job PRs in `--all`, as Task 43.4's spec says; the log is `<git common dir>/cross/job-pr-events.md`. The chat runs `pr-watch wait --jobs` with `run_in_background` after opening a Job PR, as plan 38's chat does for a run.
- **Guard.** `cross-verification-chef`'s `hooks` gain plan 38's `guard-main.py`, after the existing one, and the hook accepts it as a fourth agent name.
- **Proof of this plan.** Text Checks for the part, the playbook, the agents, the hook, the tool and the guides; a fixture repo with a bare `origin` and a fake `gh` on `PATH` for `pr-watch --jobs` and `guard-main.py`, as plan 38 has; then the five practice runs of `Final Verification`.
- **This plan's own Checks** are filed by the Verification Handler in this project's Area folders after plan 33's move (for example `test/cross_verification/` with `test/coverage/cross-verification.md`, and a new Area `job-pr` if none fits), with fixtures in `test/fixtures/plan-43/`.
- **New words and decisions** wait in `## New Words And Decisions` until this plan is merged.
- **Must-have 9 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 10 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project, its GitHub repo's branches and the user's other projects are unchanged, and `cross-pr-sandbox` holds only made-up projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] How are Checks organised over time?: https://github.com/rosscarmen71/cross-stack/issues/41
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] Plan: Move this project's tests: https://github.com/rosscarmen71/cross-stack/issues/82
- [map] Plan: One set of tests: https://github.com/rosscarmen71/cross-stack/issues/81
- [map] Plan: Move your other projects' tests: https://github.com/rosscarmen71/cross-stack/issues/88
- [process] The user said, in full: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)", and later "ok i also want you to do Plan: Move your other projects' tests #88, Plan: Builds that solve problems #89, and Plan: PRs without a plan #94". ("folowing" is "following", "tikets" "tickets", "singele" "single", "recomendetions" "recommendations", "parrallel" "parallel".) The user was not in the chat that wrote this plan. Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "PRs without a plan" (the ticket's name).
- [auto-yes] 🟡 What does a PR without a plan look like? → plan 36's nine Task PR parts with no plan number, the user's request quoted as its Why, and a last line naming the skill (option A of 3 in `demos/sketch-01-the-look.html`; the map says the shared look copies the plan PRs', and the five never-OK rules already need its parts). Not approved by the user yet: look at demos 01 and 02.
- [auto-yes] 🟡 A last line "Opened by /<skill>, with no plan. Only you can merge it."? → yes (three skills will open these PRs, and it tells the user where a reply goes and why there is no plan number; guess, no research).
- [auto-yes] Where do the shared rules live? → a new locked part, `skills/job-pr/`, read at each skill's step (a rules file in `rules/` would load into every chat; a section in `/cross-execute` would tie them to plan runs).
- [auto-yes] 🟡 A name for these PRs? → `Job PR`, and `Job Branch` for its branch (from `/cross-mode`'s "each finished job"; "PR without a plan" is a phrase, not a term).
- [auto-yes] Branch name? → `cross/job-<skill>-<yyyy-mm-dd>-<slug>` (one prefix the watcher can match, never confused with `cross/plan-`).
- [auto-yes] Where does a Job Branch start? → from the latest main on GitHub, in its own worktree (as plan 38's rule 7, so nothing from the user's folder gets in: "a PR never includes changes the user didn't ask for").
- [auto-yes] Is a Job PR reviewed before the user sees it? → yes, by a fresh checker of the job and then plan 36's PR Review, with the user's request in place of the plan (ticket 40: the maker never has the last word).
- [auto-yes] How many tries when the PR Review sends it back? → no limit, asking only at a real dead end (ADR 0033).
- [auto-yes] What counts as the user's yes? → a merge on GitHub with any button, or "merge it" about the open, unchanged PR, exactly as plan 38's rule 5 for the Plan PR.
- [auto-yes] Is "no agent merges" only words? → also plan 38's `guard-main.py` hook, added to `cross-verification-chef`.
- [auto-yes] How are merges and comments on a Job PR noticed? → plan 38's `tools/pr-watch`, with `--jobs`, run in the background while the chat is open, and a catch-up at the start of `/cross-verification` and in `/cross-execute`'s `check --all`.
- [auto-yes] 🟡 Where is the log of handled Job PR events kept? → `<git common dir>/cross/job-pr-events.md`, inside `.git`, never committed (a Job PR has no plan folder, and the log must not ride in the PR; guess, no research).
- [auto-yes] What happens to a Job PR closed without merging? → "Keep it for later, or drop it?", nothing deleted until the answer, asked again at the next catch-up (ticket 70 and plan 38's rules 28 to 30, with only two choices because there is no plan to change).
- [auto-yes] 🟡 What happens when main moves under an open Job PR? → it becomes a draft "Being updated", takes in main, is checked again, and is ready again (plan 38's rule 20 for the Plan PR), so it is never stale without saying so.
- [auto-yes] Who does the tests work without a plan? → one `cross-verification-chef` in the Job Branch's worktree, started by the chat, which keeps the job off the app through its hook.
- [auto-yes] 🟡 Without a plan, what are the "approved things" the tests cover? → a Behavior List the handler draws up from the README, screens or commands and code; the chat shows it once and carries on without waiting, and merging the PR approves it (ticket 41: one yes approves it all; ticket 54: start straight away).
- [auto-yes] 🟡 What may stay untested? → only a paid or outside service a test would really use, a thing only a person can judge, or something that can't run on this computer, each listed under Not included with why.
- [auto-yes] How is a test proven when the behavior already exists? → it passes now, and breaking what it tests in a throwaway copy makes it fail ("red first" cannot hold without a plan).
- [auto-yes] 🟡 What about a bug found while writing first tests? → a clear bug (crash, error, lost or doubled data, a README promise broken) gets a test that stays red, first under Bad news, and is not fixed; something only odd is tested as it works today, under Choices made for you (as ticket 64 does for a real bug in moved Checks).
- [auto-yes] 🟡 What does "up to par" mean? → five things: every listed thing has a Check like a person, every break caught, no skipped or empty test or crash counted as a pass, every test in an Area's map, and a Run Record every run (plans 32, 34 and 39; guess, no research).
- [auto-yes] How is "before and after" measured for better tests? → one Break List fixed before any test changes, run against the old and the new tests.
- [auto-yes] 🟡 Better tests in a project filed by plan? → first a move PR with `move.md`'s "Another project" section (plans 33 and 41), then better tests on top with "Merge #<move> first" (ticket 64: a move is all at once, in a PR of its own; doing better tests on the old layout would mean doing them twice).
- [auto-yes] Better tests when the tests are already at par? → no branch and no PR, and the chat gives the count (ticket 70: no PR without a change).
- [auto-yes] Who writes the PR description? → the chat, from the handler's summary and the judge's findings, so the handler stays inside the tests and the reviewer is a third agent.
- [auto-yes] 🟡 The `added` history row's `Why` for a test written without a plan? → `first tests · <Job Branch>`, since the PR's link does not exist yet when the row is written (plan 32 asks for the link "when there is one").
- [auto-yes] Does `maintain-verification-skill` offer a PR at the end? → no; its fixes stay in the folder with before and after in its report (ADR 0042; offering `/cross-mode` for it would break plan 21's rule against offering it for everyday jobs).
- [auto-yes] 🟡 One broken test asked of `/cross-verification`? → one line that it is `/cross-mode`'s job, nothing changed, and an offer to open it (ticket 54 routes it there; plan 21 allows an offer inside an open door for another door's job).
- [auto-yes] Demo menu? → three ideas built (first tests as a GitHub PR, better tests as a GitHub PR with a comment and a stack, a decision tree for after it opens, each with its spec), plus a sketch of three looks, then "enough". A slide deck of a whole job was not built: the two PR pages already show its start and its end.
- [auto-yes] Global demos approved as built. 🟡 The look stays to be checked by the user.
- [auto-yes] Task breakdown? → four Tasks, one after another because they share files: 43.1 `maintain-verification-skill` stops making PRs (tidying first), 43.2 the shared rules and first tests, 43.3 better tests, 43.4 after a Job PR opens (better tests first, so the practice runs of 43.4 can walk every path, the stacked PR included).
- [auto-yes] Each Task, its demos and the whole plan approved.
- [auto-yes] How is it proven? → five scripted practice runs in plan 36's `cross-pr-sandbox`, read by a fresh judge, with two judges on different models scoring the PRs of runs 1 and 2 against the demo specs (these PRs are judged by reading, like plan 36's), and the user reads the results.
- [auto-yes] Which plans go on `Depends-on Plans`? → 34, 36, 38, 39 and 41, whose output this plan uses. 🟡 The map lists only Tests you can trust and Merges; 39 and 41 are added because this plan uses the Layer Snapshot, `move.md`'s "Another project" section and the runners.
- [auto-yes] Permissions? → practice runs only in the sandbox and a test home, branches on GitHub deleted only there, and old Checks freezing changed text may be updated.
- [auto-yes] New words? → `Job PR`, `Job Branch`, `Behavior List` and `Break List` (new); two decision records waiting in `New Words And Decisions`.
- [order] Built once plans 34, 36, 38, 39 and 41 are in main (and so 31, 32, 33 and 35). Plans 21 and 23 must be in main too: their tests require every new skill to be listed as a door or part and to have the work-like-a-professional line.
- [later plans] [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95) and [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96) read `skills/job-pr/SKILL.md`, add an "Its Job PR" section of their own, add `cross-map-chef`-style agents (if any) to `guard-main.py`, and add the `pr-watch check --jobs` catch-up to their first step. `/cross-map`'s one open PR per map is a Job PR whose branch, `cross/job-map-<map>-…`, stays open across chats; that plan decides how.
- [parallel] Plan 41 ([Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88)) and the plan for [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) were written at the same time. 🟡 Clash to settle: plan 41's `Out of scope` says a project is not moved "when `/cross-verification` is used on its own, outside a build. It keeps the old way there". This plan moves a project filed by plan as the first step of better tests the user asked for, with plan 41's own method, in a Job PR. Recommended: this plan wins for that one case and plan 41's line gains "except as the first step of better tests ([Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94))"; plan 41 was not edited from here. A project moved by either way is not moved again.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 43.1 | Your verify-skill fixes stay in your folder | run `/maintain-verification-skill` on a project whose verify skill has drifted, and get the fixes in your folder with before and after in the report, and no branch, commit, push or PR | `plan/plan-43/task-1.md` | `skills/maintain-verification-skill/SKILL.md`<br>`docs/skill-catalogue.md`<br>`test/cross_verification/`<br>`test/coverage/cross-verification.md`<br>`test/fixtures/plan-43/` |  | no |
| 43.2 | A project's first tests, as a PR you can review | run `/cross-verification` in a small project with no tests and get one PR on GitHub listing what is tested and what isn't, each test proven by a break, reviewed before you see it, which only you can merge | `plan/plan-43/task-2.md` | `skills/job-pr/SKILL.md`<br>`skills/job-pr/templates/job-pr.md`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/without-a-plan.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/hooks/guard-main.py`<br>`rules/cross-doors.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`README.md`<br>`test/cross_verification/`<br>`test/job_pr/`<br>`test/coverage/cross-verification.md`<br>`test/coverage/job-pr.md`<br>`test/coverage/layer.md`<br>`test/fixtures/plan-43/`<br>the Check files that freeze the text of a file above | 43.1 | no |
| 43.3 | Better tests, as a PR you can review | run `/cross-verification` in a project with weak tests and get one PR showing how many deliberate breaks they catch before and after; in a project filed by plan, a move PR first and this one on top | `plan/plan-43/task-3.md` | `skills/cross-verification/playbooks/without-a-plan.md`<br>`test/cross_verification/`<br>`test/coverage/cross-verification.md`<br>`test/fixtures/plan-43/` | 43.2 | no |
| 43.4 | The build looks after a Job PR | merge, comment on or close a Job PR on GitHub, say nothing, and within a minute see the branch gone, the change made in the same PR with a reply, or be asked whether to keep or drop it | `plan/plan-43/task-4.md` | `tools/pr-watch`<br>`skills/job-pr/SKILL.md`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`docs/branches.md`<br>`test/job_pr/`<br>`test/coverage/job-pr.md`<br>`test/fixtures/plan-43/`<br>the Check files that freeze the text of a file above | 43.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Job PR (new)

**Job PR**:
The one PR a cross skill opens for a finished job when no plan is being built, such as a project's first `Checks`. It looks like a `Task PR` with no plan number, and only the user merges it.
_Avoid_: PR without a plan, standalone PR, ad-hoc PR

### Glossary: Job Branch (new)

**Job Branch**:
The branch a `Job PR` comes from, `cross/job-<skill>-<date>-<slug>`, started from the latest main on GitHub and deleted once the PR is merged.
_Avoid_: feature branch, work branch

### Glossary: Behavior List (new)

**Behavior List**:
The list of everything a person can do or see with a project, grouped by `Area`, that `/cross-verification` draws up when it works without a plan. Each thing is marked tested or not, with a reason. It stands in for a plan's approved items.
_Avoid_: feature list, test plan, feature map

### Glossary: Break List (new)

**Break List**:
One deliberate break per thing on the `Behavior List`, made only in a throwaway copy, fixed before any test changes, and run against the tests before and after, so "how many breaks they catch" is measured the same way twice.
_Avoid_: mutation list, fault list

### Decision record (new)

```md
---
status: accepted
---

# PRs without a plan share one set of rules and look like a Task PR

Every cross skill that changes a project without a plan opens a `Job PR` by the rules of one part, `job-pr`: plan 36's Task PR parts with no plan number and the user's request as its Why, a fresh check and the PR Review before the user sees it, only the user merges, and plan 38's handling of merges, comments, closed PRs and branches. Each skill adds only when it opens one and what its parts hold. We chose one shared part so the user meets one look and one behavior from every skill, and so `/cross-mode` and `/cross-map` add a few lines instead of their own rules.

## Considered Options

- **Each skill writes its own PR rules.** Shortest for the first skill, but the three would drift apart.
- **A short card (what, try it, tests).** Quicker to read, but it has no before and after, risk or "not included", which the five never-OK rules require.
```

### Decision record (new)

```md
---
status: accepted
---

# Tests written without a plan are proven by breaking what they test

Without a plan, the behavior a test covers already exists, so a new `Check` cannot fail first. Instead it must pass now, and breaking the thing it tests in a throwaway copy must make it fail. A clear bug found on the way gets a test that stays red, and is reported, not fixed. Better tests are measured by one `Break List`, fixed before any test changes and run before and after, and no existing test may check less.

## Consequences

- `main` can hold a red `Check` after a first-tests PR is merged, on purpose, until the bug is fixed.
```
