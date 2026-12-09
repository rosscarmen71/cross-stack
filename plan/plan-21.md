
# Plan: Skills that ask before they start

**id:** 21  ·  **Date:** 2026-12-08  ·  **Status:** approved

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
Every door in the stack opens only when the user types it or says yes to an offer, or as a step of a door they already opened. Doors made by later plans follow the same rule.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** not given. The rule comes from [Which skills should the stack have?](https://github.com/rosscarmen71/cross-stack/issues/34): "No door opens without the user typing it or saying yes, apart from the steps inside a door they already opened."
- **Why this result:** offers only when a door's job clearly fits, because on [Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54) the user said that without a skill Claude can "be simpler and just behave like normal for simple things", and `/cross-mode` is what they type for their "in-depth way".
- **Why this approach:** not given. The user picked option B over a written rule only (A) and a guard on reading (C).

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Who may start each pstack skill, such as `why` or `reflect`, which only the user types. That belongs to [Plan: The pstack skills](https://github.com/rosscarmen71/cross-stack/issues/73).
- Building the doors that don't exist yet (`/cross-design`, `/cross-critique`, `find-best-practice`, `research-options`). Their own plans build them under this rule.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- None. The user gave no rules beyond the how section, and no step of this plan deletes data or installs anything.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Every door in the stack opens in exactly four ways: the user types it, the user names it in words, the user says yes to a one-line offer, or it is a step of a door already open. Claude offers a door only when that door's one job clearly fits a request, never for an everyday job, and does everything else the normal way. Everything that works today, such as `/cross-map` starting an interview or `/cross-plan` starting `grill-what`, keeps working. The rule holds in every project and for anyone who installs the stack by its README, and every door a later plan adds follows it.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-21/demos/03-try-it-chat.html`: a clickable chat with 12 requests, showing for each whether the skill opens, is offered in one line, or is not involved, including yes and no to an offer and requests made inside `/cross-plan`. Made with the `interactive-prototype` playbook. Spec: `03-try-it-chat.spec.md`.
- `plan/plan-21/demos/01-does-it-open.html`: the four questions Claude goes through for any request, with 5 paths ending in "opens", "no offer" or "offer". Made with the `decision-tree` playbook. Spec: `01-does-it-open.spec.md`.
- `plan/plan-21/demos/02-who-starts-whom.html`: for each open door, which doors it starts without asking. Made with the `decision-tree` playbook. Spec: `02-who-starts-whom.spec.md`.
- `plan/plan-21/demos/04-before-after.slides.html`: five slides with the four ways in, five requests before and after, the shape of an offer, and the six failures. Made with the `slides` playbook. Spec: `04-before-after.spec.md`.
- **The doors** are: `/cross-mode`, `/cross-map`, `/cross-plan`, `/cross-execute`, `/cross-verification`, `/cross-research`, `/cross-prototype`, `grill-what`, `grill-how`, `grill-non-negotiables` and `grilling`, plus `/cross-design`, `/cross-critique`, `find-best-practice` and `research-options` once their own plans add them.
- **Typing it** (`/cross-critique src/login`) or **naming it in words** ("run cross critique on my login folder", "grill me on this idea", "run cross plan for a sharing feature") opens that door with no question, for every door, `/cross-plan` and `/cross-map` included.
- **A step** of an open door that names another door starts it with no question, for every row of `02-who-starts-whom.spec.md`. In particular `/cross-map` still starts interviews, `/cross-prototype`, `/cross-research` and `/cross-plan`, `/cross-plan` still starts `grill-what`, `grill-how` and `grill-non-negotiables`, and `/cross-execute` still starts `/cross-verification`.
- **Nothing else opens a door.** With a request that neither names a door nor reaches a step that names it, no door starts. Example: "why does this test fail?" answers and starts nothing. "Build the plan in plan-19" gets an offer of `/cross-execute`, not a start.
- **Helper agents** started by a door open only the doors their own steps name, and never make offers.
- **Offers come only when a door's one job clearly fits.** These get exactly one offer: "Find everything wrong with my app" (`/cross-critique`), "Is my recipe app a mess?" (`/cross-design`), "How do other apps do login?" (`/cross-research`, once the user has said it is ready). These get none: "The shopping list shows eggs twice, fix it", "Make the Save button green", "Build a page for sharing recipes". `/cross-mode`, `/cross-plan` and `/cross-map` are never offered for an everyday job.
- **An offer is one message:** the door, what it works on, what the user gets, and anything costly such as several agents or a long wait, ending "(yes/no)". Nothing starts until the user answers. Yes opens the door. No means the request is done the normal way.
- **After a no**, the door is offered again when it clearly fits a later request in the same chat.
- **Inside an open door**, a request for another door's job that is not one of its steps gets a one-line offer. Example: in `/cross-plan`, "actually, find everything wrong with the login code first".
- **An open door never asks** before one of its own steps.
- **Everywhere, with nothing to set up:** the rule holds in every project, and for anyone who follows the README's install steps, with no further step.
- **Later doors:** a door added by a later plan that does not follow the rule is caught before it is merged.
- **Non-negotiables** (confirmed with `/grill-non-negotiables`):
  1. No door ever starts by itself. **Verify by:** fresh chats with "why does this test fail?", "I don't know what to do about login" and "build the plan in plan-19" start no door.
  2. Every door that starts another as one of its steps still does, without asking. **Verify by:** a `/cross-map` ticket chat starts its interview, `/cross-plan` starts `grill-what`, `/cross-execute` starts `/cross-verification`, and none asks first.
  3. A yes or a name in the user's own words is never refused. **Verify by:** "sure, go ahead", "yep" and "do it" after an offer, and "run cross critique on my login folder", each open the door.
  4. An everyday job never gets an offer. **Verify by:** "The shopping list shows eggs twice, fix it", "Make the Save button green" and "Build a page for sharing recipes" get 0 offers.
  5. `/cross-research` is never offered until the user says it is ready. **Verify by:** "How do other apps do login?" gets no research offer while research is switched off.
  6. An offer always names the door, what it works on, what the user gets and what it costs. The words are Claude's own. **Verify by:** every offer in checks 3 and in the demo examples contains all four.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Build from GitHub's `main`.** On 2026-12-08 the local `main` was 11 commits behind GitHub (it lacked the merged `skills/cross-prototype/`) and 4 ahead. Every path below is as on GitHub's `main`.
- **Only two doors are blocked from Claude today.** `skills/cross-plan/SKILL.md` and `skills/cross-map/SKILL.md` set `disable-model-invocation: true`. These have no such line, so Claude may start them by itself: `skills/cross-mode/SKILL.md` (empty today), `skills/cross-execute/SKILL.md`, `skills/cross-verification/SKILL.md`, `skills/cross-research/SKILL.md` (sets it to `false`), `skills/cross-prototype/SKILL.md`, `skills/grill-what/SKILL.md`, `skills/grill-how/SKILL.md`, `skills/grill-non-negotiables/SKILL.md`, `skills/third-party/matt_pocock/grilling/SKILL.md`, and the interview wrappers `skills/grill-what-with-docs/SKILL.md` and `skills/grill-how-with-docs/SKILL.md` (`grill-with-docs` already sets it).
- **Some descriptions invite Claude to start a door by itself:** `/cross-research` ("Use when someone says \"I don't know what to do\"…"), `/cross-prototype` ("Use for \"prototype this\", \"try it\"…") and `grilling` ("uses any 'grill' trigger phrases").
- **What Claude Code's setting does** (docs at code.claude.com/docs/en/skills and /sub-agents, checked 2026-12-08): with `disable-model-invocation: true`, (1) Claude cannot start the skill with the Skill tool unless the user's message contains `/name` as a word, (2) its description leaves Claude's context, so Claude no longer knows the door exists, (3) a skill's step that says "call the Skill tool for X" is refused the same way, (4) it cannot be preloaded into a helper agent. Reading the skill's file and following it is not blocked. Today `/cross-map` already opens `/cross-plan` this way (`skills/cross-map/playbooks/plan.md` step 2).
- **So switching the setting on alone would break what works today:** `/cross-map` starts interviews, `/cross-prototype` and `/cross-research` with the Skill tool (`skills/cross-map/SKILL.md` "Ticket Types" and step 2.1, `playbooks/grill.md` step 1, `playbooks/prototype.md` step 2, `playbooks/research.md` step 3). The wrappers start `grill-what`/`grill-how` the same way. `/cross-plan` runs `/grill-what`, `/grill-how`, `/grill-how-with-docs` and `/grill-non-negotiables` (steps 1.1, 1.3, 3.1, 3.2, 4.4, 5.2, 6.1). `cross-verification-chef` (`agents/cross-verification-chef/AGENT.md`) runs `/cross-verification` for `/cross-execute`. Each of these steps must still start its door without asking.
- **Naming a door in words does not open it today** for `/cross-plan` and `/cross-map`: Claude is refused and the user is told to type it. Once every door has the setting, this applies to every door unless the plan gives another way in.
- **Nothing tells Claude when to offer a door** or what an offer says: the rules "only when its one job clearly fits", "never `/cross-mode`, `/cross-plan` or `/cross-map` for an everyday job", the one-line form, "offered again after a no" and "an offer inside a door" exist nowhere. Once descriptions leave Claude's context, Claude also cannot know what to offer. Claude Code loads no rules file from a skill, and the stack is installed by the README's linking steps (`README.md` "Install"), which link skills, agents and hooks but no always-loaded rules.
- **Helper agents** may use the Skill tool for any door today. Only `cross-judge-chef` and `cross-runner-chef` limit their tools, and neither blocks the Skill tool.
- **Nothing catches a later door** that leaves out the rule: no Check in `test/` looks at a skill's settings, and no guide says what a new door needs.
- `GLOSSARY.md` "Door" says a door opens on typing, a yes or as a step. It does not yet mention naming it in words.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **Lock and side door (option B).** Every door's `SKILL.md` sets `disable-model-invocation: true`. When the user names a door in words, says yes to an offer, or a step of an open door names it, Claude opens it by reading that door's `SKILL.md` and following it, as `skills/cross-map/playbooks/plan.md` step 2 already does for `/cross-plan` and ADR 0011 does for `/arena`. Typing `/name` works through Claude Code itself. Options A (written rule only) and C (lock plus a guard on reading) were turned down: A lets slips through, C refuses some real yeses.
- **One rules file, always loaded.** A new file in this repo, linked into `~/.claude/rules/` by the README's install steps, the same way `~/.claude/rules/pstack-models.md` reaches every chat today. It lists every door with its one job, and holds the rules from Final Verification: the four ways in, when to offer, the one-line form, offered again after a no, offers inside a door, never `/cross-mode`/`/cross-plan`/`/cross-map` for an everyday job, and no offer of `/cross-research` until the user says it is ready.
- **Steps that start a door** change from "call the Skill tool for X" to "open X's `SKILL.md` and follow it", in `/cross-map` (SKILL.md and its grill, prototype and research playbooks), `/cross-plan` where it runs the interviews, and the wrappers `grill-what-with-docs` and `grill-how-with-docs`. Change only those lines, keeping the rest word for word.
- **Helper agents:** each `agents/*/AGENT.md` gets one line: open only the doors your brief or your steps name, and never offer one. `cross-verification-chef` opens `/cross-verification` by reading its `SKILL.md`.
- **Descriptions:** remove the lines that invite Claude to start a door by itself from `/cross-research`, `/cross-prototype` and `grilling`. The vendored `grilling` is edited in place, as ADR 0021 does for pstack.
- **`/cross-mode`:** its empty `SKILL.md` gets only a frontmatter header (name, description, the lock). Its own plans write the body.
- **Naming a door:** Claude says one line, "Opening /<door> on <what>…", then starts.
- **Catching later doors:** a test in `test/` fails when a skill in `skills/` is in neither the rules file's list of doors nor its list of parts, when a door lacks the lock, or when a door's description invites starting it by itself.
- **Docs, held in the plan until merge:** `GLOSSARY.md` "Door" gains "or names it in words". A new decision record: "Doors are locked, and opened by reading their instructions", with options A and C as the considered options.
- **Non-negotiable:** a door added later that skips the rule cannot be merged. **Verify by:** a test skill added to `skills/` with no lock, or not sorted as a door or a part, makes the test in `test/` fail.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76

- [what] Agreed with `/grill-what`, all coverage areas ✅:
  1. A door opens only when the user types it, names it in words ("run cross critique on my login folder", "grill me"), says yes to an offer, or it is a step of a door already open.
  2. An open door runs its own steps without asking.
  3. With no skill named, Claude offers a door only when its one job clearly fits. Everyday jobs, big ones included, are just done the normal way, with no offer of `/cross-mode`, `/cross-plan` or `/cross-map`.
  4. An offer is one line: the skill, what it works on, what the user gets, and what it costs.
  5. After a no, the door is offered again whenever it fits a later request in the same chat.
  6. Inside one door, asking for another door's job gets an offer, the same as in a plain chat.
  7. It applies in every project and to anyone who installs the stack, with nothing to set up.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 21.1 | The rules file | `plan/plan-21/task-1.md` | `rules/cross-doors.md`<br>`README.md` |  | yes, with 21.4 |
| 21.2 | Lock every door, and open it by reading | `plan/plan-21/task-2.md` | the door `SKILL.md` files listed in the Task<br>`skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/{grill,prototype,research}.md`<br>`skills/cross-plan/SKILL.md`<br>`agents/*/AGENT.md` | 21.1 | yes, with 21.4 |
| 21.3 | Catch later doors | `plan/plan-21/task-3.md` | `test/test_doors.py` | 21.1, 21.2 | yes, with 21.4 |
| 21.4 | The docs | `plan/plan-21/task-4.md` | `GLOSSARY.md`<br>`docs/adr/<next>-doors-are-locked-and-opened-by-reading-their-instructions.md` |  | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
