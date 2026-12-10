# Plan: Merges

**id:** 38  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 31 (Plans that wait for each other): this plan starts a waiting plan after a merge with `tools/plan-waits reminders`, the `queued` status, and plan 31's questions for a dropped plan.
- plan 36 (PRs you can review): this plan decides what happens to the Task PRs, fix PRs and Plan PR that plan 36 opens, uses its PR template, PR Review, Pictures Branch and `prs/` folder, and runs its renumber check whenever the Plan Branch takes in main.

## Goal
`/cross-execute` handles everything around a merge by itself, and only the user ever brings a plan into main. One Run Setting, `Mode`, replaces `Task merge approval` and `Plan merge approval`: `Hands-on` (the default) has the user merge every Task PR, `Hands-off` merges Task PRs for them, and in both the user alone merges the Plan PR, on GitHub or by saying "merge it" about the open PR, which a hook makes sure no agent can get around. Merging the Plan PR is the approval and marks the plan `done`, with no question in the chat. The build notices merges, reviews, comments and closed PRs within about a minute while the chat is open, and at the next `/cross-execute` otherwise. It deletes its own branches safely, starts every plan from the latest main on GitHub, keeps building while a PR waits (with Tasks built on top of it), puts requested changes into the same PR with a reply below each comment, catches the Plan PR up when main moves, asks what to do with a PR closed without merging, and starts or offers a plan that was waiting once the one it needs is merged.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** from the goal "Cross-execute v2" of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33): "The user keeps having to report merges and delete stale branches." They want to approve each Task's PR rather than have Tasks merged with no PR ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this result:** from [What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48) and ADR 0039. Nothing reaches main until the user has looked at its PR and approved it, because tests cannot tell whether a result is what the user meant, and taking a plan back out of the project costs far more than the one click it saves. The build keeps going while a PR waits, because a run standing still overnight wastes more than redoing a small Task. PRs on top catch up once, after the user approves the one below, not after every round of changes. A plan waits for the plans it needs until they are in main, because a plan built on one the user has not approved may have to be redone ([How does a plan wait for another plan?](https://github.com/rosscarmen71/cross-stack/issues/46)). The six things that must never happen are the must-haves below. The user marked the waiting rules as uncertain: they "may change this later and add settings".
- **Why this approach:** the facts about what happened on GitHub are worked out by one small read-only command, `tools/pr-watch`, as plan 31 does with `tools/plan-waits`, so the chat, the catch-up and the Execution Agent see the same events and the command can be tested. What the build does for each event is written once, in one playbook, `pr-events.md`. The rule that no agent merges into main is enforced by a hook as well as by the text, because it is the one mistake that cannot be taken back quietly. The Plan PR carries the `done` status inside it, so that main says `done` exactly when the user merges it and no agent ever has to write to main. Existing skill text changes as little as possible. These are the agent's recommendations, taken as approved with the user's yes in advance ("assume that i say yes to every singele one of your recomendetions").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- What a PR looks like, which PRs a run opens, the PR Review, the Pictures Branch, record numbers and the tour: [Plan: PRs you can review](https://github.com/rosscarmen71/cross-stack/issues/86) (plan 36). This plan only adds three first lines and one part to its template.
- The `Depends-on Plans` list, `tools/plan-waits`, the questions when a plan is run too early, shares a file, or needed a dropped plan, and the reminder after "not now": [Plan: Plans that wait for each other](https://github.com/rosscarmen71/cross-stack/issues/80) (plan 31). This plan only calls them after a merge.
- `Major Change` and asking before one in `Hands-on`, and when a build may repair something already approved: [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89). It uses this plan's `Mode`.
- 🟡 The Run Setting `Undecided choices` keeps its values `hands-off` and `hands-on`, even though `Mode` uses the same words. Plan: Builds that solve problems decides whether the two become one.
- What happens to a dropped plan's Checks: [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81) (plan 32).
- PRs made without a plan, by `/cross-mode`, `/cross-map` or `/cross-verification`: [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94). They may reuse `tools/pr-watch` and `pr-events.md`.
- 🟡 Waiting for only one Task of a needed plan, and a setting to start a waiting plan before the one it needs is merged. The user may want either later.
- Watching a build live, such as a page of which agents are working (the map's `Out of scope`).
- The pstack plugin, and the copies of the skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo or the user's other projects.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- Old Checks that freeze the text of a skill, agent, playbook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
In a run of `/cross-execute`, the user chooses `Hands-on` or `Hands-off` and can switch at any time. Every merge, review, comment and closed PR is noticed without the user saying anything, within about a minute while the chat is open or at the next `/cross-execute`. The run's branches are deleted as soon as their PRs are merged, unless they hold unmerged work, and the user's own branches and the Pictures Branch are never touched. Tasks keep being built while a PR waits, changes go into the same PR with a reply, and nothing out of date is ever shown without saying so. The plan reaches main only when the user merges its Plan PR, which marks it `done`, and a plan that waited for it is offered or started. No agent of the run can merge into main.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-38/demos/01-a-run-with-merges.slides.html` (+ `01-a-run-with-merges.spec.md`): before and after, the two modes, a day with a three-Task plan, the chat's messages, a comment and its reply, building on, main moving, closed PRs, branches, what must never happen, and the files that change. Made with the slides playbook. The spec's 30 rules and its examples are each a requirement.
- `plan/plan-38/demos/02-a-task-pr.html` (+ `.spec.md`): everything that can happen to a Task PR, 11 paths, one behavior each. Made with the decision-tree playbook.
- `plan/plan-38/demos/03-the-plan-pr.html` (+ `.spec.md`): everything that can happen to the Plan PR, 12 paths, one behavior each. Made with the decision-tree playbook.
- **Done when:**
  1. `agents/cross-execute-chef/AGENT.md` has one `Mode` row, default `Hands-on`, and no `Task merge approval` or `Plan merge approval` row. No skill, agent, playbook or guide names either old setting.
  2. `/cross-execute` asks no approval question at the end, and its report ends with "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."
  3. `tools/pr-watch` prints the events of every row of `plan/plan-38/task-2-demos/02-pr-watch.spec.md`'s Examples, with the exit codes given, and never writes a file or changes a git ref.
  4. `skills/cross-execute/playbooks/pr-events.md` exists and says, for every event of rule 10, what the build does, as rules 11 to 30 say.
  5. Every path of demos 02 and 03, and of `plan/plan-38/task-2-demos/01-can-this-branch-go.html`, is walked by at least one practice run, as the tables in their spec files say.
  6. `docs/execution-settings.md`, `docs/when-it-asks-you.md`, `docs/workflow.md` and `docs/branches.md` say in plain words what the user does and sees around a merge, and no longer tell them to approve in the chat or delete branches.
- **Practice runs.** Four runs in `cross-pr-sandbox`, in a test home that installed the stack from the README, with a scripted user who acts only through the chat and through `gh` as a person would click GitHub's buttons. Run 1: `Hands-on`, plan A with three Tasks (A.3 needs A.2), plan B queued for A in another chat, and a branch `my-idea` of the user's. Run 2: `Hands-off`, plan C with two Tasks and one `plan` entry, plan D queued for C in the same chat. Run 3: `Hands-on`, plan E with three Tasks, main moved twice while its Plan PR waits. Run 4: `Hands-on`, plans F and H with one Task each, plan J needing H, and the chat closed and reopened in the middle. Which run walks which path is in the spec files of demos 02 and 03 and of Task 38.2's tree. A fresh judge reads every transcript and the GitHub state after each step against those paths, and the user reads the results.
- **Must-have 1 · Nothing reaches main before the user said yes to its PR.** **Verify by:** in every practice run, each commit that reached the sandbox's `main` came from a merge the scripted user made on GitHub, or from the chat's `gh pr merge` after a logged "merge it" whose recorded `headRefOid` equals the merged PR's last commit. Plus a test of `guard-main.py` that runs every command in the hook table of `plan/plan-38/task-1-demos/01-only-you-merge-into-main.spec.md` as each of the three agents, and gets the result given.
- **Must-have 2 · The user never has to say they merged.** **Verify by:** in runs 1 to 3, after each merge the scripted user makes on GitHub, `plan/plan-<id>/pr-events.md` has its `merged:<pr>` line within 120 seconds, with no chat message from the user in between. In run 4, the merge made while the chat was closed is handled by the next `/cross-execute` before anything else.
- **Must-have 3 · The user never deletes a branch the build made.** **Verify by:** within 120 seconds after each Plan PR merge in runs 1 and 2, `git ls-remote --heads origin 'cross/plan-<id>*'` and `git branch --list 'cross/plan-<id>*'` list only `cross/plan-<id>-pictures`, and no `.cross-worktrees/cross-plan-<id>*` folder is left.
- **Must-have 4 · No work is lost to a deletion.** **Verify by:** in run 2, a commit added locally to C.2's branch after its PR was opened: when the PR is merged, the branch is still there locally and on GitHub, and the chat names the commit. In run 3, no branch of a closed PR is deleted before the scripted user answers.
- **Must-have 5 · The user never reviews an out-of-date PR without it saying so.** **Verify by:** in run 3, between the moment main moves and the moment the Plan PR is ready again, `gh pr view --json isDraft,body` shows `isDraft: true` and the "Being updated" first line at every check (every 10 seconds); in run 1, A.3's PR is a draft with the "Waiting" line for the whole time A.2 is being changed.
- **Must-have 6 · A PR never changes after a yes and gets merged without the user knowing.** **Verify by:** in run 1, the "merge it" said before plan A's Plan PR existed merges nothing; in run 3, a "merge it" followed by a push from main's catch-up merges nothing until the user says it again, and every push after a PR opened appears in its description and in a comment with the marker.
- **Must-have 7 · Branches the user made, and the Pictures Branch, are never touched.** **Verify by:** in run 1, `my-idea` and `main` have the same commit before and after the run except for the Plan PR's merge, and `cross/plan-<id>-pictures` exists after every run.
- Lines that no rule in `How` touches stay word for word (Must-have 8, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 26, 28, 31, 32, 34, 35 and 36 are approved and not built, and each changes `skills/cross-execute/` files this plan changes. Plan 36 makes every Task open a PR in both modes (`handle-task.md` step 5.3), pushes the Plan Branch whenever there is a remote (`new-branch.md` L18), adds `templates/pr.md`, the PR Review, the Pictures Branch, `plan/plan-<id>/prs/` and a "Record Numbers" section in `merge.md`, and keeps `Task merge approval` and `Plan merge approval` "until Plan: Merges settles the modes". Plan 31 adds `tools/plan-waits`, `queued` and the reminders to step 1. This plan works from the text as they leave it; the line numbers below are today's.
- **Two merge settings, and one can merge into main.** `agents/cross-execute-chef/AGENT.md` L41–42: `Task merge approval` (`hands-off` "merges it, with no PR") and `Plan merge approval` (`hands-off` "the run merges the PR itself"). `shipping.md` L9–12 runs `gh pr merge <link> --merge` with `hands-off`. `SKILL.md` L218 passes `Plan merge approval` to the ship entry. ADR 0039 and the glossary's `Hands-on` and `Hands-off` already describe the result and replace both settings, but no skill follows them yet.
- **Nothing stops an agent from merging into main.** Neither hook in `agents/hooks/` looks at `gh pr merge` or a push to the default branch for the `/cross-execute` agents.
- **Approval is asked in the chat, apart from the merge.** `SKILL.md` step 4.5 (L206) asks "whether they approve the result" and step 4.6 (L207–210) sets `done` only on a yes, then commits the plan files to the Plan Branch or, if the PR is already merged, to the user's branch in the project root.
- **The Plan Branch starts from the user's folder.** `new-branch.md` L16 makes it "from the branch the user is on". `SKILL.md` L56 asks about uncommitted changes, and `new-branch.md` L15 stops on them.
- **Merges are noticed only when the user says so.** `SKILL.md` L161: the user is asked to "review the PR at <link>", and the run looks at the PR only when the main agent resumes it with the user's answer. Nothing watches GitHub, and nothing checks PRs at the next `/cross-execute`. There is no `tools/pr-watch` and no record of handled events.
- **Branches.** `merge.md` "After A Merge" (L24–26) deletes a run branch with `git branch -d` "only when merged", which refuses after a squash or rebase merge (ADR 0015), and never deletes on GitHub. The Plan Branch and its worktree are kept after shipping (`shipping.md` L13) and nothing removes them after the Plan PR is merged.
- **A waiting Task PR stops what needs it.** `handle-task.md` L81 reports `needs-human` for a hands-on Task PR, and every entry that waits for it stays `pending` (`SKILL.md` L147, L152). `new-branch.md` L23 starts every branch from the Plan Branch, so a Task cannot build on one whose PR waits. The glossary's `Task Branch` already says it may start "from the branch of a `Task` it needs whose PR is still open".
- **Comments.** `handle-task.md` step 7 (L102–109) handles comments only when the user tells the main agent. It does not reply below comments, mark PRs on top as drafts, or ask about unclear comments.
- **Merged Task PRs.** `handle-verification.md` "After The User Merges Task PRs" (L57–64) works only with `hands-on` and on resume.
- **Main moving.** Nothing takes main into a Plan Branch while its PR waits. Plan 36's rule 18 is written in `merge.md` for this plan to call.
- **Closed PRs.** Nothing notices a PR closed without merging, and nothing asks what to do.
- **Waiting plans.** After plan 31, a `queued` plan is reminded only at the next `/cross-execute`. Nothing offers or starts it when the plan it needs is merged.
- **Guides.** `docs/execution-settings.md` L11–12 and L18, `docs/when-it-asks-you.md` L31, L53–66 and L68–85, `docs/workflow.md` L94–113 and `docs/branches.md` describe the two old settings, the approval in the chat and merging with a merge commit. `docs/images/build.py` draws "approve, merge" in `journey`, `plan_status`, `asks_when` and `task_pr`.
- **No existing Check pins** `shipping.md`, `merge.md`, `new-branch.md`, `handle-task.md` or the guides' text (no hit in `test/` outside a fixture). Plans 31 and 36 add text Checks in `test/plan_31/` and `test/plan_36/` that this plan must keep passing or change as its Permissions allow.
- **This project is filed by plan,** so this plan's Checks go in `test/plan_38/` and `test/plan-38-coverage.md`, unless plan 33 has moved this project's Checks into Area folders before it is built.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Your uncommitted changes are no longer asked about at the start of a run.** The plan is built from the latest main on GitHub, so they can't get into it. One line tells you they stay in your folder.
- ⚠ **A plan is built from main on GitHub, not from the branch your folder is on.** If you work on another branch, its changes are not in the build.
- ⚠ **Switching to Hands-off in the middle of a run merges the Task PRs waiting for you** that have no change request open.
- ⚠ **The build posts replies on your PRs from your own GitHub account,** each ending with a hidden mark so it can tell them from yours.
- ⚠ **Once the Plan PR is merged, the build deletes the run's leftover files in your project folder** (`plan/plan-<id>/execution-queue.md` and `plan/plan-<id>/file-scopes/`) and its folders in `.cross-worktrees/`.
- ⚠ **In Hands-off, a waiting plan starts by itself only if you asked to run it in the same chat.** In a new chat you are asked, because the mode is written nowhere.
- ⚠ **A dropped Task does not stop the plan:** the Plan PR can still be opened and merged, and its bad news says what the plan no longer does.
- **One setting, `Mode`,** replaces `Task merge approval` and `Plan merge approval`. Default `Hands-on`. You can switch by saying so.
- **No question "do you approve?" at the end.** Merging the Plan PR is your yes and marks the plan `done`. Nothing, in any mode, merges the Plan PR for you, and a guard stops any agent that tries.
- **You never report a merge or delete a branch.** Merges, reviews, comments and closed PRs are noticed within about a minute while the chat is open, and at your next `/cross-execute` otherwise. The run's branches are deleted on GitHub and locally once their PRs are merged, with any merge button.
- **The build keeps going while a Task PR waits:** later Tasks are built on top of it, and their PRs say "Merge 7.2 first".
- **Your comments start work at once,** in the same PR, with a reply below each. PRs on top become drafts while the one below changes, and catch up once after you merge it.
- **The Plan PR catches up by itself when main moves,** as a draft until it is checked again.
- **Closing a PR without merging is a question:** drop it, build it differently, keep it for later, or change something. Nothing is deleted until you answer.
- **A plan waiting for this one** is offered the moment you merge (Hands-on), or started (Hands-off, if you asked for it in this chat).

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **The mode.** `agents/cross-execute-chef/AGENT.md` replaces the rows `Task merge approval` and `Plan merge approval` with one row `Mode`, worded as in `plan/plan-38/task-1-demos/01-only-you-merge-into-main.spec.md`. Every place that names either old setting is changed to `Mode` with the same meaning (`hands-on` → `Hands-on`, `hands-off` → `Hands-off`), and `shipping.md` loses its `hands-off` merge. A switch said in the chat is passed by the main agent when it next resumes the Execution Agent, and held only by it (ADR 0004).
- **The guard.** A new hook, `agents/hooks/guard-main.py`, Python 3 standard library only, refuses the commands in Task 38.1's hook table for `cross-execute-chef`, `cross-execute-sub-chef` and `cross-runner-chef`, and is listed in each agent's `hooks` after the existing one. The README's install lines gain `ln -sf "$PWD/agents/hooks/guard-main.py" ~/.claude/hooks/cross-guard-main.py`. Task PRs, fix PRs and small PRs are merged for the user only as today's `hands-off` does it: by moving the base branch to the PR's last commit and pushing it.
- **"merge it".** The main agent of `/cross-execute` is the only one that merges a Plan PR, with `gh pr merge <n> --merge`, after the checks of rule 5. For a Task PR, it resumes the Execution Agent as today's step 3.2.4 does.
- **Done in the Plan PR.** `shipping.md` step 1 first makes the commit `chore(<plan id>): mark plan <plan id> done` on the Plan Branch, holding what today's step 4.6 commits, with `done` statuses. `SKILL.md` step 4.5 becomes "Show the report" with the closing line of rule 6, and step 4.6 keeps only what is left to do after a merge, pointing to `pr-events.md`.
- **From main.** `new-branch.md` "Steps, For The Plan Branch" step 2 makes the branch from `origin/<default branch>` after `git fetch origin`, found with `git symbolic-ref refs/remotes/origin/HEAD`; without a remote, from the local default branch. Its step 1 and `SKILL.md` step 1.2's question become the one-line notice of rule 7.
- **The facts.** A new command, `tools/pr-watch`, does exactly what `plan/plan-38/task-2-demos/02-pr-watch.spec.md` says, in the style of `tools/show-plan` and `tools/plan-waits`. It only reads.
- **The rules, written once.** A new playbook, `skills/cross-execute/playbooks/pr-events.md`, with one section per event: "Noticing" (rules 8 to 11), "A Task PR Is Merged" (12), "The Plan PR Is Merged" (13), "Deleting A Branch" (14, and the tree of Task 38.2), "Starting A Waiting Plan" (15), "Building On A Waiting PR" (16 to 19), "Main Moves While The Plan PR Waits" (20, 21), "A Change Is Asked For" (22 to 27) and "A PR Closed Without Merging" (28 to 30). `SKILL.md`, `handle-task.md`, `handle-verification.md`, `merge.md` and `shipping.md` point to its sections and copy none of it.
- **The watcher.** `SKILL.md` gains, for the main agent: while the run has a PR that is open or waits, run `tools/pr-watch wait <id>` with `run_in_background`, and on its end resume the Execution Agent with the events (or, in a new chat, start one that continues the run), then start the watcher again unless it exited 3. Step 1 gains, first and before plan 31's `plan-waits reminders`, `tools/pr-watch check --all` and handling its events.
- **Continuing a run.** When the Execution Agent's brief says `continue`, it skips steps 2 and 3.1 and goes on with the existing queue file, Plan Branch and worktrees.
- **The log.** `plan/plan-<id>/pr-events.md` is added to the files only the Execution Agent writes (`SKILL.md` non-negotiable 5 and step 3.2 "One writer"), with the format of the `pr-watch` spec, and is committed with `verdicts/` and `prs/`.
- **The queue.** Step 3.2's statuses gain `in review`, with the start rule of Task 38.3's spec. "Verified before merged" stays: a Task Branch still reaches the Plan Branch only after its own verification passed with the latest Plan Branch taken in.
- **Merged with any button.** `handle-verification.md` "After The User Merges Task PRs" works in both modes and for merge, squash and rebase: `git pull --ff-only` in the Plan Branch's worktree, then the tree comparison it already has. `merge.md` "After A Merge" points to `pr-events.md` "Deleting A Branch" for branches with a PR, and keeps `git branch -d` for branches without one.
- **The template.** Plan 36's `templates/pr.md` gains the three first lines and the `## Changed since it was opened` part of Task 38.3's spec. Everything else in it stays.
- **Guides.** Each Task changes only the part of the guides that describes what it changes: 38.1 the settings and the end of a run, 38.2 noticing and branches, 38.3 waiting PRs and comments, 38.4 closed PRs. `docs/images/build.py` and the drawings it makes change where they show "approve" before merging or the old settings, and are made again with it.
- **This plan's own Checks** go in `test/plan_38/`, `test/plan-38-coverage.md` and `test/fixtures/plan-38/`, unless plan 33 has moved this project's Checks into Area folders first, in which case the Verification Handler files them there. Text Checks for the setting, the hook, the playbook, the tool and the guides, a fixture repo with a bare `origin` and a fake `gh` on `PATH` for `tools/pr-watch` and `guard-main.py`, then the four practice runs of `Final Verification`.
- **Must-have 8 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 9 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project, its GitHub repo's branches and the user's other projects are unchanged, and `cross-pr-sandbox` holds only made-up projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] How does a plan wait for another plan?: https://github.com/rosscarmen71/cross-stack/issues/46
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] Grill: Which old decision records and words still need to change?: https://github.com/rosscarmen71/cross-stack/issues/71
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [map] Plan: Plans that wait for each other: https://github.com/rosscarmen71/cross-stack/issues/80
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [process] The user said, in full: "do the folowing run tikets and assume that i say yes to every singele one of your recomendetions (run in parrallel)". ("folowing" is "following", "tikets" "tickets", "singele" "single", "recomendetions" "recommendations", "parrallel" "parallel".) Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "Merges" (the ticket's name).
- [auto-yes] How does merging the Plan PR mark the plan done, when no agent may write to main? → the Plan PR's last commit sets the plan and its Tasks to `done`, so main says `done` exactly when it is merged (an agent committing to main after the merge breaks ADR 0039; a follow-up PR asks the user twice).
- [auto-yes] How does the build notice a merge "within a minute or so" while the chat is open? → a read-only `tools/pr-watch wait` run in the background by the chat, checking GitHub every 60 seconds, plus `pr-watch check --all` at the next `/cross-execute` (a webhook needs a server; a scheduled cloud task can't see the user's folder). 🟡 guess, no research: relies on a background command re-waking the chat when it ends, as Claude Code does today.
- [auto-yes] Keep two settings or make one? → one `Mode` setting with `Hands-on` (default) and `Hands-off` (ADR 0039 already removes both old ones, and the Plan PR has only one possible value left).
- [auto-yes] What does switching to Hands-off mid-run do to Task PRs already waiting? → merges those with no open change request (that is what "hands-off" means from that moment). 🟡
- [auto-yes] Is "no agent merges into main" only a written rule? → also a hook, `guard-main.py`, on the three `/cross-execute` agents (a hard-to-undo mistake gets a guard, not only words).
- [auto-yes] When does "merge it" in the chat count for the Plan PR? → only for an open Plan PR whose last commit has not changed since it was said (from "a yes given in advance doesn't count" and "a PR changes after they approve it" in ticket 48).
- [auto-yes] Which merge method does the chat use for "merge it"? → a merge commit, which keeps every verified commit (the docs' rule today).
- [auto-yes] Which merge buttons must the build handle when the user merges? → all three, merge, squash and rebase (ADR 0015 says the user merges by rebase).
- [auto-yes] What happens to the question about uncommitted changes, now that a plan starts from main on GitHub? → it becomes a one-line notice, since those changes can no longer get into the build. 🟡
- [auto-yes] Where does a PR built on a waiting one go? → into the waiting Task's branch, so it shows only its own work (GitHub's way of stacking PRs), moved onto the Plan Branch once the one below is merged. 🟡 if the user merges the top one first, it lands in the lower PR, and the build says so.
- [auto-yes] A Task that needs two Tasks whose PRs both wait? → it waits until at most one of them still waits, so each PR has one PR below it. 🟡
- [auto-yes] What status does an entry get while its Task PR waits? → a new queue status, `in review`, so waiting for the user no longer stops what needs it.
- [auto-yes] In Hands-off, which waiting plan starts by itself? → only a `queued` plan the user asked to run in the same chat, since the mode is written nowhere (ADR 0004); any other is asked about. 🟡
- [auto-yes] What does the build delete after the Plan PR is merged? → every run branch except the Pictures Branch, the run's worktrees, and its untracked run files in the project folder (`execution-queue.md`, `file-scopes/`).
- [auto-yes] How does the build tell its own comments from the user's, when both post from the same account? → a hidden marker `<!-- cross-execute -->` on everything it writes.
- [auto-yes] Does an approving review with no comment ask for anything? → no.
- [auto-yes] What does dropping a Task do to the plan? → the Task's entry is `skipped` and its Sub-plan `discarded`; the plan still ships, its Plan PR's bad news says what it no longer does, and merging it marks the plan `done`. 🟡
- [auto-yes] Where is a Task rebuilt "differently"? → on a new branch `cross/plan-<id>-task-<n>-v<m>` from the Plan Branch, and the old branch is deleted once the new PR is merged. 🟡
- [auto-yes] What is a Plan PR kept "for later"? → the plan is `paused`, everything is kept, and plan 31's rules for a paused plan apply.
- [auto-yes] Branch name for the small PR that changes the Plan PR? → `cross/plan-<id>-change-<n>`.
- [auto-yes] Commits someone else pushed to a run branch? → kept, verified again, and listed in the description.
- [auto-yes] Before deleting a branch other PRs are built on? → move those PRs onto the Plan Branch first with `gh pr edit --base`, rather than counting on GitHub to do it. 🟡 guess, no research.
- [auto-yes] A question about a closed PR that is never answered? → asked again at the next `/cross-execute`, and nothing is deleted meanwhile.
- [auto-yes] Is a run that waits only for the user restarted later? → no, continued from its queue file and Plan Branch.
- [auto-yes] Demo menu? → three ideas built (a slide deck of a run with merges, a decision tree for a Task PR, a decision tree for the Plan PR, each with its spec), then "enough". A clickable fake GitHub page was not built: the slides already draw the PR and its comments.
- [auto-yes] Global demos approved as built.
- [auto-yes] Task breakdown? → four Tasks, built one after another because they share `SKILL.md`: 38.1 only you merge into main, 38.2 noticing and tidying up, 38.3 building on and changes, 38.4 closed PRs.
- [auto-yes] Each Task, its demos (a spec each, plus a decision tree for deleting branches and a spec for `tools/pr-watch` in 38.2), and the whole plan approved.
- [auto-yes] How is it proven? → four scripted practice runs in plan 36's `cross-pr-sandbox`, walking every path of the three trees, read by a fresh judge and by the user. 🟡 No two-judge scoring as plan 36 has, because these behaviors have one right answer per path.
- [auto-yes] Which plans go on `Depends-on Plans`? → only plans 31 and 36, whose output this plan uses. Plans that only edit the same files go in `[order]`.
- [auto-yes] Permissions? → practice runs only in the sandbox and a test home, branches on GitHub deleted only there, and old Checks freezing changed text may be updated.
- [auto-yes] New words? → `PR Watcher` and `In Review` (new), `Hands-off` (changed, to cover fix PRs and small PRs), waiting in `New Words And Decisions`. No new decision record: ADR 0039 and 0015 already say it.
- [order] Built once plans 26, 28, 31, 32, 34, 35 and 36 are in main: each changes files this plan changes. [Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88), [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) and [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94) wait for this plan.
- [later plans] Plan: Builds that solve problems uses `Mode` for `Major Change`, and decides whether `Undecided choices` keeps its own `hands-on` and `hands-off` values. Plan: PRs without a plan may reuse `tools/pr-watch` and `pr-events.md` for PRs that have no Plan Branch.
- [parallel] Plans 37 and 39 were written at the same time ([Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84) and [Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92)). The picture of your tests also changes what goes in a PR; any clash is settled when it is next read, as plan 31 says.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 38.1 | Only you bring a plan into main | run a sample plan to the end and see its Plan PR open with the plan already marked `done` inside it, no approval question in the chat, "merge it" merge it only while it is unchanged, and an agent's attempt to merge into main refused | `plan/plan-38/task-1.md` | `agents/cross-execute-chef/AGENT.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`agents/cross-runner-chef/AGENT.md`<br>`agents/hooks/guard-main.py`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`README.md`<br>`docs/execution-settings.md`<br>`docs/when-it-asks-you.md`<br>`docs/workflow.md`<br>`docs/images/build.py`<br>`docs/images/journey.svg`<br>`docs/images/plan-status.svg`<br>`docs/images/asks-when.svg`<br>`test/plan_31/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan-38-coverage.md`<br>`test/fixtures/plan-38/` |  | no |
| 38.2 | The build notices merges and tidies up | merge a Task PR and then the Plan PR on GitHub, say nothing, and within a minute see each merge reported, the run's branches gone except the Pictures Branch, and the plan that waited for it offered | `plan/plan-38/task-2.md` | `tools/pr-watch`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-execute/playbooks/handle-verification.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`README.md`<br>`docs/branches.md`<br>`docs/workflow.md`<br>`test/plan_31/`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan-38-coverage.md`<br>`test/fixtures/plan-38/` | 38.1 | no |
| 38.3 | Building on while a PR waits, and your changes | comment on a waiting Task PR and get the fix and a reply with before and after in the same PR, while the next Task is already built on top of it with "Merge 7.2 first"; and see the Plan PR catch up by itself when main moves | `plan/plan-38/task-3.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/opening-a-pr.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-execute/templates/pr.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`docs/when-it-asks-you.md`<br>`docs/task-life-cycle.md`<br>`docs/images/build.py`<br>`docs/images/task-pr.svg`<br>`test/plan_36/`<br>`test/plan_38/`<br>`test/plan-38-coverage.md`<br>`test/fixtures/plan-38/` | 38.2 | no |
| 38.4 | A PR closed without merging | close a Task PR or the Plan PR without merging and be asked what you want, with everything else still building and nothing deleted until you answer | `plan/plan-38/task-4.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`docs/when-it-asks-you.md`<br>`docs/workflow.md`<br>`test/plan_38/`<br>`test/plan-38-coverage.md`<br>`test/fixtures/plan-38/` | 38.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: Built on branch `worktree-plan-38` in `.claude/worktrees/plan-38`, stacked on `stack/base-36` (7c112aa: plans 34, 35 and 36 on top of main with 31 and 32), because those plans are not in main yet; the user chose to stack rather than wait for the `[order]` line. This worktree is the Plan Branch. The four Tasks depend on each other in a line, so each is built straight on it, one after another, instead of on its own Task Branch; no Task PRs are opened, and the run ships one PR. Plan 33 is not in this base, so this plan's Checks are filed in `test/plan_38/` and `test/plan-38-coverage.md`. The Execution Agent starts each Task's judge itself, so every `with` verification is still a fresh judge. As in plan 37's build, builders are general-purpose agents told never to open `test/`, because the installed hook lets `cross-execute-sub-chef` edit only under `.cross-worktrees/`.
- 2026-12-10: The Verification Layer for the plan's own items is `c014bfa`: 10 plan-level Checks in `test/plan_38/test_plan_level.py` (4 guards green, 6 new red). The practice runs, Done when 5, the slides walk-through and every Must-have whose Verify by needs a practice run are `uncovered`: they need a live signed-in Claude session in a test home and `cross-pr-sandbox`, so they are `needs-human`. The layer's judge used all 3 fix attempts and accepted it with fixes recommended (false alarms on some plain guide wordings, and loose spots), listed under "Open disputes" in `test/plan-38-coverage.md`; a Check that a verdict finds fooled or wrong is sent to a fresh Verification Handler then.
- 2026-12-10: Task 38.1 built (18df200..7e501d5, fixes 74ba650, b8622bf, 19499b6). V1: every Target Check of 38.1 passes and the plan-level guards pass. All 3 fix attempts were used: the builder's fix, then two stricter versions of two fooled Checks (TheEnd's no-approval-question and FromMain's folder-left-alone), each rejected by a fresh reviewer for false alarms and reverted (fb44a76, 8b6e547). Those two Checks stay as C1 wrote them, a known limit: the product text is right, but a later edit ordering a switch, reset or quoted approval question elsewhere would pass. Two failures need the user: `docs/images/task-life-cycle.svg` is outside every file scope and now out of step with `build.py` (plan 1's drawings guard fails; redrawing it is `python3 docs/images/build.py`), and `plan/plan-36.md` is still `in progress` though its build is merged at 7c112aa, so plan 36's run-scoped guard reports this plan's lines. C1's Handler stopped before its own judge; V1 reviewed its new and three altered plan 36 Checks.
- 2026-12-10: Choices made in 38.1: the hook also refuses `git push --all`/`--mirror`/`--branches`, a wildcard refspec matching main, `gh api` merges and ref writes to main, and the GraphQL merge mutations; an unresolvable folder is allowed. The Execution Agent sets the `done` statuses and the closing line before the ship entry (one writer). The done commit is shipping step 1.0 and a renumber commit goes before it. Plan 32's Discarded bullet is kept as a new step 4.7. Without a remote the report says the Plan Branch is ready locally. The Plan Branch is made with `--no-track`. The builder noted that, since a plan now starts from main on GitHub, the plan file must already be in main there; no playbook says so yet.
- 2026-12-10: C2 wrote Task 38.2's Checks at 5164122 (40 new, all red for the right reason; one plan 31 Check altered). All 3 of its fix attempts were used; two disputes stay open in the Coverage Map (plan 31's confirm-step Check pins step numbers; the reminders Check may reject two plausible catch-up wordings).
- 2026-12-10: Task 38.2 built (0bde462..424c5b0): `tools/pr-watch`, `pr-events.md` with its first five sections, the catch-up, the PR Watcher and `continue` in SKILL.md, AGENT.md, merge.md, handle-verification.md, README, docs/branches.md and docs/workflow.md. 25 new Builder Tests pass (177 in all). Not judged: see the next line. The builder noted, outside its scope: shipping.md step 1.0 does not copy `pr-events.md` into the done commit (left untracked in the project root, which pr-watch reads); new-branch.md does not log `base:<sha>` itself; handle-task.md 5.3 `Hands-off` does not ask the sub-agent to report the merge for the log.
- 2026-12-10: The user stopped all verification for cost and will verify later: no judge, Verification Handler, whole-layer run or new Check after this point. V2 (Task 38.2's judge) was stopped before its verdict. Tasks 38.3 and 38.4 were built by the Execution Agent itself, with no `checks` entry and no judge. The final verification did not run.
- 2026-12-10: Task 38.3 built (1d21e9a..a327faf) and Task 38.4 built (f907b93, 2e206f0). The words entry wrote `PR Watcher`, `In Review` and the changed `Hands-off` into GLOSSARY.md (92a8fb0). `docs/images/task-life-cycle.svg` was again restored after `build.py` redrew it, since it is outside every file scope.

## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: PR Watcher (new)

**PR Watcher**:
The check that runs in the background while the chat that started a run is open, and asks GitHub every minute what happened to the run's PRs, so the build notices merges, comments and closed PRs without being told.
_Avoid_: poller, babysitter, listener

### Glossary: In Review (new)

**In Review**:
The status of a `Queue Entry` whose `Task PR` waits for the user. `Tasks` that need it may be built on top of it meanwhile.
_Avoid_: waiting, blocked, needs-human

### Glossary: Hands-off (changed)

**Hands-off**:
The mode of a run in which `Task PRs`, and the small PRs that fix or change them, are merged without the user, who still approves the `Plan PR`. A `Major Change` goes ahead and is the first thing they read.
_Avoid_: autopilot, automatic mode
