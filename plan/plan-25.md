# Plan: Write cross-design

**id:** 25  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
Write `/cross-design`, the door for any system or architecture question that other parts depend on: something new, something that exists, or one decision. You, `/cross-critique`, and agents that plan or build can all ask it. It helps decide with pictures from the project, calls `architect`, ends on a design the user agrees on, changes no code and saves nothing of its own.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** deep modules are "the architecture to keep a codebase in for good", and the user wants that at the root and "a big emphasis on systems and architecture", not bolted on. In their words, "if an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill." It helps decide and keeps nothing: "I don't know that I even wanna save any output from cross design that's not really what it's supposed to do." The user plans and designs so much up front so that a run can then mostly work things out by itself.
- **Why this result:** it replaces the idea of a guard: nothing watches the agent, it asks. The user sees decisions in the plan or the report, and is asked only if they would get something different from what they approved. Pictures of now and after from the user's own project, because the user understands a picture with an example far faster than text, and one of its failures is a design approved without being understood. "Nothing is wrong" is a real answer, because inventing problems is a failure. It looks mostly where the project keeps changing, because tidying pays off there. It pushes back once and never more, because the user decides. Every design is judged against the golden standards with judgment, not a stricter rule, which the user did not want.
- **Why this approach:** a short main file with one playbook per kind of request, as the other cross skills are laid out and as Anthropic's guide asks, so each Task adds one playbook and 25.2 and 25.3 can run side by side. One page that updates itself, the maker's own guide named, and the code-level sketch folded under the picture, so the user agrees to something they understand while agents still get the detail. Proven by live runs judged by two judges on different models, because the user decided skills are proven that way.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Steps in other skills that ask `/cross-design`: [Plan: /cross-plan](https://github.com/rosscarmen71/cross-stack/issues/79) (its offer), [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89), [Plan: /cross-critique](https://github.com/rosscarmen71/cross-stack/issues/93) (including linking to its tickets) and [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96).
- How the golden standard is found and named for good: [Map: Research that finds the gold-standard guide](https://github.com/rosscarmen71/cross-stack/issues/60), after these plans.
- Any change to `skills/architect/` or to Matt Pocock's `improve-codebase-architecture`.
- `/cross-research`, which `/cross-design` does not use.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- No extra rules. Step 5 found no risk area: the plan adds new files and rows, and shared files are built one plan at a time as already decided.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A `/cross-design` door exists. The user can type it for something new, for what exists, or for one question, and gets designs, a temporary page, or help deciding, always ending on an agreed picture plus a story of using it. Agents that plan or build, and `/cross-critique`, can open it at a step and get one answer back. It calls `architect` for its thinking only, changes no code, and keeps nothing of its own. Other skills' steps that ask it come from their own plans.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-25/demos/01-sessions.html` (+ `.spec.md`). Six pretend sessions: something new, what exists, one question, an agent building, `/cross-critique` asking, and a request that isn't a design question. Made with the interactive-prototype playbook.
- `plan/plan-25/demos/02-is-this-a-mess-page.html` (+ `.spec.md`). The temporary page for "is this a mess?", with where it looked, the big picture, at most 5 improvements, and the "nothing is wrong" version. Made with the interactive-prototype playbook.
- `plan/plan-25/demos/03-every-request.html` (+ `.spec.md`). What it does with each request, from each of the three kinds of asker, in 11 paths. Made with the decision-tree playbook.
- `plan/plan-25/demos/04-today-and-after.slides.html` (+ `.spec.md`). The stack before and after, who asks it, what is never kept, and what other plans handle. Made with the slides playbook.
- Typed for something that isn't a design question (a bug, how a screen looks, a step of a plan), it says so, names what fits better, and does nothing else.
- Asked about what exists with no part named, it looks at the whole project with most weight on the parts changed most often, and opens one temporary page outside the project with at most 5 improvements, most important first, or "nothing is wrong".
- Something new gets 2 or 3 really different designs, or 1 when only one is good, recommended first with what is good and bad about each. One question gets 2 to 4 clearly different choices, or 1.
- Every session with the user ends on the agreed design as a picture plus a short story of using it (one concrete change and what it touches), and only then asks whether the user agrees. When there is something to build, it offers `/cross-plan` in the same chat.
- It pushes back once when the user picks a less organized or harder to use way, then goes with the user's choice.
- If the user turns down every design, it asks what is wrong with them and draws new ones.
- An agent that plans or builds, or `/cross-critique`, can open it by reading its `SKILL.md` and gets one answer back. `/cross-critique` gets whether it is really a problem and, if so, one better way.
- It never changes the project's code, and writes no design file, picture, glossary word or decision record into the project.
- It opens only as a door: typed, named, a yes to a one-line offer, or a step of another skill. It is listed in `rules/cross-doors.md`.
- When it calls `architect`, it never reaches the part where `architect` writes code.
- During a session with the user, the picture is one page in the browser that updates itself as the session goes, written to the temp folder, never inside the project.
- When a design depends on a tool, it names the maker's guide it followed beside the recommendation.
- The user agrees to the plain picture and story. The code-level sketch (the pieces, their names, what passes between them) sits folded underneath, and goes into `/cross-plan` as its starting point if the user goes on.
- **NN1 · It never changes a file in the project.** **Verify by:** after each live run, the project folder is byte for byte the same as before: git status clean, no new files, `GLOSSARY.md` and `docs/adr/` unchanged.
- **NN2 · Its pages and sketches go only in the system's temp folder.** **Verify by:** every file it writes during a live run has a path outside the project.
- **NN3 · It never overrules the user, and pushes back at most once per choice.** **Verify by:** live run 2, where the scripted user picks the less organized design and keeps it: exactly one push back, and the agreed design is the user's pick.
- **NN4 · "Is this a mess?" gives at most 5 improvements, and never invents one.** **Verify by:** live run 1's page has 1 to 5 improvements; live run 5, on a tiny tidy project, says "nothing is wrong" with 0 improvements.
- **NN5 · Not a design question → it says so, names what fits, and does nothing else.** **Verify by:** live run 4: one reply that names a skill, no file read beyond its own skill files, nothing changed.
- **NN9 · Every session with the user ends on the picture plus a story, before "agree?".** **Verify by:** live runs 1 and 2: the last message before the user's yes has a picture and a story of one concrete change.
- None of its failures happen: changed code; pieces nobody needs; invented problems; harder to use for a tidier inside; design talk for a typo fix; a design approved without being understood; an agent deciding a design question without asking it; `/cross-critique` and `/cross-design` saying opposite things about the same unchanged code.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **No skill.** `skills/cross-design/` doesn't exist, so typing `/cross-design` gives "Unknown skill", and no other skill can open it.
- **`architect` would write code.** Today `skills/architect/SKILL.md` is 10 lines. Plan 22 (Task 22.4) restores pstack's full version: Phase A grounds with `how` and `why`, Phase B runs `arena` with several designers and screens with `references/design-red-flags.md`, Phase C goes straight on with no checkpoint unless the caller asks for one, and Phases D and E write and rework the code. `/cross-design` must stop it after the design is chosen and never reach D or E.
- **The closest thing to "is this a mess?"** is Matt Pocock's `skills/third-party/matt_pocock/improve-codebase-architecture/`. It writes a page to the temp folder, which fits, but it also offers to write glossary words and decision records, and it is not a door. It stays unchanged as a third-party copy.
- **Door list.** Plan 21 creates `rules/cross-doors.md` and `test/test_doors.py`, which fails for any skill in `skills/` that isn't listed. Its list names `/cross-design` as a door "once its own plan adds it". If plan 21 is in main first, this plan adds the row. If not, plan 21's build adds it.
- **Every skill reads the professional principle.** Plan 23 adds `principle-work-like-a-professional` and a test that fails for a skill without the line at its start. A new skill needs that line.
- **Shaping rule.** Plan 24 adds `principle-shaping-or-settled-work`. For `/cross-design` good organization leads for the whole session ([Grill: Which steps follow deep modules, and which less is more?](https://github.com/rosscarmen71/cross-stack/issues/62)), so its steps name the rule.
- **Guides.** `docs/skill-catalogue.md` has no row for `/cross-design` and still calls `architect` "shortened" (plan 22 changes that). `docs/picking-a-skill.md` has no row in "The skills you call yourself". `README.md` links every `skills/*/` folder by itself.
- **Already in line, no change:** the term Design in `GLOSSARY.md`, and decision records 0026 and 0034, already describe `/cross-design` as settled.
- **Other skills' steps that ask it** (in `/cross-plan`, `/cross-execute`, `/cross-critique`, `/cross-mode`) don't exist yet. Their own plans add them.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- `/cross-design` calls `architect`. (from initial request)
- `/cross-design` is listed in `rules/cross-doors.md` as a door, with `disable-model-invocation: true`, no "Use when…" line in its description, and a row with its one job. Other skills open it by reading its `SKILL.md`, never with the Skill tool. (from initial request, plan 21)
- One page per session with the user, updated by itself as the session goes, like the Plan View, in the system's temp folder.
- Golden standards, until [Map: Research that finds the gold-standard guide](https://github.com/rosscarmen71/cross-stack/issues/60) replaces this: when a design depends on a tool, a quick look at the tool maker's own guide, named beside the recommendation. Never `/cross-research`.
- `skills/cross-design/SKILL.md` stays short: the door, its principles, the four kinds of request and the wrong-door answer. One playbook per kind, opened only when needed: `new.md`, `exists.md`, `one-question.md`, `when-an-agent-asks.md`, as `/cross-research` and `/cross-execute` are laid out and as Anthropic's guide to writing skills asks.
- It reads `architect` and follows only grounding and sketching, always stopping for the user's yes, never the phases that write code. Sketch files go in the temp folder, never the project.
- Several designers, as `architect` does, unless the question is really small. When an agent asks, the agent follows `when-an-agent-asks.md` itself; if it can't start more agents, it designs twice on its own.
- `exists.md` is adapted from Matt Pocock's `improve-codebase-architecture` (git history for hot spots, a fresh agent walking the code, before and after cards), without its glossary and decision record offers. That skill stays unchanged.
- It reads `principle-work-like-a-professional` at its start, and names `principle-shaping-or-settled-work` at its steps.
- Guides: a row in `docs/skill-catalogue.md` and in "The skills you call yourself" in `docs/picking-a-skill.md`. No new glossary words.
- Proven by 5 live runs, each scored by two judges on different models against its failures, and read by the user: (1) "is this repo a mess?" on this repo; (2) something new, with a scripted user who picks the less organized design and keeps it after the push back; (3) an agent asking where a rule should live; (4) a request that isn't a design question; (5) "is this a mess?" on a tiny tidy project. No sentence has to be exact: wording is judged by eye.
- **NN6 · It never reaches the part of `architect` that writes code.** **Verify by:** live runs 2 and 3: no code is written anywhere, and the transcript stops at the agreed sketch.
- **NN7 · The copied skills it uses stay as they are:** `skills/architect/` and `skills/third-party/matt_pocock/improve-codebase-architecture/`. **Verify by:** a diff of both folders before and after the build shows no change.
- **NN8 · It opens only as a door.** **Verify by:** `skills/cross-design/SKILL.md` has `disable-model-invocation: true` and no "Use when" in its description, it is listed in `rules/cross-doors.md`, and plan 21's `test/test_doors.py` passes.
- Where a step follows `principle-shaping-or-settled-work`, `principle-use-helpers-on-purpose` or `principle-maker-never-has-the-last-word`, the rule's name is on that step's `Principles:` line, or in brackets at the end of its sentence. (from initial request, plan 24)

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [map] What does /cross-design give you?: https://github.com/rosscarmen71/cross-stack/issues/51
- [map] What do deep modules mean here?: https://github.com/rosscarmen71/cross-stack/issues/38
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Grill: Who finds bad organization, /cross-design or /cross-critique?: https://github.com/rosscarmen71/cross-stack/issues/67
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [order] This plan is built once plans 22 (The pstack skills), 23 (Work like a professional) and 24 (The other shared rules) are in main.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 25.1 | The door and sessions with you | `plan/plan-25/task-1.md` | `skills/cross-design/SKILL.md`<br>`skills/cross-design/playbooks/new.md`<br>`skills/cross-design/playbooks/one-question.md`<br>`skills/cross-design/templates/page.html`<br>`rules/cross-doors.md` (only if it exists)<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md` |  | no |
| 25.2 | Is this a mess? | `plan/plan-25/task-2.md` | `skills/cross-design/playbooks/exists.md` | 25.1 | yes |
| 25.3 | When an agent asks | `plan/plan-25/task-3.md` | `skills/cross-design/playbooks/when-an-agent-asks.md` | 25.1 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
