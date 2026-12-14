# When it stops and asks you

Planning is a conversation, so `/cross-plan` asks you things all the time. `/cross-execute` is the opposite: it asks a few things before it starts, then works in the background and comes back only when a decision is yours alone. This page lists every such moment and what your answer leads to.

![What you are asked before, during and after a run](images/asks-when.svg)

## Before the run starts

| You are asked | Notes |
|---|---|
| How many entries may run at once? | Always asked. The default is 2. |
| Change any other Run Setting? | Asked once. The settings are listed in [execution settings](execution-settings.md). |
| Is this the right plan, with these Tasks? | If you picked only some Tasks, you are also told which unfinished Tasks will run because yours depend on them. That part is a notice, not a question. |

You are not asked about uncommitted changes in your folder. The build starts from the latest main on GitHub, so one line tells you they stay in your folder and are not part of it.

## During the run

The run stops for you only in the situations below. Entries that do not wait for the stuck one keep running, and you see each question as soon as it comes up, numbered `Q1`, `Q2`, and so on, while the rest keeps building.

| Situation | Stops |
|---|---|
| The work needs a file another running Task is changing, and that Task waits for this one too | always |
| A clash with something that already worked, with no way to keep both | always |
| The work would break a line of the plan's `Permissions` or `Out of scope` | always |
| A Check contradicts the plan | always |
| A part is at a dead end, or there is proof it can't be done | always |
| A merge conflict has no clear resolution, or touches a file outside the Task's file scope | always |
| The Road Map contradicts itself, such as two Tasks waiting for each other | always |
| A Task can no longer be built as written, because the code it names was removed or rewritten | always |
| A change to a Check would weaken it | always |
| A `Major Change` the plan did not settle | only in `Hands-on` |
| Anything that can't be undone | always |
| A Task passed and you merge its pull request yourself | when `Mode` is set to `Hands-on` |
| An old bug's fix pull request waits for you: something was already broken before the plan, the plan needs it, and the run fixed it in a pull request of its own | only in `Hands-on` |
| You closed an old bug's fix pull request that the plan needs: what do you want instead? | always |
| Only you can get a test the plan needs running, such as by signing in again | always; the rest keeps building |
| A test the plan needs can't be repaired, such as one of something the project no longer has | always |
| Old tests that a finished plan's approved change made wrong | never: one question per run lists them all, and nothing waits for it |
| You closed a pull request without merging it: drop the Task or build it differently, or, for the Plan PR, change something, keep it for later, or drop the plan | always; nothing is deleted until you answer |

### You are told, not asked

Some things you hear about right away, numbered with the questions, need no answer, and nothing waits for them:

| You are told | Notes |
|---|---|
| An old bug's fix pull request is open | With its link |
| A ticket was made for an old bug the plan doesn't need | With its link, or the ticket file when the project has no GitHub. When a ticket for the same cause is already open, no second one is made, and you get its link |
| Only you could get a test the plan doesn't need running | What you could do, such as signing in again. The plan does not wait, and the Plan PR lists the test first as not checked |

A test that was only unreliable itself is repaired by a separate agent and confirmed by another. You are never asked or told about it: the Plan PR lists it under `## Checked together`.

One case is reported but not asked: an agent that cannot run at all is retried once with a fresh agent. If that fails too, its entry is marked `failed`, everything that waits for it is `skipped`, and the final report says so.

### One question about tests a finished plan made wrong

A test can fail only because a plan you already approved and finished changed what it checks, such as a test of README text that a plan later rewrote. A judge has to prove that: the test passes just before that plan's change and fails on it. A test that fails for any other reason, such as a leftover file, is an old bug and gets its ticket as before.

You are asked once per run, in one question that lists every such test with the plan and the change behind it. The plan does not wait. Each test is listed as not checked until you answer. For each test you say one of:

| Your answer | What happens |
|---|---|
| Re-anchor it | A separate agent changes it to check today's approved state, and another agent confirms it is at least as strict. A broken README link turns the README test red |
| Remove it | It is deleted, and the test's history says you asked for it, with the plan and the change |
| Keep it red | Nothing changes. Your answer is recorded |

With no answer, nothing is changed or removed, and the next run asks again. A test you have answered about is never asked about again.

### When you tell it a judge missed something

A cheaper judge sometimes passes something that was broken. If you see one, say so in the chat, naming which judge and what it missed, such as "the Task verification missed the board step". You are not asked anything back. The run records the miss, which puts that judge's job back on Opus for every run on this computer until a new proof that includes the miss passes, opens one ticket, and adds the missed state to the judges' tests in the Plan PR. A miss the run finds itself, when a later check fails something an earlier cheaper judge passed, is handled the same way.

### What you are shown

```md
### Q1 · T2 · Task 7.2 · dead end
- **Actionable Item:** the item that is stuck
- **Failed requirement:** the final verification item
- **What the judge observed:** from the last verdict
- **What was tried:** the list of every fix, test and replanning, one line each
- **Why it is stuck:** why the part cannot go on
- **What the sub-agent thinks is wrong:** its diagnosis
- **What it needs from the user:** the decision or information
- **Recommendation:** the pick a top professional would make, or none
```

### What your answer leads to

