
# Plan: Work like a professional

**id:** 23  ·  **Date:** 2026-12-08  ·  **Status:** approved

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
Write `principle-work-like-a-professional` and have every skill and agent in the stack read it once at its start, so that each keeps asking what someone at the top of their field, doing this exact thing, would do here and what they would ask. The user can also type it for a short list of what a top professional would do that they are missing. A test makes sure skills and agents added later read it too.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** in the user's words, it is "a fundamental core thing" that has to "permeate everything in the code base": "anytime you're working on something where you need clarification it needs to make a decision needs to make an architectural decision like you want to be asking the questions making the decision decisions that a professional in this space would be doing". The part of `sharpen` they "really really really like" is its push for what a top professional would do, not its rewriting of the request.
- **Why this result:** the user wants it "a little more judgment based about when to invoke … invoking it at the beginning and just making sure that it applies throughout", like the other principles, rather than special steps. It must reach every skill, the copied pstack and Matt Pocock ones included, and skills written later, because it is "fundamental to the entirety of the code base". It must not turn into nagging, extras or lectures, which is why the five ways it fails are what the judges score.
- **Why this approach:** a principle every skill reads at its start, like the others, so the agent judges when it matters, with no special steps (decision record 0038). One added line is the smallest change, which matters most for the copied skills, kept as close to their originals as possible. A test is the only thing that reliably reaches skills written later.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Changing what a skill does beyond reading the principle. The research rule in `principle-clarify-first` and the interviews belongs to [Plan: Interviews](https://github.com/rosscarmen71/cross-stack/issues/78), undecided choices and `task-decompose.md` to [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89), and the checker to [Plan: Helpers and honest checking](https://github.com/rosscarmen71/cross-stack/issues/90).
- Plain chats in which the user typed no skill. No principle is read there, as [Plan: The pstack skills](https://github.com/rosscarmen71/cross-stack/issues/73) settled.
- How the best sources are found. That belongs to [Map: Research that finds the gold-standard guide](https://github.com/rosscarmen71/cross-stack/issues/60).
- The overview of the whole stack in the guides. That belongs to [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100). This plan updates only its own lines.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Live runs always use a temporary test home folder and a throwaway copy of this project, never the user's real `~/.claude` or this project. If one can't work that way, stop and ask the user.
- Adding the one line to the skills and agent copied from pstack or Matt Pocock may go ahead without asking. Any other change to them must stop and ask the user.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`principle-work-like-a-professional` exists, and every skill and agent in the stack reads it once at its start, so that each asks and does what a top professional in the field at hand would, without bluffing, piling on extras, nagging or lecturing. The user can type it for a short list of what they are missing. A test fails when a skill or agent lacks the line, and the docs have its entry.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-23/demos/01-before-and-after.html` (+ `.spec.md`). Pretend chats, today next to after the plan: a vague interview, a hands-off build with a tempting extra, a typo fix, the user typing the principle, and a plain chat. Made with the interactive-prototype playbook.
- `plan/plan-23/demos/02-who-gets-the-line.slides.html` (+ `.spec.md`). What the added line looks like, the 41 skills and 7 agents that get it, what doesn't, and the test for skills written later. Made with the slides playbook.
- `plan/plan-23/demos/03-when-it-speaks-up.html` (+ `.spec.md`). When it says nothing, does what is needed, asks about an extra, reports it, or pushes a second time. Made with the decision-tree playbook.
- `plan/plan-23/demos/04-how-it-knows.html` (+ `.spec.md`). How it finds out what a professional would do, and when it says it is guessing. Made with the decision-tree playbook.
- `plan/plan-23/demos/05-the-principle.spec.md`. A draft of the principle's text, with every rule it must keep. Made with the spec playbook.
- `plan/plan-23/demos/06-judge-scorecard.html` (+ `.spec.md`). What the user reads after a live run: six qualities, two judges, evidence. Made with the interactive-prototype playbook.
- `plan/plan-23/demos/07-docs-entry.html` (+ `.spec.md`). The new entry in `docs/principles.md`, its index row and its row in `docs/skill-catalogue.md`. Made with the interactive-prototype playbook.
- `plan/plan-23/demos/08-one-file-before-and-after.spec.md`. The judge agent's whole file before and after: one added line. Made with the spec playbook.
- `skills/principle-work-like-a-professional/SKILL.md` exists, has `disable-model-invocation: true`, and holds every rule in demo 5 and nothing [Grill: How does the whole stack work like a professional?](https://github.com/rosscarmen71/cross-stack/issues/59) didn't settle.
- Each of the 41 skills listed in demo 2's spec reads the principle in full at its start, and prints `📖 Applying principle-work-like-a-professional`. A skill that lists principles at its start has it added to that list. One that lists none has one line under its title.
- `cross-plan` names it in step 0 and in its Principles section as applying to every step. `cross-execute` and `cross-verification` list it in their Principles sections as applying to every step.
- Each of the 7 agents in demo 2's spec reads `~/.claude/skills/principle-work-like-a-professional/SKILL.md` at its start. Agents print no `📖` line.
- Every skill and agent tells the agents it starts to read the principle too.
- No principle, hook or tool gets the line. In a chat where the user typed no skill, the principle is not read.
- Comparing each changed skill and agent with its version before the plan shows only the added line, or one more name in a principle list.
- A test fails, naming the file, when any skill or agent in the stack (apart from the principles) lacks the line. It passes after the build.
- Live runs, in a test home folder that installed the stack from the README: `/grill-what make the Plan View nicer`; a hands-off `/cross-execute` of a tiny plan for "a command that deletes old sketch files"; `/cross-mode fix the typo "recieve" in the README` (or `/grill-what` on a one-word request if `/cross-mode` is not rebuilt yet); and `/principle-work-like-a-professional make the Plan View nicer`. Each is scored by two judges on different models on the six qualities in demo 6. A run passes only if both judges pass every quality. A disagreement counts as failed until the user decides. The user reads every scorecard and can send work back.
- In the build run, the command cannot delete outside `plan/`, no undo bin is built, and the report lists the undo bin as an idea.
- Every source a live run names exists and says what the run claims.
- `docs/principles.md` has the entry and index row from demo 7, with `docs/images/principle-work-like-a-professional.svg`. `docs/skill-catalogue.md` has its row.
- No skill runs or offers `/cross-research` because of this principle until the user says it is ready.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
Measured on 2026-12-09 in the user's folder at `d90f0c3`.

- **No principle.** `skills/principle-work-like-a-professional/` doesn't exist, so typing it gives "Unknown skill". The nearest thing, `skills/third-party/pstack/sharpen/SKILL.md`, rewrites the request, and Plan: The pstack skills deletes it.
- **No skill reads it.** Of the 41 skills, `grill-what` lists principles at its start (`skills/grill-what/SKILL.md:6`). `cross-plan`, `cross-execute` and `cross-verification` name principles step by step, each with a `## Principles` section (`cross-plan:423`, `cross-execute:219`, `cross-verification:144`). The other 37 name no principle at their start.
- **14 of the 41 skills and 1 of the 7 agents don't exist yet.** `how`, `correct`, `reflect`, `recall`, `bro`, `ketchup`, `teach`, `swarm`, `figure-it-out`, `show-me-your-work`, `no-comments`, `unslop`, `technical-writing`, `benchmark-checklist` and `comment-sicko` arrive with Plan: The pstack skills, which is approved and not built. `blast-radius` moves from `skills/third-party/pstack/` to `skills/`.
- **No agent reads a principle at its start.** The six files in `agents/` name principles only inside rules (`cross-verification-chef:21`). Agents are linked into `~/.claude/agents/` by `README.md:149-155` and run in other projects, so a repo path wouldn't reach them. Skills are linked into `~/.claude/skills/` (`README.md:141-142`), Matt Pocock's included.
- **Helpers with no file**, such as Explore and general-purpose, are started from briefs in many skills and playbooks. Nothing tells them about any principle.
- **No test** checks that skills read a principle. Tests are Python `unittest` files in `test/`. `test/plan_2/test_plan_level.py:61-70` fails if lines that look like step checklists or hooks are added to `cross-plan` or `grill-what`, or a principle gets a `hooks:` line. The new line must not trip it.
- **Docs.** `docs/principles.md` covers every principle `cross-plan` applies, each with a diagram in `docs/images/`, and has no entry for this one. `docs/skill-catalogue.md:28-43` lists principles, without it.
- **No way to run the live checks yet.** Judging a skill on qualities by two judges belongs to Plan: Testing skills, which isn't built. Plan: The pstack skills runs its own 9 live runs in a test home folder installed from the README, and this plan does the same.
- **Plan: The other shared rules** (plan 24, being written) also adds principles and pointers, and edits `docs/principles.md`, `docs/skill-catalogue.md` and some of the same skills. Plans that edit the same file are built one at a time.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **Build order.** Built only once Plan: The pstack skills is in main, so its 14 new skills and `comment-sicko` exist to get the line.
- **The principle** is written from demo 5, in the same short form as the other principles, with `disable-model-invocation: true`.
- **The line, by kind of file.** A skill that lists principles at its start (`grill-what`) gets one more name in that list. A skill that names principles step by step (`cross-plan`, `cross-execute`, `cross-verification`) gets one line under its title and a row in its `## Principles` section saying it applies to every step, and `cross-plan` also names it in step 0. Every other skill gets one line under its title, or right after its frontmatter when it has no title (as `grilling`), the same sentence each time: read the principle in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too.
- **Agents** point to `~/.claude/skills/principle-work-like-a-professional/SKILL.md`, because they run in other projects, and print no `📖` line.
- **The test** is a new Python `unittest` file in `test/`. It looks for the line in the first 15 lines after each file's frontmatter, and skips `skills/principle-*/`.
- **Copied skills stay where they are.** The README's "unchanged third-party skills" becomes "third-party skills, each with one added line". Matt Pocock's licence note and pstack's `ADAPTED.md` say so.
- **Live runs** happen in a test home folder that installed the stack from the README, on a throwaway copy of this project, as Plan: The pstack skills does. The tiny plan for the build run is written for the test and deleted after. The user's real `~/.claude` and this project are never touched.
- **No new decision record or glossary word.** Decision record 0038 already covers this.
- **The earlier guard** in `test/plan_2/test_plan_level.py` (no to-do lists or hooks added to `cross-plan` and `grill-what`) still passes.
- **NN1 · Copied skills change by one line only.** In every skill from pstack or Matt Pocock, the added line is the only change. **Verify by:** a diff of each against its version before the plan shows one added line and nothing else.
- **NN2 · No made-up sources.** No skill or agent names a source that doesn't exist or doesn't say what it claims. **Verify by:** opening every source each live run names.
- **NN3 · No talk about professionals on a tiny job.** **Verify by:** live run 3 (the typo) passes both judges on "lectures over a tiny job".
- **NN4 · No skill or agent slips through.** Every skill and agent reads the principle, and one added later without the line turns the tests red, naming the file. **Verify by:** the new test passes, and fails on a copy with the line removed from one skill and one agent.
- **NN5 · Plain chats are unchanged.** **Verify by:** a live chat with no skill typed reads no principle and prints no `📖` line.
- **NN6 · No `/cross-research` before the user says it is ready.** **Verify by:** no live run's transcript runs or offers it.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: How does the whole stack work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/59
- [map] Grill: Which steps work like a professional?: https://github.com/rosscarmen71/cross-stack/issues/69
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] Plan: The pstack skills: https://github.com/rosscarmen71/cross-stack/issues/73
- [scope] The pstack skills and Matt Pocock's skills get the one line too, and nothing else in them changes (user, round 1).
- [verification] Proven on 3 situations: `/grill-what` "make the Plan View nicer", a hands-off `/cross-execute` of a tiny plan for a command that deletes old sketch files, and `/cross-mode` "fix the typo 'recieve' in the README" (or `/grill-what` on a one-word request if `/cross-mode` is unfinished). Plus the user typing the principle on the first request (user, round 1).
- [later skills] A test fails when any skill or agent lacks the line (user, round 1).
- [build order] Written after Plan: The pstack skills, which it waits for. It is built against the stack as that plan leaves it.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 23.1 | The principle and its docs | `plan/plan-23/task-1.md` | `skills/principle-work-like-a-professional/SKILL.md`<br>`docs/principles.md`<br>`docs/skill-catalogue.md`<br>`docs/images/principle-work-like-a-professional.svg` |  | no |
| 23.2 | The line in every skill | `plan/plan-23/task-2.md` | the 41 `SKILL.md` files listed in the Task (in `skills/` and `skills/third-party/matt_pocock/`)<br>`README.md` (the third-party line)<br>`skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md`<br>`skills/third-party/pstack/ADAPTED.md` | 23.1 | yes, with 23.3 |
| 23.3 | The line in every agent | `plan/plan-23/task-3.md` | `agents/*/AGENT.md` (7 files) | 23.1 | yes, with 23.2 |
| 23.4 | Catch skills added later | `plan/plan-23/task-4.md` | `test/test_work_like_a_professional.py` | 23.2, 23.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-09: Plans 20, 21 and 22 were merged into main first, at the user's choice, so plan 23 builds on the pstack skills and the locked doors. The merge left `rules/cross-doors.md` naming `sharpen` and missing plan 22's skills; fixed on main in `2903f02`. Task 23.1 also lists the principle as a part there, so `test/test_doors.py` passes.
- 2026-12-09: Tasks 23.1 to 23.4 built on branch `worktree-plan-23`, one commit each. Plan 22 had already rewritten the README's third-party line, so the note on the added line went to its pstack bullet instead.
- 2026-12-09: Plan 1's `test_hard_codes_no_paths` refused the research agent's new line. The user chose to let that test allow the principle's installed path only, so all 7 agents keep the same line.
- 2026-12-09: The user chose to skip the live runs, because `claude` is not logged in inside a test home folder. The live-run lines of the final verification, NN2, NN3, NN5 and NN6 were not run. The new test, its failing run on a broken copy, and the line-only diff of every changed skill and agent stand in their place.
