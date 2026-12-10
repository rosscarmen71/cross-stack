# Plan: PRs you can review

**id:** 36  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
`/cross-execute` makes PRs the user can review from the description alone. Every Task opens one Task PR into the Plan Branch, in every mode, and one last Plan PR takes the user on a tour of the whole plan before it goes into the project. Every PR has a fixed title and fixed plain-words parts, with pictures, and before and after. Test code is folded shut where GitHub shows the changed files, and a fresh judge sends a PR back before the user sees it if it breaks one of five never-OK rules. A Task that turns out to be two becomes two PRs, a fix to something already approved has the same form, and a stuck Task gets no PR. The plan's waiting new words and decision records reach the project only in the Plan PR, with record numbers that never clash between plans. This replaces plan 26's stopgap.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** PRs are too big to review (goal 3 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). In four past Task PRs, about 3,000 of 3,025 to 3,383 lines were tests and their setup, and the `/cross-prototype` PR held all five Tasks, 4,007 lines. In the user's words: "It's more an issue with how and when PR's are created for what not the exact size." They want neither gigantic PRs nor "five gazillion" of them.
- **Why this result:** from [What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47) and ADRs 0035 and 0036. The user decides from the description and the pictures, and opens the code only if something seems off, so the description must be readable in a minute, with proof, and in words they would not have to look up. A stuck Task gets no PR, so a PR always means "this works, do you like it?". New words and big decisions reach the real docs only when the user merges ([How should the planning interview behave?](https://github.com/rosscarmen71/cross-stack/issues/45)).
- **Why this approach:** whoever made something never has the last word ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)), so a fresh judge reviews each PR, and the builder, who never sees a Check, copies the Tests part from the judge. GitHub's own `linguist-generated` attribute hides files' changes by default ([GitHub docs](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)), so folding needs no tool of our own. Pictures sit on a branch of their own, as research files do in `/cross-map`, so the project's history holds no screenshots. The words go in the Plan PR, not a PR of their own, so there is one PR fewer and they are approved with the plan they belong to. Records are numbered as late as possible, against `main` and every other Plan Branch, because two plans can be built side by side. The user accepted every recommendation in this plan without adding reasons ("asume that i asy yes to every single one of your recmendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- How a PR is merged, hands-on and hands-off and what they mean, noticing merges, deleting branches, "Merge 7.2 first", drafts while a PR is changed, answering comments, and a closed PR: [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87). This plan only makes sure every Task has a PR, and keeps today's merge settings as they are.
- When a build may repair something already approved, and the PR that stops a repeated mistake: [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89). This plan only gives such PRs their form.
- The line on a PR for a cheat suspected but not proven: [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90).
- A snapshot of the picture of the tests in a PR: [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92).
- PRs made without a plan, by `/cross-mode`, `/cross-map` or `/cross-verification`: [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) and [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95). They may reuse this plan's template.
- How a plan's Tasks are cut, and the `After this you can` line: [Plan: /cross-plan](https://github.com/rosscarmen71/cross-stack/issues/79) (plan 28).
- When Checks and Builder Tests are written: [Plan: Tests one Task at a time](https://github.com/rosscarmen71/cross-stack/issues/85) (plan 35).
- The copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- `.gitattributes` in a user's project may gain the two fold lines of rule 20, and nothing else in it may change.
- Old Checks that freeze the text of a skill, agent, playbook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder, throwaway copies, and one public GitHub repo, `cross-pr-sandbox`, that holds only made-up sample projects. The build asks the user once before making it, and keeps it. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a run of `/cross-execute`, every Task that works reaches the user as one Task PR into the Plan Branch, or two for a Task that turned out to be two, and a stuck Task as a message with no PR. Every PR has the title of rule 8 and the parts of rule 11 or 19, passed the PR review first, and shows test files folded shut in GitHub's changed files. The run ends with one Plan PR that is a tour of the whole plan and holds the plan's new words and decision records, numbered so that no two plans share a number.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-36/demos/01-prs-you-can-review.slides.html` (+ `.spec.md`): a run before and after, a Task PR as the user sees it, the PR review and the five never-OK rules, the tour, how records are numbered, folded test code, three special cases, and the files that change. Made with the slides playbook. The spec's 21 rules and its examples are each a requirement.
- `skills/cross-execute/templates/pr.md` exists and holds the Task PR's parts (rule 11), the Plan PR's parts (rule 19), the title forms (rule 8), the fix PR (rule 12) and the five never-OK rules (rule 10), each with an example.
- `opening-a-pr.md` uses that template and no longer names `## Scope`, `## Tradeoffs`, `## Blast Radius` or `## Verification`.
- `cross-judge-chef` has a section "Reviewing A PR" that replies only `ok` or `send back` with each broken rule, as rule 9 says, and every Task's own verdict has the `Tests in plain words` block of rule 14.
- `handle-task.md` step 5.3 opens a PR in both `Task merge approval` modes, and `new-branch.md` pushes the Plan Branch whenever there is a remote.
- The `## Needs human` record format has a `**Picture:**` line.
- `/cross-execute` step 3.1 item 5 has the words entry of rule 16 in place of plan 26's stopgap bullet, and `shipping.md` follows rules 3, 18 and 19.
- **Must-have 1 · Nothing reaches the user as a PR before the review said `ok`.** **Verify by:** in practice runs 1 and 2, for every PR, `plan/plan-<id>/verdicts/pr-<id>.md` ends in `ok` and is older than the PR's creation time (`gh pr view --json createdAt`), and the run's log shows each `send back` of practice run 3 followed by a changed description.
- **Must-have 2 · Test code is folded shut.** **Verify by:** in practice run 1, a headless-Chrome screenshot of one Task PR's changed files in `cross-pr-sandbox` shows every file under the verification home and the Builder Tests Place collapsed and every code file open.
- **Must-have 3 · No two plans share a record number.** **Verify by:** practice run 2's two plans: with plan B's Plan Branch holding the next number, plan A's record takes the one after it; then, when both take the same number at once and plan B is merged first, plan A's record moves up in one `renumber` commit that its Plan PR mentions.
- **Must-have 4 · Every Task that works has exactly one PR, and a stuck one has none.** **Verify by:** practice runs 1 to 3: one PR per Task, `a` and `b` PRs for the Task built to split, and no PR for the Task built to be stuck, whose `## Needs human` record has a `**Picture:**` line.
- **Must-have 5 · The five never-OK rules are each caught.** **Verify by:** practice run 3 hands the review six prepared PRs, one breaking each rule and one that breaks none, and gets `send back` naming the right rule for the five and `ok` for the last.
- Two judges on different models score practice runs 1 and 2 against the demo spec, and the user reads the results.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plans 26, 28, 31, 32, 34 and 35 first.** All are approved and not built, and each changes files this plan changes: plan 26 adds the stopgap bullet this plan replaces (`plan/plan-26/task-2.md` L76–78). Plan 28 has `/cross-plan` step 4.3 say the Task list "is also the list of PRs to expect, plus one last PR". Plan 32 has `shipping.md` delete run-only Checks before the final PR. Plan 34 adds the verdict's `Needs your eye` and `breaks` lines. Plan 35 adds the `Builder Tests` lines and the Builder Tests Place, and writes each Task's Checks on its branch. Plan 31 reads open PRs with head `cross/plan-<id>`.
- **No PR for a Task by default.** `agents/cross-execute-chef/AGENT.md` L41: `Task merge approval` `hands-off` "merges it, with no PR". `handle-task.md` step 5.3 (L79–81) opens a PR only with `hands-on`. `new-branch.md` L18 pushes the Plan Branch "only with `Task merge approval` set to `hands-on`". `opening-a-pr.md` L4 is "Invoked … with `Task merge approval` set to `hands-on`".
- **Today's PR text.** `opening-a-pr.md` L9–11: title `type(scope): subject`, body "under 40 lines" with `## Why`, `## What changed`, `## Scope`, `## Tradeoffs`, `## Blast Radius`, `## Verification`. No task id, no before and after, no Tests part in plain words, no pictures, and nobody checks it before the user sees it.
- **Nothing folds test code.** There is no `.gitattributes` in this project, and nothing in the stack writes one (no hit for `linguist` or `gitattributes` outside a test fixture).
- **The judge** (`agents/cross-judge-chef/AGENT.md`) has no PR review, and the verdict format (`handle-verification.md` L30–39) has no plain-words list of what is tested.
- **A split Task, a fix to something approved, a stuck Task.** `task-decompose.md` "Changing The List" can change Actionable Items but never splits a Task into two PRs. Fix branches of the final verification (`handle-verification.md` step 6.1) merge `hands-off` with no PR. The `## Needs human` record (`SKILL.md` L174–184) has no picture.
- **The Plan PR** is opened by `shipping.md` through `opening-a-pr.md`, with the same six parts. It shows no Task, no Task PR links and no new words.
- **Words and records.** After plan 26, one unlabeled entry writes them "each record with the next free number", counting only what is on the Plan Branch, so two plans built side by side can both take 0044. `docs/adr/` ends at 0043 today. Plans 32, 34 and 35 keep their waiting words in a How bullet, not in a `## New Words And Decisions` section.
- **The run's report** (`SKILL.md` L202) lists Task PR links only "with `Task merge approval` set to `hands-on`".
- **Guides.** `docs/plan-files.md`, `docs/execution-settings.md` L12–15 and `docs/when-it-asks-you.md` L30–31, L55, L68–80 describe PRs per Task only with `hands-on`, and today's PR parts.
- **No existing Check freezes** `opening-a-pr.md`, `shipping.md` or `handle-task.md`. The tree-wide guards in `test/plan_1/` and `test/plan_5/` are run-scoped and skipped. Plans 32, 34 and 35 add Checks that allow their own lines in `handle-task.md`, which this plan must keep passing.
- **This project is filed by plan,** so this plan's Checks go in `test/plan_36/` and `test/plan-36-coverage.md`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A Task PR even in hands-off.** Today hands-off merges a Task with no PR. After: the PR is opened and merged right away, so you have one per Task to look back at. You didn't ask for this exact behavior: it follows from "one Task is one PR" until [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) settles the modes.
- ⚠ **Your projects gain two lines in `.gitattributes`** the first time they get tests. Test files then fold shut in every PR there, your own included, and stop counting in GitHub's language bar.
- ⚠ **A new branch per plan, `cross/plan-<id>-pictures`,** holds the PR screenshots. It is never merged and is kept, so old PRs keep their pictures.
- ⚠ **A decision record's number can change** after you approved its Task, if another plan is merged first with the same number. The Plan PR says so.
- ⚠ **A PR review before every PR.** One more fresh judge per PR, which takes time and can send the PR back; each send-back uses one fix attempt.
- **PR titles** start with the Task or plan id, and their subjects are plain words.
- **PR descriptions** have nine fixed parts instead of six, with pictures and before and after, and the Tests part comes from the judge.
- **The Plan PR** is a tour of every Task, with links to their PRs and the plan's new words and records.
- **A Task that is two things** becomes two PRs. **A fix** to something approved goes into its open PR, or a small PR of its own, including fixes after the final verification. **A stuck Task** gets no PR and a picture in its message.
- **Plan 26's stopgap** is replaced by the words entry, which numbers records against `main` and every other Plan Branch.
- **The run's report** lists every Task PR, whatever the mode.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **The template** is a new file, `skills/cross-execute/templates/pr.md`, with the Task PR, the fix PR and the Plan PR as three fenced Markdown blocks, the title forms, and the five never-OK rules, each with one example from the demo. `opening-a-pr.md` points to it and keeps its own steps for pushing and opening. It opens PRs with `gh pr create --title … --body-file …` and updates them with `gh pr edit --body-file …`.
- **The PR review** is a section "Reviewing A PR" in `agents/cross-judge-chef/AGENT.md`, like plan 34's "Reviewing a changed Check": its brief holds the description file, the branch, its base, the Sub-plan or plan and the demos, and it replies in the format of rule 9 and nothing else. The builder starts it as the one judge it may run at a time. For the Plan PR, the ship entry's sub-agent starts it.
- **The `Tests in plain words` block** is added to the Verdict Format in `handle-verification.md`, filled only at a Task's own verification and at the final verification. Plan 34's `breaks` line feeds `Broken on purpose`, and plan 35's `Builder Tests` line feeds `Builder Tests`.
- **The builder writes the description** in its scratch folder, `<project root>/.cross-worktrees/scratch-<branch>/pr.md`, and its report gains `**PR:** <link, or "ready locally">` and `**PR description:** <path>`. The Execution Agent copies it to `plan/plan-<id>/prs/<task id>.md`.
- **Screenshots** are taken by the builder from the app it runs, as `handle-task.md` already allows, with the before taken on the Plan Branch tip in a detached throwaway worktree. They go to the pictures branch with `git worktree add --orphan` the first time, as `/cross-map`'s "Files On Their Own Branch" does.
- **Folding** is one more duty of the Verification Handler at `/cross-execute` step 2, written in `agents/cross-verification-chef/AGENT.md` and in step 2's brief: after the layer and the Builder Tests Place exist, add the missing fold lines and commit them on the Plan Branch. The patterns are the verification home and the Builder Tests Place as `verification-layer-paths.txt` and the Layer File record them, each with `/**` for a folder.
- **Splitting** is a new case in `task-decompose.md` "Changing The List", and `handle-task.md` step 5 runs once for part `a` and once for part `b`. The Execution Agent records the split in `road map evolution` and the queue's `covers` text, and never adds a Task to the Road Map.
- **The words entry** reads `git ls-tree` of `docs/adr/` on every remote Plan Branch, listed with `git ls-remote --heads origin 'cross/plan-*'` and kept only where nothing follows the id, and on the branch the run started from, after `git fetch`. `shipping.md` gains the renumber check of rule 18 before it opens the Plan PR. The "whenever the Plan Branch takes in the branch the run started from" part is written as a rule in `merge.md`, so that [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) uses it when it adds that step.
- **This plan's own Checks** are filed the old way, in `test/plan_36/` and `test/plan-36-coverage.md`, with fixtures in `test/fixtures/plan-36/`.
- **Proof.** Text Checks for the template, the playbooks, the judge and the verdict format. Then 3 practice runs with a scripted user, in a test home that installed the stack from the README. (1) A tiny web app with a screen in `cross-pr-sandbox` gets a three-Task plan, hands-off. (2) A small skill-only project in the same repo gets two plans, A and B, each with a new word and a decision record, built so that B's Plan Branch already holds the next number when A's words entry runs; then both words entries run at the same moment and take the same number, and B is merged first. One Task of plan A is built to split. (3) The review gets six prepared PRs, and a third plan has one Task built to be stuck and one fix to an already approved Task, with its PR open and with it merged. Two judges on different models score runs 1 and 2 against the demo spec, and the user reads the results.
- **New words, waiting in this plan until it is merged:** **PR Review** (the fresh judge's check of a PR against the five never-OK rules, before the user sees it), **Pictures Branch** (`cross/plan-<id>-pictures`, which holds a plan's PR images, is never merged and is kept) and **Words Entry** (the Queue Entry that writes a plan's waiting words and decision records on the Plan Branch, just before the final verification). **Task PR** gains "opened in every mode, after the PR Review". **Plan PR** gains "a tour of every Task, holding the plan's new words and decision records". A decision record waits here too: "Decision records are numbered against `main` and every other Plan Branch, and renumbered if another plan is merged first".
- **Must-have 6 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 7 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project and the other projects are unchanged, and `cross-pr-sandbox` holds only the made-up sample projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] Plan: Tests one Task at a time: https://github.com/rosscarmen71/cross-stack/issues/85
- [map] Plan: /cross-plan: https://github.com/rosscarmen71/cross-stack/issues/79
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run these plans and asume that i asy yes to every single one of your recmendetions", then confirmed it for this plan in this chat. No demo, Task or choice was shown to them before the final approval. ("asy" probably means "say", and "recmendetions" means "recommendations".)
- [order] Built once plans 26, 28, 31, 32, 34 and 35 are in main. Each changes files this plan changes. [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) is written after this plan and builds on it.
- [id] Plan 33 is held by the chat writing [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82), and plan 34 is [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83).
- [later plans] [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) must never delete a Pictures Branch, and runs rule 18's renumber check whenever a Plan Branch takes in main. [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) uses the fix PR form of rule 12 and the template for the PR that stops a repeated mistake. [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) may reuse the template and the PR Review.
- [github] GitHub's docs say `linguist-generated` files are "hidden by default in diffs", and do not say whether `.gitattributes` is read from the PR's branch or its base. Must-have 2 proves it in practice run 1. If GitHub reads the base, test code folds from the second plan in a project on, and the first Plan PR's `## Bad news` says so.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 36.1 | A PR you can read in a minute | read the PR template, and hand the PR Review a bad and a good description and see the bad one sent back with the broken rule and the good one pass | `plan/plan-36/task-1.md` | `skills/cross-execute/templates/pr.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`test/plan_36/`<br>`test/plan-36-coverage.md`<br>`test/fixtures/plan-36/` |  | no |
| 36.2 | Every Task opens its own PR | build a sample three-Task plan and get one Task PR for each Task, reviewed first, with test code folded shut, plus `a` and `b` PRs for a Task that splits and none for a stuck one | `plan/plan-36/task-2.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/task-decompose.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`.gitattributes`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan-36-coverage.md`<br>`test/fixtures/plan-36/` | 36.1 | no |
| 36.3 | The tour, with your new words | finish the sample plan and get one tour PR with a picture and a link for every Task, and its new words and decision records numbered so no two plans clash | `plan/plan-36/task-3.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`docs/plan-files.md`<br>`docs/execution-settings.md`<br>`docs/when-it-asks-you.md`<br>`README.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_26/`<br>`test/plan_32/`<br>`test/plan_36/`<br>`test/plan-36-coverage.md`<br>`test/fixtures/plan-36/` | 36.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: Built on branch `worktree-plan-36` in `.claude/worktrees/plan-36`, stacked on `stack/base-36` (plan 35 at PR #122, with `stack/base-32` (plans 32 and 34) and `origin/main` (plan 26) merged in), because plans 28 to 35 are not in main yet. Task worktrees go under this worktree's `.cross-worktrees/`. The Execution Agent starts each Task's judge itself, so every `with` verification is still a fresh judge.
- 2026-12-10: The Verification Layer for the plan's own items is `ece810d`: two plan-level guards (Must-have 6, and "No other old Check may be loosened"). Practice runs 1 to 3, the two-judge scoring and Must-have 7 are `uncovered`: they need a live signed-in Claude session and the user's approval to create `cross-pr-sandbox`, so P1 is `needs-human`.
- 2026-12-10: The base took in plan 35's follow-up (`origin/worktree-plan-35` b35d4d2..c7dd4d4) as `stack/base-36` 7401eb3, merged into the Plan Branch as 84e0d15. Four old guards of plans 26, 28 and 31 conflicted; both sides were kept. Results from here on are taken on the updated base.
- 2026-12-10: Task 36.1 built and merged into the Plan Branch at 7f91915. V1 passed after 3 of 3 fix attempts: (1) the template's form (Title example, open and left-out parts inside the Task PR, each never-OK rule with its own example, the reply lines); (2) never-OK rules 2 and 3 scoped so vague wording is rule 1 only; (3) rule 5 settled: an exact command the user is told to run is a step, not a word to look up. Must-have 5 passed with six fresh reviewers. A seventh plan-level change: a Verification Handler re-pinned the old-checks guard's snapshot to the updated base 84e0d15 (e42da7b), approved by a fresh reviewer. The Execution Agent first filed attempt 1's six review replies under the wrong letters, by arrival order instead of by reviewer; they were refiled by reviewer id, and later attempts were filed by reviewer id from the start.
- 2026-12-10: Choices made in 36.1: opening-a-pr.md keeps its old "draft: false" line word for word and adds the `gh … --body-file` line after it; where the PR Review's reply is saved (`verdicts/pr-<task id>.md`) is left to 36.2; a part hidden in `<details>` breaks rule 1.
- 2026-12-10: C2 in progress. The Task's Checks are committed as f67158c on `cross/plan-36-task-2` (13 Checks, 12 red for the right reason, 1 guard green, each run on its own; no old Check changed). Two Verification Handlers were stopped before `/cross-verification` step 6 (whole-suite red-first run, reverse-order run, fresh judge), so C2 is not yet done.
- 2026-12-10: C2 done at d0577ef (a third Verification Handler finished step 6: whole suite 82 failed, 901 passed at f67158c, the only new failures the 12 red Checks; a fresh judge's four weak spots fixed in d0577ef).
- 2026-12-10: Task 36.2 built and merged into the Plan Branch at 3cf76ea. V2 passed after 2 of 3 fix attempts: (1) nine wording fixes the judge named; (2) step 4.5.4 of handle-task.md restored word for word with the stuck Task's `**Picture:**` on its own line (attempt 1 had appended it to a held line). The judge's breaks caught six of seven tries; a second "open a PR anyway" line placed elsewhere while "A stuck Task opens no PR." stayed was not caught.
- 2026-12-10: Choices made in 36.2: this project's own `.gitattributes` is left unchanged (rule 20 is the Verification Handler's duty in a user's project); the PR Review's reply is saved by the builder as `pr-review.md` in its scratch folder and copied by the Execution Agent to `verdicts/pr-<task id>.md` with `cp -p`, so it stays older than the PR; each send-back is one fix attempt; a split Task's part `b` is made with `git switch -c` in the same worktree; with `hands-on`, a split Task reports once with both PRs.
- 2026-12-10: C3 done at 277b174 after five fresh judge rounds on the Checks; the fifth judge's blocking point (a hands-off PR denied with "never", "doesn't" or "skipping") and two minor ones were closed by making the Checks stricter, and a fifth-round minor point (the old story split over two sentences) is a known limit recorded in the map. No old Check was changed in any Task.
- 2026-12-10: Task 36.3 built and merged into the Plan Branch at 6b918ff. V3 passed after 1 of 3 fix attempts (the words entry names `GLOSSARY.md` and `docs/adr/`, the tour takes "the final verdict", a clashing record moves in one commit, README step 9 opens the Plan PR). Two earlier V3 judges were cut off (a usage limit, a dropped connection) before replying and a third was started fresh.
- 2026-12-10: Choices made in 36.3: the Plan PR's description is saved as `prs/<plan id>.md` and its review as `verdicts/pr-<plan id>.md`; "this plan's records" are the files the words entry's commit added; the renumber check compares only against the start branch, with the new number counted as rule 17 does; one renumber commit per moved record; shipping.md's step 1 line is kept and the new steps are sub-steps. `docs/workflow.md` L84 and `docs/picking-a-skill.md` L15 still tell the old "one pull request" story; they are outside every file scope and are left for a later plan.

- 2026-12-10: V4 ran three times: attempt 0 found 1 fooled Check (198bc61 made it stricter), attempt 1 found 3 (ac4936d), attempt 2 found 2 (product code right each time; 925 passed, 70 Baseline failures, 50 excused). The third fix to the step 5.3 both-modes and fold-without-asking Checks is committed after a first reviewer send-back and a revision; its second review and a fourth V4 did not run, because the user stopped the run here as good enough. The coordinator opens the PR.
