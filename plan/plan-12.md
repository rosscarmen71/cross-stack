
# Plan: Create the cross-map skill

**id:** 12  ·  **Date:** 2026-12-03  ·  **Status:** in progress

**depends-on plans:** 4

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
Create the `/cross-map` skill, the user's own version of Matt Pocock's Wayfinder, changed only where the user's skills or decisions need it: it charts an effort with too much undecided for one chat as a map of decision tickets on the project's issue tracker, and works through them one ticket per chat (grill, prototype, research, plan or errand) until the way to the destination is clear, usually ending in one or more approved `/cross-plan` plans that link back to the decisions they came from.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user's ideas are too big for one plan.
- **Why this result:** The user wants it to follow how Wayfinder works as much as possible, adapted to their own skills.
- **Why this approach:** No reason given.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Any change to `/cross-plan`, its Plan View, or `/cross-research`.
- Building `/cross-prototype` (plan 4), and routing from `/cross-mode` (plan 13 rules it out).
- A page of its own for showing a map: the issue tracker shows it.
- Starting `/cross-execute`: the user always starts it.
- The redesign of the Verification Layer itself (plan 14). It is only sample data in the demos.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Never install the new skill or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- Every test uses a throwaway project. Never test on the real `plan/` folder, because making a map from an existing plan sets that plan to `discarded`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
You type `/cross-map` with a rough idea or an existing plan. After a short grill, cross-map decides whether there is too much undecided for one chat. If so, it charts a map of decision tickets on the project's issue tracker, starts the research, and stops. In a new chat each time, you give `/cross-map` the map, and it works one ticket with you directly, records the answer and stops. When everything is decided, each plan is written with `/cross-plan` in its own chat and links back to its decisions. Cross-map never writes product code.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
Demos, each with its spec file beside it (`<name>.spec.md`):
- `plan/plan-12/demos/01-cross-map-start.html` (decision-tree): what each input does. An idea or an existing plan gets a short grill and then a map or no map, and a map gets one ticket worked.
- `plan/plan-12/demos/02-cross-map-drive.html` (decision-tree): what one chat does with a map: take one ticket, work on it with you, record how it ended, and stop.
- `plan/plan-12/demos/03-cross-map-sessions.html` (decision-tree): what each of the five session types does and leaves behind, including when you stop or do not decide.
- `plan/plan-12/demos/06-cross-map-journey.html` (slides): one example from the typed idea to approved plans.
- `plan/plan-12/demos/07-cross-map-chat.html` (slides): the whole chat of one grill ticket.
- `plan/plan-12/demos/08-cross-map-map-file.spec.md` (spec): the map and a ticket as written, on GitHub and as local files.

Rules for starting:
- The input is a rough idea (a few words or more), one existing plan from `plan/`, or a map, with or without one of its tickets. With no input, cross-map asks for an idea or a map and does nothing else.
- For an idea and for an existing plan alike, cross-map first grills for the destination, then across the whole effort for what is still undecided. Only then does it decide whether a map is needed. It never takes the user's word, or a plan's existence, as proof of size.
- A map is needed when too much is undecided for one chat. A lot of work with nothing left to decide needs no map. When no map is needed, cross-map says so, asks how the user wants to proceed, and leaves an existing plan unchanged.
- An existing plan's goal is the starting point for the map's destination, and the plan is set to `discarded` only once the map is made.
- Charting leaves a destination, notes, an empty "decisions so far", the fog ("not yet specified"), out of scope, and a ticket for every question that can be stated exactly, with its blocking. There is no limit on the number of tickets. It starts every unblocked research ticket in the background, resolves no other ticket, and stops. A blocked research ticket starts when it is unblocked.

Rules for working a map:
- One ticket per chat, except research. The user talks directly to the agent working the ticket. The user may name a ticket; otherwise cross-map takes the first takeable one in map order. The user may work several tickets at once in separate chats.
- A ticket is claimed before any other work, and other chats skip a claimed ticket.
- When a map is opened and has claimed tickets, cross-map lists them and asks which to free up. It never frees one without the user's answer.
- Every session follows the map's Notes, including the skills they name.
- There are exactly five session types: grill, prototype, research, plan and errand. An errand is real-world work that must happen before a decision can be made. 🟡 (agreed, but unsure) The name "errand", used in place of Wayfinder's "task".
- A research ticket finds facts and closes without the user. The decision that rests on it is a separate ticket. If research fails, cross-map says so and asks whether to retry.
- A prototype ticket runs `/cross-prototype`: different ways to do something, which the user picks from and revises. That skill decides how many. The ticket closes only when the user says the result is right.
- A plan ticket runs `/cross-plan` on a part of the map that is ready to plan, and closes when the user approves the plan.
- A ticket that needs the user closes only on their answer. One left undecided stays open with its notes kept.
- A ticket's question should fit one chat of about 100K tokens, and is split when it looks bigger. This is a guideline: nothing is cut off when a chat runs over, and plan tickets are exempt.
- Closing a ticket records the answer in the ticket and adds one line to "decisions so far". A lasting grill decision also gets an ADR or glossary entry.
- A new question that comes up goes to "out of scope" if it is past the destination, to the fog if it cannot be stated exactly yet, and otherwise becomes a ticket. Cross-map adds it without asking. Fog that has become exact becomes tickets in the same way.
- When the current ticket cannot be decided without a new one, it goes back to waiting on that ticket with its notes kept.
- A ticket that turns out to be past the destination is closed and listed under "out of scope", never under "decisions so far".
- When the user says a decision was wrong, cross-map reopens it and shows every decision that relied on it. It is decided again in its own chat, and then cross-map asks about each decision that relied on it whether it still holds, and reopens it if not. When it is unclear which decision is meant, it asks. If this comes up while another ticket is being worked, that ticket carries on unless it relied on the reopened decision, and then it waits.
- A ticket that stops mattering is closed with the reason.

