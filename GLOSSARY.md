# Cross Skills

Custom planning and grilling skills. These terms are the language the skills (starting with `/cross-plan`) use for plans and their parts.
They also cover research: `/cross-research` uses the research terms below for its requests and findings.

## Language

**Task**:
One unit of work listed in a plan's Road Map. It is separately testable, has its own demo, file scope and task scope, and is identified as `<plan-id>.<n>`.
_Avoid_: sub-task, sub task

**Sub-plan**:
The file that fully describes one Task, stored at `plan/plan-<id>/task-<n>.md` and created from `templates/sub-plan.md`.
_Avoid_: task file, task plan

**Demo**:
A file that shows the intended final behavior of a plan or `Task`, paired with a `.spec.md` for anything it cannot show. When no visual format is practical, the `.spec.md` alone is the `Demo`.
_Avoid_: mockup, demo object

**Final State**:
The description of what is true once a plan or `Task` is finished.
_Avoid_: end state, target state

**Final Verification**:
The list, under a plan's or `Sub-plan`'s `Final State`, of every `Demo`, rule and spec that must hold for it to count as finished.
_Avoid_: acceptance criteria, verification layer (that is the runnable `Checks`)

**Current Delta**:
The difference between the project as it is now and the `Final State`, listed as what must be added, changed or removed.
_Avoid_: gap, diff

**Road Map**:
The table in a plan that lists every `Task` with its `Sub-plan`, `File Scope`, the `Tasks` it waits for and whether it may run in parallel.
_Avoid_: task list, breakdown

