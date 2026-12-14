# Workflow: using the stack, step by step

This page follows a planned change, from idea to merged pull request, with `/cross-plan` and `/cross-execute`. For almost any other job, type `/cross-mode`, and for an idea with too much undecided for one chat, start with `/cross-map`: [picking a skill](picking-a-skill.md) says which to type.

It shows what you do at each point. The running example is the one from the main README: *"add a week view to the calendar"*, planned as plan `7` with three Tasks.

- [The whole journey](#the-whole-journey)
- [Before you start](#before-you-start)
- [Part 1: `/cross-plan`](#part-1-cross-plan)
- [Part 2: `/cross-execute`](#part-2-cross-execute)
- [Part 3: approve and merge](#part-3-approve-and-merge)
- [Coming back to a plan](#coming-back-to-a-plan)

Related pages: [what ends up on disk](plan-files.md), [when it stops and asks you](when-it-asks-you.md), [picking a skill](picking-a-skill.md).

## The whole journey

You are involved at the start (planning) and at the end (approving). In between, the run works in the background and only comes to you when it is stuck.

![What you do and what the stack does, from typing /cross-plan to merging the pull request](images/journey.svg)

## Before you start

1. Install the skills, the agents and the hook once, as the [main README](../README.md#install) describes.
2. **Start Claude Code in the root folder of the project you want to change.** Plans are stored in that project's `plan/` folder, and the run creates its branches there.
3. Get the work the plan builds on into main on GitHub. `/cross-execute` builds from the latest main there, in its own copy of the folder, and leaves your folder as it is: uncommitted changes stay in it and are not part of the build.
4. For the pull request at the end, the project needs a GitHub remote and the `gh` command signed in. Without them the run still finishes, and reports that the branch is ready locally.

## Part 1: `/cross-plan`

`/cross-plan` only plans. It never changes your code. You type it yourself: Claude cannot start it for you.

It decides **what** you want first. Nothing about **how** is decided until you have approved a demo of the result.

From step 0, `/cross-plan` opens the plan in the **Plan View**, one page in your browser with the plan, its demos, its sketches and its Sub-plans in a sidebar. It updates as they are written, and new entries are marked ●. It is the same page that [`show-plan`](show-plan.md) opens.

![The seven steps of /cross-plan and the loops back to earlier steps](images/plan-steps.svg)

| Step | What happens | What you do |
|---|---|---|
| 0. Setup | A new plan file is created | Give the plan a title |
| 1. What | An interview, then one or more demos of the finished result | Answer, then say what is wrong with the demos until nothing is |
| 2. Delta | Claude reads the code and writes down the gap between today and the demos | Nothing |
| 3. How | An interview about how it should be built, then about what must hold no matter what. If a big design choice is open, you're offered a `/cross-design` session first. | Answer. Each non-negotiable gets a way to verify it |
| 4. Tasks | The work is split into Tasks, each ending with something you can use or see, with the Tasks it waits for, a Sub-plan and its own demos | Approve the breakdown, then each Task's demos |
| 5. Permissions | Questions about risky work only, such as deleting data | Answer. Often there are none |
| 6. Finalize | Loose ends are swept up, then everything is shown to you once more | Approve each Task, then the whole plan |

### What your approvals mean

| When | What you see | What your yes means |
|---|---|---|
| Step 1 | Each demo of the finished result | "This is the result I want." Every later Check is written from these demos. |
| Step 4 | The list of Tasks: what you can do after each, and what it waits for | "This is how the work may be split." |
| Step 4 | Each Task's own demos | "This is what this one Task must show." |
| Step 6 | Each Task's Sub-plan | "This Task may be built as written." |
| Step 6 | The whole plan | "Execute this." The status becomes `approved`. |

### The kinds of demo

A demo is something you can look at, with a spec file beside it for everything it cannot show.

| Demo | Used when |
|---|---|
| Interactive prototype | The change is something you click through or type into. A single HTML page with fake data. |
| Slides | The change is best shown as a few before-and-after pictures. |
| Video | The behavior only makes sense in motion. |
| Spec alone | Nothing visual is practical, such as a rule inside the code. A table of exact inputs and expected outputs. |

### What the plan must not contain

How work is shipped (branches, commits, pull requests) and how a run behaves when it is stuck are **Run Settings**. You choose them when you execute, not when you plan, so the same plan can be run cautiously one day and freely the next. If you bring one up during planning, Claude tells you so and leaves it out.

### The life of a plan

![The statuses of a plan, from writing in progress to done](images/plan-status.svg)

Each Sub-plan carries the same statuses for its own Task.

## Part 2: `/cross-execute`

Type `/cross-execute plan 7` to run the whole plan, or name Tasks to run only those (see [coming back to a plan](#coming-back-to-a-plan)).

Before anything runs you are asked three things: how many Tasks may run at once, whether to change any other [setting](execution-settings.md), and whether the plan and Tasks named are the right ones. Then the run goes to the background.

![Inside a run: Tasks 7.1 and 7.2 are built side by side, each judged and merged, then Task 7.3, the final Judge and one pull request](images/run.svg)

Each `build ▶ Judge` is a loop: when the Judge reports a problem, the Task is fixed from the verdict and judged again, with no limit on fixes: a fix that did not help is undone and a fresh builder takes over, and the Task asks you only at a dead end. The loop is drawn in [task life cycle](task-life-cycle.md) and [a Judge's verdict](judge-decision.md).

Three rules explain most of what you will see:

- **The agent that writes the code never sees the Checks.** It only receives a Judge's verdict: what failed and where in the code the cause is. A hook blocks it from opening the Checks.
- **A Task merges only after a Judge has passed it** with everything merged so far taken in. So the Plan Branch only ever holds verified work.
- **A stuck Task does not stop the others.** Everything that does not wait for it keeps running, and you get one message listing every open question once nothing else can move. See [when it stops and asks you](when-it-asks-you.md).

**In a project whose Checks are still filed by plan,** the first build opens one extra pull request before any Task: the Move PR, which moves those Checks into one set and holds nothing else. The plan is built on top of it while it waits, and every pull request of the plan starts with "Merge the move first". Only you merge it. When two plans start at once on one computer, one run makes the Move PR and the other writes one line, "move-checks owned by plan 6 (since …), waiting for it to be proven", and builds on it. The same goes for making an old-problem ticket and fixing one old bug: one run does it, and you are never asked who owns it. If only a half-built plan's own branch holds such Checks, they move in that branch's first commit instead, with no extra pull request, and the Plan PR shows the move first.

## Part 3: approve and merge

When the run ends you get one report. It always opens with the goal of the plan, then lists:

- the Tasks completed, and any Task added to the run because another depended on it;
- every entry that is not done, with the reason;
- the choices the run made where the plan left something open;
- the verdict of the final verification and where its evidence is stored;
- the demos to compare the result against;
- the link to the pull request.

It asks you nothing, and ends with "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."

Then:

1. Open the demos you approved during planning.
2. Open the pull request, or run the project on the Plan Branch, and compare.
3. Merge the pull request when you are happy with it, on GitHub or by saying "merge it" in the chat while it is open.
   - **Merging it is your approval.** The plan and its finished Tasks are already marked `done` inside it, so main says `done` the moment you merge. Nothing merges it for you, in any mode.
   - **You never say you merged.** While the chat is open, the build checks GitHub every minute and notices the merge by itself. If the chat was closed, the next `/cross-execute` in the project notices it first, before anything else. The same goes for each Task PR you merge.
   - **Not happy:** leave it unmerged and say what is wrong. Change the plan with `/cross-plan`, or run `/cross-execute` again. The plan stays `in progress` until you merge.

Merge pull requests with any button: a merge commit, a squash or a rebase. The build takes in the result either way, and checks it again when it differs from what a Judge passed.

### After you merge the Plan PR

Within about a minute while the chat is open, or at your next `/cross-execute`, without a word from you:

- the plan is `done` in main;
- the run's branches are deleted on GitHub and on your computer, except the Pictures Branch, and so are its folders in `.cross-worktrees/` and its leftover files in `plan/plan-7/` (`execution-queue.md` and `file-scopes/`). See [branches](branches.md);
- the chat says "Plan 7 is in main. Your folder is on `main`, 3 commits behind main on GitHub. Nothing in it was changed." Pull when you are ready;
- a plan that was waiting for this one is offered to you, or, in Hands-off, started by itself if you asked to run it in this chat.

## Coming back to a plan

| Situation | What to type | What happens |
|---|---|---|
| Run the whole plan | `/cross-execute plan 7` | Every Task that is not done is queued. |
| Run only some Tasks | `/cross-execute plan 7, tasks 7.1 and 7.2` | Those Tasks run, plus any unfinished Task they depend on. You are told which were added. |
| The run was stopped | `/cross-execute plan 7` again | A Task counts as done only if its status is `done` and its Checks pass, so finished work is skipped and the rest is queued. |
| You merged a pull request while the chat was closed | `/cross-execute` | Before anything else, it notices the merge, takes it in and tidies up, as if the chat had been open. |
| You have not merged the Plan PR because the result is not right | Fix the plan with `/cross-plan`, or run `/cross-execute` again | The plan stays `in progress` until you merge its pull request. |
| The code changed a lot since planning | `/cross-execute plan 7` | The run notes the drift in the plan. If a Task can no longer be built as written, it stops and asks you. It never redesigns the plan itself. |
| The plan needs a plan that isn't in main yet | `/cross-execute plan 7` | Nothing is built. You are told which plan it needs and why, and offered to build that one first or not now. There is no start anyway: if the plan's `Depends-on Plans` list is wrong, it is corrected with you. A plan that waits is `queued`, and you are reminded of it the first time you use `/cross-execute` once its wait is over. |
| The plan shares a file with another plan | `/cross-execute plan 7` | If the other plan is being built (`in progress`, or its pull request is open), plan 7 can't start and is `queued` until that plan is done. If the other plan is `paused`, plan 7 starts and the paused plan gives up its turn: it resumes only once plan 7 is done, after taking in the latest main. |
| You closed a pull request without merging it | Answer the question in the chat | For a Task: drop it, or build it differently. For the Plan PR: change something, keep it for later, or drop the plan. Everything else keeps building, and nothing is deleted until you answer. If you close the chat first, you are asked again at the next `/cross-execute`. |
| A plan it needs was dropped | `/cross-execute plan 7`, or `/cross-plan` | Before anything else you are asked whether to change plan 7 to work without it, move the missing part into plan 7, or drop plan 7 too. Plan 7 is not built until you answer. |
