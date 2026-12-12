# What ends up on disk

Everything the stack writes lives in the project you are changing, never in this repo. This page shows each file, who writes it and whether you need to read it.

## The folders

```
your-project/
├── plan/
│   ├── plan-7.md                         the plan  ★ you approve this
│   └── plan-7/
│       ├── demos/                        demos of the finished result  ★ you approve these
│       │   ├── 01-week-view.html
│       │   └── 01-week-view.spec.md      what the demo cannot show
│       ├── task-1.md                     the Sub-plan of Task 7.1  ★ you approve this
│       ├── task-1-demos/                 that Task's own demos  ★ you approve these
│       ├── task-2.md
│       ├── task-2-demos/
│       ├── execution-queue.md            what the run will do, and how far it is  ☆ worth watching
│       ├── handover.md                   the Execution Agent's note before a long wait on you, replaced each time, so a fresh one can wake from it
│       ├── verdicts/                     what each Judge found  ☆ read when stuck
│       │   ├── baseline.md               the plan's own Checks, and which passed before any work
│       │   ├── checks-<task id>.md       each Task's Checks, written just before it, and their first result
│       │   ├── old-problems-start-1.md   which of the Checks that failed before any work were already broken, and whether the plan needs them
│       │   ├── V1-1.md                   one file per verdict, <name>-<n>.md, written by the Judge before it answers and never replaced
│       │   └── V1-2.md                   the next round of the same check: the highest number is the last verdict
│       ├── old-problems.md               what was already broken before the run, and what happened to each  ☆ worth a look
│       ├── tickets/                      only without GitHub: one ticket per old problem the plan doesn't need, such as O2.md
│       ├── prs/                          the description of each pull request: one per Task, one for the plan  ☆ worth a look
│       ├── sessions.txt                  the chats the run used, one per line, for the meter
│       ├── cost.md                       what the run cost, per agent and per test run, written last  ☆ worth a look
│       ├── verification-layer-paths.txt  where the Checks are, for the hook
│       └── file-scopes/                  which files each running entry may edit, for the hook
├── test/  (or wherever the project keeps tests)
│   ├── coverage/                         the Layer File and one Coverage Map per Area: what each Check requires today, and its history
│   ├── ...the Checks...
│   └── evidence/                         the output of the latest run of each Check  ☆ read when stuck
├── builder-tests/  (or next to your code)  the Builder Tests the builders write for their own work, outside the Checks
└── .cross-worktrees/                     one private copy of the project per running Task
```

★ you read and approve it. ☆ useful to look at. Everything else is bookkeeping for the agents.

`.cross-worktrees/` and the evidence folder are hidden from git. The plan files, the verdicts and the Checks are committed on the Plan Branch and arrive in the pull request. The queue file, `handover.md` and `file-scopes/` are never committed. `sessions.txt` and `cost.md` are committed on the Plan Branch as the run's very last step, and the Plan PR and the final report end with the short `## Cost of this run` from `cost.md` ([`meter`](meter.md)).

Every pull request's description is saved in `plan/plan-7/prs/`, one file per Task and one for the plan, and the PR Review's answer to it in `verdicts/pr-<id>.md`. Screenshots in those pull requests live on the Pictures Branch, `cross/plan-7-pictures`, which holds nothing else, is never merged and is kept. The plan's new words and decision records wait in the plan until the Words Entry writes them into `GLOSSARY.md` and `docs/adr/` near the end of the run, so they reach the project only when you merge the last pull request, the Plan PR.

The Checks are **one set** that describes how the project works today, grouped by Area. A later plan reuses, changes or deletes a Check only as its What Changes From Before says, and every change adds a row to its Area's history, which is never edited. `check-coverage-maps` fails when a map and the real Checks drift apart. A project started before this, filed by plan with one `plan-<id>-coverage.md` per plan, keeps that layout until it is moved.

## Who writes what

| Written by | Files | Built from |
|---|---|---|
| `/cross-plan`, with you | The plan, the Sub-plans, the demos and their spec files | Your answers |
| A Verification Handler, at the start of a run for the plan's own Checks, and just before each Task for that Task's | The Checks, the Coverage Maps, the evidence | The plan, the Sub-plans and the demos. Never the code |
| A Judge, at every verification | Its verdict, as `verdicts/<name>-<n>.md`, before it answers | The Checks, the code and the earlier verdicts |
| The Execution Agent, during a run | The queue, the Handover note, any verdict a Judge left without a file, the two files for the hook, and the statuses and log inside the plan | The plan and what the other agents report |
| Execution Sub-agents, one per Task | Your product code and its Builder Tests, on a Task Branch | The Sub-plan and the Judges' verdicts. Never the Checks |

Checks are written Task by Task: each Task's Checks exist, and fail, before its product code is written. The builder writes small Builder Tests of its own as it works, and the Judge runs both kinds. The agent writing the code never opens the Checks, the Coverage Maps or the evidence.

## How one requirement travels

Take one thing you asked for during planning: *"an empty week shows the message 'Nothing planned this week'."*

![How one requirement travels from the interview to a Check, a Judge and the pull request](images/requirement.svg)

If a requirement has no Check, the Verification Handler says so with a reason, and the run reports it.

## Reading the plan file

