
# Plan: Write cross-prototype

**id:** 19  ·  **Date:** 2026-12-07  ·  **Status:** in progress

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
Write a `/cross-prototype` skill that shows how something could look or work, in small, rough versions where the thing being decided really runs. It proposes before it builds, and the user tries the versions and gives the verdict. Only the picked version and a note of the decision are kept, on a side branch that is never merged.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** Research strengthens both the what and the how of a plan. A prototype proves the how with real code.
- **Why this result:** Building is expensive, so it always asks first. Smaller is better. A finished prototype is worth keeping as a reference. Only the pick is kept, because "I don't want to keep a bunch of useless prototypes in my project." The side branch keeps the project clean, and the user does not have to decide each time whether to save. Every verdict is written down, also when nothing won, so the same thing is not tried again. Leaving without a verdict deletes everything, because never coming back is the same as discarding it.
- **Why this approach:** Every ending is treated the same, so there is one rule to remember: when the chat ends, the versions go.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- `/cross-execute`, including its `playbooks/prototype.md`. The user is going to rework it heavily later, so nothing in it changes here. What decision record 0010 says about `/cross-execute` using saved prototypes is not built by this plan.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- The only existing file that may be deleted is the empty `skills/cross-research/playbooks/conjure-prototypes.md`. It may be deleted without asking.
- Old tests that expect `prototypes` as an Output Type, or 8 Output Types, may be changed to expect 7 without `prototypes`, without asking.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`/cross-prototype` exists and can be started by the user, by a yes to an offer from `/grill-how` or `/cross-research`, and by a `/cross-map` prototype ticket. It proposes, builds small versions outside the project once the user says go, and revises them until the user picks, rejects or leaves. After a pick, only the pick and a one-screen note are on a side branch. After a rejection, only the note is. After leaving, nothing is. `show-prototype` lists and opens what was saved, without changing the project.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-19/demos/01-prototype-session.html` (+ `.spec.md`): a pretend "How should a to-do list look?" session to click through, from the proposal to every ending, with the switcher and the note. Playbook: `interactive-prototype`.
- `plan/plan-19/demos/02-every-ending.html` (+ `.spec.md`): a tree of what is kept and deleted when the user stops, picks, rejects or leaves. Playbook: `decision-tree`.
- `plan/plan-19/demos/03-after-the-chat-ends.html` (+ `.spec.md`): a tree of what happens to undecided versions after a chat is closed or crashes, or the computer stops. Playbook: `decision-tree`.
- `plan/plan-19/demos/04-show-prototype.html` (+ `.spec.md`): listing and opening saved prototypes with the `show-prototype` tool, and the same by asking in chat. Playbook: `interactive-prototype`.
- Who it is for: the one person in the chat, whether that is the user or someone else who installs the stack. Only that person gives the verdict. Versions never go online for others to try.
- Ask first: nothing is built until the user says go to a short proposal. It gives the goal, the versions, what is real and fake in each, and anything that needs installing, an account or money. The answers are go, change or stop. This holds even when the user typed the command and named the way.
- The goal: it works out the goal from the request, or from a demo if there is one, and asks only when it can't make a fair guess. It never changes a demo without the user. If the user changes the goal halfway, it says so and carries on with the new goal.
- Finding ways: unless the user named the way, it looks at the project and does a quick web search for ways to do it.
- Real and fake: the thing being decided really runs. Everything else can be fake, and it says which parts are.
- How many: "How should it look?" gets 3 versions, up to 5 if asked, on one page with a switcher. "Which way should it work?" gets one per really different way, usually 2 or 3 and at most 5, in one browser tab each with the same situations to try. "Does this one idea work?" gets 1 page with several situations to try.
- Really different: switching later would mean rewriting code, not changing a setting. For looks, the layout differs, not only colors or text.
- Size: the first try is as small as it can be while still clearly answering the question, at about 200 lines or fewer per version. It grows only as the user asks for changes. It asks every time before a version goes over 600 lines or 5 files: cut it down (and what is lost), let it grow, or drop it. When a change the user asked for makes it too big, only that change is dropped. When it is too big from the start, that version is dropped. A yes covers only the size agreed to.
- Place: something that belongs on an existing page is shown on a copy of that page. Anything else stands alone. Prototype code never enters the real project while prototyping.
- Plain words: someone who doesn't read code can judge the versions by clicking and watching, or from a small results table when there is nothing to click.
- Who builds: the agent the user is talking to, not one in the background.
- Verdict: the user can pick one, ask for changes as often as they like, mix versions into a new one, or reject them all. It says which it would choose and why, but never picks. Silence is not a verdict. After a rejection it asks what was wrong, saves the note and deletes the versions, and then the user chooses to try again or stop. The note stays even if they try again and then leave. When versions are mixed, the originals stay until the user picks.
- Check before deleting: it asks "Is B your pick? I'll delete A and C." unless the user already said so clearly.
- Why it won: after a pick, it asks once what made the user choose it over the others. They can skip it. The note never gives a reason the user did not give, and says "No reason given" when they skip.
- What is kept: after a pick, only the pick, still runnable, and the note. After a mix is picked, only the mix and the note. After a rejection, only the note, which says what was wrong. After leaving without a verdict, nothing. If the user says not to keep the code, only the note.
- Where it is kept: on a side branch that is never merged, pushed if the project is on GitHub. With no git, it asks where to put the files. Nothing is saved before a verdict. Until then the versions are temporary files outside the project, and they are deleted once the pick and the note are safely saved.
- No internet: if the pick is saved on the user's computer but can't go to GitHub, the other versions are deleted anyway. It says the pick is not on GitHub yet, and tries again when the user asks.
- Leftovers: if the whole computer stops, the versions left behind are deleted the next time `/cross-prototype` is used. It never touches a prototype that another open chat is still using.
- Map tickets: when a map ticket is being worked on, the decision also goes into that ticket.
- Time: there is no time limit on a build. The user will add one later if it becomes a problem.
- Broken versions: a version that does not work is never shown as if it did.
- The chat ends without a verdict: every version is deleted straight away, whether the user closed the chat or it crashed, even if the same chat is reopened later. The reopened chat says they were deleted and offers to make them again. A laptop going to sleep does not count as ending.
- Data: a prototype uses made-up data. It uses a copy of real data only when the answer depends on it, and the proposal says so first. It never works on the real data itself.
- After a pick with no plan or map ticket open: it says where the pick and the note are saved, and stops. It does not offer `/cross-plan`.
- Missing demo: if the user points to a demo that does not exist, it says it can't find it and waits. It never guesses.
- Only one sensible way: it says so and proposes one version, with no filler versions.
- Note: it fits on one screen and has the question, the pick and why, why the others lost, what was real and fake, and how to run it.
- Reuse: the side branch is never merged. The real build may reuse the real parts of the pick, which go through the same tests and review as any other code. The fake parts are never reused.
- What goes in a plan: the decisions and why, which real code to reuse, and a link to the side branch. Never the prototype itself. The user sees the exact lines and says yes before they are added.
- Looking at a saved prototype again: a `show-prototype` tool, like `show-plan`. With no name it lists the project's saved prototypes, and with a name it opens that one from a temporary copy, so the project is not touched. It includes prototypes that are only on GitHub. With no internet, it lists what is on this computer and says so. The note also has the command to run it by hand. Asking in chat opens the same pick and note, and it asks which one when more than one fits.
- Offer: `/grill-how` offers `/cross-prototype` with a yes/no when a question has 2 or more really different answers and seeing them run would help the user choose, or when the user says "try it". It never runs it without a yes. "I'm not sure" about something with nothing to try gets a better explanation, not an offer.
- Old prototypes: a new session starts fresh. It reads an old decision note only when the user mentions it.
- `/cross-map`: a prototype made for a map ticket is saved once, by `/cross-prototype`, on its side branch. The ticket links to that branch, and no copy goes in the project.
- `/cross-research`: it has 7 Output Types, without `prototypes`. When the user says "try it", the report ends by naming the question for `/cross-prototype`, and the user is asked yes or no.
- Proof: besides the tests, the user runs three real sessions on tiny examples, each from the request to its end: one for looks, one for "which way should it work?", and one for "does this idea work?". The three are:
  - Looks: "How should a to-do list look?" shows 3 different layouts on one page with a switcher. The user picks one.
  - Which way: "Should a to-do list save by itself or with a Save button?" opens 2 tabs with the same situations to try in each. The user rejects both.
  - Does it work: "Can I reorder a to-do list by dragging?" shows 1 page where dragging really works. The user leaves without a verdict.

**Non-negotiables (what)**
- N1: Nothing is built, installed or paid for before the user says go. **Verify by:** in a session stopped at the proposal, no version exists and nothing was installed.
- N2: The project's own files and the user's real data never change. The only exception is the lines the user says yes to adding to the plan they are writing. **Verify by:** comparing every project file, the checked-out branch and any data a version reads, before and after a session, for every ending.
- N3: After a verdict, nothing is deleted until what is kept is safely saved. **Verify by:** making the save fail, and finding every version still there.
- N4: The agent never picks for the user. Silence, or a first reaction such as "I like B", is not a pick until the user confirms it. **Verify by:** the chats of the three real sessions, and a session in which the user only says "I like B".
- N5: Versions that were not picked never go online. **Verify by:** after a pick is pushed to a test remote, the remote has only the pick and the note, in the whole history of the branch.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **The skill:** `skills/cross-prototype/` does not exist. Nothing in the project proposes, builds, saves or deletes a prototype.
- **The tool:** `tools/` has only `show-plan`. Nothing lists or opens files on a `prototype/` branch, and there are no such branches yet.
- **The offer:** `skills/grill-how/SKILL.md` never offers a prototype.
- **`/cross-map`:** step 4 of `playbooks/prototype.md` saves a second copy on a branch. `SKILL.md` describes saving prototype files itself ("Files On Their Own Branch") and says `/cross-prototype` starts agents ("Pass that rule on"). Its prototype tickets wait until the skill is installed.
- **`/cross-map`'s hook:** `agents/hooks/guard-cross-map.py` already allows commits and pushes on `prototype/...` branches, files in a `prototypes/` folder, and files outside any project. It refuses every other project file, so what is saved from a map chat has to fit those rules.
- **`/cross-research`:** `SKILL.md` lists `prototypes` as the last of 8 Output Types (description, list, "try it" rule and run order), and `playbooks/conjure-prototypes.md` is empty. `GLOSSARY.md` says eight.
- **Docs:** `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md` and the `pick-a-skill` diagram (drawn by `docs/images/build.py`) do not list the skill, and nothing describes `show-prototype`. `docs/show-plan.md` is the model for a tool guide. The README's Status section says prototype tickets wait for `/cross-prototype`.
- **Tests that hold the old state:** `test/plan_1` (`OUTPUT_TYPES` and the eight-types Check) and `test/helpers/research_report.py` (`TYPES`) expect `prototypes`. The guards that pin these files to older plans are skipped, because those plans are done or deleted.
- **Tests that fail today:** on 2026-12-07 the whole suite ran 356 tests with 66 failures and 1 error, before any work on this plan. The last ones shown fail because files of plan 3 were deleted.
- **Knowing that a chat ended:** Claude Code has a `SessionEnd` hook. Its docs do not say whether it runs when a VS Code tab is closed or after a crash, or whether a skill can carry it. Commands run from a chat do get `CLAUDE_PID` and `CLAUDE_CODE_SESSION_ID` (seen in 2.1.335 in VS Code, not found in the docs).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- The offer is one new rule in `skills/grill-how/SKILL.md`: "**Offer a prototype**: when a question has 2 or more really different answers and seeing them run would help the user choose, or the user says "try it", offer `/cross-prototype` with a yes/no. Never run it without a yes." `skills/cross-plan/SKILL.md` does not change.
- One small program saves and deletes the versions, so that what is kept is safely saved before anything is deleted. The agent runs it and never does those steps by hand.
- A small background helper starts with the versions, waits for the chat to end, deletes them and stops. It needs no setup by the user. Test first that closing a VS Code tab ends the chat's process. If it does not, stop and ask the user.
- The switcher is made once, tested, and reused for every prototype. The agent fills in only the versions.
- Versions are plain web pages that need nothing installed, unless the thing belongs on an existing page or the answer depends on the project's code.
- Each saved prototype has its own side branch, `prototype/<short-name>`, with its files in a `prototypes/` folder, as the `/cross-map` hook requires.
- The program and `show-prototype` are Python 3 with the standard library only, like `show-plan`.
- In `/grill-how`, `/cross-map` and `/cross-research`, only the lines that conflict change.
- `/cross-map` changes in three places only: step 4 of `skills/cross-map/playbooks/prototype.md` (link to the branch `/cross-prototype` made, and save nothing again), and in `skills/cross-map/SKILL.md`, "Files On Their Own Branch" (research only) and "Pass that rule on" (no mention of agents that `/cross-prototype` starts, because it builds in the user's chat).
- `/cross-research` changes only where it names `prototypes`: the description, the list of types (8 becomes 7), the "try it" rule and the run order in `skills/cross-research/SKILL.md`. The empty `skills/cross-research/playbooks/conjure-prototypes.md` is deleted, and the `Output Type` entry in `GLOSSARY.md` says seven. These are text edits: nobody runs `/cross-research`.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] What is a prototype session like?: https://github.com/rosscarmen71/cross-stack/issues/35

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 19.1 | Keeping and deleting | `plan/plan-19/task-1.md` | `skills/cross-prototype/tools/prototype.py`<br>`skills/cross-prototype/templates/note.md` |  | yes |
| 19.2 | The A/B/C buttons | `plan/plan-19/task-2.md` | `skills/cross-prototype/templates/switcher.html` |  | yes |
| 19.3 | The skill itself | `plan/plan-19/task-3.md` | `skills/cross-prototype/SKILL.md`<br>`skills/cross-prototype/playbooks/**` | 19.1, 19.2 | yes |
| 19.4 | show-prototype | `plan/plan-19/task-4.md` | `tools/show-prototype`<br>`docs/show-prototype.md` | 19.1 | yes |
| 19.5 | Telling the rest of the stack | `plan/plan-19/task-5.md` | `skills/grill-how/SKILL.md`<br>`skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/prototype.md`<br>`skills/cross-research/SKILL.md`<br>`skills/cross-research/playbooks/conjure-prototypes.md`<br>`GLOSSARY.md`<br>`README.md`<br>`docs/README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/images/build.py`<br>`docs/images/pick-a-skill.svg` | 19.3, 19.4 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
