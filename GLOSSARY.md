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
_Avoid_: diff

**Gap**:
One entry of the `Current Delta`: one thing that must be added, changed or removed. Every `Gap` must be addressed by at least one `how` decision.
_Avoid_: delta item, difference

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

**Run Record**:
The one standard file a run of the `Verification Layer` leaves behind: the result, plain-words message and `Evidence` location of every `Check`, plus when the run started, on which commit, and the state of the project's files at that moment.
_Avoid_: test report, results file, junit output

**Seam Map**:
The `Verification Layer`'s list of the project's modules, the `Seams` between them, and the `Checks` that sit at each one. It follows the `Design` when one exists.
_Avoid_: module map, architecture map

**Area**:
One top-level group of the `Layer View`: a module from the `Seam Map`, or `Guards` for `Guard Checks` that belong to no single module.
_Avoid_: category, section, component

**Layer View**:
The local page that shows the whole `Verification Layer` as of the latest `Run Record`: an overview of `Areas`, a tree down to each `Check`, and each `Check`'s state.
_Avoid_: dashboard, test report, coverage page

**Layer Snapshot**:
The image of the whole `Layer View` and the folded list of failing and erroring `Checks` that go into a PR.
_Avoid_: PR block, screenshot, test summary

**Expected Red**:
The state of a `Check` that fails because the work it checks is not done yet, as opposed to failing because something broke.
_Avoid_: pending, todo, known failure

**Missed Impact**:
A change to what an older `Check` requires that a plan intended but did not list while it was being written, so it is found only during the run.
_Avoid_: regression (that is a break nobody intended), side effect, surprise

**Quarantined Check**:
A `Check` set aside because its result cannot be trusted, with a reason and a deadline. It never counts as a pass.
_Avoid_: skipped, disabled, ignored, muted

**Plan Record**:
The summary a finished or discarded plan leaves behind of what happened to its `Checks`: which prove its items today, which older ones it changed or retired, and its `Missed Impacts`.
_Avoid_: run report (that covers one run), changelog

**Stale Result**:
A `Check`'s result from a run that started before the project's files last changed.
_Avoid_: outdated, old result, cache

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
_Avoid_: execute sub-agent, stream agent, worker

**Helper**:
An agent started by another agent to do one piece of that agent's split work, under all of its starter's rules.
_Avoid_: worker, child, delegate

**Brief**:
The five-part message that starts a `Helper` or any other agent: goal, files, inherited rules, what to return, and what is already ruled out.
_Avoid_: prompt, instructions

**Return**:
The four-part final message an agent sends to whoever started it: result, files changed, findings, and what it did not do.
_Avoid_: report, result, reply

**Nesting Depth**:
How many starts an agent is away from the main session. An agent the main session starts is at 1.
_Avoid_: depth (alone), level

**Sub-agent Standard**:
The one page of rules for when and how a cross skill starts agents.
_Avoid_: delegation guide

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
One of the seven forms a `Research Request`'s findings can take: `answer`, `options`, `best-practices`, `standards`, `principles`, `explanation` or `examples`. Each has its own playbook.
_Avoid_: result type, deliverable, format

**Research Scope**:
Whether the findings of a `Research Request` serve one specific task, choice or problem (`narrow`) or ground a field without a decision attached yet (`broad`). Set by the outcome wanted, not by the material read.
_Avoid_: scope (alone; collides with `File Scope`), breadth, depth

**Kind**:
The label that opens every `Output Type` section and says how settled the topic is: `SCHOOLS OF THOUGHT`, `CONSENSUS`, `EMERGING`, `THIN EVIDENCE`, or `FIELD` for a field-wide result whose areas each have their own Kind.
_Avoid_: status, verdict, category

**Output Template**:
The file that lays out one `Output Type`'s section, which the Research Agent fills in for every run of that type.
_Avoid_: format, layout, output shape

**Situation**:
One of the five reasons a `best-practices` request is made: compare my plan (S1), choose between (S2), how X is generally built (S3), field-wide (S4) or brainstorming (S5).
_Avoid_: use case, mode, trigger

**Finding**:
One sourced claim in a research report, with its source kind, date and confidence.
_Avoid_: result, fact

**Link Checker**:
The fresh sub-agent of the `Research Agent` that opens every cited link, and keeps, downgrades or drops each `Finding` by whether its source says what the `Finding` claims.
_Avoid_: verifier, fact-checker, judge

