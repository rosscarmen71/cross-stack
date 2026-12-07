
# Plan: Make the whole-layer run fast and visible

**id:** 10  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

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
<description>

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** <reason>
- **Why this result:** <reason>
- **Why this approach:** <reason>

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- 🟡 Fix B (a time limit per Check and cleanup of leftover headless Chromes) and fix D (changing `/cross-execute` so a Task's verification runs only part of the layer): the user picked only A and C.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- <description> or <rule>

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
<description>

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- <spec> or <rule> or <demo> etc.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- <difference> or <image> or <video> or <path> or <code_segment> etc.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Fix A: the whole-layer run prints progress per Check to a log a judge can watch while it runs, so a judge never waits blind. (from initial request)
- Fix C: the headless-Chrome Checks share one Chrome per group of Checks and wait for the page to be ready instead of sleeping a fixed time, so the whole-layer run takes much less than its current ~13 minutes, without weakening any Check. (from initial request)
- Cache files: running the Checks no longer leaves git-tracked changes; the 31 committed `test/**/__pycache__/*.pyc` files are removed from git (kept on disk) and `__pycache__/` is ignored. (from initial request)

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] The work is done outside plan 4's worktree (`.cross-worktrees/cross-plan-4`); plan 4 is paused until this plan lands.
- [why] Judges kept waiting a long time on whole-layer runs with no output, then took roundabout routes to finish.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| <plan-id>.<n> | <title> | `plan/plan-<id>/task-<n>.md` | <paths, folders or globs, separated by `<br>`> | <task ids, or empty> | <yes or no> |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
