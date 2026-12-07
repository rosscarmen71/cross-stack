
# Plan: Create the cross-map skill

**id:** 12  ·  **Date:** 2026-12-03  ·  **Status:** approved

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
Create the `/cross-map` skill, the user's own version of Matt Pocock's Wayfinder: it charts an effort too big for one session as a map of decision tickets in `plan/`, shown in the Plan View, and works through them one session at a time (grill, prototype, research, plan or errand) until the way to the destination is clear, usually ending in one or more approved `/cross-plan` plans that link back to the decisions they came from.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user's ideas are too big for one plan.
- **Why this result:** No reason given.
- **Why this approach:** No reason given.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Any change to `/cross-plan`, its Plan View, or `/cross-research`.
- Building `/cross-prototype` (plan 4), and routing from `/cross-mode` (plan 13 rules it out).
- Keeping maps as GitHub issues.
- The `Walk the map` bar and chat strip of the Plan View demo: they are demo controls.
- The redesign of the Verification Layer itself (plan 14). It is only sample data in the demos.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Never install the new skill, agent or hook into `~/.claude`. The README explains how, and the user runs it when ready.
- Every test uses a throwaway project. Never test on the real `plan/` folder, because the "too-big plan" path sets a plan to `discarded`.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
You type `/cross-map` with a rough idea, or with one existing plan that is too big. Cross-map charts a map of decision tickets in `plan/`, shown in the Plan View, and then drives it from your chat: a fresh agent works each ticket as a grill, prototype, research, plan or errand session, every decision is yours, and any decision can be reopened by saying so. When every ticket is closed, the final plan step turns the map into `/cross-plan` plans that link back to the decisions they came from. No session ever writes product code.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
Demos, each with its spec file beside it (`<name>.spec.md`):
- `plan/plan-12/demos/01-cross-map-start.html` (decision-tree): what each input does. A rough idea lists the unfinished maps and continues one or charts a new one, a clear idea gets no map, and a too-big plan becomes a map.
- `plan/plan-12/demos/02-cross-map-drive.html` (decision-tree): one pass of driving a map. Reopen a decision, work the next takeable ticket, say what it is waiting for, or finish.
- `plan/plan-12/demos/03-cross-map-sessions.html` (decision-tree): what each of the five session types does and leaves behind, including when you stop or do not decide.
- `plan/plan-12/demos/04-cross-map-plan-view.html` (interactive-prototype): the map as a page of the Plan View, with ticket states, a detail panel, a list and graph view, and a 10-step walk.
- `plan/plan-12/demos/05-cross-map-walk.webm` (video): the same walk recorded, showing the frontier move, fog graduate, a decision reopen, and the final plans.
- `plan/plan-12/demos/06-cross-map-journey.html` (slides): the Verification Layer example from the typed idea to approved plans, one slide per session type.
- `plan/plan-12/demos/07-cross-map-chat.html` (slides): the chat of one research session, from claim to closed ticket.
- `plan/plan-12/demos/08-cross-map-map-file.spec.md` (spec): the map file and a ticket file as Markdown.

