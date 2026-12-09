
# Plan: The other shared rules

**id:** 24  ·  **Date:** 2026-12-08  ·  **Status:** approved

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
Write three shared rules, each once, as principles that skills point to instead of copying: when good organization leads and when less is more, use helpers on purpose, and the maker never has the last word. Add a plain pointer to each rule at the steps that use it, where the step already does what the rule says. Steps that have to change what they do get their pointer from their own plan.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** honest checking is the user's first reason for using agents at all, ahead of better work, speed and usage. Big jobs lost quality when one agent did them alone, and the user wants helpers used "to their maximum reasonable capacity", never just because they can be. Deep modules are "the architecture to keep a codebase in for good", and the user plans and designs so much up front so that a run can then mostly work by itself. Each rule is written once and pointed to, not copied into every skill.
- **Why this result:** the rules decide what the user gets, so the user approved them word for word, and saw what changes and what doesn't in pretend chats and close calls. Each skill points to a rule only at a step that already agrees with it, so a skill never gets two clashing orders while later plans are unbuilt. A specification isn't a build's to trade away: "it can't just decide it's gonna start on Sunday instead". Whether the user would notice decides nothing: "plenty of things I don't notice are still extremely important". Where pstack already answers a question, the user wanted pstack's simpler way.
- **Why this approach:** each rule written once and pointed to, never copied, as the user decided for the two agent principles. Two Tasks, the rules and then the pointers, so /cross-plan and /cross-verification are edited only once, and no pointer ever points at a rule that does not exist yet.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Any change to what a skill does beyond naming a rule. Those changes, and the pointers at the steps they change, belong to [Plan: Interviews](https://github.com/rosscarmen71/cross-stack/issues/78), [Plan: /cross-plan](https://github.com/rosscarmen71/cross-stack/issues/79), [Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83), [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89), [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90), [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95) and [Plan: Research](https://github.com/rosscarmen71/cross-stack/issues/98).
- Every file under `skills/cross-execute/` and `agents/`, and `skills/cross-map/`, `skills/grill-what/` and `skills/grill-non-negotiables/`.
- `/cross-design` and `/cross-mode`, which have no text yet. Their own plans point to the rules.
- Every pstack skill. None gets a pointer.
- How a builder's blocks reach its helpers (decision record 0018). That belongs to Plan: Helpers and honest checking.
- `principle-work-like-a-professional`, which is [Plan: Work like a professional](https://github.com/rosscarmen71/cross-stack/issues/74).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- No extra rules. The user was asked and chose none.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Three principles exist, each written once: `principle-shaping-or-settled-work`, `principle-use-helpers-on-purpose` and `principle-maker-never-has-the-last-word`, with the text the user approved. `/cross-plan`, `grill-how`, `/cross-verification` and both `/cross-research` scope playbooks name them at the steps that already agree with them, and nothing else in any skill changes. The guides list them.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-24/demos/01-the-three-rules.slides.html` (+ `.spec.md`). The three rules word for word, as an agent reads them, with the diagram for rule 1. Made with the slides playbook.
- `plan/plan-24/demos/02-today-and-after.html` (+ `.spec.md`). Pretend chats in /cross-plan, grill-how, /cross-verification and /cross-research, today and after, plus a build that does not change yet. Made with the interactive-prototype playbook.
- `plan/plan-24/demos/03-close-calls.html` (+ `.spec.md`). 11 pairs of look-alike cases on each side of each rule, as the user agreed they land. Made with the interactive-prototype playbook.
- `plan/plan-24/demos/04-every-line-it-changes.slides.html` (+ `.spec.md`). Every line added, today next to after, and what does not change. Made with the slides playbook.
- Each rule's `SKILL.md` matches the text in demo 01 word for word, and has `disable-model-invocation: true`.
- **Must-have 1:** each rule's `SKILL.md` says exactly what the user approved in demo 01. **Verify by:** comparing the file with the text in `plan/plan-24/task-1.md`, `Other Specs`, word for word.
- **Must-have 2:** existing skill files only gain lines. Nothing is removed or reworded. **Verify by:** every line in each file before the build is still there after it, in the same order.
- **Must-have 3:** only the files in demo 04's first slide change. **Verify by:** comparing the list of changed files with that list.
- **Must-have 4:** no pointer sits at a step whose text says something the rule contradicts. **Verify by:** a fresh agent reads each pointed step next to its rule and finds no clash.
- **Must-have 5:** the close calls in demo 03 land on the side the user agreed. **Verify by:** a fresh agent that gets only the rule and each case puts every case on the same side as demo 03.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- None of the three principles exists. `skills/principle-shaping-or-settled-work/`, `skills/principle-use-helpers-on-purpose/` and `skills/principle-maker-never-has-the-last-word/` are new. Their reasons are already written in decision records 0026, 0028, 0029 and 0040, and the terms Shaping Work, Settled Work, Major Change, Hands-on and Hands-off are already in `GLOSSARY.md`.
- `skills/cross-plan/SKILL.md`: the `Principles:` lines of steps 3, 3.1, 4, 4.1 and 4.4 do not name rule 1, and its `## Principles` list has no entry for it.
- `skills/grill-how/SKILL.md` names no principle at all today.
- `skills/cross-verification/SKILL.md`: step 5 item 2 says nothing about code that is hard to reach, step 4 item 3 leaves batches to "the executing agent" with no rule, and its `## Principles` list names neither rule.
- `skills/cross-research/playbooks/scope-broad.md` and `scope-narrow.md`: steps 4 and 6 already start researchers and a fresh Link Checker, but name no principle.
- `docs/skill-catalogue.md` says "Five are mine" and lists none of the three. `docs/principles.md` has no entry for rule 1, and must have one: `test/plan_2/test_task_5_docs.py` requires an entry, and an index row, for every principle `/cross-plan` applies.
- Old tests that this plan changes: `test/plan_1/test_plan_level.py` (`test_guard_cross_plan_and_the_grill_skills_unchanged`) holds `skills/cross-plan` and `skills/grill-how` to fixed hashes, and fails on any change. `test/plan_2/test_plan_level.py` lets grill-how gain only `Principles:` lines, which this plan keeps to.
- `/cross-design` and `/cross-mode` have no text yet (`skills/cross-mode/SKILL.md` is empty), so nothing points to the rules there.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Each rule is a `skills/principle-<name>/SKILL.md` in the same form as the other principles: frontmatter with `name`, `description` and `disable-model-invocation: true`, then the text approved in demo 01.
- A pointer is the rule's name added to a step: to its `Principles:` line where the step has one, otherwise appended to the step's sentence in brackets, as `/cross-verification` and `/cross-execute` already do.
- grill-how gets a single `**Principles:**` line at the top, saying the rule is for questions about how pieces are arranged.
- No pointer is added at a step whose text says something the rule contradicts. That step keeps its text, and its own plan adds the pointer when it changes the step.
- The entry for rule 1 in `docs/principles.md` has the same six parts as the other entries, and an index row.
- The old test `test/plan_1/test_plan_level.py` (`test_guard_cross_plan_and_the_grill_skills_unchanged`) is updated to allow this plan's lines in `skills/cross-plan` and `skills/grill-how`.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] What do deep modules mean here?: https://github.com/rosscarmen71/cross-stack/issues/38
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [order] This plan is built once [Plan: The pstack skills](https://github.com/rosscarmen71/cross-stack/issues/73) (plan 22) is in main.
- [doors] If plan 21 is in main first, each new principle is also listed as a part in `rules/cross-doors.md`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 24.1 | The three rules | `plan/plan-24/task-1.md` | `skills/principle-shaping-or-settled-work/`<br>`skills/principle-use-helpers-on-purpose/`<br>`skills/principle-maker-never-has-the-last-word/`<br>`docs/skill-catalogue.md`<br>`rules/cross-doors.md` (only if it exists) |  | no |
| 24.2 | The pointers | `plan/plan-24/task-2.md` | `skills/cross-plan/SKILL.md`<br>`skills/grill-how/SKILL.md`<br>`skills/cross-verification/SKILL.md`<br>`skills/cross-research/playbooks/scope-broad.md`<br>`skills/cross-research/playbooks/scope-narrow.md`<br>`docs/principles.md` | 24.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