**Standard Practice**:
The range of how a thing is normally done: formal standards, de facto conventions and common practice among practitioners. It is what a `standards` report covers.
_Avoid_: best practice (that is the `best-practices` Output Type), the standard (alone)

**School of Thought**:
One group of practitioners who do a thing the same way, for reasons they state. A report may call it a camp. Standard Practice often holds several Schools of Thought, and one alone is reported as consensus.
_Avoid_: genre, approach, faction

**Camp Status**:
How widely a School of Thought is held: Dominant, Major school, Minority or Emerging / hype.
_Avoid_: popularity, rank

**Compare Mode**:
A `standards` part that sets the caller's plan or idea against Standard Practice, aspect by aspect, as aligned, diverges, contested or not covered.
_Avoid_: gap analysis, diff

**Camp Challenger**:
The fresh sub-agent of the `Research Agent`, on a different model, that reads a part's claims and looks for Schools of Thought they missed and for evidence against them.
_Avoid_: devil's advocate, adversary, critic

**Plan Branch**:
The one branch that collects all the work of one run of a plan, started from the branch the user was on.
_Avoid_: feature branch, integration branch, run branch

**Task Branch**:
The branch one `Task` is built on, started from the `Plan Branch` and merged back into it only after that `Task`'s own verification has passed.
_Avoid_: entry branch, work branch

**Verification Layer PR**:
The PR, titled `<plan-id>.V`, that holds only a run's new or changed `Verification Layer` and must be merged before any `Task` starts.
_Avoid_: test PR, layer PR, 0th task

**Fix Ladder**:
The fixed order of escalating `Fix Attempts` on a failing `Check`: a plain smallest fix, then a different fix that `interrogate` attacks, then a premise test and an `arena` redesign, then the user.
_Avoid_: retry loop, fix loop

**Fix Attempt**:
One change made to turn a failing `Check` green, followed by a fresh `Judge`, kept only if no `Check` that passed before now fails.
_Avoid_: retry, try, iteration

**Context**:
The section of a plan or Sub-plan that holds facts the user gave which fit no other field but could affect decisions, one tagged line per fact.
_Avoid_: notes, background, scratch pad

**Plan View**:
One page that shows a whole plan beside the planning conversation from its first step: the plan, its `Demos`, its `Sketches`, and every `Sub-plan` with its own `Demos`. Text is shown rendered, as GitHub would show it, and everything on the page refreshes as the plan fills in.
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

**Prototype**:
Working code, partly dummy where it does not matter, that shows one or more ways *how* a result could be built. Unlike a `Demo`, which shows only *what*. Made by `/cross-prototype` and kept on a branch of its own that is never merged, with only the picked version and a note of the decision.
_Avoid_: spike, demo, mockup, proof of concept

**Best-Option Filter**:
The adversarial pass that drafts many options for a question, attacks them with evidence, and keeps the best 3–4 plus one "also considered" line.
_Avoid_: option ranking, shortlist

**Option Weighing**:
The light pass, `/weigh-options`, that writes 3 options for one decision, scores them against the caller's rubric and picks one, recording why, with no sub-agents.
_Avoid_: quick arena, mini best-options

**Deep Module**:
A module whose small interface hides a lot of behavior; deleting it would spread complexity to every caller.
_Avoid_: component, service, wrapper

**Shallow Module**:
A module whose interface is nearly as complex as what it hides; deleting it would barely change its callers.
_Avoid_: thin wrapper, pass-through

**Seam**:
The interface between two modules, where what is behind it can be swapped or tested without editing either side.
_Avoid_: boundary, API, layer

**Foundation Change**:
A `how` decision that adds a module other code calls, changes what a module exposes, or moves behavior between modules. Editing the inside of one module is not one.
_Avoid_: structural change, refactor

**Module**:
Anything other code calls through an interface: a function, a file, a service, or, in a skill repo, a skill, playbook or principle.
_Avoid_: component, unit, piece

**Interface**:
Everything a caller must know to use a module: its inputs, outputs, errors and the order it must be called in. It is the module's test surface.
_Avoid_: API, door (that is a skill, see `Door`), signature

**Adapter**:
One concrete thing that sits behind a seam. One adapter makes a hypothetical seam; two make a real one.
_Avoid_: implementation, plugin, driver

**Leverage**:
How much behavior a caller gets per thing it has to learn about a module's interface.
_Avoid_: power, reuse

**Locality**:
How much of one concept's behavior lives in one module, so a change to it touches one place.
_Avoid_: cohesion, encapsulation

**Design**:
The approved output of `/cross-design`: a module map with each module's interface, what it hides, and which tests sit at which seam.
_Avoid_: architecture doc, blueprint, spec

