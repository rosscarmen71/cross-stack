
# Plan: Cross mode: one entry point for every cross skill

**id:** 13  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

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
Fill in `skills/cross-mode/` so that `/cross-mode <task>` is the one front door to the cross stack, the way poteto-mode is for pstack. It has always-on rules that hold for the rest of the session, an index of every finished principle, and 11 playbooks (brain-fog, build, compare, decide, evaluate, explain, find-problems, fix, report, research, write-a-skill). Each playbook routes the task to finished cross skills and ends with a set hand-back.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user wants one "everything interface" for their own skills, as poteto-mode is for the potato stack, but for the cross stack. No further reason given.
- **Why this result:** No reason given. The user chose each result from options shown with a recommendation.
- **Why this approach:** <reason>

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Building the skills that are empty today (cross-eval, cross-prototype, cross-critique, cross-design, just-show-me, find-standard, research-options). Playbooks name where each will plug in later.
- cross-map (plan-12). cross-mode does not route to or depend on it.
- Changing pstack skills (poteto-mode and its playbooks) in the plugin folder.
- Running `/cross-research`. This plan only writes the route to it.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- (none yet)

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`skills/cross-mode/SKILL.md` and its 11 playbooks are complete. Typing `/cross-mode <task>` restates the goal, names the playbook it picked and why, runs that playbook through finished cross skills, and hands back the result listed for it. The docs name `/cross-mode` as the place to start.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-13/demos/01-routing-control.html` (+ `01-routing-control.spec.md`). How a request is routed: one playbook fits, two fit, none fits, or several are needed in a row. Made with the decision-tree playbook.
- `plan/plan-13/demos/02-playbooks-change.html` (+ `02-playbooks-change.spec.md`). When fix, build and write-a-skill open, and what each hands back. Made with the decision-tree playbook.
- `plan/plan-13/demos/03-playbooks-understand.html` (+ `03-playbooks-understand.spec.md`). When explain, research and report open, and what each hands back. Made with the decision-tree playbook.
- `plan/plan-13/demos/04-playbooks-choose-or-judge.html` (+ `04-playbooks-choose-or-judge.spec.md`). When decide, compare, evaluate, find-problems and brain-fog open, and what each hands back. Made with the decision-tree playbook.
- `plan/plan-13/demos/05-fake-session.html` (+ `05-fake-session.spec.md`). 17 mock sessions showing the parts of every reply and their order, including a job that grows and a change of subject. The wording and results are samples. Made with the interactive-prototype playbook.
- `plan/plan-13/demos/06-anatomy.slides.html` (+ `06-anatomy.spec.md`). The sections of `SKILL.md`, the 6 principle groups, the 5 parts of a playbook file, and each playbook's steps with the skill each step uses. Made with the slides playbook.
- `plan/plan-13/demos/07-several-in-a-row.webm` (+ `07-several-in-a-row.spec.md`). One request runs research, stops at "Next: build. Go?", and starts build only after "go". Made with the video playbook.
- 🟡 Typing `/cross-mode <task>` handles that task, and the always-on rules keep applying for the rest of the session.
- 🟡 Only the user can start it (`disable-model-invocation: true`). Claude never starts it on its own.
- 🟡 `docs/picking-a-skill.md` and `README.md` say to start with `/cross-mode`. Building goes through the build playbook, which calls `/cross-plan` and then offers `/cross-execute`.
- 🟡 `skills/cross-mode/` holds a non-empty `SKILL.md` and 11 non-empty playbooks: brain-fog, build, compare, decide, evaluate, explain, find-problems, fix, report, research, write-a-skill.
- 🟡 Every playbook step names only finished skills or principles. Where a future skill will plug in (cross-eval, cross-prototype, cross-critique, just-show-me), the playbook says so.
- Routing: each of these 11 requests, in 2 wordings each (22 runs), opens the named playbook: "the Plan View doesn't refresh when the plan changes" → fix · "add a dark mode to the Plan View" → build · "why does cross-execute use worktrees?" → explain · "should Checks live in test/ or next to each skill?" → decide · "arena vs interrogate for reviewing a skill, which is better here?" → compare · "what are best practices for skill descriptions?" → research · "is my grill-what skill any good?" → evaluate · "poke holes in plan-8" → find-problems · "I don't even know what I want, I'm fried" → brain-fog · "summarise what changed in the repo this week" → report · "add a step to grill-how that asks about rollbacks" → write-a-skill.
- Each playbook ends with its hand-back:
  - **build** → an approved plan from `/cross-plan`, then the question "Run `/cross-execute` on plan-N now?"; on the user's yes it starts `/cross-execute`, never without it. Small lane: a change to one file that needs no demo and has an obvious result is made directly by the playbook's steps and checked, with no plan. A new skill always goes through build, never write-a-skill. The build branch is labelled "Make something that doesn't exist yet"
  - **fix** → bug reproduced, root cause named, fix with a Check in `test/` that fails before and passes after, plus a before/after screenshot when the bug is on something visible (Plan View, docs diagram). A fix goes through `/cross-plan` instead when any of these holds: it changes more than one skill, the root cause is unclear after reproducing, or the user would want a demo before it is built. The fix is verified on the same surface the bug appeared on; an inconclusive result counts as a fail
  - **explain** (questions whose answer lives in this repo: skills, plans, ADRs, commits) → a visual plus text that says what it shows, every claim citing `file:line`, an ADR or a commit (anything not found labelled a guess), and a research offer it never acts on without the user's yes. If the user says they still don't understand, it explains once more with a different visual and a smaller first step, then offers the user-level `/im_not_following` skill. The branch is labelled "Understand why or how something in this repo works"
  - **research** (no named candidates yet; the answer lives outside this repo) → the playbook picks the `/cross-research` Output Type that fits the request ("best practices for…" → `best-practices`, "what are the options…" → `options`) and names it in its first line, returns the findings with their sources as `/cross-research` returns them, and suggests the next playbook when there is an obvious one (e.g. decide). Typing a research request is the user's yes; it does not ask again. The branch is labelled "Find out what's known outside this repo"
  - **decide** (a choice about this project that later work must follow) → the options side by side as a visual with their trade-offs, a research offer before the recommendation, a recommendation, the user's choice and its reason, and an ADR through `domain-modeling` when any of these holds: it affects more than one skill, it reverses an earlier ADR, or someone would later ask "why is it like this?"; otherwise choice and reason stay in the chat reply. When part of the question is a fact observable by running something, decide runs a quick throwaway sketch to settle that part and asks the user only the preference part (the playbook notes that cross-prototype will take this over). The branch is labelled "Choose something later work must follow"
  - **compare** (2 or more named candidates, a one-off judgement, nothing recorded) → first proposes 3–5 criteria drawn from the request and has the user confirm or edit them, then gives a side-by-side table where every cell cites `file:line`, a run or a source or is labelled a guess, a research offer before the recommendation, and one recommendation naming the criterion that decided it. When the candidates are code it never starts `/arena` (user-only); it ends with the exact `/arena …` command ready to copy. If the user says to make the result a rule, it hands off to decide. When the user asks to compare one thing with best practice, it asks "Want me to research best practices first, then compare?" and on a yes runs the research, then compares against the findings. The branch is labelled "Pick between named options, for now"
  - **evaluate** (how good one thing is overall; compare is 2+ things, find-problems is what is wrong) → 3–6 criteria proposed first that the user confirms or edits, each scored pass / partial / fail with its evidence (`file:line`, a sample run's output, or "guess"), a one-line overall verdict, and an offer of find-problems for the fails or write-a-skill to fix them. When the thing can be run (a skill, a script, the Plan View) it reads it and also runs it on 2–3 sample requests through subagents, and the scorecard says which score came from which; when it cannot (a plan, a doc) it reads it only. The playbook notes that cross-eval will take over the running part. The branch is labelled "Judge how good one thing is"
  - **find-problems** (a hunt with no known symptom yet; a known symptom is fix) → runs `/interrogate` and returns proven problems grouped as blocker (it cannot do its job) / major (it does its job wrong in a case that will come up) / minor (wording, style or a rare case), each with its proof, then an "unproven" list underneath, then an offer to send each blocker to fix (or write-a-skill for a skill). For code and skills the proof is a run; for a plan, design or doc it is two quoted lines that contradict each other or a concrete scenario where following the text goes wrong. The playbook notes that cross-critique will plug in later for design critique. The branch is labelled "Hunt for problems nobody has reported yet"
  - **brain-fog** (the user does not know yet what they want; also the fallback when none fits and the closest is declined) → works gently: offers 2–3 one-line readings of what the user might mean and lets them pick, at most 3 questions per round each with a recommended answer; returns the goal in 1–2 sentences that the user confirms, plus the playbook it fits with "Go?", and on the user's yes runs that playbook, which grills as normal. The branch is labelled "Doesn't know yet what they want"
  - **report** (what happened: changes over a period, a plan's progress, how a run went; how or why something works is explain) → reads git history, plan files (status, road map, verdicts) and pull requests through `gh`, over the last 7 days unless the user names a period (stated in its first line), and returns at most 10 one-sentence bullets grouped by plan or skill, each citing its commit, plan or pull request, one visual (a timeline or table of what changed per plan or skill), and an offer to publish it as a private shareable page that it never acts on without the user's yes. The playbook notes that just-show-me will plug in later. The branch is labelled "Summarise what happened"
  - **write-a-skill** (any file under `skills/` or `agents/`: SKILL.md, playbooks, templates, principles, agent definitions) → the edit with only the conflicting or missing lines changed and nothing rewritten, one line per changed passage saying why, the whole test layer passing after the edit (`python3 -m unittest discover -s test -t .`), and `GLOSSARY.md` updated through `domain-modeling` if a term changed. It goes through `/cross-plan` instead when the edit touches more than one skill or the user would want a demo first. The branch is labelled "Change what an existing skill does". Docs edits go through build's small lane, or fix when the docs say something wrong.
- Ambiguity: each playbook carries "Distinct from X" notes for its known neighbours. On a real tie it asks, naming both playbooks, and does not guess. When none fits it offers the closest playbook, and if the user says no it falls back to brain-fog. A deliberately ambiguous request produces the "which?" question.
- A request that needs several playbooks runs them one at a time, with "next: X. Go?" between each.
- A job that outgrows its playbook (fix, write-a-skill or build's small lane turns out to need a plan): cross-mode stops before editing further, says why, lists what is done and what carries over, and asks "Next: plan it. Go?". If the user wants only the part they reported, it does that part and lists what is still broken.
- A change of subject: a quick question is answered, and the open question is repeated in the same reply. A new job gets "Pause X and start it?" and starts only on a yes; when it is done, cross-mode names the paused job and where it stopped, and offers to go back. A paused plan can be picked up in a later session with `/cross-mode carry on with plan-N`.
- Always-on rules show in replies: it restates the goal first, prints `📖 Applying principle-<name>` for each principle it uses, names the picked playbook and why in the first line, shows the extraction table after any message with more than one point, gives a visual plus a research offer with every explanation (the offer is left out while another job waits on an open question, so a plain "yes" means one thing), writes in the repo's writing style, and stops to ask before anything irreversible (delete, force-push, publish).
- Never: does the work itself instead of routing to the playbook's skills; switches playbook halfway without telling the user; starts `/cross-execute` on an unapproved plan; runs research without the user's yes; calls an empty skill.
- The research and explain playbooks route to `/cross-research`.
- The principles index lists all 35 finished `principle-*` skills, each with "use when …", in groups.
- cross-mode does not route to or depend on cross-map.
- cross-mode has no rules of its own for agent types or models. The skills it calls decide that.
- Wherever a playbook goes through `/cross-plan` (build, and larger jobs in fix and write-a-skill), planning starts right away in the same session: cross-mode reads `skills/cross-plan/SKILL.md` and follows it, and the user types no second command. `/cross-plan` stays user-only and unchanged, as ADR 0011 does for `/arena`.
- fix vs write-a-skill: "it does X, it should do Y" opens fix; "I want it to also/instead do Z" opens write-a-skill. The fix branch is labelled "It does X, it should do Y".

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Gap 1 · No skill.** `skills/cross-mode/SKILL.md` is 0 bytes. It is already linked at `~/.claude/skills/cross-mode`, so typing `/cross-mode` today loads nothing.
- **Gap 2 · No playbooks.** The 10 files in `skills/cross-mode/playbooks/` (brain-fog, build, compare, decide, evaluate, explain, find-problems, fix, report, research) are 0 bytes, and `write-a-skill.md` does not exist.
- **Gap 3 · The docs start elsewhere.** `docs/picking-a-skill.md:3` says "Most of the time you need two commands: `/cross-plan`, then `/cross-execute`", and its tables never mention `/cross-mode`. `README.md`'s Overview table has no row for it, and `README.md:158` says it is empty. `docs/workflow.md:29` says the user types `/cross-plan` themselves.
- **Gap 4 · The diagram has no front door.** `pick()` in `docs/images/build.py:406` draws `pick-a-skill.svg` starting from "An approved plan?", with no `/cross-mode`.
- **Gap 5 · Not in the catalogue.** `docs/skill-catalogue.md`'s table of cross skills has no `cross-mode` row.
- **Gap 6 · No way to prove routing.** Checks on skills only read their text. The one live run in the repo, `test/plan_5/research_run.py` (headless `claude -p`), covers `/cross-research` only, so nothing can run the 22 routing requests.
- **Already there:** every skill the playbooks call is finished (`why`, `tdd`, `grill-what`, `domain-modeling`, `cross-plan`, `cross-execute`, `cross-research`, `interrogate`, `in-your-own-words`), and so are 35 principles.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- <item> or <specification> or <rule> etc.
- <item> or <specification> or <rule> etc.
- ...

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [scope] The user accepted the Round 1 answers (session-wide mode, user-only start, front door, 11 playbooks, playbooks use only finished skills) for now and may change their mind later.
- [demos] The user approved demo 01-routing-control, worked through the playbook tree one playbook at a time, and asked for it to be split into three trees (02-playbooks-change, 03-playbooks-understand, 04-playbooks-choose-or-judge), which the user then approved. The user also approved 05-fake-session, 06-anatomy and 07-several-in-a-row, and two more sessions added to 05 (a small job that turns out big, changing the subject halfway). The user then said that is enough demos.
- [scope] cross-mode and cross-map (plan-12) are unrelated; cross-mode does not route to or depend on cross-map.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| <plan-id>.<n> | <title> | `plan/plan-<id>/task-<n>.md` | <paths, folders or globs, separated by `<br>`> | <task ids, or empty> | <yes or no> |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
