# Sub-plan: When an agent asks

**plan-id:** 25  ·  **task-id:** 25.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 25.1


## Goal
Write `playbooks/when-an-agent-asks.md`: an agent that plans or builds, or `/cross-critique`, follows it itself and gets one answer back.

## Why
- **Why the user wants this:** deep modules are "the architecture to keep a codebase in for good", and the user wants "a big emphasis on systems and architecture", not bolted on. "If an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill." It keeps nothing: "I don't know that I even wanna save any output from cross design that's not really what it's supposed to do."
- **Why this result:** it replaces the idea of a guard: nothing watches the agent, it asks. The user is asked only if they would get something different from what they approved.
- **Why this approach:** the asking agent follows the playbook itself, as plan 21 has other skills open a door by reading its `SKILL.md`. When it cannot start more agents, it designs twice on its own.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Everything outside `skills/cross-design/playbooks/when-an-agent-asks.md`.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
An agent with an open design choice gets one answer, one line why, and the code-level sketch, plus a flag when the user would get something different from what they approved. `/cross-critique` gets whether it is really a problem and one better way.

### Final Verification
- `plan/plan-25/task-3-demos/01-agent-asks.slides.html` (+ `.spec.md`). The steps, and what `/cross-critique` gets. Made with the slides playbook.
- Tabs 4 and 5 of `plan/plan-25/demos/01-sessions.html`, and the agent and `/cross-critique` paths of `plan/plan-25/demos/03-every-request.html`, match what happens.
- NN1 and NN6 hold.
- Live run 3 (an agent asks where the rule for old sketch files should live) passes both judges.



## Current Delta
- `skills/cross-design/SKILL.md` (Task 25.1) links to `playbooks/when-an-agent-asks.md`, which doesn't exist yet.



## How 
- It returns one answer, one line why, and the code-level sketch, and nothing is saved.
- A flag when the answer would give the user something different from what they approved.
- Several designers through `architect` when it can start agents, unless the question is really small; otherwise it designs twice on its own.

### How out of scope
- Steps in `/cross-plan`, `/cross-execute`, `/cross-critique` or `/cross-mode` that ask `/cross-design`: their own plans add them.
- Any change to `skills/architect/` or `skills/third-party/matt_pocock/improve-codebase-architecture/` (NN7).



## Context
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [order] Built once plans 22, 23 and 24 are in main.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