**Shaping Work**:
Work in which the best shape is still being worked out: making something new, designing or organizing. `Deep Modules` lead.
_Avoid_: architecture work, strategic work

**Settled Work**:
Work whose shape is already decided: fixing a bug, building an approved design or a quick implementation. The smallest change that really solves it leads.
_Avoid_: tactical work, small change (it can be large)

**Depends-on Plans**:
The plans that must be `done` before a plan may run: plans whose output it uses, plans that change the same files, or plans the user names.
_Avoid_: prerequisites, blockers

**Queued**:
The status of a plan that was asked to run while a plan it depends on, or a running plan touching its files, was not done. It starts only on the user's yes.
_Avoid_: blocked, waiting, pending

**Attack Area**:
One of the 12 kinds of break `/cross-critique` tries on code, such as edge inputs or concurrency, plus `Other` for a break that fits none of them.
_Avoid_: area (alone; collides with `Area`), lens, category

**Proven Break**:
A way the code fails that comes with a command and its output, and that fails again when someone other than its attacker runs the command.
_Avoid_: finding (collides with `Finding`), bug, issue

**Unproven Item**:
A suspected risk or a weak spot that no run has shown to fail. It is always reported and never fixed.
_Avoid_: finding, possible bug, warning

**Coverage Grid**:
The table in a `Critique Report` with one row per part of the attacked code and one column per `Attack Area`. A blank cell means the run is incomplete.
_Avoid_: coverage map (collides with `Coverage Map`), matrix, heat map

**Critique Report**:
The file one `/cross-critique` run leaves behind: its `Proven Breaks`, its `Unproven Items` and its `Coverage Grid`.
_Avoid_: review, audit, findings file

**Fix Round**:
One pass of fixing `Proven Breaks` followed by an attack from fresh attackers.
_Avoid_: iteration, loop, `Fix Attempt` (one try at one failure during `/cross-execute`)

**Held Break**:
A `Proven Break` in security, data or product behaviour that waits for the user's answer before anyone fixes it.
_Avoid_: blocked break, pending fix

**Adapted Skill**:
A skill or agent taken from another source and changed only where it breaks this repo's rules, so it keeps every behavior of the original.
_Avoid_: ported skill, forked skill, vendored skill

**Map**:
The index of one effort that has too much undecided for one chat: its `Destination`, the decisions made so far, the `Fog` and what is out of scope. Its open questions are its `Tickets`.
_Avoid_: road map (that is a plan's `Road Map`), board, backlog

**Ticket**:
One question on a `Map`, sized to be settled in one chat. It is a grill, prototype, research, plan or `Errand` ticket.
_Avoid_: task (that is a `Task` of a plan), issue, story

**Destination**:
What reaching the end of a `Map` looks like: one or more plans, a decision, an ADR or a change. It decides what is in scope.
_Avoid_: goal (that is a plan's), target, final state

**Frontier**:
The `Tickets` on a `Map` that are ready to work on: open, waiting for nothing, and not taken by another chat.
_Avoid_: queue, next up

**Fog**:
What a `Map` can tell is coming but cannot yet state as an exact question.
_Avoid_: backlog, todo

**Errand**:
Real-world work that must happen before a decision on a `Map` can be made, such as getting access to a service. It never builds anything, and it is not a `Task`.
_Avoid_: task, chore

**Door**:
A skill that opens only when the user types its slash command or says yes to an offer, or as a step of another `Door` the user already opened. Each has one job that no other `Door` does.
_Avoid_: entry point, main skill, command

**Part**:
A skill that agents may use while they work, without asking the user. Some may be used whenever they fit, such as the principles, and expensive ones only at a `Named Step`, such as `swarm` or `arena`. The user can type it too.
_Avoid_: helper (that is a `Helper`, an agent), sub-skill, building block

**Named Step**:
A step in a skill's own text that says which `Part` to use there. An agent's guess that a `Part` might help is not one.
_Avoid_: trigger, hook

**Typed Skill**:
A skill that runs only when the user types its slash command, such as `why` or `reflect`. Agents may mention it but never start it, not even as a step of another skill.
_Avoid_: manual skill, `Door` (that can also open on a yes to an offer)

## Relationships

Which work is merged where:

```
Actionable Item → never merged on its own: it is one or a few small commits on its Task Branch.
Task            → its Task Branch is merged into the Plan Branch.
Plan Branch     → goes into the branch the run started from, through one pull request at the end.
```