| Section | What it holds | Written in |
|---|---|---|
| Goal | One sentence to one paragraph on what will be accomplished | Step 1 |
| Why | Why you want it, why this result, why this approach | Steps 1 and 3 |
| Out of scope | What the plan deliberately does not cover | Any step |
| Permissions | Hard rules about how the code may be edited, in your words | Step 5 |
| Final State | A description of the finished result | Step 1 |
| Final Verification | Every demo, rule and spec that must hold | Steps 1 and 3 |
| Skill Runs | How many skill runs and judge answers testing the plan needs, a table or `none` | Steps 1, 3 and 6 |
| Current Delta | The gap between the code today and the final state | Step 2 |
| What Changes From Before | Every way the project will work differently from today, surprises first | Step 2 |
| How | The directions you gave for building it | Step 3 |
| Context | One-line, tagged facts you gave that fit no other section but could affect decisions | Steps 0 to 3 |
| Road Map | One row per Task: what you can do after it, its Sub-plan, the files it may touch, what it waits for | Step 4 |
| Road map evolution | A dated log of what a run did and changed | During execution |

A Sub-plan has the same sections for one Task, except the Road Map. A Task's file scope is written only in the plan's Road Map.

`Skill Runs` shows what testing the plan costs, before you approve it. A Final Verification item that can only be checked by running a skill or agent ends with `(skill run: /<name>)`. Each such skill runs 3 requests (normal, hard, hold back) after the build, 3 more before it if the skill exists today, and 1 more per Non-negotiable its runs check. Two judges answer each run, so judge answers are twice the runs. A plan with no such item says `none`. The final approval question repeats the totals.

## Reading the Execution Queue

```md
| id | label        | covers                | files    | waits-for | run by    | status  |
|----|--------------|-----------------------|----------|-----------|-----------|---------|
| T1 | task         | Task 7.1              | Road Map |           | sub-agent | done    |
| V1 | verification | Checks of Task 7.1    |          | T1        | with T1   | done    |
| T2 | task         | Task 7.2              | Road Map |           | sub-agent | running |
| V2 | verification | Checks of Task 7.2    |          | T2        | with T2   | running |
| T3 | task         | Task 7.3              | Road Map | V1, V2    | sub-agent | pending |
| V3 | verification | Checks of Task 7.3    |          | T3        | with T3   | pending |
| V4 | verification | every Task in the run |          | V3        | judge     | pending |
| E1 |              | ship the run          |          | V4        | sub-agent | pending |
```

- `T` is a Task, `V` a verification, `P` work the plan asks for outside any Task, `E` anything else, such as shipping.
- `C` writes one Task's Checks on its branch, just before it. Each Task waits for its own `C` entry, left out above to keep the example short.
- An entry starts as soon as everything in its `waits-for` is `done`.
- `with T1` means the Task's own agent asks a Judge for that verification at the end of its work.

An entry moves through these statuses:

![The statuses of a queue entry](images/entry-status.svg)

## Reading a verdict

Every Judge replies in the same form, and saves its reply under `verdicts/` before it answers, one file per verdict (`V1-1.md`, `V1-2.md`, …), never replaced. The one with the highest number is the last verdict:

```md
- **Verified:** cross/plan-7-task-2 at 4f1c2ab, in .cross-worktrees/cross-plan-7-task-2
- **Baseline:** baseline.md
- **Checks:** one line each: name · Baseline or Target · pass, fail or excused (`excused` only for a run-scoped guard of a finished plan)
- **Builder Tests:** python3 -m pytest builder-tests -q · 14 passed, 0 failed · 3 new, all fail without the work
- **Failures:** one block each: the Check, the requirement, the Task that owns it, the kind of failure (such as `problem`, `cheat` or `fails at its job`), what was observed, and the cause in the code with file and line, then `old: no`, or `old: yes` with the command that shows the same failure on the commit the run started from, its kind (`old bug`, `bad Check` or `can't run`) and whether the plan needs that part
- **Old problems:** one line per cause: its kind, whether the plan needs it, the Checks and the cause, or none
- **Checks that contradict the plan:** none
- **Beyond the Checks:** one line each: what was tried, the command, what happened, and "new" when no earlier verdict tried it, or "skipped:" with the reason, such as `skipped: a Check failed`
- **Suspicions:** one plain-words line each, with its file, or none
- **Breaks:** one line each: the Non-negotiable, the break tried, and the Checks that failed on it, or `skipped: a Check failed` when a Check failed
- **Needs your eye:** one line each: the Check, its item, the path to its picture and the path to its demo
  and one line per skill with new results since your last yes, such as /tidy-notes · 3 new · 2 pass · 1 needs your eye · test/evidence/skill-runs/tidy-notes/results.html
- **Layer Snapshot:** at a Task's own verification and the final one: how all your tests stand after the PR, one row per part with its counts and what changed, and the problems that were already there. It goes into the PR under the Tests part
- **Result:** pass | pass with expected failures | pass with old problems | problem
```

`pass with old problems` means every failure left was already there before the run, in a part the plan doesn't need. The run lists each in `old-problems.md`, and the pull requests list it first under `## Bad news` as `Not checked`.

What each kind of failure leads to is drawn in [a Judge's verdict](judge-decision.md).

To see all your tests, not only a verdict's, say "show me my tests" in any chat, or run `tools/show-layer` in the project. It draws the latest Run Record (`test/evidence/run-record.json`, which every run of the layer leaves) as one page, and never runs a test. A finished build's last message links the same page.
