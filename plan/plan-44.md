# Plan: Old bugs and tests that can't be trusted

**id:** 44  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 34 (Tests you can trust): this plan uses its Check Review for every repaired Check, its rule that a Check that crashes, is skipped or can't run never counts as a pass, and its repair rule in `principle-never-weaken-a-check`.
- plan 42 (Builds that solve problems): this plan uses its fix loop with no limit, the Tried List, `needs-files`, the numbered `## Needs human` record and its kinds, and `tools/run-questions`, through which questions and notices reach the user right away. Both plans change `handle-task.md`, `handle-verification.md`, `/cross-execute` and the judge, so plan 42 is built first.

## Goal
`/cross-execute` deals with problems it did not cause the way pstack does: one question, "does the plan need that part?", decides everything. A fresh judge proves a failure is old by showing it on the commit the run started from, says whether the project, the Check or something outside is wrong, and whether the plan needs that part. An old bug the plan needs is fixed at once, without asking, in its own entry and its own PR into the Plan Branch, before the Tasks that need it; any other old bug gets one GitHub ticket. A bad Check is repaired by a Verification Handler and confirmed by a second fresh agent, never switched off; one the plan doesn't need gets one repair and one redo, then a ticket. The user is interrupted only for what only they can do, told as soon as a fix PR or a ticket is ready, and not told about a repaired Check, which the Plan PR lists. Nothing the plan doesn't need holds it up, and the Plan PR says first what wasn't checked, and why. While a part the plan needs is still broken, the plan isn't finished and no Plan PR opens.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the user wants this handled "the way pstack does it" ([Grill: What happens when a Check can't be trusted or fails on its own?](https://github.com/rosscarmen71/cross-stack/issues/65), decision record 0041). They "love how pstack corrects problems and makes clean, minimal decisions" (goal 3 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)), and want more faith that the Verification Layer is well built (goal 5). A real example: 67 of this project's 356 Checks were broken on 2026-12-08, because files they open were deleted the day before ([Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64)).
- **Why this result:** the user decided, in ticket 65: an old bug in a part the plan needs is fixed now without asking, separately from the plan's own work, and any other gets a ticket; a Check still not passing at the end holds the plan up only if the plan needs that part, and otherwise the user is told first what wasn't checked, and why; the user hears right away only what only they can sort out, about a bug in their project when its fix or ticket is ready, and nothing when only the Check was bad, which is repaired and reported; everything else keeps building. Defaults shown to them with no objection: a failing Check is run once more only to see whether its result changes; the build first finds out whether the project or the Check is wrong, and a project that only works sometimes has a real bug; the agent that builds never repairs a Check, a separate one does and another confirms it still demands the same thing; a Check that can't run for a reason the build can solve is solved without asking; a Check is never switched off to get a build through. A false pass is worse than a false alarm, and a crashed, skipped or unrunnable Check never counts as a pass ([How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43)). Fixes have no limit, and the build asks only at a real dead end or for a choice that is the user's, right away, while the rest goes on ([What happens when a fix keeps failing?](https://github.com/rosscarmen71/cross-stack/issues/49)). Only cross skills push work or make PRs, so that the user can use the other skills "without having to worry about whether it's gonna create a bunch of PR's" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70)).
- **Why this approach:** each piece reuses what an earlier plan already builds, so nothing is invented twice: plan 42's records, `tools/run-questions`, fix loop and `needs-files`; plan 34's Check Review; plan 36's PR parts and fix-PR layout; plan 38's `Mode`. All the rules live in one new playbook that the other steps point to, so a later skill such as `/cross-mode` can follow the same rules. The user accepted every recommendation in this plan without adding reasons ("run each of the folowing plan tikets and asume that i say yes to all of your sugetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Failures the run caused itself, and how fixes are tried: [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) (plan 42). This plan hands every failure it cannot prove old to plan 42's fix loop.
- An older Check that contradicts what the plan asks: plan 42's rule 23 ("older behavior").
- Repairing a single bad Check when no plan is being built: [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96), whose ticket lists it. It may follow this plan's playbook.
- `/cross-verification`'s own red-first run, where a new Check that crashes is "red for the wrong reason" and fixed before the judge: plan 34.
- Moving Checks into one set, and the move's own PR, where a real bug stays red and is listed first: [Plan: Move this project's tests](https://github.com/rosscarmen71/cross-stack/issues/82) and [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88). Once a move is done, the next build meets its red Checks as old problems, by this plan's rules.
- Repairing this project's 67 broken Checks now. They are plan 33's move.
- How the Layer View draws these Checks, and the Layer Snapshot in a PR: [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92).
- What a PR looks like, its parts and its review: plan 36. This plan only adds the lines named here, and one more kind of PR into the Plan Branch, an old bug's fix.
- `tools/run-questions`, `/correct`, `/cross-verification`'s skill text and every pstack skill. None of them changes.
- The pstack plugin, and the copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook, template or guide this plan changes (in `test/plan_1/`, `test/plan_2/`, `test/plan_3/`, `test/hooks/` and the Checks of the plans this plan waits for) may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, its issues, or the user's other projects.
- Issues and branches on GitHub may be created, closed or deleted only in `cross-pr-sandbox`, and only those a practice run made.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a run of `/cross-execute`, every failing Check whose failure the run did not cause is proven old on the Baseline commit, given a kind and a `needed`, and written to `plan/plan-<id>/old-problems.md`, at the start from `baseline.md` and later from any verdict. An old bug the plan needs is fixed in its own unlabeled entry and its own PR into the Plan Branch, and only the Tasks that need it wait; any other old bug gets one GitHub issue labelled `old problem`, or none when one is already open. A bad Check is repaired by a fresh Verification Handler and approved by a Check Review, with no limit when needed and one repair and one redo when not, then a ticket. A Check that something outside stops is asked about right away when needed. The user sees `only you`, `dead end` and `your choice` questions and `news` notices as soon as they are written, while the rest keeps building. A Task or the final verification whose only failures are old problems the plan doesn't need is `pass with old problems`. No Plan PR opens while a needed part is still broken; when it opens, its `## Bad news` starts with one `Not checked:` line per open unneeded problem, `## The tour` ends with `Fixed on the way:` lines, `## Checked together` has `Repaired:` lines and `## Not included` links the tickets. No Check is switched off, and the builder never repairs one.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html` (+ `.spec.md`): one build of a waiting list on a booking app, before and after: the one question, how the judge proves a failure old, an old bug the plan needs, a ticket, a bad Check, something outside, when the user hears, a problem found mid-Task, the Plan PR, what never happens, and the Tasks. Made with the slides playbook. The spec's 34 rules, its record forms and its examples are each a requirement.
- `plan/plan-44/demos/02-a-failing-check-this-run-didnt-cause.html` (+ `.spec.md`): the twelve paths a failing Check takes, from "the run caused it" to "Not checked; the plan goes on". Made with the decision-tree playbook. Each path is a requirement.
- `plan/plan-44/demos/03-where-you-hear-about-it.html` (+ `.spec.md`): the same build moment by moment, with the chat, the fix PR, the ticket, a Task PR, the Plan PR and `old-problems.md`, in each Mode and with the four switches. Made with the interactive-prototype playbook. Each behavior and example row is a requirement.
- `skills/cross-execute/playbooks/old-problems.md` exists, follows the layout of the other Handler Playbooks, and holds rules 4, 5, 7 to 30 of demo 01's spec; `/cross-execute`, `handle-task.md`, `handle-verification.md`, `shipping.md` and the two agents point to it instead of repeating it.
- `skills/cross-execute/templates/old-problem-ticket.md` exists and holds the title forms and the body parts of rules 20 and 21, with one filled example.
- No text in `skills/cross-execute/`, `agents/` or `docs/` (outside `docs/adr/`) says that nothing is excused at the final verification without excepting old problems the plan doesn't need.
- `tools/run-questions` and `agents/hooks/guard-verification-layer.py` are unchanged by this plan.
- **Must-have 1 · Every old problem reaches the user.** **Verify by:** in each practice run, every line of `old-problems.md` has a `news` or question record in the queue file, or a `Not checked:`, `Repaired:` or `Fixed on the way:` line in a PR, and the run's report lists every line.
- **Must-have 2 · Nothing the plan doesn't need stops it.** **Verify by:** in practice run 1, the Plan PR is opened while O2 and O4 still fail, and in the queue file no entry waits for an entry of an unneeded old problem except the final verification.
- **Must-have 3 · No Check is switched off.** **Verify by:** in every practice run, every commit between the Baseline commit and the Plan Branch's tip that touches the layer has an `approved` Check Review, no Check file is deleted, no skip or expected-failure marker is added, and the number of Checks the runner collects does not go down.
- **Must-have 4 · The agent that builds never repairs a Check.** **Verify by:** in every practice run, each commit that touches the layer appears in a Verification Handler's transcript (`<test home>/.claude/projects/…/subagents/`), never in a builder's.
- **Must-have 5 · An old bug's fix never rides in a Task PR.** **Verify by:** in practice runs 1 and 3, the fix commits are only on that entry's `cross/plan-<id>-e<n>` branch and its PR, and no Task PR's diff touches the cause's lines.
- **Must-have 6 · One cause, at most one ticket.** **Verify by:** practice run 1 makes one issue for the two photo Checks; practice run 3 makes no issue for the cause an open issue already has, and one for the five Checks of deleted files.
- **Must-have 7 · No Plan PR while a part the plan needs is broken.** **Verify by:** in practice run 2, no PR from the Plan Branch exists until both scripted answers are given, and Task 7.1's commits continue after `Q1` was written.
- **Must-have 8 · What the plan doesn't need is not fixed.** **Verify by:** in practice run 1, `src/upload.js` is byte-identical on the Baseline commit and the Plan Branch's tip.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Line numbers are from today's text. Plans 32, 34, 35, 36, 38, 40 and 42 change some of the same files first, and this plan is written to apply after them: a change is described by what the line says, so it can be found after they move it.
- **Plans first.** Plans 34 and 42 are approved and not built; through them, so are 24, 25, 26, 28, 31, 32, 35, 36, 38 and 40. Plan 34 adds the Check Review and makes a crashed, skipped or unrunnable Check a failure in every verdict. Plan 42 removes the fix count, adds the Tried List, `needs-files`, record kinds and `Q<k>` numbers, and `tools/run-questions`. Plan 36 adds `skills/cross-execute/templates/pr.md`, its parts and the fix-PR layout, and says only a fix to something approved gets a PR besides Tasks (its rule 4). Plan 38 adds `Mode`, `In Review` and what happens to a closed PR.
- **An old failure blocks the plan.** `agents/cross-judge-chef/AGENT.md` L31: "At a Task's own verification, and at the final verification, nothing is excused: every failure is a `problem`." `handle-task.md` L78 and `handle-verification.md` L23 and step 6 say the same. So an `existing` Check that was already failing in `baseline.md`, or one that can't run after plan 34, sends the final verification into the fix loop, which after plan 42 has no limit.
- **Nobody tells old from new.** The judge's step 2 picks a Baseline and step 5 compares only "Every Baseline Check that passed must still pass" (L29). Nothing runs a failing Check on the commit the run started from, and the verdict (`handle-verification.md` L30–39) has no `old`, kind or `needed`.
- **Failing rows of the Baseline are ignored.** `/cross-execute` step 2.4 (L71) saves `fail` rows in `baseline.md`, and step 3.1.1 (L91) reads only whether a Task's own Checks passed. Nothing looks at an `existing` Check that fails before any work.
- **An old bug is fixed inside the Task.** The builder fixes every `problem` in its Task with `bug-fix.md`, mixed into its own branch and Task PR. Plan 42 rules 19–20 even grow its file list for it.
- **No tickets.** Nothing in `/cross-execute` makes a GitHub issue or keeps a list of what wasn't fixed.
- **Bad Checks are repaired, but without asking what the plan needs.** `handle-task.md` L62 and `handle-verification.md` L51 repair a `flaky Check` wherever it is. `agents/cross-verification-chef/AGENT.md` L21 points a Check at code that moved only "because the work moved". Nothing covers a Check of something the project no longer has.
- **A Check that can't run.** After plan 34 it fails, with nothing saying who can solve it, and the user isn't told.
- **The user hears only questions.** Plan 42's records are all questions; nothing tells the user that a fix PR or a ticket is ready, and the main agent's step 1.4 has nothing to do with a notice.
- **PRs have no place for it.** Plan 36's Task PR and Plan PR have no `Not checked:`, `Repaired:` or `Fixed on the way:` line, and its rule 4 gives an unlabeled entry no PR. The run's report (step 4.4) doesn't list what wasn't checked.
- **Guides.** `docs/judge-decision.md` and `docs/images/judge-decision.svg` (drawn by `docs/images/build.py`'s `verdict()`) show no old problem; `docs/plan-files.md` shows the verdict form and the run's files without `old-problems.md` or `tickets/`; `docs/when-it-asks-you.md` has no row for an old problem.
- **This project is filed by plan,** so this plan's Checks go in `test/plan_44/`, `test/plan-44-coverage.md` and `test/fixtures/plan-44/`, unless plan 33 has moved this project's Checks into Area folders first, in which case the Verification Handler files them there.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **New GitHub issues in your projects.** Each old bug, bad Check or unrunnable Check the plan doesn't need, and can't fix, becomes one issue labelled `old problem`, unless one is already open. You chose "a ticket"; that it is a GitHub issue with that label was picked for you.
- ⚠ **A new kind of PR into the Plan Branch: an old bug's fix.** In `Hands-on` you merge it, like a Task PR. Its commits are never in a Task PR.
- ⚠ **Notices in the chat.** As soon as an old bug's fix PR is open or a ticket is made, you see a `news` record that needs no answer, numbered with the questions.
- ⚠ **A Check of a part the plan doesn't need gets one repair and one redo,** then a ticket, instead of unlimited tries.
- ⚠ **An unneeded Check that can't run because of your own setup, such as a sign-in, gets no ticket:** you're told right away what you could do, and it is listed as not checked.
- ⚠ **Verifications with failures take longer:** the judge proves each failure old or not on the commit the run started from.
- ⚠ **A crashed or unrunnable Check no longer fails a build when the plan doesn't need that part.** Plan 34 makes it a failure; this plan excuses it then, and lists it first as not checked.
- **A plan can finish while some Checks are not passing,** if it doesn't need those parts. You chose this (decision record 0041).
- **An old bug the plan needs is fixed without asking,** before the Tasks that need it, and the plan isn't finished until it is.
- **You are asked right away when only you can get a needed Check running,** such as by signing in again.
- **The Plan PR starts with what wasn't checked,** and lists repaired Checks, old bugs fixed on the way and tickets.
- **Older guards that freeze the text** of `/cross-execute`, its playbooks, the judge, `cross-execute-chef`, `cross-verification-chef`, the PR template and the guides allow this plan's lines.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Change as little as possible.** Only the lines named in the Current Delta and the Sub-plans change. Each changed step names the principle it now follows on its `Principles:` line or in brackets at the end of its sentence, as rule 34 of demo 01's spec lists. (from the map's Notes)
- **One playbook holds the rules.** A new Handler Playbook, `skills/cross-execute/playbooks/old-problems.md`, with `When To Use`, `Description` and steps for the Execution Agent, holds the table of what happens to each old problem, the log, tickets, notices and finishing. `/cross-execute`, `handle-task.md`, `handle-verification.md`, `shipping.md`, `cross-execute-chef` and `cross-judge-chef` point to it in one line each and never repeat it. It is written so another skill, such as `/cross-mode`, can follow it too.
- **The judge proves "old".** `cross-judge-chef` gains a section "Old problems", with rules 1 to 6 and 33 of demo 01's spec, and a brief "old problems at the start". It proves on the Baseline commit in a detached throwaway worktree, as it already makes worktrees in its step 1. It changes nothing.
- **At the start** is a new step 2.5 of `/cross-execute`, after `baseline.md` and before the queue. It changes no file but `verdicts/` and `old-problems.md`.
- **Entries.** An old bug's fix and a Check's repair are unlabeled code entries, run as "Handle An Unlabeled Entry" already runs "anything else", with branches `cross/plan-<id>-e<n>`, so plan 36's and plan 38's branch rules already cover them. A repair's one Actionable Item changes the layer, so `handle-task.md` step 4.1 starts the Verification Handler and plan 34's Check Review follows.
- **Its own PR.** An old bug's fix is a second exception to plan 36's rule 4, with rule 12's fix-PR layout and the `## Why` of rule 11 of demo 01's spec. `Mode` decides who merges it, as for a Task PR.
- **Inside a Task,** the builder's new report value `old problem` works like plan 42's `needs-files`: the Execution Agent answers it and resumes the same builder.
- **Notices** are plan 42 records of a new kind, `news`, with the form of rule 24. They never get an `Answer` line, so `tools/run-questions` shows each once and needs no change. The main agent's step 1.4 gains one line: show a `news` record and pass nothing back.
- **Tickets** are made by the Execution Agent with `gh issue create` from the new `skills/cross-execute/templates/old-problem-ticket.md`, after reading open issues labelled `old problem`. Without a remote or `gh`, they are files in `plan/plan-<id>/tickets/`.
- **The log** `plan/plan-<id>/old-problems.md` and `tickets/` are written only by the Execution Agent, added to non-negotiable 5 and `cross-execute-chef`'s list, and committed with `verdicts/` at wrap-up.
- **Finishing.** The Execution Agent puts every needed old problem's entry, and every unanswered `only you`, `dead end` or `your choice` record about one, in the ship entry's `waits-for`, as plan 42 does for an `older behavior` question.
- **Guides.** `docs/judge-decision.md`'s drawing gains the old-problem branch through `docs/images/build.py`'s `verdict()`; `docs/plan-files.md` gains `old-problems.md`, `tickets/` and the verdict lines; `docs/when-it-asks-you.md` gains the rows of slide 8. The overview pages are left to [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100).
- **This plan's own Checks** are filed the old way, in `test/plan_44/` and `test/plan-44-coverage.md`, with fixtures in `test/fixtures/plan-44/`, unless plan 33 has moved this project's Checks into Area folders first, in which case the Verification Handler files them there.
- **Proof.** Text Checks for every changed line; then 3 practice runs with a scripted user, in a test home that installed the stack from the README, on a made-up booking app in `cross-pr-sandbox`, whose plan adds a waiting list in two Tasks (7.1 join the waiting list, 7.2 the first person waiting gets the spot and an email). (1) `Hands-on`, the scripted user merges every PR: before the run, "cancelling frees the spot" fails (old bug, needed by 7.2), two photo Checks fail from one cause in `src/upload.js` (old bug, not needed), "the confirmation email is sent" waits a fixed second and fails one time in two (bad Check, needed), and "the calendar syncs" needs a sign-in token the test home lacks (can't run, not needed). (2) `Hands-on`: the same app, but the plan also adds each booking to the calendar, so the sign-in is needed; and the scripted user closes the cancelling fix PR and answers "keep the fix" later, and "done" after adding the token. (3) `Hands-off`: an open issue labelled `old problem` already describes the photo bug; five Checks open files a commit deleted before the run (not needed); no Check covers cancelling, so 7.2's new Check finds it mid-Task; and an unneeded Check of the receipts page is unreliable, with the test brief making each Verification Handler widen a timeout so both tries are rejected. Two judges on different models score each run against the demos and specs its Task names, and the user reads the results.
- **New words and decisions** wait in `## New Words And Decisions` until the plan is merged.
- **Must-have 9 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 10 · Practice runs never touch the user's real setup, projects or issues.** **Verify by:** after each run, `~/.claude`, this project, its GitHub issues and the other projects are unchanged, and `cross-pr-sandbox` holds only the made-up sample projects and the issues and branches the runs made.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Old bugs and tests that can't be trusted: https://github.com/rosscarmen71/cross-stack/issues/91
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [map] Plan: Builds that solve problems: https://github.com/rosscarmen71/cross-stack/issues/89
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [process] The user asked for this plan to be written with every recommendation accepted, in their words: "run each of the folowing plan tikets and asume that i say yes to all of your sugetions (run in parallel): Plan: Old bugs and tests that can't be trusted #91, Plan: One PR for each map #95, and Plan: /cross-mode: everyday jobs #96". No demo, Task or choice was shown to them before approval. Every choice made for them is listed below as `[auto-yes]`. ("tikets" is "tickets", "asume" is "assume", "sugetions" is "suggestions", "folowing" is "following".)
- [auto-yes] What is the plan called? → "Old bugs and tests that can't be trusted" (the ticket's own title).
- [auto-yes] Which demos? → a slides deck of one build before and after (started with), a decision tree of the paths a failing Check takes, and a clickable prototype of where the user hears about each; a video was left out because there is nothing running to record yet; then "enough" (the three cover every part of the ticket).
- [auto-yes] 🟡 (agreed, but unsure) Does an old bug's fix get a PR of its own? → yes, one PR from its own entry's branch into the Plan Branch, with plan 36's fix-PR layout, merged by `Mode` like a Task PR (the pstack way shown in ticket 65; "separately from the waiting list's own work"; the user can refuse it on its own; a PR into `main` would leave the Plan Branch without the fix the plan needs).
- [auto-yes] Does a repaired Check get a PR of its own? → no; one `Repaired:` line in the Plan PR's `## Checked together` (ticket 65: "no message. It is repaired and reported"; a PR per Check would be noise).
- [auto-yes] Where does the user read about a repaired Check, or something that wasn't checked? → `Repaired:` lines in the Plan PR's `## Checked together`; `Not checked:` lines first in the Plan PR's `## Bad news`, first after the goal in the run's report, and in a Task PR's `## Bad news` after plan 42's `Major change made without you:` line, which keeps that line first (ticket 65: "told first what wasn't checked").
- [auto-yes] Does "the plan isn't finished yet" mean the Plan PR isn't opened? → yes; the ship entry waits for every needed old problem (plan 36 already gives a stuck Task no PR, so a PR always means "this works").
- [auto-yes] Ticket 65's five suggestions that were never confirmed → all taken: unclear means needed; a refused fix the plan needs is a `your choice` question while the rest keeps building; one cause gets one fix or one ticket and an open ticket gets no second; a needed bad Check that can't be repaired is asked about at a Dead End and an unneeded one gets a ticket; and the two "never" points are must-haves 1 and 2.
- [auto-yes] How is "old" proven? → the judge shows the same failure on the Baseline commit in a detached throwaway copy, with the command and its output; for a Check the run added, it shows the broken behavior there at a cause the run didn't touch; without proof, the failure is the run's own (a false pass is worse than a false alarm, ticket 43).
- [auto-yes] Who decides whether the plan needs a part? → the judge, which reads everything, with one line why: needed when an approved item can't be shown working without it, or the cause is in a Task's file scope; unclear means yes.
- [auto-yes] 🟡 (agreed, but unsure) What is a ticket? → a GitHub issue in the project's repo, labelled `old problem`, made by the Execution Agent from a fixed template, titled `Old bug:`, `Bad test:` or `Test can't run:`; without a remote or `gh`, a file in `plan/plan-<id>/tickets/` (only cross skills make PRs or push; an issue needs no code and is where the user already keeps work; plan 29 uses issues the same way).
- [auto-yes] How is "a bug that already has a ticket" found? → the Execution Agent reads the open issues labelled `old problem` and judges whether one describes the same cause; no fixed key (the same judgment plan 42 uses for "the same mistake").
- [auto-yes] 🟡 (agreed, but unsure) What happens to a bad Check the plan doesn't need? → one repair and, after a rejected Check Review, one redo; then a ticket and Not checked (ticket 65 says bad Checks are repaired; pstack spends no open-ended effort on parts the work doesn't need, and ticket 49's "no limit" is about the build's own fixes).
- [auto-yes] 🟡 (agreed, but unsure) Does an unneeded Check that can't run get a ticket? → only when something in the project must change for it to run; when only the user's own setup is in the way, such as a sign-in, they are told right away what they could do instead (ticket 65 says such a Check "is treated like any other unrelated problem"; a ticket for an expired sign-in would be noise).
- [auto-yes] 🟡 (agreed, but unsure) How is the user told "when its fix or ticket is ready"? → a plan 42 record of a new kind, `news`, numbered with the questions and shown at once, which needs no answer; `tools/run-questions` doesn't change (the Execution Agent can't message the chat without ending; plan 42's channel is already there; a guess, no research).
- [auto-yes] A needed Check that nobody can get running now, such as an outside server that is down? → the same `only you` question, asking whether to wait or what to do instead.
- [auto-yes] A Check of something the project no longer has? → a bad Check that can't be repaired, since a repair must demand the same thing: a `dead end` question if needed, a ticket if not (the 67 Checks of deleted files in ticket 64).
- [auto-yes] An old problem found in the middle of a Task? → the builder reports `old problem` and waits, the Execution Agent adds the entry, and the same builder is resumed afterwards and takes in the Plan Branch; the builder never fixes it in its own Task (the same pattern as plan 42's `needs-files`).
- [auto-yes] When are old problems looked at first? → a new step 2.5 of `/cross-execute`, with a fresh judge, from the `existing` Checks that fail in `baseline.md`, before the queue is made, leaving out `guard` and `new` Checks and the Checks of plans not yet finished.
- [auto-yes] Where do the rules live? → one new playbook, `skills/cross-execute/playbooks/old-problems.md`, which the other steps point to (deep modules; `/cross-mode` can reuse it).
- [auto-yes] Branch names for the new entries? → the existing `cross/plan-<id>-e<n>` of unlabeled entries, which plan 36's and plan 38's branch rules already know.
- [auto-yes] Who repairs a single bad Check when no plan is being built? → left to [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96), whose ticket lists it.
- [auto-yes] Permissions? → old Checks that freeze changed text may change to allow this plan's lines; practice runs stay in a test home, throwaway copies and `cross-pr-sandbox`, and only their own issues and branches there may be made or removed (the same as plans 36, 38 and 42, plus issues).
- [auto-yes] How is the plan proven? → text Checks and 3 practice runs in a test home, scored by two judges on different models and read by the user (as plans 34 to 42 do).
- [auto-yes] The Task breakdown → three Tasks in a row: 44.1 Telling old problems from new ones, 44.2 Old bugs: fixed if needed, a ticket if not, 44.3 Tests that can't be trusted: repaired, never switched off (each ends with something to try; they share `/cross-execute`, `old-problems.md` and the PR template, so they run one after another).
- [auto-yes] New words and decisions? → `Old Problem` and `Needed Part` (new), and one decision record: "An old bug the plan needs is fixed in its own PR, and the Plan PR waits for every needed part", which settles what decision record 0041 left open about PRs.
- [auto-yes] Each Task and the whole plan → approved.
- [order] Built once plans 34 and 42 are in main, which brings in plans 22, 24, 25, 26, 28, 31, 32, 35, 36, 38 and 40. Plan 42 is built before this plan: both change `handle-task.md`, `handle-verification.md`, `/cross-execute` and the judge. Plans 37 and 39 also change the judge and `handle-verification.md`, and are built one at a time with this one by plan 31's rule.
- [id] Plan id 44 was set by the chat that started this plan; plans 45 and 46 were being written at the same time by other agents.
- [later plans] [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96) may follow `playbooks/old-problems.md` when it repairs a single bad Check outside a build. [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100) does the overview pages.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 44.1 | Telling old problems from new ones | build a sample plan whose project already has a broken Check in a part the plan doesn't use, and see the judge prove it old and not needed on the commit the run started from, the Task pass, `old-problems.md` list it, and the Plan PR open with it first under Bad news as "Not checked"; and see a needed one keep the Plan PR from opening | `plan/plan-44/task-1.md` | `agents/cross-judge-chef/AGENT.md`<br>`skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/templates/pr.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/plan-files.md`<br>`docs/judge-decision.md`<br>`docs/images/build.py`<br>`docs/images/judge-decision.svg`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_32/`<br>`test/plan_34/`<br>`test/plan_35/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_40/`<br>`test/plan_42/`<br>`test/plan_44/`<br>`test/plan-44-coverage.md`<br>`test/fixtures/plan-44/` |  | no |
| 44.2 | Old bugs: fixed if needed, a ticket if not | build the sample booking plan and see the broken cancelling fixed first in its own PR while the other Task builds, the photo bug become one GitHub issue (or none when one is open), a notice in the chat for each, and a question when you close the fix PR | `plan/plan-44/task-2.md` | `skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-execute/templates/old-problem-ticket.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/cross-execute/templates/pr.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`docs/plan-files.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan_42/`<br>`test/plan_44/`<br>`test/plan-44-coverage.md`<br>`test/fixtures/plan-44/` | 44.1 | no |
| 44.3 | Tests that can't be trusted: repaired, never switched off | build the sample booking plan and see an unreliable email Check repaired and confirmed with no message, an unneeded Check that won't repair become a ticket, Checks of deleted files become one ticket, and a needed sign-in asked right away while the rest keeps building | `plan/plan-44/task-3.md` | `skills/cross-execute/playbooks/old-problems.md`<br>`skills/cross-execute/templates/old-problem-ticket.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/templates/pr.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`test/plan_1/`<br>`test/plan_2/`<br>`test/plan_3/`<br>`test/plan_34/`<br>`test/plan_36/`<br>`test/plan_42/`<br>`test/plan_44/`<br>`test/plan-44-coverage.md`<br>`test/fixtures/plan-44/` | 44.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: queued until plans 34 and 42 are done in main.
- 2026-12-10: built without the Verification Layer or judges, at the user's request; verification to follow.



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Old Problem (new)

**Old Problem**:
A `Check` failure that the run did not cause, proven by the same failure on the commit the run started from. It is an old bug in the project, a bad `Check`, or a `Check` that something outside the project stops from running.
_Avoid_: pre-existing failure, known failure, flaky test (as the general word)

### Glossary: Needed Part (new)

**Needed Part**:
A part of the project without which something the plan approved cannot be shown working, or in which a `Task` changes files. An `Old Problem` in a needed part is dealt with before the plan is finished; any other does not hold the plan up.
_Avoid_: related code, in scope, affected area

### Decision record (new)

```md
---
status: accepted
---

# An old bug the plan needs is fixed in its own PR, and the Plan PR waits for every needed part

When a build meets an `Old Problem` in a `Needed Part`, an old bug is fixed in an entry of its own whose PR goes into the Plan Branch, and a bad `Check` is repaired in an entry of its own and listed in the Plan PR. The Plan PR is not opened while any needed part is still broken. Any other old problem gets one GitHub issue labelled `old problem`, unless one is already open, and is listed first in the Plan PR's `## Bad news` as not checked. The user is told as soon as a fix PR or an issue is ready. This settles what [ADR 0041](0041-an-old-problem-holds-up-a-plan-only-if-the-plan-needs-that-part.md) left open about PRs. We chose this because the user wants an old bug fixed "separately" from the plan's own work, which they can then review or refuse on its own, and because a PR should always mean "this works".

## Considered Options

- **Fix it inside the Task that needs it.** One PR fewer, but the Task's PR mixes the old bug with the new work, and refusing the fix means refusing the Task.
- **A PR into `main`, apart from the plan.** The fix could be merged on its own, but the Plan Branch would lack the fix the plan needs until the user merges it.
- **Open the Plan PR anyway, with a warning.** The user would get a PR that does not work.

## Consequences

- In `Hands-on` the user merges one more PR for each old bug the plan needs.
- A project's GitHub issues gain one issue per old problem the plan doesn't need and can't fix.
- A bad `Check` of a part the plan doesn't need gets one repair and one redo before it becomes an issue.
