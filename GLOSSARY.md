# Cross Skills

Custom planning and grilling skills. These terms are the language the skills (starting with `/cross-plan`) use for plans and their parts.
They also cover research: `/cross-research` uses the research terms below for its requests and findings.

## Language

**Task**:
One narrow but complete unit of work listed in a plan's Road Map, which ends with something the user can use or see. It is separately testable, has its own demo, file scope and task scope, and is identified as `<plan-id>.<n>`.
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
The files one `Task` is expected to create, change or delete, recorded only in the plan's `Road Map`. A repair may go beyond them, and the `Task PR` says so.
_Avoid_: file list (that is a `Queue Entry`'s copy of it), allowed files

**Demo Playbook**:
The instructions, and any template they use, for creating and showing one format of `Demo`, kept in `playbooks-demos/`.
_Avoid_: demo type

**Non-negotiable**:
A requirement whose violation makes the result unacceptable, or one the user explicitly declares mandatory even if the result would still work without it.
_Avoid_: hard requirement, must-have

**Verification Layer**:
Everything runnable in a project that proves whether it behaves as the user approved. A project has one, grouped by `Area`, and it describes how the project behaves today. While a plan is being built, the `Checks` for its unfinished work stay with that plan.
_Avoid_: test suite, tests folder

**Check**:
One runnable verification tied to exactly one requirement, such as a test, a script, or a scripted drive of the real app. A requirement listed in both a plan and a `Task` is still one requirement.
_Avoid_: verification, comparison, test (as the generic word)

**Builder Test**:
A small test that an `Execution Sub-agent` writes for its own work while it builds. It is not a `Check`, and never decides whether a `Task` passes.
_Avoid_: unit test, own Check

**Guard Check**:
A `Check` for a requirement that is already true before execution and must stay true, so it passes from the start instead of failing first.
_Avoid_: regression test, invariant test

**Quality List**:
The qualities a result must have when it comes out differently every time, taken from the approved plan. It describes the kind of result that is wanted, never one exact answer.
_Avoid_: rubric, answer key, expected output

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
The file in the `Verification Layer` that lists the `Checks` of one `Area`: what each requires today, where its `Evidence` lands, and its history, with the plans that made, changed or removed it and why.
_Avoid_: traceability matrix, test plan

**Run Record**:
The one standard file a run of the `Verification Layer` leaves behind: the result, plain-words message and `Evidence` location of every `Check`, plus when the run started, on which commit, and the state of the project's files at that moment. It is kept in the evidence folder, which git ignores.
_Avoid_: test report, results file, junit output

**Area**:
One part of the project that `Checks` are grouped by, following the `Design` when one exists, or `Whole app` for `Checks` that cover several parts.
_Avoid_: category, section, component

**Layer View**:
The local page that shows the whole `Verification Layer` as of the latest `Run Record`: what needs attention, how the `Areas` fit together, and which approved things are tested in each, down to one `Check`.
_Avoid_: dashboard, test report, coverage page

**Layer Snapshot**:
The smaller version of the `Layer View` that goes into a PR: one row per `Area` with its counts and what changed, and the problems the PR did not cause. It never repeats the Tests part.
_Avoid_: PR block, screenshot, test summary

**Expected Red**:
The state of a `Check` that fails because the work it checks is not done yet, as opposed to failing because something broke.
_Avoid_: pending, todo, known failure

**Missed Impact**:
A clash between a plan and what an older `Check` requires that nobody listed while the plan was being written, so it is found only during the run.
_Avoid_: regression (that is a break nobody intended), side effect, surprise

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
An agent started by another agent to do one piece of that agent's split work, under all of its starter's rules. It is started as an agent type that carries its starter's blocks: a builder's as `cross-runner-chef`, a Verification Handler's as `cross-verification-chef`.
_Avoid_: worker, child, delegate

**Handover**:
A fresh agent taking over a long job from one that is running out of room, or that ended to wait for the user and may have waited an hour or more, with a Handover note of what is done, what is left, what was tried and what is still in doubt.
_Avoid_: hand-off, relay, restart, wake-up note

**Brief**:
The five-part message that starts a `Helper` or any other agent: goal, files, inherited rules, what to return, and what is already ruled out.
_Avoid_: prompt, instructions

**Return**:
The final message an agent sends to whoever started it: what is done, what is not, and any surprises.
_Avoid_: report, result, reply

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

**Meter**:
The tool that measures what a `/cross-execute` run cost, from Claude Code's saved chat logs: each agent's tokens, dollars, minutes working and waiting, and each Verification Layer run's minutes.
_Avoid_: cost tracker, usage log

**Benchmark Replay**:
One run of a finished plan again, from the commit before it was built, in a throwaway copy, measured by the Meter so skill changes can be compared on the same work.
_Avoid_: rerun, re-execution

**Research Request**:
The input to one call of `/cross-research`: the question or topic to research, with optionally the caller's context, the wanted `Output Types` and whether to save the result.
_Avoid_: research prompt, query, research task

**Research Agent**:
The agent that carries out one `Research Request` in the background from a fixed brief, runs the research playbooks and returns the findings. It never asks the user.
_Avoid_: research chef, researcher, research orchestrator

**Output Type**:
One of the six kinds a `Research Request`'s findings can take: `answer`, `options`, `best-practice`, `principles`, `explanation` or `examples`. Each has its own playbook, except that find-best-practice does best-practice and research-options does options.
_Avoid_: result type, deliverable, format

**Research Scope**:
Whether the findings of a `Research Request` serve one specific task, choice or problem (`narrow`) or ground a field without a decision attached yet, as when brainstorming (`broad`). Set by the outcome wanted, not by the material read.
_Avoid_: scope (alone; collides with `File Scope`), breadth, depth

**Output Template**:
The file that lays out one `Output Type`'s section, which the Research Agent fills in for every run of that type.
_Avoid_: format, layout, output shape

**Situation**:
One of the five reasons a `Research Request` about how a thing is done is made: compare my plan (S1), choose between (S2), how X is generally built (S3), field-wide (S4) or brainstorming (S5).
_Avoid_: use case, mode, trigger

**Finding**:
One sourced claim in a research report, with its source kind, date and confidence.
_Avoid_: result, fact

**Link Checker**:
The fresh sub-agent of the `Research Agent` that opens every cited link, and keeps, downgrades or drops each `Finding` by whether its source says what the `Finding` claims.
_Avoid_: verifier, fact-checker, judge

**Best Practice**:
How a thing is done, as one subject: what is common, what the most trusted sources recommend, and any official rules. "Standard" and "normal" practice mean the same thing here.
_Avoid_: standard practice (as a separate thing), the standard (alone)

**School of Thought**:
One group of practitioners who do a thing the same way, for reasons they state. A report may call it a camp. Best Practice often holds several Schools of Thought, and one alone is reported as consensus.
_Avoid_: genre, approach, faction

**Camp Status**:
How widely a School of Thought is held: Dominant, Major school, Minority or Emerging / hype.
_Avoid_: popularity, rank

**Compare Mode**:
A Best Practice part that comments on the caller's plan or idea beside each question it touches: it matches, it differs (change it or keep it), people disagree, or nobody covers it.
_Avoid_: gap analysis, diff

**Camp Challenger**:
The fresh sub-agent of the `Research Agent`, on a different model, that looks for Schools of Thought a part's claims missed and for evidence against them. It is used when people could disagree about the topic.
_Avoid_: devil's advocate, adversary, critic

**Plan Branch**:
The one branch that collects all the work of one run of a plan, started from the latest main on GitHub.
_Avoid_: feature branch, integration branch, run branch

**Task Branch**:
The branch one `Task` is built on, started from the `Plan Branch`, or from the branch of a `Task` it needs whose PR is still open. It goes into the `Plan Branch` through its `Task PR`, only after that `Task`'s own verification has passed.
_Avoid_: entry branch, work branch

**Task PR**:
The one PR that brings a finished `Task` into the `Plan Branch`, where the user says whether they like it.
_Avoid_: small PR, sub-PR

**Plan PR**:
The last PR of a plan, which brings the whole `Plan Branch` into the project and shows the user everything working together. It is merged only after the user has looked at it and approved it.
_Avoid_: final PR, main PR

**Hands-on**:
The normal mode of a run, in which the user approves every `Task PR` and the `Plan PR`, and is asked before a `Major Change`.
_Avoid_: manual mode, supervised

**Hands-off**:
The mode of a run in which `Task PRs`, and the small PRs that fix or change them, are merged without the user, who still approves the `Plan PR`. A `Major Change` goes ahead and is the first thing they read.
_Avoid_: autopilot, automatic mode

**PR Watcher**:
The check that runs in the background while the chat that started a run is open, and asks GitHub every minute what happened to the run's PRs, so the build notices merges, comments and closed PRs without being told.
_Avoid_: poller, babysitter, listener

**In Review**:
The status of a `Queue Entry` whose `Task PR` waits for the user. `Tasks` that need it may be built on top of it meanwhile.
_Avoid_: waiting, blocked, needs-human

**Major Change**:
A change the plan did not settle that is hard to go back on, or that would surprise the user when there was a real alternative. How many files it touches does not matter.
_Avoid_: big change, noticeable change

**Dead End**:
The point at which a failing part has also been planned a different way, that failed too, and nothing new is left to try, or at which there is proof that it cannot be done.
_Avoid_: stuck, out of attempts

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
The list of good, clearly different ideas for a `Demo`, each with the `Demo Playbook` that would make it, shown before any `Demo` is built and offered again with new ideas after each approved `Demo`, until the user says "enough".
_Avoid_: demo list, demo options

**Sketch**:
A quick drawing of the options of one interview question, shown to help the user choose between them. It is never a `Demo` and never listed in `Final Verification`.
_Avoid_: mockup, wireframe, demo

**Prototype**:
Working code, partly dummy where it does not matter, that shows one or more ways *how* a result could be built. Unlike a `Demo`, which shows only *what*. Made by `/cross-prototype` and kept in the project's `prototype/` folder on this computer only, with only the picked version, packed, and a note of the decision.
_Avoid_: spike, demo, mockup, proof of concept

**Deep Module**:
A module whose small interface hides a lot of behavior; deleting it would spread complexity to every caller.
_Avoid_: component, service, wrapper

**Shallow Module**:
A module whose interface is nearly as complex as what it hides; deleting it would barely change its callers.
_Avoid_: thin wrapper, pass-through

**Seam**:
The interface between two modules, where what is behind it can be swapped or tested without editing either side.
_Avoid_: boundary, API, layer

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
How the parts of a system are organized and fit together, as agreed with the user in `/cross-design`. It is kept only as part of a plan, never in a file of its own.
_Avoid_: architecture doc, blueprint, spec

**Shaping Work**:
Work in which the best shape is still being worked out: designing, organizing, or making something new that can sensibly be arranged in more than one way. `Deep Modules` lead.
_Avoid_: architecture work, strategic work

**Settled Work**:
Work whose shape is already decided: fixing a bug, building an approved design, or adding something small that has one sensible place. The smallest change that really solves it leads.
_Avoid_: tactical work, small change (it can be large)

**Depends-on Plans**:
The unfinished plans a plan needs, each with the reason: plans whose output it uses, or plans the user names. Plans that only edit the same files are not among them.
_Avoid_: prerequisites, blockers

**Queued**:
The status of a plan the user asked to run that has to wait, for a plan it needs or for a running plan that edits the same file. When the wait is over it starts on the user's yes, or by itself in a `Hands-off` run.
_Avoid_: blocked, waiting, pending

**Attack Area**:
One of the 12 kinds of break `/cross-critique` tries on code or a skill, such as edge inputs or concurrency, plus `Other` for a break that fits none of them.
_Avoid_: area (alone; collides with `Area`), lens, category

**Proven Break**:
A way code or a skill fails that comes with the exact steps and their result, and that fails again when an agent other than its attacker repeats them.
_Avoid_: finding (collides with `Finding`), bug, issue

**Caught Break**:
A break that today's `Checks` and `Judges` catch, either a past fix undone or a planted one, stored so it can be put back into today's project on its own.
_Avoid_: bug, regression, past bug

**Break Collection**:
All of one project's `Caught Breaks`, kept next to its `Verification Layer`.
_Avoid_: bug bank, bug corpus, benchmark

**Catch Proof**:
Running today's setup and a proposed cheaper one on every `Caught Break` in the part the cut changes, to show the cheaper one catches each at least as often.
_Avoid_: replay (Evonics_Gym uses it for recorded episodes), eval, benchmark

**Suspicion**:
A cheat the checker suspects but could not prove by running anything. It is one `Not proven` line in the PR's `## Bad news`, never a failure or a ticket.
_Avoid_: hunch, warning, soft failure

**Hunch**:
A problem `/cross-critique` suspects but cannot back with the proof its kind needs. It gets one line on the `Critique Ticket` and no ticket of its own.
_Avoid_: unproven item, finding, possible bug, warning

**Coverage Grid**:
The table from one `/cross-critique` run with one row per part of the attacked code and one column per `Attack Area`. A blank cell means the run is incomplete. With one part, it is one row per `Attack Area`.
_Avoid_: coverage map (collides with `Coverage Map`), matrix, heat map

**Critique Ticket**:
The parent ticket one `/cross-critique` run leaves behind, with a sub-issue for each break, design flaw or better way worth reporting, and its `Hunches`. The user closes the sub-issues they do not want, and the open ones are what they want done.
_Avoid_: critique report, review, audit, findings file

**Adapted Skill**:
A skill or agent taken from another source and changed only where it breaks this repo's rules, so it keeps every behavior of the original.
_Avoid_: ported skill, forked skill, vendored skill

**Map**:
The index of one effort that has too much undecided for one chat: its `Destination`, the decisions made so far, the `Fog` and what is out of scope. Its open questions are its `Tickets`.
_Avoid_: road map (that is a plan's `Road Map`), board, backlog

**Ticket**:
One question on a `Map`, sized to be settled in one chat. It is a grill, prototype, research, plan, survey or `Errand` ticket. Nothing ever waits for a survey ticket.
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
A skill that opens only when the user types its slash command, names it in words or says yes to an offer, or as a step of another `Door` the user already opened. Each has one job that no other `Door` does.
_Avoid_: entry point, main skill, command

**Part**:
A skill that agents may use while they work, without asking the user. Some may be used whenever they fit, such as `unslop` or `technical-writing`, and others only at a `Named Step`, such as `swarm`, `arena` or a principle. The user can type it too.
_Avoid_: helper (that is a `Helper`, an agent), sub-skill, building block

**Named Step**:
A step in a skill's own text that names a `Part` and says what it is good for there. The agent at that step judges whether to use it, and the reasons given guide it without limiting it.
_Avoid_: trigger, hook

**Typed Skill**:
A skill that runs only when the user types its slash command, such as `why` or `reflect`. Agents may mention it but never start it, not even as a step of another skill.
_Avoid_: manual skill, `Door` (that can also open on a yes to an offer)

**Survey**:
The questions sent to people for their answers: an opening, numbered questions with background and options, and a sign-off, kept as one file. Never the replies that come back.
_Avoid_: questionnaire, form, poll

## Relationships

Which work is merged where:

```
Actionable Item → never merged on its own: it is one or a few small commits on its Task Branch.
Task            → its Task Branch goes into the Plan Branch, through its Task PR.
Plan Branch     → goes into main, through the Plan PR at the end.
```
