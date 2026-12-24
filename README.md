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

![From your request to one Plan PR: /cross-plan writes the plan, then one run of /cross-execute creates the Plan Branch, writes each Task's Checks just before it, builds the Tasks, and a Judge verifies each; only you merge the Plan PR](docs/images/overview.svg)

There are three ways in, as the first three rows below; every other door does one job. [`docs/picking-a-skill.md`](docs/picking-a-skill.md) says which one to type.

| Door | You | It produces |
|---|---|---|
| [`/cross-mode`](skills/cross-mode/SKILL.md) | Ask for almost any job or question, big or small | An answer, or the job done and proven as PRs that only you merge |
| [`/cross-plan`](skills/cross-plan/SKILL.md), then [`/cross-execute`](skills/cross-execute/SKILL.md) | Answer questions, approve demos, the Task breakdown and the plan; then choose the settings, answer if an agent gets stuck, merge the Plan PR | `plan/plan-<id>.md`, plus one **Sub-plan** and its demos for each **Task** (a separately testable unit of work); then a **Plan Branch** holding all the work, one pull request per Task, and one last pull request, the **Plan PR**, a tour of the whole plan, which only you merge |
| [`/cross-map`](skills/cross-map/SKILL.md) | Type it with a rough idea, then settle one ticket per chat | A **Map** of decision tickets in your issue tracker, usually ending in approved plans, and one PR for each map with its decisions and new words, which only you merge |
| [`/cross-verification`](skills/cross-verification/SKILL.md) | Nothing; `/cross-execute` runs it, or type it in a project for its first or better tests | The **Verification Layer**: one set of Checks grouped by Area, with a **Coverage Map** per Area listing what each Check requires today and its history |
| [`/cross-research`](skills/cross-research/SKILL.md) | Answer a few questions; read the findings | The key points in chat, with a link, and the whole report as a drawn **Report Page** that opens by itself; another skill gets the text only. Saved to `research/` on request or with "save that" later, which git skips on this computer |
| [`/find-best-practice`](skills/find-best-practice/SKILL.md) | Answer a few questions; read the findings | A report of how a thing is usually done, with the camps and a pick, given like `/cross-research`'s |
| [`/research-options`](skills/research-options/SKILL.md) | Answer a few questions; read the findings | The strongest ways to do one thing and one pick, given like `/cross-research`'s |
| [`/cross-prototype`](skills/cross-prototype/SKILL.md), when something is easier to try than to describe | Say go to its proposal, try the versions, pick one or none | Your pick, packed, and a note of the decision, in the project's `prototype/` folder on this computer only |
| [`/cross-design`](skills/cross-design/SKILL.md) | Talk through a system or architecture question | A design you agree on, as a picture plus a story; no code changes |
| [`/cross-critique`](skills/cross-critique/SKILL.md) | Point it at some code or a skill | One parent ticket, and one ticket for each proven problem; no code changes |
| [`/cross-survey`](skills/cross-survey/SKILL.md), never offered: type it, or add a `Survey:` ticket to a map | Name a topic or a stuck decision, then edit the survey and send it yourself | A survey for people's views, with checked facts, open in the survey editor |
| [`/cross-rev-dev`](skills/cross-rev-dev/SKILL.md), a draft | Bring a working prototype, answer its grilling rounds, approve each file | A `final-product-def/` folder with the Delta, Bare Bones and Fog, then a minimal working version on its own branch |
| [`grilling`](skills/third-party/matt_pocock/grilling/SKILL.md), [`/grill-what`](skills/grill-what/SKILL.md), [`/grill-how`](skills/grill-how/SKILL.md), [`/grill-non-negotiables`](skills/grill-non-negotiables/SKILL.md) | Answer questions until an idea is pinned down | A list of decisions, directions or must-haves |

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
9. A final Judge verifies the whole plan, the run opens the Plan PR, and you compare the result with the demos and merge it when you are happy with it. Merging is your yes.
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
| **Mode Helper**: one piece of a `/cross-mode` job | [`cross-mode-chef`](agents/cross-mode-chef/AGENT.md) | yes, only in the Job Branch's worktree | yes, the project's own tests | may add tests, never changes or deletes one |

These limits are enforced by a hook, [`guard-verification-layer.py`](agents/hooks/guard-verification-layer.py), and not only by instructions. It refuses a sub-agent's attempts to open the Verification Layer, to run Checks, or to edit a file outside its Task's file list. It lets the sub-agent write and run its own Builder Tests.

A second hook, [`guard-main.py`](agents/hooks/guard-main.py), stops the Execution Agent, its sub-agents, their `arena` and `interrogate` agents and the Mode Helpers from merging into main: it refuses `gh pr merge` and any push to main, so only you bring a plan into main.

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
│   ├── cross-mode-chef/            Mode Helper: one piece of a /cross-mode job
│   ├── comment-sicko/              removes comments that don't earn their place, for no-comments
│   └── hooks/
│       ├── guard-verification-layer.py   keeps each agent inside its role
│       ├── guard-main.py           stops agents from merging or pushing into main
│       └── guard-cross-map.py      keeps a /cross-map chat from writing product code
├── builder-tests/                  this repo's Builder Tests, written by builders for their own work
├── docs/                           the guides and diagrams, starting at workflow.md
│   └── adr/                        the decision records: why it works this way (listed below)
├── plan/                           this repo's own plans, their demos and run records
├── rules/
│   └── cross-doors.md              when a door opens, and which skills are doors, parts or reference only
├── test/                           this repo's Checks, one folder per Area, with a Coverage Map each
├── tools/
│   ├── show-layer                  terminal command: all your tests on one page
│   ├── show-plan                   terminal command: a plan, its Sub-plans and all demos on one page
│   ├── show-prototype              terminal command: list saved prototypes and open one
│   ├── new-survey                  terminal command: make a new blank survey and open it, ready to edit
│   ├── edit-survey                 terminal command: open a saved survey, ready to edit
│   ├── read-survey                 terminal command: open a saved survey to read, as the email reads
│   ├── pr-watch                    what happened to a run's pull requests on GitHub, for /cross-execute
│   ├── plan-waits                  which plans a plan waits for, and which share its files
│   └── run-questions               the questions a run has written for you and not yet shown
└── skills/
    ├── cross-mode/                 do almost any job in your in-depth way
    │   └── playbooks/              one per kind of job, from a bug fix to cleaning up old worktrees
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
    ├── find-best-practice/  research-options/   the two narrower kinds of research
    ├── cross-prototype/            try small running versions before deciding
    │   ├── templates/  tools/      the page that flips between versions, the note, and saving and deleting
    │   └── playbooks/              one per kind of question
    ├── cross-design/               decide a system or architecture question
    ├── cross-critique/             find every problem in code or a skill, one ticket each
    │   └── playbooks/              code, skills, and the tickets
    ├── cross-survey/               write a survey you send to people; never offered
    │   ├── templates/              the survey editor
    │   └── playbooks/              generate, change, add a question, combine, save
    ├── show-tests/                 open the picture of your tests, the Layer View
    ├── grill-*/  domain-modeling/  interview skills, and glossary and ADR upkeep
    ├── principle-*/                working principles the other skills cite
    ├── how/  why/  architect/  arena/  swarm/  ...   adapted from pstack 0.15.36
    └── third-party/                Matt Pocock's skills, third-party licences, and the pstack source list and conversion table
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

**Understand-Anything (required).** [Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) (MIT) is a dependency of this stack. It builds a graph of a project that `how`, `blast-radius`, `/cross-design` and `/cross-critique` read first when it exists. Install it once on your computer as a Claude Code plugin by typing these in Claude Code:

```
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything
```

Then type `/understand` in a project to build its graph. It starts many agents, so the first run can cost a lot. The cross skills never build or refresh a graph themselves, and their agents ignore its auto-update messages; the `Understand-Anything` section of [`cross-doors.md`](rules/cross-doors.md) has the rules. Leave `--auto-update` off in a project where `/cross-execute` runs, so its many commits don't each ask for a graph update.

**Testing skills.** A build tests a skill by running it in a test home of its own, which needs a login token.
Run `claude setup-token` once, and export `CLAUDE_CODE_OAUTH_TOKEN` in the shell that starts a build.
Without it, every Check that runs a skill fails and says so, and is never skipped.

Then, in the project you want to change, type `/cross-mode` for almost any job, or `/cross-plan` and, once the plan is approved, `/cross-execute`.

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

### `new-survey`: start a new blank survey

Makes a new blank survey, `survey/<yyyy-mm-dd>-<name>.html`, and opens it in your browser, ready to edit. Everything you type is saved into that file at once. There is no Save button. It needs only Python 3 and a browser.

**When to use it:** to write a survey yourself, without Claude.

**How to use it:** set it up once, from the root of this repo, then open a new terminal. In zsh:

```sh
echo "alias new-survey='$PWD/tools/new-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead:

```sh
echo "alias new-survey='$PWD/tools/new-survey'" >> ~/.bashrc
```

In Windows PowerShell:

```powershell
Add-Content $PROFILE "function new-survey { python '$PWD\tools\new-survey' @args }"
```

Then, in any folder:

```sh
new-survey login    # make survey/2026-12-11-login.html and open it
new-survey          # ask for a name first
```

In a git project, the survey goes in `survey/` in the project's top folder, even from a subfolder. Anywhere else, it goes in `survey/` in the current folder.

**[See the guide: `docs/new-survey.md`](docs/new-survey.md)**

### `edit-survey`: go on with a saved survey

Opens a survey you already have in your browser, ready to edit. Everything you type is saved into its file at once, and the tab keeps in step when the file changes outside it, such as when Claude changes it. It needs only Python 3 and a browser.

**When to use it:** to go back to a survey, by yourself or after Claude changed it.

**How to use it:** set it up once, from the root of this repo, then open a new terminal. In zsh:

```sh
echo "alias edit-survey='$PWD/tools/edit-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead:

```sh
echo "alias edit-survey='$PWD/tools/edit-survey'" >> ~/.bashrc
```

In Windows PowerShell:

```powershell
Add-Content $PROFILE "function edit-survey { python '$PWD\tools\edit-survey' @args }"
```

Then, in any folder of your project:

```sh
edit-survey login    # open the survey whose file name has "login" in it
edit-survey          # list every survey, newest first, and pick one
```

It looks in the same `survey/` folder as `new-survey`. A survey made with an older editor is moved to the current one the first time, with its content unchanged, and a file outside `survey/` can be copied in.

**[See the guide: `docs/edit-survey.md`](docs/edit-survey.md)**

### `read-survey`: read a survey as the email reads

Opens a saved survey in your browser in read mode: no editing controls, just the email as the people it goes to will read it, with "Copy email text" and "Download all pictures" to send it. The view keeps in step with the file. It never changes a file, and it needs only Python 3 and a browser.

**When to use it:** to see a survey as it will be sent, or to keep a live preview beside an `edit-survey` tab.

**How to use it:** set it up once, from the root of this repo, then open a new terminal. In zsh:

```sh
echo "alias read-survey='$PWD/tools/read-survey'" >> ~/.zshrc
```

In bash, write to `~/.bashrc` instead:

```sh
echo "alias read-survey='$PWD/tools/read-survey'" >> ~/.bashrc
```

In Windows PowerShell:

```powershell
Add-Content $PROFILE "function read-survey { python '$PWD\tools\read-survey' @args }"
```

Then, in any folder of your project:

```sh
read-survey login                     # open the survey whose file name has "login" in it
read-survey                           # list every survey, newest first, and pick one
read-survey ~/Downloads/pricing.html  # open a survey file from anywhere, as it is
```

It finds surveys the way `edit-survey` does, in the same `survey/` folder.

**[See the guide: `docs/read-survey.md`](docs/read-survey.md)**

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

- Claude Code does not apply a sub-agent's hook to the agents that sub-agent starts (tested on 2.1.197), so a Sub-agent's helpers, lookups and `arena` and `interrogate` agents are started as `cross-runner-chef`, which carries the hook itself. Agents starting agents three levels deep, the frontmatter hooks and the hook's `agent_type` input were confirmed by the same test.
- `/cross-map`'s prototype and research tickets ask the user yes or no before they start. Its hook does not reach agents started from the chat (tested on 2.1.197), so those are held by instructions only.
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
├── new-survey.md           make a new blank survey and open it, from your terminal
├── edit-survey.md          open a saved survey to go on editing it, from your terminal
├── read-survey.md          open a saved survey to read, as the email reads, from your terminal
├── architecture.md         the skills, the agents and who may touch what
├── task-life-cycle.md      what happens to one Task, from Sub-plan to merge
├── judge-decision.md       what each Judge verdict leads to, and when a run stops for you
├── branches.md             the Plan Branch, the Task Branches and how they merge
├── execution-settings.md   the settings you choose when a run starts, and their defaults
├── skill-catalogue.md      every skill in the repo, its kind, what it does and where it came from
├── principles.md           the principles /cross-plan applies, each with a diagram and examples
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
| How do I start a new survey by myself? | [`new-survey.md`](docs/new-survey.md) |
| How do I go on editing a survey I have? | [`edit-survey.md`](docs/edit-survey.md) |
| How do I read a survey as the email it sends? | [`read-survey.md`](docs/read-survey.md) |
| How do the pieces fit together? | [`architecture.md`](docs/architecture.md) |
| What does an agent do with one Task? | [`task-life-cycle.md`](docs/task-life-cycle.md) |
| What happens when a Check fails? | [`judge-decision.md`](docs/judge-decision.md) |
| Which branches does a run create? | [`branches.md`](docs/branches.md) |
| What can I change about a run? | [`execution-settings.md`](docs/execution-settings.md) |
| Which skill does what? | [`skill-catalogue.md`](docs/skill-catalogue.md) |
| What does a principle ask of an agent? | [`principles.md`](docs/principles.md) |
| Why was it built this way? | [`docs/adr/`](docs/adr/), listed below |

- The decision records explain why:

| ADR | Decision |
|---|---|
| [0001](docs/adr/0001-red-first-verification-layer.md) | The Verification Layer is written red-first, before execution. |
| [0002](docs/adr/0002-plan-permissions-cover-editing-not-shipping.md) | A plan's Permissions cover how code is edited, not how it ships. |
| [0003](docs/adr/0003-a-fresh-judge-runs-every-verification.md) | A fresh judge runs every verification during execution. |
| [0004](docs/adr/0004-run-settings-belong-to-the-execution-agent.md) | Run Settings belong to the Execution Agent, never to the plan. |
| [0005](docs/adr/0005-only-a-verification-handler-changes-the-verification-layer.md) | Only a Verification Handler changes the Verification Layer. |
| [0006](docs/adr/0006-problem-handling-belongs-to-the-execution-agent.md) | How a run handles problems belongs to the Execution Agent, never to the plan. |
| [0007](docs/adr/0007-decision-tree-playbook-ships-a-tested-template.md) | The Decision Tree playbook ships a tested template. |
| [0008](docs/adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md) | Research runs in a background Research Agent with a fixed brief. |
| [0009](docs/adr/0009-research-rules-live-in-the-scope-playbooks-and-a-link-checker-verifies-citations.md) | Shared research rules live in the scope playbooks, and a fresh Link Checker verifies every citation. |
| [0010](docs/adr/0010-building-to-learn-lives-in-cross-prototype-not-research.md) | Building to learn lives in /cross-prototype, not in research. |
| [0011](docs/adr/0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md) | /best-options reads /arena and /interrogate, and proves attacks with evidence. |
| [0012](docs/adr/0012-plan-dependencies-are-enforced-when-cross-execute-runs.md) | Plan dependencies are enforced when /cross-execute runs. |
| [0013](docs/adr/0013-the-run-record-is-the-seam-between-a-layer-and-its-view.md) | The Run Record is the seam between a Verification Layer and its view. |
| [0014](docs/adr/0014-cross-verification-keeps-a-seam-map-and-decides-in-two-tiers.md) | /cross-verification keeps a Seam Map and weighs its decisions in two tiers. |
| [0015](docs/adr/0015-a-merge-is-read-from-github-and-run-branches-are-deleted-only-when-their-tip-matches.md) | A merge is read from GitHub, and run branches are deleted only when their tip matches. |
| [0016](docs/adr/0016-a-camp-challenger-on-a-different-model-looks-for-missed-schools-of-thought.md) | A Camp Challenger on a different model looks for missed Schools of Thought. |
| [0017](docs/adr/0017-a-school-of-thought-is-not-a-conflict.md) | A School of Thought is not a conflict, so research names no winner. |
| [0018](docs/adr/0018-typed-helpers-carry-inherited-rules.md) | Typed helpers carry the rules they inherit. |
| [0019](docs/adr/0019-slot-budgets-replace-parallel-entries.md) | Slot budgets replace `Parallel entries`. |
| [0020](docs/adr/0020-output-templates-are-separate-files-the-brief-lists.md) | Output Templates are separate files that the brief lists. |
| [0021](docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md) | pstack skills are edited in place, not translated at run time. |
| [0022](docs/adr/0022-in-cross-critique-the-fixer-writes-the-failing-test-and-a-judge-guards-it.md) | In /cross-critique the fixer writes the failing test, and a judge guards it. |
| [0023](docs/adr/0023-coverage-maps-are-kept-per-area-and-hold-each-checks-history.md) | Coverage Maps are kept per area and hold each Check's history. |
| [0024](docs/adr/0024-maps-live-in-the-issue-tracker.md) | Maps live in the issue tracker, while plans are local files. |
| [0025](docs/adr/0025-cross-mode-replaces-poteto-mode.md) | /cross-mode replaces poteto-mode instead of sitting beside it. |
| [0026](docs/adr/0026-deep-modules-lead-while-shaping-less-is-more-once-settled.md) | Deep modules lead while the shape is being worked out, less is more once it is settled. |
| [0027](docs/adr/0027-one-set-of-checks-describes-today-and-a-plan-lists-what-it-changes.md) | One set of Checks describes the project today, and a plan lists what it changes in it. |
| [0028](docs/adr/0028-the-maker-never-has-the-last-word.md) | The maker never has the last word. |
| [0029](docs/adr/0029-helpers-are-used-on-purpose-with-no-limits-of-our-own.md) | Helpers are used on purpose, with no limits of our own. |
| [0030](docs/adr/0030-one-check-like-a-person-and-the-details-from-outside-a-piece.md) | One Check works like a person, and the detailed cases test a piece from outside. |
| [0031](docs/adr/0031-varying-results-are-judged-on-qualities-by-two-judges.md) | Results that vary are judged on their qualities, by two Judges on different models. |
| [0032](docs/adr/0032-a-plan-waits-for-what-it-needs-and-plans-sharing-a-file-run-one-at-a-time.md) | A plan waits for what it needs, and plans that share a file run one at a time. |
| [0033](docs/adr/0033-fixes-have-no-limit-and-a-run-asks-only-at-a-dead-end.md) | Fixes have no limit, and a run asks only at a dead end. |
| [0034](docs/adr/0034-cross-critique-finds-problems-and-never-fixes-them.md) | /cross-critique finds problems and never fixes them. |
| [0035](docs/adr/0035-one-narrow-task-is-one-pr.md) | One narrow Task is one PR. |
| [0036](docs/adr/0036-checks-are-written-task-by-task-and-the-builder-adds-its-own-tests.md) | Checks are written Task by Task, and the builder adds its own tests. |
| [0037](docs/adr/0037-best-and-standard-practice-are-one-kind-of-research.md) | Best and standard practice are one kind of research, and it says which to follow. |
| [0038](docs/adr/0038-working-like-a-professional-is-a-principle-every-skill-follows.md) | Working like a professional is a principle every skill follows. |
| [0039](docs/adr/0039-only-the-user-brings-a-plan-into-the-project.md) | Only the user brings a plan into the project. |
| [0040](docs/adr/0040-what-is-specified-or-works-today-is-fixed-during-a-build.md) | What is specified, or works today, is fixed during a build. |
| [0041](docs/adr/0041-an-old-problem-holds-up-a-plan-only-if-the-plan-needs-that-part.md) | An old problem holds up a plan only if the plan needs that part. |
| [0042](docs/adr/0042-only-cross-skills-make-prs.md) | Only cross skills make PRs. |
| [0043](docs/adr/0043-doors-are-locked-and-opened-by-reading-their-instructions.md) | Doors are locked, and opened by reading their instructions. |
| [0044](docs/adr/0044-a-builders-helpers-are-cross-runner-chef-agents-in-their-own-worktrees.md) | A builder's helpers are `cross-runner-chef` agents in their own worktrees. |
| [0045](docs/adr/0045-a-pr-shows-how-all-the-tests-stand-by-part.md) | A PR shows how all the tests stand, by part, and leaves the Task's own tests to the Tests part. |
| [0046](docs/adr/0046-smallest-change-inside-a-module-deep-at-the-seams.md) | Smallest change inside a module, deep at the seams. |