Rules:
- The input is a rough idea (a few words or more) or one existing plan from `plan/`. Cross-map never takes a ticket as input and never asks you to name one.
- When unfinished maps exist, an idea first lists all of them, newest first, each with its destination, and asks "continue one of these, or start new?".
- When you continue a map that has claimed tickets, cross-map shows each one and asks whether to release it. It never releases a claim without your answer.
- When the way to the destination is already clear, no map is made, and cross-map points to `/cross-plan` or a grill.
- A charting session leaves a destination, notes, an empty "decisions so far", the fog ("not yet specified"), out of scope, and at most 7 tickets with their blocking. It starts every research ticket that is not blocked, and resolves none. A blocked one starts when it is unblocked.
- A too-big plan's goal becomes the map's destination, and the plan is set to `discarded` as soon as the map is charted.
- A fresh agent works each ticket, claims it before any other work, and asks you through the chat you started cross-map in. The next ticket is the first takeable one in map order. Research runs in parallel; tickets that need you run one at a time.
- There are exactly five session types: grill, prototype, research, plan and errand. An errand is real-world work that must happen before a decision can be made.
- A ticket that needs you closes only on your answer. The agent never answers its own questions and never picks a prototype variant. A ticket you leave undecided stays open and is takeable on the next pass.
- Closing a ticket records the answer in the ticket, adds one line to "decisions so far", and turns fog that is now sharp into tickets. A lasting grill decision also gets an ADR or glossary entry.
- Saying in the chat that a decision was wrong marks it reopened, flags everything that relied on it "needs a re-check", and puts it back on the frontier.
- Once a reopened decision is decided again, cross-map asks about each closed decision that relied on it whether it still holds, and reopens it if not.
- When it is unclear which decision the user means, cross-map asks and does not guess.
- When a ticket's agent fails, cross-map releases the ticket, says what went wrong, and asks whether to try again.
- The destination can be a plan, a decision, an ADR or a change. Usually it is one or more plans, each linking back to its decisions. A decision or an ADR ends in a summary with links and no plan. A change is handed to `/cross-plan`.
- No session writes product code, and prototype variants are never merged into it.
- Tickets are shown by name, never by number alone.
- Cross-map works in any project that uses the cross skills.
- **Non-negotiable:** no session writes product code. **Verify by:** a ticket agent's edit outside its allowed folders is blocked by the hook.
- **Non-negotiable:** the agent never answers its own questions, picks a prototype, or closes a ticket that needs you. **Verify by:** a test session with no answer from the user leaves the ticket open.
- **Non-negotiable:** two chats never work the same ticket. **Verify by:** of two claims made at the same moment, exactly one succeeds.
- **Non-negotiable:** you never have to name a ticket. **Verify by:** a whole map is finished without a ticket name being typed.
- **Non-negotiable:** `map.md` always agrees with the ticket files. **Verify by:** change a ticket's status, rebuild, and compare.
- **Non-negotiable:** nothing is deleted: closed tickets, old answers of reopened decisions and unpicked variants stay. **Verify by:** reopen and re-decide a ticket; the old answer is still in its file.
- **Non-negotiable:** a map never has more than 7 open tickets, except when a reopened decision comes back. **Verify by:** adding an 8th open ticket is refused, and reopening with 7 open works.
- **Non-negotiable:** only the user can start cross-map, by typing it. **Verify by:** `disable-model-invocation: true` in its frontmatter.
- **Non-negotiable:** cross-map never commits, pushes or opens a PR. **Verify by:** `git log` and the branch are unchanged after a session.
- Grilling asks in rounds, each question with a recommended answer.
- The example passes: `/cross-map` on a real big effort the user picks when the skill is built (not the Verification Layer redesign, which plan 14 already covers), worked until every ticket is closed, ends in approved `/cross-plan` plans that link back to their decisions.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **No skill.** `skills/cross-map/` is an empty folder. There is no `SKILL.md`, no session playbooks and no map or ticket template.
- **No map in the Plan View.** `skills/cross-plan/tools/serve-plan.py` already serves every file under `plan/`, so a map file would open with `?plan=`. But `skills/cross-plan/tools/plan-view.html` renders one Markdown file as text: no ticket states, counts, status line, detail panel or graph.
- **`/cross-plan` cannot be started by an agent.** Its frontmatter has `disable-model-invocation: true` (`skills/cross-plan/SKILL.md:4`), and `docs/picking-a-skill.md:22` says only you can start it. A plan session needs it.
- **No link from a plan to a map.** `skills/cross-plan/templates/plan.md` has no place to record the map decisions a plan came from.
- **No agent for a ticket session.** No agent definition in `agents/` works a ticket. The pattern for a background agent asking you through the chat exists in `skills/cross-research/SKILL.md:145`: the agent ends with a question, the main agent relays it and resumes the agent with the answer.
- **No prototype skill.** `skills/cross-prototype/` is empty. Plan 4 builds it and is `paused`.
- **`/cross-research` exists** and can be called by another skill with a `Caller:` line (`docs/picking-a-skill.md:23`).
- **No glossary terms.** `GLOSSARY.md` defines `Plan View` but not map, ticket, destination, frontier, fog or session.
- **Docs do not mention it.** `README.md`, `docs/skill-catalogue.md` and `docs/picking-a-skill.md` have no cross-map entry. The README's install loop links every skill folder that has a `SKILL.md`, so it needs no change.
- **Rules other plans add.** Plan 8 (`approved`) will require every new cross skill to carry the deep-modules header and push. Plan 13 (`writing in progress`) says `cross-mode` does not route to cross-map.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- One playbook per session type in `skills/cross-map/playbooks/` (grill, prototype, research, plan, errand). `SKILL.md` holds only starting, charting and driving, and a ticket's agent reads only its own type's playbook. (from initial request, confirmed)
- A ticket's agent asks you by relay, as `/cross-research` does: it ends with a question, the main chat shows it to you, and the same agent is resumed with your answer.
- A plan session opens `skills/cross-plan/SKILL.md` and follows it. The user approved this as an exception to that skill's `disable-model-invocation: true`, only for plan tickets on a map the user started. The setting itself stays.
- Prototype sessions use cross-map's own short playbook, which can hand over to `/cross-prototype` once that skill exists. Cross-map does not wait for plan 4.
- A research session is written to call `/cross-research`, then grills you on the findings. Nothing runs `/cross-research` until the user says it is ready.
- A ticket's status lives only in its ticket file. Agents write only their own ticket file, and a small script rebuilds the ticket list in `map.md` from the ticket files. The same script claims tickets, so two chats cannot both claim one.
- A map is shown by its own page, `skills/cross-map/tools/map-view.html`, with the Plan View's look. A copy is placed in each map's folder as `plan/map-<id>/index.html`, refreshed whenever the map is started or continued, and the existing Plan View server serves it unchanged.
- A dedicated agent, `cross-map-chef`, works each ticket. A hook blocks its edits outside `plan/`, `research/`, `docs/adr/` and `GLOSSARY.md`. The hook does not reach agents that the ticket agent starts itself (`README.md:155`), so those are held by instructions only.
- File layout: `plan/map-<id>/map.md`, `plan/map-<id>/tickets/<nn>-<slug>.md` and `plan/map-<id>/assets/`. Maps have their own numbering, separate from plans.
- A plan links back to its decisions with lines in its `context` section, such as `- [map] <ticket name>: <link>`. `/cross-plan` and its template are not changed.
- **Non-negotiable:** `plan-view.html`, `/cross-plan` and `/cross-research` stay unchanged. **Verify by:** `git diff` shows no change under `skills/cross-plan/` or `skills/cross-research/`.
- **Non-negotiable:** the script and the map page use only the Python standard library and plain HTML, with nothing to install and no internet. **Verify by:** the imports, and no external requests from the page.
- The build adds Map, Ticket, Destination, Frontier, Fog and Errand to `GLOSSARY.md`, and one ADR on why maps are local files and not GitHub issues.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [how] Cross-map is the user's own version of Matt Pocock's Wayfinder skill (`skills/third-party/matt_pocock/wayfinder/SKILL.md`).
- [what] The user expects to make many decisions about what cross-map looks like and how it works.
- [what] The user is unsure whether a research session is just a call to `/cross-research` or a mix of grilling and `/cross-research`.
- [how] The user expects a lot of looking into things before these decisions are made.
- [what] Cross-map should function the way Wayfinder does; the user pointed to Matt Pocock's YouTube video on Wayfinder as the reference for how it works.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 12.1 | Map files and script | `plan/plan-12/task-1.md` | `skills/cross-map/templates/map.md`<br>`skills/cross-map/templates/ticket.md`<br>`skills/cross-map/tools/map.py` |  | yes |
| 12.2 | Map page | `plan/plan-12/task-2.md` | `skills/cross-map/tools/map-view.html` | 12.1 | yes |
| 12.3 | Ticket agent and hook | `plan/plan-12/task-3.md` | `agents/cross-map-chef/AGENT.md`<br>`agents/hooks/guard-cross-map.py` |  | yes |
| 12.4 | Session playbooks | `plan/plan-12/task-4.md` | `skills/cross-map/playbooks/grill.md`<br>`skills/cross-map/playbooks/prototype.md`<br>`skills/cross-map/playbooks/research.md`<br>`skills/cross-map/playbooks/plan.md`<br>`skills/cross-map/playbooks/errand.md` | 12.1, 12.3 | yes |
| 12.5 | The skill | `plan/plan-12/task-5.md` | `skills/cross-map/SKILL.md` | 12.1, 12.2, 12.3, 12.4 | yes |
| 12.6 | Docs, glossary and ADR | `plan/plan-12/task-6.md` | `README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`GLOSSARY.md`<br>`docs/adr/*-maps-are-local-files.md` | 12.5 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
