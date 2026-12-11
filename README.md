# Cross Skills

A set of [Claude Code](https://claude.com/claude-code) skills and agents for planning a change with a person and then building it with agents that cannot grade their own work.

An agent that writes the code, writes the tests and decides whether the tests pass tends to fit the tests to the code. The cross skills split those jobs apart: you approve a demo of the result before anything is built, the tests are written from that demo before the code exists, and the agent that writes the code never sees them.

The repo also holds the supporting skills this relies on: interview ("grilling") skills, a set of working principles, and skills adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) and from Matt Pocock.

### Table Of Contents:
* [Overview](#overview)
* [Setup](#install)
* [How A Run Works?](#how-a-run-works)
* [Example Walk-Through](#a-walk-through)
* [Repo Layout](#repo-layout)
* [Tools](#tools)
* [Repo Status](#status)

>[**Where to read more?**](#where-to-read-more)

## Overview

![From your request to one pull request: /cross-plan writes the plan, then one run of /cross-execute creates the Plan Branch, writes the Checks, queues and runs the Tasks, and a Judge verifies each](docs/images/overview.svg)

| Stage | You | It produces |
|---|---|---|
| [`/cross-map`](skills/cross-map/SKILL.md), only when too much is undecided for one chat | Type it with a rough idea, then settle one ticket per chat | A **Map** of decision tickets in your issue tracker, usually ending in approved plans, and one PR for each map with its decisions and new words, which only you merge |
| [`/cross-plan`](skills/cross-plan/SKILL.md) | Answer questions, approve demos, the Task breakdown and the plan | `plan/plan-<id>.md`, plus one **Sub-plan** and its demos for each **Task** (a separately testable unit of work) |
| [`/cross-verification`](skills/cross-verification/SKILL.md) | Nothing; `/cross-execute` runs it, or type it in a project for its first or better tests | The **Verification Layer**: one set of Checks grouped by Area, with a **Coverage Map** per Area listing what each Check requires today and its history |
| [`/cross-execute`](skills/cross-execute/SKILL.md) | Choose the settings, answer if an agent gets stuck, approve the result | A **Plan Branch** holding all the work, one pull request per Task, and one last pull request, the **Plan PR**, a tour of the whole plan |
| [`/cross-research`](skills/cross-research/SKILL.md) | Answer a few questions; read the findings | The key points in chat, with a link, and the whole report as a drawn **Report Page** that opens by itself; another skill gets the text only. Saved to `research/` on request or with "save that" later, which git skips on this computer |
| [`/cross-prototype`](skills/cross-prototype/SKILL.md), when something is easier to try than to describe | Say go to its proposal, try the versions, pick one or none | Your pick and a note of the decision, on a side branch that is never merged |

## A walk-through

The request: *"add a week view to the calendar."*

1. **`/cross-plan`** interviews you about what a week view must do, builds an interactive HTML prototype, and revises it until you approve.
   From its first step it opens the **Plan View**, one page in your browser with the plan, its demos and its Sub-plans, which updates as they are written.
2. It reads the code to find the gap between now and the demo, interviews you about how you want it built, and records anything you forbid or allow under `Permissions`.
3. It splits the work into Tasks, for example `7.1` week grid, `7.2` view switcher, `7.3` empty-week message, each with its own demo, the exact files it may touch, and which Tasks it must wait for. You approve each one, then the whole plan.
4. **`/cross-execute plan 7`** shows you the run's settings and asks how many Tasks may run at once. From here it works in the background.
5. `/cross-execute` writes the Checks Task by Task, and its builders write Builder Tests of their own. A Verification Handler turns the plan's own requirements and demos into Checks, and, just before each Task, writes that Task's Checks on its branch. All the new ones fail, as they should.
6. Tasks `7.1` and `7.2` touch different files, so they run side by side, each in its own copy of the project. `7.3` waits for both.
7. Each Task's agent builds its work in small steps. It writes small Builder Tests of its own as it goes, asks a Judge for a verdict along the way, and fixes what the Judge reports, without ever seeing a Check. The Judge runs both kinds, and sends back a Builder Test that fails, proves nothing or was weakened.
8. Before a Task merges, it takes in everything merged so far and a Judge runs every Check again. Only a passing Task reaches the Plan Branch.
9. A final Judge verifies the whole plan, the run opens the Plan PR, and you compare the result with the demos and approve.
   That last pull request, the **Plan PR**, is a tour: a picture and a link for each Task's own pull request, which every Task that works opens in every mode, and the plan's new words and decision records, written in by the **Words Entry** just before the final check. A **PR Review**, a fresh Judge, reads every pull request before you do, and the screenshots live on a **Pictures Branch** that is never merged.

## How a run works

### Who does what

![The agents of a run: the Execution Agent starts a Verification Handler, one Execution Sub-agent per Task and the final Judge; each Sub-agent starts its own Judge](docs/images/agents.svg)

| Agent | Defined in | Writes code | Runs Checks | Changes Checks |
|---|---|---|---|---|
| **Execution Agent** | [`cross-execute-chef`](agents/cross-execute-chef/AGENT.md) | never | never | never |
| **Execution Sub-agent** | [`cross-execute-sub-chef`](agents/cross-execute-sub-chef/AGENT.md) | yes, in its own files only | never, and never reads them | never |
| A helper a Sub-agent starts: part of its Task, a lookup, or an `arena` or `interrogate` agent | [`cross-runner-chef`](agents/cross-runner-chef/AGENT.md) | only in its own worktree or scratch folder, on the Task's files | never, and never reads them | never |
| **Judge** | [`cross-judge-chef`](agents/cross-judge-chef/AGENT.md) | never | yes | never |
| **Verification Handler** | [`cross-verification-chef`](agents/cross-verification-chef/AGENT.md) | never | yes | yes, never by weakening one |
| **Research Agent** | [`cross-research-chef`](agents/cross-research-chef/AGENT.md) | never | never | never |

These limits are enforced by a hook, [`guard-verification-layer.py`](agents/hooks/guard-verification-layer.py), and not only by instructions. It refuses a sub-agent's attempts to open the Verification Layer, to run Checks, or to edit a file outside its Task's file list. It lets the sub-agent write and run its own Builder Tests.

A second hook, [`guard-main.py`](agents/hooks/guard-main.py), stops the Execution Agent, its sub-agents and their `arena` and `interrogate` agents from merging into main: it refuses `gh pr merge` and any push to main, so only you bring a plan into main.

### The Execution Queue

The Execution Agent first writes down everything the run will do and what each entry waits for. Entries with nothing left to wait for run at the same time.

| id | label | covers | waits for | run by |
|----|-------|--------|-----------|--------|
| T1 | task | Task 7.1 | | sub-agent |
| V1 | verification | Checks of Task 7.1 | T1 | with T1 |
| T2 | task | Task 7.2 | | sub-agent |
| V2 | verification | Checks of Task 7.2 | T2 | with T2 |
| T3 | task | Task 7.3 | V1, V2 | sub-agent |
| V3 | verification | Checks of Task 7.3 | T3 | with T3 |
| V4 | verification | every Task in the run | V3 | judge |
| E1 | | ship the run | V4 | sub-agent |

Each Task also waits for a `checks` entry (`C1`, `C2`, ...) just before it, in which a Verification Handler writes that Task's Checks on the Task's branch. They are left out above to keep it short.

## Repo Layout

```
.
├── README.md
├── GLOSSARY.md                     the vocabulary every cross skill uses
├── agents/
│   ├── cross-execute-chef/         Execution Agent, and the default Run Settings
│   ├── cross-execute-sub-chef/     Execution Sub-agent
│   ├── cross-runner-chef/          helpers a Sub-agent starts: parts, lookups, arena, interrogate
│   ├── cross-judge-chef/           Judge
│   ├── cross-verification-chef/    Verification Handler
│   ├── cross-research-chef/        Research Agent
│   └── hooks/
│       ├── guard-verification-layer.py   keeps each agent inside its role
│       └── guard-cross-map.py      keeps a /cross-map chat from writing product code
├── docs/                           the guides and diagrams, starting at workflow.md
│   └── adr/                        six decision records: why it works this way
├── tools/
│   ├── show-layer                  terminal command: all your tests on one page
│   ├── pr-watch                    what happened to a run's pull requests on GitHub, for /cross-execute
│   ├── show-plan                   terminal command: a plan, its Sub-plans and all demos on one page
│   └── show-prototype              terminal command: list saved prototypes and open one
└── skills/
    ├── cross-map/                  find the way through an effort with too much undecided
    │   ├── templates/  trackers/   what a map and a ticket hold, on GitHub or as local files
    │   └── playbooks/              one per kind of ticket
    ├── cross-plan/                 plan a request
    │   ├── templates/              plan, Sub-plan and demo-playbook templates
    │   └── playbooks-demos/        how to build each kind of demo
    ├── cross-verification/         build the Verification Layer
    │   └── playbooks/              from scratch, from existing tests, or moving old tests
    ├── cross-execute/              run a plan
    │   └── playbooks/              one file per kind of work (see below)
    ├── job-pr/                     the shared rules for a PR without a plan
    ├── cross-research/             answer a Research Request with sourced findings
    │   └── playbooks/              one per Research Scope and per Output Type
    ├── cross-prototype/            try small running versions before deciding
    │   ├── templates/  tools/      the page that flips between versions, the note, and saving and deleting
    │   └── playbooks/              one per kind of question
    ├── grill-*/  domain-modeling/  interview skills, and glossary and ADR upkeep
    ├── principle-*/                working principles the other skills cite
    ├── how/  why/  architect/  arena/  swarm/  ...   adapted from pstack 0.15.36
    └── third-party/                third-party licences, and the pstack source list and conversion table
```

The playbooks of `/cross-execute`:

| Playbook | Used for |
|---|---|
| `handle-task.md`, `handle-plan.md`, `handle-verification.md` | One per kind of queue entry: a Task, plan-level work, a verification |
| `task-decompose.md` | Breaking a Task into Actionable Items and placing the Judge runs |
| `feature.md`, `bug-fix.md`, `refactoring.md`, `prototype.md` | How one Actionable Item is carried out |
| `new-branch.md`, `merge.md`, `opening-a-pr.md`, `shipping.md` | Everything git |

## Install

From the root of this repo. Everything is linked, not copied, so edits here take effect at once.

**Skills.** This replaces any skill of the same name already in `~/.claude/skills/`. The first loop removes each link in `~/.claude/skills/` that points into this repo at a skill that no longer exists; it never touches a working link, a link that points elsewhere, or a real folder.

```sh
mkdir -p ~/.claude/skills
for l in ~/.claude/skills/*; do
  [ -L "$l" ] && [ ! -e "$l" ] && case "$(readlink "$l")" in "$PWD"/*) rm "$l" ;; esac
done
for s in skills/*/ skills/third-party/*/*/; do
  [ -f "$s/SKILL.md" ] && ln -sfn "$PWD/${s%/}" ~/.claude/skills/"$(basename "$s")"
done
```

**Agents and the hooks**, which `/cross-execute` and `/cross-map` need:

```sh
mkdir -p ~/.claude/agents ~/.claude/hooks
for a in cross-research-chef; do
  ln -sf "$PWD/agents/$a/AGENT.md" ~/.claude/agents/$a.md
done
for a in cross-execute-chef cross-execute-sub-chef cross-runner-chef cross-judge-chef cross-verification-chef cross-mode-chef; do
  ln -sf "$PWD/agents/$a/AGENT.md" ~/.claude/agents/$a.md
done
ln -sf "$PWD/agents/comment-sicko/AGENT.md" ~/.claude/agents/comment-sicko.md
ln -sf "$PWD/agents/hooks/guard-verification-layer.py" ~/.claude/hooks/cross-guard-verification-layer.py
ln -sf "$PWD/agents/hooks/guard-cross-map.py" ~/.claude/hooks/cross-guard-map.py
ln -sf "$PWD/agents/hooks/guard-main.py" ~/.claude/hooks/cross-guard-main.py
```

The hooks only work in Claude Code, and only in a project folder you have trusted. In other tools the written rules are the only guard. Link `cross-guard-map.py` before you use `/cross-map`: without it, Claude Code refuses every edit and command in that chat.

**The door rules**, which tell Claude when a big cross skill may open:

```sh
mkdir -p ~/.claude/rules
ln -sf "$PWD/rules/cross-doors.md" ~/.claude/rules/cross-doors.md
```

A big cross skill, such as `/cross-plan` or `/cross-map`, opens only when you type it, name it in words, or say yes to Claude's offer, or as a step of another big skill you already opened. Claude offers one only when its one job clearly fits your request, in a single question that ends with "(yes/no)". For an everyday job it just does the job.

**Testing skills.** A build tests a skill by running it in a test home of its own, which needs a login token.
Run `claude setup-token` once, and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell that starts a build.
Without it, every Check that runs a skill fails and says so, and is never skipped.

Then, in the project you want to change: `/cross-plan`, and once the plan is approved, `/cross-execute`.

## Tools

Commands you run in your own terminal, without Claude Code.

### `show-plan`: see a whole plan on one page

Opens a plan, its demos, its Sub-plans and their demos on one browser page, with a sidebar to click through them. The page updates by itself. `/cross-plan` opens this same page for you.

**When to use it:** to look over a plan before you approve or execute it, to come back to an older plan, or to compare finished work with the demos you approved.

**How to use it:** set it up once, from the root of this repo, then open a new terminal:

```sh
echo "alias show-plan='$PWD/tools/show-plan'" >> ~/.zshrc
```

In any project with a `plan/` folder:

```sh
show-plan        # list the plans, with their numbers and statuses
show-plan 12     # open plan 12
```

**[See the guide and demo: `docs/show-plan.md`](docs/show-plan.md)**

### `show-prototype`: look at a saved prototype again

Lists the prototypes that `/cross-prototype` saved in a project, and opens one in your browser with its note. Your project does not change.

**When to use it:** to try a pick again, or to read why you picked it or why you rejected every version.

**How to use it:** set it up once, from the root of this repo, then open a new terminal:

```sh
echo "alias show-prototype='$PWD/tools/show-prototype'" >> ~/.zshrc
```

In any project with saved prototypes:

```sh
show-prototype                   # list them
show-prototype todo-list-look    # open one
```

**[See the guide: `docs/show-prototype.md`](docs/show-prototype.md)**

### `show-layer`: see all your tests on one page

Draws a project's tests as one page: what needs you on top, then a map of the parts, then a table of what is tested in each part, down to a card for one thing. Each thing shows ✓ Works, ✗ Broken, ? Don't know (with the reason) or ◉ Needs your eye. It reads the last run's results and never runs a test. Saying "show me my tests" in any chat opens the same page.

**When to use it:** to see what is tested and what is not, part by part, or to check where things stand after a build. A finished build's last message links it too.

**How to use it:** set it up once, from the root of this repo, then open a new terminal:

```sh
echo "alias show-layer='$PWD/tools/show-layer'" >> ~/.zshrc
```

In a project whose tests are in one set:

```sh
show-layer            # build the page from the last run and open it
show-layer --plan 12  # show only what plan 12 asked for
```

## Status

This is a work in progress.

- `/cross-execute` has not yet been run end to end on a real plan. The hook has been tested with sample calls only.
- Claude Code does not apply a sub-agent's hook to the agents that sub-agent starts (tested on 2.1.197), so a Sub-agent's helpers, lookups and `arena` and `interrogate` agents are started as `cross-runner-chef`, which carries the hook itself. Agents starting agents three levels deep, the frontmatter hooks and the hook's `agent_type` input were confirmed by the same test.
- `/cross-map` has not yet been used on a real effort. Its research tickets are switched off until `/cross-research` is ready (the note at the top of [`research.md`](skills/cross-map/playbooks/research.md)). Its hook does not reach agents started from the chat (tested on 2.1.197), so those are held by instructions only.
- [`merge.md`](skills/cross-execute/playbooks/merge.md) is a first adaptation of pstack's merge-conflict rules and has not been reviewed.
- The skills adapted from pstack follow pstack 0.15.36. [`ADAPTED.md`](skills/third-party/pstack/ADAPTED.md) lists each one, who can start it, and how it differs from pstack.
- The third-party skills, from pstack and Matt Pocock, each have one added line that reads `principle-work-like-a-professional` at their start. Nothing else in them changes.
- `/cross-mode` also does long jobs: working alone until done, pausing and picking up, looking after a PR, improving one number, finding a cause, matching a picture, testing and writing skills, running a big project, working through a list of jobs, and cleaning up old working copies. Every job that changes your project still ends in PRs that only you merge.

## Where to read more

- [`GLOSSARY.md`](GLOSSARY.md) defines every term used here, and which words to avoid.
- The [`docs/`](docs/README.md) folder goes into more detail. **Start with [`workflow.md`](docs/workflow.md)**: it is the guide to using the stack day to day, and the other pages are reference for when you need one part explained.

```
docs/
├── README.md               index of everything below
├── workflow.md          ★  START HERE: how to use the stack, step by step
├── picking-a-skill.md      which skill to type in which situation
├── when-it-asks-you.md     every moment a run stops for you, and where your answer leads
├── plan-files.md           every file the stack writes in your project, and who reads it
├── show-plan.md            see a whole plan and its demos on one page, from your terminal
├── show-prototype.md       list saved prototypes and open one, from your terminal
├── architecture.md         the skills, the agents and who may touch what
├── task-life-cycle.md      what happens to one Task, from Sub-plan to merge
├── judge-decision.md       what each Judge verdict leads to, and when a run stops for you
├── branches.md             the Plan Branch, the Task Branches and how they merge
├── execution-settings.md   the settings you choose when a run starts, and their defaults
├── skill-catalogue.md      every skill in the repo, what it does and where it came from
└── adr/                    why it works this way (listed below)
```

| If you want to know | Read |
|---|---|
| **How do I use this on my own project?** | [**`workflow.md`**](docs/workflow.md) |
| Which skill do I type? | [`picking-a-skill.md`](docs/picking-a-skill.md) |
| When will it stop and ask me something? | [`when-it-asks-you.md`](docs/when-it-asks-you.md) |
| What are all these files in `plan/`? | [`plan-files.md`](docs/plan-files.md) |
| How do I look through a plan and its demos? | [`show-plan.md`](docs/show-plan.md) |
| How do I look at a saved prototype again? | [`show-prototype.md`](docs/show-prototype.md) |
| How do the pieces fit together? | [`architecture.md`](docs/architecture.md) |
| What does an agent do with one Task? | [`task-life-cycle.md`](docs/task-life-cycle.md) |
| What happens when a Check fails? | [`judge-decision.md`](docs/judge-decision.md) |
| Which branches does a run create? | [`branches.md`](docs/branches.md) |
| What can I change about a run? | [`execution-settings.md`](docs/execution-settings.md) |
| Which skill does what? | [`skill-catalogue.md`](docs/skill-catalogue.md) |
| Why was it built this way? | [`docs/adr/`](docs/adr/), listed below |

- The decision records explain why:

| ADR | Decision |
|---|---|
| [0001](docs/adr/0001-red-first-verification-layer.md) | The Verification Layer is written before execution, and every new Check must fail first. |
| [0002](docs/adr/0002-plan-permissions-cover-editing-not-shipping.md) | A plan's `Permissions` cover how code is edited, not how it ships. |
| [0003](docs/adr/0003-a-fresh-judge-runs-every-verification.md) | A fresh Judge runs every verification. |
| [0004](docs/adr/0004-run-settings-belong-to-the-execution-agent.md) | Run Settings belong to the Execution Agent, never to the plan. |
| [0005](docs/adr/0005-only-a-verification-handler-changes-the-verification-layer.md) | Only a Verification Handler changes the Verification Layer. |
| [0006](docs/adr/0006-problem-handling-belongs-to-the-execution-agent.md) | How a run handles problems belongs to the Execution Agent, never to the plan. |
| [0007](docs/adr/0007-decision-tree-playbook-ships-a-tested-template.md) | The Decision Tree playbook ships a tested template instead of being hand-built each time. |
| [0008](docs/adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md) | Research runs in a background Research Agent with a fixed brief. |
| [0024](docs/adr/0024-maps-live-in-the-issue-tracker.md) | Maps live in the issue tracker, while plans are local files. |