**File Scope**:
The exact files one `Task` may create, change or delete, recorded only in the plan's `Road Map`.
_Avoid_: file list (that is a `Queue Entry`'s copy of it), allowed files

**Demo Playbook**:
The instructions, and any template they use, for creating and showing one format of `Demo`, kept in `playbooks-demos/`.
_Avoid_: demo type

**Non-negotiable**:
A requirement whose violation makes the result unacceptable, or one the user explicitly declares mandatory even if the result would still work without it.
_Avoid_: hard requirement, must-have

**Verification Layer**:
Everything runnable in a project that proves whether its current state matches the `final verification` of a plan or `Task`. It passes only when every item is met.
_Avoid_: test suite, tests folder

**Check**:
One runnable verification tied to exactly one requirement, such as a test, a script, or a scripted drive of the real app. A requirement listed in both a plan and a `Task` is still one requirement.
_Avoid_: verification, comparison, test (as the generic word)

**Guard Check**:
A `Check` for a requirement that is already true before execution and must stay true, so it passes from the start instead of failing first.
_Avoid_: regression test, invariant test

**Evidence**:
The stored output of one `Check` run that lets a human or an agent judge it without running it again.
_Avoid_: artifact, log

**Baseline**:
The set of `Checks` that pass at a given moment, recorded before work starts so that the next run can show whether anything that passed has stopped passing.
_Avoid_: snapshot, known-good set

**Target Checks**:
The `Checks` that a piece of work is expected to make pass once it is finished. A piece of work may have none.
_Avoid_: expected passes, goal tests

**Coverage Map**:
The file in the `Verification Layer` that lists every `final verification` item of a plan and its `Tasks`, with the `Checks` that prove it and where their `Evidence` lands.
_Avoid_: traceability matrix, test plan

**Execution Queue**:
The list of everything one run of a plan will carry out, where each entry names the entries it must wait for. An entry may start as soon as everything it waits for is done.
_Avoid_: execution stream, workstream, lane, track

**Queue Entry**:
One element of an `Execution Queue`: a whole `Task`, a run of `Checks`, a piece of work the plan asks for outside any `Task`, or any other action the run needs.
_Avoid_: stream entry, step, queue task, queue item, execution item, action item

**Entry Label**:
The single tag a `Queue Entry` may carry to name its kind of work: `task` for one `Task`, `verification` for a run of `Checks` that edits nothing, or `plan` for work that only makes sense at the scale of the whole plan and could not have been part of any `Task`. An entry that fits none of them carries no label.
_Avoid_: global (use `plan`), local (use `task`), utility, tag, category

**Actionable Item**:
One concrete piece of work that a `Queue Entry` is broken into just before it is carried out, smaller than a `Task`. It has one outcome and is, ideally, a modular piece of code that could be tested on its own.
_Avoid_: to-do, todo, sub-task, step

**Handler Playbook**:
The fixed method for carrying out every `Queue Entry` that has a given `Entry Label`. It is never chosen: the label decides.
_Avoid_: label playbook, entry handler

**Execution Playbook**:
A pre-set method for carrying out one `Actionable Item`, chosen by its `When To Use` section.
_Avoid_: entry playbook, task playbook, verification playbook (these collide with `/cross-verification`'s own playbooks)

**Execution Agent**:
The agent that runs one plan's execution: it works through the `Execution Queue`, starts each entry when it is ready and is the only writer of the plan's shared files.
_Avoid_: execute agent, orchestrator, stream coordinator

**Execution Sub-agent**:
An agent spawned by the `Execution Agent` to carry out one `Queue Entry` of work, together with the `verification` entry that directly follows it, if there is one. It never sees the `Verification Layer`.
_Avoid_: execute sub-agent, stream agent, worker, helper

**Judge**:
A fresh agent that knows nothing of the reasoning of the agent whose work it examines. It may read everything, runs `Checks` or reviews coverage, and reports a verdict. It never changes what it examines.
_Avoid_: reviewer, verifier, grader

**Verification Point**:
A moment in the work on a `Queue Entry` at which a `Judge` is asked for a verdict on what exists so far. Where the points fall is decided when the entry is broken into `Actionable Items`, and the last one, at the end of the entry, excuses nothing.
_Avoid_: checkpoint, test run

**Verification Handler**:
The only kind of agent allowed to change the `Verification Layer`. It never changes product code.
_Avoid_: verification agent, verification handler agent, test writer

**Run Settings**:
The settings one `Execution Agent` runs with: which agents do the work, how many at once, how the run behaves when it is stuck, and how it ships. Each `Execution Agent` starts from its defaults and holds any changes the user asked for. They are never part of the plan.
_Avoid_: agent and autonomy settings, settings block, config

**Permissions**:
A plan's or `Sub-plan`'s rules for how its code may be edited, such as files that must not be touched or one kind of change that is allowed, each written as a plain sentence. A `Sub-plan`'s only narrow those of its plan. They never cover shipping or how a run handles problems.
_Avoid_: Problem Solving Philosophy, Emergency Strategy

**Research Request**:
The input to one call of `/cross-research`: the question or topic to research, with optionally the caller's context, the wanted `Output Types` and whether to save the result.
_Avoid_: research prompt, query, research task

**Research Agent**:
The agent that carries out one `Research Request` in the background from a fixed brief, runs the research playbooks and returns the findings. It never asks the user.
_Avoid_: research chef, researcher, research orchestrator

**Output Type**:
One of the eight forms a `Research Request`'s findings can take: `answer`, `options`, `best-practices`, `standards`, `principles`, `explanation`, `examples` or `prototypes`. Each has its own playbook.
_Avoid_: result type, deliverable, format

**Research Scope**:
Whether the findings of a `Research Request` serve one specific task, choice or problem (`narrow`) or ground a field without a decision attached yet (`broad`). Set by the outcome wanted, not by the material read.
_Avoid_: scope (alone; collides with `File Scope`), breadth, depth

**Plan Branch**:
The one branch that collects all the work of one run of a plan, started from the branch the user was on.
_Avoid_: feature branch, integration branch, run branch

**Task Branch**:
The branch one `Task` is built on, started from the `Plan Branch` and merged back into it only after that `Task`'s own verification has passed.
_Avoid_: entry branch, work branch

**Context**:
The section of a plan or Sub-plan that holds facts the user gave which fit no other field but could affect decisions, one tagged line per fact.
_Avoid_: notes, background, scratch pad

**Plan View**:
A plan or `Sub-plan` shown rendered, as GitHub would show it, beside the planning conversation from its first step, refreshing as the plan fills in.
_Avoid_: preview, rendered plan, plan viewer

**Accepted As Given**:
An answer the user let stand ("ok", "fine", "good enough") without making it specific or measurable. It is kept as the user gave it and marked 🟡 wherever it is recorded.
_Avoid_: waived, approved, signed off

**Demo Menu**:
The list of at least three ideas for a `Demo`, each with the `Demo Playbook` that would make it, shown before any `Demo` is built and offered again with new ideas after each approved `Demo`, until the user says "enough".
_Avoid_: demo list, demo options

**Sketch**:
A quick drawing of the options of one interview question, shown to help the user choose between them. It is never a `Demo` and never listed in `Final Verification`.
_Avoid_: mockup, wireframe, demo

## Relationships

Which work is merged where:

```
Actionable Item → never merged on its own: it is one or a few small commits on its Task Branch.
Task            → its Task Branch is merged into the Plan Branch.
Plan Branch     → goes into the branch the run started from, through one pull request at the end.
```