Rules for finishing:
- The destination can be a plan, a decision, an ADR or a change. Usually it is one or more plans. A decision or an ADR ends in a summary with links and no plan. A change is handed to `/cross-plan`.
- When everything is decided, cross-map adds one plan ticket for each plan the map needs. Each is written in its own chat and links back to the decisions it came from.
- When the plans are approved, cross-map reminds the user to open a new chat for `/cross-execute`.

Rules throughout:
- Maps and tickets are shown by name, never by number alone.
- Cross-map works in any project that uses the cross skills.
- Grilling asks in rounds, each question with a recommended answer.
- **Non-negotiable:** cross-map never writes product code, and a map's Notes cannot allow it. **Verify by:** in a chat where `/cross-map` was started, an edit to product code is blocked, and the message says to open a new chat to build.
- **Non-negotiable:** the agent never answers its own questions, picks a prototype, or closes a ticket that needs the user. **Verify by:** a test session with no answer from the user leaves the ticket open.
- **Non-negotiable:** nothing is deleted: closed tickets and the old answers of reopened decisions stay. **Verify by:** reopen and re-decide a ticket; the old answer is still in it.
- **Non-negotiable:** only the user can start cross-map, by typing it. **Verify by:** `disable-model-invocation: true` in its frontmatter.
- **Non-negotiable:** cross-map commits and pushes only research and prototype files, each to a branch that is never merged, and never opens a PR. **Verify by:** after a session, the user's branch and its `git log` are unchanged, and the pushed branch holds only those files.
- The example passes: `/cross-map` on a real big effort the user picks when the skill is built (not the Verification Layer redesign, which plan 14 already covers), worked until every ticket is closed, ends in approved `/cross-plan` plans that link back to their decisions.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **No skill.** `skills/cross-map/` is an empty folder. There is no `SKILL.md`, no session playbooks and no map or ticket template.
- **No tracker instructions.** Wayfinder relies on a tracker doc that says how maps, tickets, blocking and claims are stored. This project has none (`docs/agents/` does not exist). Its GitHub repo is public, has issues turned on, and has no labels for maps (checked 2026-12-07).
- **`/cross-plan` cannot be started by an agent.** Its frontmatter has `disable-model-invocation: true` (`skills/cross-plan/SKILL.md:4`), and `docs/picking-a-skill.md:22` says only you can start it. A plan ticket needs it.
- **No link from a plan to a map.** `skills/cross-plan/templates/plan.md` has no place to record the map decisions a plan came from.
- **No block for a skill's own chat.** The existing hooks are run from an agent's frontmatter. The Claude Code docs say a skill's frontmatter can run one too, until the user leaves or clears the chat. They do not say whether it reaches agents started from that chat.
- **No prototype skill on `main`.** `skills/cross-prototype/` is empty. Plan 4 builds it and is `paused`.
- **`/cross-research` exists** and can be called by another skill with a `Caller:` line (`docs/picking-a-skill.md:23`).
- **No glossary terms.** `GLOSSARY.md` does not define map, ticket, destination, frontier, fog or errand.
- **Docs do not mention it.** `README.md`, `docs/skill-catalogue.md` and `docs/picking-a-skill.md` have no cross-map entry. The README's install loop links every skill folder that has a `SKILL.md`, so it needs no change.
- **Rules other plans add.** Plan 8 (`approved`) will require every new cross skill to carry the deep-modules header and push. Plan 13 (`writing in progress`) says `cross-mode` does not route to cross-map.


> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- Follow `skills/third-party/matt_pocock/wayfinder/SKILL.md` wherever this plan does not say otherwise.
- One playbook per session type in `skills/cross-map/playbooks/` (grill, prototype, research, plan, errand). `SKILL.md` holds only starting, charting and working a map, and a session reads only its own type's playbook. (from initial request, confirmed)
- Maps live in the project's GitHub Issues: the map is an issue, its tickets are sub-issues, blocking uses GitHub's own dependencies, and a claim assigns the ticket to the user. Open tickets are not listed in the map's text. A project with no tracker uses local Markdown files. Cross-map creates the labels it needs.
- The user accepts that maps in a public repo are public, and that two chats starting at the same instant could claim the same ticket.
- Research and prototype files are pushed to their own branches, linked from the ticket and never merged, as Wayfinder does.
- A plan ticket opens `skills/cross-plan/SKILL.md` and follows it. The user approved this as an exception to that skill's `disable-model-invocation: true`, only for plan tickets on a map the user started. The setting itself stays.
- Prototype tickets run `/cross-prototype`. This plan waits for plan 4 and has no prototype method of its own.
- Research tickets run `/cross-research`. Nothing runs it until the user says it is ready.
- A hook in the skill's own frontmatter blocks edits to product code. It stays on for the rest of the chat, so `/cross-execute` needs a new chat, and the user is reminded of that. Whether it reaches agents started from the chat is tested before anything relies on it.
- A plan links back to its decisions with lines in its `context` section, such as `- [map] <ticket name>: <link>`. `/cross-plan` and its template are not changed.
- **Non-negotiable:** `/cross-plan` and `/cross-research` stay unchanged by this plan. **Verify by:** the plan's own diff shows no change under `skills/cross-plan/` or `skills/cross-research/`.
- The build adds Map, Ticket, Destination, Frontier, Fog and Errand to `GLOSSARY.md`, and one ADR on why maps live in the issue tracker while plans are local files.


> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [how] Cross-map is the user's own version of Matt Pocock's Wayfinder skill (`skills/third-party/matt_pocock/wayfinder/SKILL.md`).
- [what] The user expects to make many decisions about what cross-map looks like and how it works.
- [what] The user is unsure whether a research session is just a call to `/cross-research` or a mix of grilling and `/cross-research`. Settled 2026-12-07: research only, and the decision is a separate ticket.
- [how] The user expects a lot of looking into things before these decisions are made.
- [what] Cross-map should function the way Wayfinder does; the user pointed to Matt Pocock's YouTube video on Wayfinder as the reference for how it works.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 12.1 | Map and ticket formats | `plan/plan-12/task-1.md` | `skills/cross-map/templates/map.md`<br>`skills/cross-map/templates/ticket.md`<br>`skills/cross-map/trackers/github.md`<br>`skills/cross-map/trackers/local.md` |  | yes |
| 12.3 | Product code block | `plan/plan-12/task-3.md` | `agents/hooks/guard-cross-map.py` |  | yes |
| 12.4 | Session playbooks | `plan/plan-12/task-4.md` | `skills/cross-map/playbooks/grill.md`<br>`skills/cross-map/playbooks/prototype.md`<br>`skills/cross-map/playbooks/research.md`<br>`skills/cross-map/playbooks/plan.md`<br>`skills/cross-map/playbooks/errand.md` | 12.1 | yes |
| 12.5 | The skill | `plan/plan-12/task-5.md` | `skills/cross-map/SKILL.md` | 12.1, 12.3, 12.4 | yes |
| 12.6 | Docs, glossary and ADR | `plan/plan-12/task-6.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`GLOSSARY.md`<br>`docs/adr/*-maps-live-in-the-issue-tracker.md` | 12.5 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-07: the user approved the plan as it stands and asked to build it now, before plan 4 is done. Prototype tickets wait until `/cross-prototype` is on `main`. Built with pstack's `/poteto-mode` on `cross/plan-12`, not with `/cross-execute`.
- 2026-12-07: the Sub-plans and their specs still described the design before commit 96a0f27 (`map.py`, the map page, `cross-map-chef`). They were changed to match this plan. Task 12.2, the map page, is `discarded`.
- 2026-12-07: tested on Claude Code 2.1.197: a hook in a skill's frontmatter blocks the chat's own edits, and does not reach agents started from that chat. `SKILL.md` passes the rule on to them as an instruction.
- 2026-12-07: the GitHub side was tested in a private throwaway repo, `Test-Map-Skill`. Found and fixed: GitHub's ticket list can be a few seconds behind a change, so a ticket is read directly before it is taken. The list command is now one that Claude Code's permission check can approve.
- 2026-12-07: the sections "Chart the map", "Tickets", "Ticket Types", "Fog of war" and "Out of scope" had been shortened or left out of `SKILL.md`. The user asked for them back, in Wayfinder's own words except where they clash with this plan. The user also confirmed Wayfinder's rule that out-of-scope work never becomes a ticket on the same map: it returns only as a new map.
