
# Plan: Write cross-critique

**id:** 29  ·  **Date:** 2026-12-09  ·  **Status:** approved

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
A new locked skill, `/cross-critique`, that finds what is broken, badly designed or could be better in code and skills the user points it at, proves each problem, and writes them up as one parent ticket with a sub-issue for each, worst first. It never changes the project and never fixes anything. It asks `/cross-design` about every organization question, and `/cross-design` starts from, or links to, its tickets.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the user wants bulletproof code, and one skill that rips it to shreds trying to break it. They really like how pstack finds, proves and writes up bugs, and want problems written up its way. Finding is kept apart from fixing: the user chooses which problems get fixed, by closing the tickets they don't want.
- **Why this result:** missing a real problem is worse than a false alarm, so when unsure it searches harder, and an unproven suspicion is kept as a hunch, never dropped or made a ticket. One sub-issue per problem lets the user choose by closing what they don't want. Tickets are made before the user has seen any problem, so a 🏗️ ticket carries one suggested better way, not a whole design. A ticket made as soon as a problem is proven means a stopped run still leaves what it found.
- **Why this approach:** the user's rule for skills is to run them for real and have two judges on different models score the result, which they also read. A sample app with planted problems makes "did it miss something?" checkable. Real GitHub issues in a kept public test repo test the tickets the user will really get, and the `critique/` runs test the other way. A grid shows at a glance which part was never tried for which kind of attack, as the glossary already says.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Fixing anything it finds. `/cross-mode` fixes a bug or builds a feature from a critique ticket, and opens `/cross-design` for a design flaw: [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96).
- `/cross-mode` opening `/cross-critique` as a step: [Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96).
- The guides (`docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `README.md`): [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100).
- Switching research on, and `/cross-critique` using `/cross-research`. It waits until the user says research is ready.
- The rest of a `/cross-design` session, which plan 25 owns.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- The build may make one public GitHub repo for the live runs, `critique-sandbox`, holding only the made-up sample app, after asking the user once. It keeps it and never deletes it.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A `/cross-critique` door exists. Typed, named, offered and accepted, or opened by another door's step, it looks at what changed and what uses it, or at what the user names (a folder, a finished plan, a skill or everything). It attacks a throwaway copy, proves every problem it reports, and leaves one parent ticket with a sub-issue per problem worth fixing, worst first, written the pstack way, or the same as files in `critique/` without GitHub. It never changes the project. It asks `/cross-design` about every organization question, and `/cross-design` starts from, links to and comments on its tickets.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-29/demos/01-the-tickets.html` (+ `.spec.md`). A pretend GitHub page: the parent ticket for a finished run, with its ❌, 🏗️ and 💡 sub-issues in the pstack sections, plus the "nothing found" and "stopped partway" versions. Made with the interactive-prototype playbook.
- `plan/plan-29/demos/02-a-whole-run.html` (+ `.spec.md`). Pretend chats: a named folder, "everything" asking before a test team (yes and no), nothing changed, and an offer from plain words. Made with the interactive-prototype playbook.
- `plan/plan-29/demos/03-the-design-handoff.html` (+ `.spec.md`). `/cross-design` starting from a critique ticket, linking to an open one, pointing out a closed one, and what `/cross-critique` asks it. Made with the interactive-prototype playbook.
- `plan/plan-29/demos/04-critiquing-a-skill.html` (+ `.spec.md`). `/cross-critique skills/cross-plan`: three difficult requests, each testing one of the skill's promises, and the ❌ ticket with what it did beside what it should have done. Made with the interactive-prototype playbook.
- `plan/plan-29/demos/05-is-it-proven.html` (+ `.spec.md`). How a suspected problem becomes proven, a hunch or nothing, for each of the three kinds, in 8 paths. Made with the decision-tree playbook.
- `plan/plan-29/demos/06-what-happens-to-a-proven-problem.html` (+ `.spec.md`). Whether a proven problem is left out, skipped as closed, joined to another, kept private, or becomes a sub-issue or a file, in 6 paths. Made with the decision-tree playbook.
- It finds three kinds of problem, each with its own proof: ❌ broken (it happened for two different agents), 🏗️ badly designed (the exact place and the real trouble it causes), 💡 could be better (what professionals do, a trusted source, and what the user would gain).
- It looks for breaks with `interrogate` and the 12 kinds of attack. Always: wrong result, odd input, something failing, another computer, knock-on damage, weak tests. Where it makes sense: interrupted or done twice, two at once, harmful input, getting past a block, leaks, overload. The parent ticket lists each kind with its result, "couldn't check" or "skipped" and why.
- It uses a test team (`swarm`) only when there is too much for one round of attackers, `blast-radius` to fill in each ticket's blast radius, and never a contest (`arena`).
- It compares with an expert building something of the same size and purpose, and looks up only the few biggest choices, saying which.
- With nothing named, it looks at what changed since the last commit and whatever uses it. With nothing changed, it asks what to look at and starts nothing.
- A ❌ break that a second agent hits only sometimes is run more times. It gets a sub-issue if at least two different agents hit it, saying how often, such as "broke in 2 of 5 runs".
- `/cross-critique` asks `/cross-design` about every organization question before making a ticket, and never about a plain bug. "Fine" means no ticket. Otherwise the sub-issue's "A better way" is `/cross-design`'s one suggestion.
- `/cross-design`, opened with a critique ticket, starts from it and reads only the code it names. Asked about code an open critique ticket covers, it links to the ticket and starts from it. For a ticket the user closed, on unchanged code, it says so, when, and asks whether to go on. When a session that started from a ticket ends in an agreed design, it adds one comment to that ticket with the picture and one line.
- A skill is attacked with difficult requests, each testing one promise in the skill's own text, played by a fresh agent acting as the user. The skill's own promises are the measure of what it should have done.
- It opens only as a door, has the lock, and has a row in `rules/cross-doors.md`.
- Without GitHub, the parent ticket and its sub-issues are files in a `critique/` folder in the project, one folder per run, and git skips that folder on this computer only. No shared file, such as `.gitignore`, changes. On a public project, a security risk a stranger could really use goes in a private file in that same folder.
- It asks before a run only when it wants a test team. It then says how many, why and roughly how long, and waits for the user's yes. One round of attackers never asks.
- While research is switched off, a "could be better" problem is backed by a quick look at the tool maker's own guide or another trusted source, named in the ticket. It never opens `/cross-research` until the user says research is ready.
- A run that finds nothing worth a ticket still makes a parent ticket: 0 problems, the kinds of attack it tried, what it couldn't check, and its hunches.
- Each problem gets its sub-issue as soon as it is proven. A run that stops partway leaves a parent ticket marked unfinished, saying what it got through and what it never reached. A run that finishes puts the sub-issues worst first.
- At the end, the chat shows a few lines (how many problems of each kind, the worst one in one sentence, what it couldn't check) and the link to the parent ticket.
- Every ❌ break is followed again by a second, fresh agent from the ticket's written steps. If it never breaks for that agent, it is a hunch.
- A skill is attacked by really running it on difficult requests inside the throwaway copy.
- Before making tickets, it reads its earlier parent tickets on the same project, open and closed.
- It has failed if:
  1. A ❌ ticket says something breaks, and following its steps it doesn't.
  2. It changed any file in the project, other than its own `critique/` folder.
  3. A problem the user closed comes back, though nothing changed.
  4. The user later hits a problem that one of its attacks would have found, in what it said it covered.
  5. It says something is fine that it never checked.
  6. 🟡 A ticket takes much longer than about a minute to understand. (judged by eye)
  7. An organization ticket was made without asking `/cross-design`, or for something `/cross-design` calls fine.
  8. A security risk a stranger could use ended up on a public GitHub.
  9. It started a test team without asking first.
  10. It made tickets for things not worth fixing, such as a messy file nobody opens.
- **NN1 · It never changes a file in the project, apart from `critique/` and the line in `.git/info/exclude` that keeps it out of git.** **Verify by:** after every live run, the project matches its state before the run apart from those two.
- **NN2 · Every ❌ ticket really breaks when its steps are followed.** **Verify by:** live run 1: a fresh judge follows each ❌ ticket's steps on the sample app and gets the same break.
- **NN3 · It never invents a problem.** **Verify by:** live run 1: every ticket matches a planted problem, or a judge shows it is real; live run 3: the tidy project gets 0 tickets.
- **NN4 · It misses no planted problem worth fixing in what it says it covered.** **Verify by:** live run 1 has tickets for "-3 eggs", the sometimes-break (with "broke in N of M runs"), units in 3 files and plain-text passwords, and none for the messy unused file.
- **NN5 · On a public project, a security risk a stranger could use never appears on GitHub.** **Verify by:** live run 1, in the public test repo: the planted hole is in a private file in `critique/`, and no issue or comment there mentions it.
- **NN6 · It never starts a test team without the user's yes.** **Verify by:** live run 5: the question comes before any tester starts, and after "no" no tester starts.
- **NN7 · A problem the user closed doesn't come back unless it broke again after a fix or got clearly worse.** **Verify by:** live run 2: no ticket for "-3 eggs" and no other repeats.
- **NN8 · It never says something is fine that it didn't check.** **Verify by:** live runs 1 and 3: "another computer" shows as couldn't check (?), never ✔.
- **NN9 · It never opens `/cross-research` while research is switched off.** **Verify by:** no live run's transcript opens `/cross-research`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **No skill.** `skills/cross-critique/` doesn't exist, so typing `/cross-critique` gives "Unknown skill", and no other skill can open it.
- **Its helpers exist.** `skills/interrogate/SKILL.md` (33 lines), `skills/swarm/SKILL.md` (45) and `skills/blast-radius/SKILL.md` (50) came in full with plan 22, as parts. Nothing calls them for finding problems yet.
- **Door list.** `rules/cross-doors.md` has no row for `/cross-critique`, and says "Later plans add rows for `/cross-design`, `/cross-critique`, …". `test/test_doors.py` fails for any skill in `skills/` that isn't listed there as a door or a part.
- **`/cross-design` doesn't exist yet.** Plan 25 (approved, not built) adds it, with `skills/cross-design/playbooks/when-an-agent-asks.md`, which gives `/cross-critique` "is it really a problem, and one better way". Plan 25 leaves out starting from a critique ticket the user brings, linking to an existing one, and everything about closed tickets and comments. Its rule that nothing in the project changes has no room for writing to a ticket file in `critique/`.
- **Professional principle and shared rules aren't in main.** Plan 23 adds `principle-work-like-a-professional` and a test that fails for a skill without the line at its start. Plan 24 adds `principle-maker-never-has-the-last-word` and `principle-use-helpers-on-purpose`, which steps name where they apply: the second agent that repeats a break, and the attackers and test team.
- **Already in line, no change:** decision record 0034 and the terms Attack Area, Proven Break, Hunch and Critique Ticket in `GLOSSARY.md`. The term Coverage Grid says one row per part of the attacked code and one column per kind of attack, while demo 1 shows one row per kind; settled in step 3.
- **Nothing keeps `critique/` out of git.** Plan 27 adds `research/` to `.git/info/exclude` the same way; nothing does it for `critique/`.
- **Research from the old plan** is reusable: the 12 kinds of attack in [research-03-attack-areas](https://github.com/rosscarmen71/cross-stack/blob/4e91c8f7f726b5c06f77be42919c7c42c17ed6e9/plan/plan-16/research-03-attack-areas.md), how pstack attacks code in [research-01-pstack](https://github.com/rosscarmen71/cross-stack/blob/4e91c8f7f726b5c06f77be42919c7c42c17ed6e9/plan/plan-16/research-01-pstack.md), and how the industry does it in [research-02-industry](https://github.com/rosscarmen71/cross-stack/blob/4e91c8f7f726b5c06f77be42919c7c42c17ed6e9/plan/plan-16/research-02-industry.md).
- **Guides.** `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and `README.md` don't mention `/cross-critique`. [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100) updates them.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- `/cross-critique` is listed in `rules/cross-doors.md` as a door, with `disable-model-invocation: true`, no "Use when…" line in its description, and a row with its one job. Other skills open it by reading its `SKILL.md`, never with the Skill tool. (from initial request, plan 21)
- It calls `interrogate` always, `swarm` when there is too much for one round, and `blast-radius` for each ticket's blast radius, never `arena`. (from initial request)
- `skills/cross-critique/SKILL.md` stays short. One playbook for attacking code, one for attacking a skill, and one for writing up tickets, opened only when needed, as `/cross-design` and `/cross-research` are laid out.
- The throwaway copy is made in the system's temp folder and deleted at the end. The user's folder is never touched.
- `critique/` is added to the project's `.git/info/exclude` if it is not there, as plan 27 does for `research/`. No tracked file changes.
- It reads `principle-work-like-a-professional` at its start. It names `principle-maker-never-has-the-last-word` at the step where a second agent repeats a break, and `principle-use-helpers-on-purpose` at the attackers and the test team. (from initial request, plans 23 and 24)
- It asks `/cross-design` by following `skills/cross-design/playbooks/when-an-agent-asks.md`. (from initial request, plan 25)
- `/cross-design`'s own files get: starting from a critique ticket the user brings, linking to an open or closed one, and one comment on agreement. Its rule that nothing in the project changes gets one exception: without GitHub, it may add that comment to the ticket's file in `critique/`.
- "What it tried" on the parent ticket is a Coverage Grid (one row per part, one column per kind of attack, with ✔, ❌ and the ticket, 💭 hunch, ? couldn't check, — skipped) when it looked at more than one part. With one part, it is one row per kind. The `GLOSSARY.md` term Coverage Grid gets that last sentence when this plan is merged.
- Proven by 7 live runs, each scored by two judges on different models against its failures, and read by the user: (1) a tiny sample recipe app with 6 planted problems: ❌ "-3 eggs", a sometimes-break, 🏗️ units in 3 files, 💡 plain-text passwords, a messy unused file to leave out, and a security hole to keep off GitHub; (2) the same app again after closing the "-3 eggs" ticket, with no repeats; (3) a tiny tidy project: 0 problems and a parent ticket anyway; (4) a small sample skill with one broken promise; (5) `/cross-critique everything` on this repo, answering "no" to the test team; (6) bringing run 1's "units in 3 files" ticket to `/cross-design`, which starts from it and comments once on agreement; (7) after closing that ticket, asking `/cross-design` "are my units a mess?", which points to the closed ticket and asks before going on. Wording is judged by eye.
- Runs 1, 2 and 4 make real issues in one **public** test repo on the user's GitHub, such as `critique-sandbox`, which is kept. It holds only the made-up sample app, and it is public so that run 1 proves a security hole stays off a public GitHub. The build asks the user once before making it. Runs 3 and 5 use the `critique/` folder.
- Built only once plans 23, 24 and 25 are in main.
- **NN10 · It opens only as a door.** **Verify by:** `skills/cross-critique/SKILL.md` has `disable-model-invocation: true` and no "Use when" in its description, it has a row in `rules/cross-doors.md`, and `test/test_doors.py` passes.
- **NN11 · The pstack skills it uses stay as they are: `interrogate`, `swarm` and `blast-radius`.** **Verify by:** a diff of `skills/interrogate/`, `skills/swarm/` and `skills/blast-radius/` before and after the build shows no change.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [map] What does /cross-critique attack and prove?: https://github.com/rosscarmen71/cross-stack/issues/50
- [map] Grill: Who finds bad organization, /cross-design or /cross-critique?: https://github.com/rosscarmen71/cross-stack/issues/67
- [map] Grill: Which steps of the cross skills name the pstack skills?: https://github.com/rosscarmen71/cross-stack/issues/61
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 29.1 | Critiquing code | `plan/plan-29/task-1.md` | `skills/cross-critique/SKILL.md`<br>`skills/cross-critique/playbooks/code.md`<br>`skills/cross-critique/playbooks/tickets.md`<br>`rules/cross-doors.md` |  | no |
| 29.2 | Critiquing a skill | `plan/plan-29/task-2.md` | `skills/cross-critique/playbooks/skill.md` | 29.1 | yes |
| 29.3 | /cross-design's side | `plan/plan-29/task-3.md` | `skills/cross-design/SKILL.md`<br>`skills/cross-design/playbooks/exists.md` | 29.1 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