You answer in your own words. No fixed options are offered. Your answer is treated as one of these:

![What each kind of answer leads to](images/answers.svg)

### When a Task's pull request waits for you

Every Task that works opens its own pull request, in both modes. With `Mode` set to `Hands-off` it is merged right away and stays on GitHub for you to look back at. With `Hands-on` it waits for you: the message says "review the PR at" with a link. On GitHub you can:

![What happens when you merge, comment on, or ask the run to merge a Task's pull request](images/task-pr.svg)

Merge with any button: a merge commit, a squash or a rebase. The build notices within about a minute and takes it in.

The build keeps going while a pull request waits for you. A Task that needs the waiting one is built on top of it, and its pull request starts with "Merge 7.2 first", so you merge them in order.

Comment on a pull request, or submit a review, and the build acts on it by itself: you never tell it in the chat. The fix goes into the same pull request, with a reply below each comment showing before and after. While it changes, the pull requests on top become drafts that say "Waiting: 7.2 is being changed". If a comment is unclear, or its change would break something, the build replies with a question and changes nothing until you answer. An approval with no comment asks for nothing.

### When you close the Move PR, or merge it

In a project whose tests were filed by plan, the first build opens a Move PR that moves them into one set while the plan is built on top of it. If other plans are built at the same time on the same computer, they wait for that one Move PR and build on it, and you are not asked which of them owns it. Merge it with any button. Comment on it, such as asking a removed test back, and the build changes it and shows you before and after, while the plan's pull requests wait as drafts.

If you close it without merging, nothing is deleted and you are asked: "You closed the Move PR. Change the move, keep the old way for this project, or pause plan 5?" If you do not answer, you are asked again at the next `/cross-execute`. After you merge it, you may be asked once whether to update files in your folder that git ignores and that name the old test paths.

### What the pull requests show you

- **One per Task, in every mode.** Each has the same plain-words parts, with a before and after picture, and the test code folded shut. A Task that turns out to be two things gets two, and a stuck Task gets none: you get a message with a picture of where it is stuck.
- **The PR Review.** Before you see any pull request, a fresh Judge reads it and sends it back if you could not tell what changed within a minute, if it holds something the plan did not ask for, if it claims something works without proof, if it has no before and after, or if it uses a word you would have to look up.
- **The Pictures Branch.** The screenshots in the pull requests live on a branch of their own, `cross/plan-<id>-pictures`, which is never merged and is kept, so old pull requests keep their pictures.
- **The Plan PR, a tour.** The last pull request walks through every Task, with its picture and a link to its own pull request, and lists the plan's new words and decisions.
- **The Words Entry.** New words and decision records wait in the plan until you merge it. Just before the final check, one step of the run writes them into the glossary and the decision records, so they arrive in the Plan PR. Each record gets a number no other plan is using; if another plan is merged first with the same number, yours moves to the next free one and the Plan PR says so.

## After the run

You receive the final report. It asks you nothing, and ends with "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."

After the final check passes for a plan with several Tasks, the run may start a test team, one fresh tester for each thing you approved and one for older behavior; the Plan PR says how many ran and why, or why none did. In `Hands-off` the run also keeps a log of its decisions, and a reviewer on another model flags what deserves a look, in the Plan PR's `## Bad news` as `Worth your eye`.

The report also says how many suspicions the run left, things the checker suspected but could not prove, and that each is a `Not proven` line in the pull requests' `## Bad news`, on its Task's pull request and on the Plan PR.

- **Happy with it:** merge the Plan PR on GitHub, or say "merge it" in the chat while it is open. Merging it is your approval: the plan and its finished Tasks are already marked `done` inside it. If the Plan PR changed after you said "merge it", nothing is merged and you are asked again.
- **Not happy:** leave it unmerged and say what is wrong. The plan stays `in progress` until you merge it.

Nothing merges the Plan PR for you, in any mode, and a guard stops any agent of the run that tries.

When the run makes the same kind of mistake twice, it also opens a guard pull request, separate from the plan, with something automatic that catches that mistake. It waits for you, the plan never waits for it, and you may close it.

## Hands-off and hands-on

`Mode` decides how often you are asked. You choose it before the run starts.
You can switch `Mode` at any time by saying so in the chat, such as "go hands-off". Switching to `Hands-off` also merges the Task pull requests waiting for you that have no change request open.

| Setting | Default | With `hands-off` | With `hands-on` |
|---|---|---|---|
| Mode | `Hands-on` | A Task that passes its verification opens its pull request, which is merged into the Plan Branch for you once its PR Review says ok | Each Task's pull request waits for you |

What a run looks like from your seat at each extreme:

| Everything `hands-off` | The defaults | Everything `hands-on` |
|---|---|---|
| Start the run | Start the run | Start the run |
| Answer only if it is truly stuck | Answer only if it is truly stuck | Decide every Major Change |
| Look back at one merged pull request per Task, if you like | Review and merge one pull request per Task | Review and merge one pull request per Task |
| Read the report, merge the Plan PR | Read the report, merge the Plan PR | Read the report, merge the Plan PR |

No setting lets a run break a line of `Permissions`. A file outside a Task's file list is added when a repair needs it and the plan does not forbid it, and the pull request names it.
