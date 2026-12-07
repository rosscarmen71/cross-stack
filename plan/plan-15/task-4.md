# Sub-plan: Counting, estimate and flat mode

**plan-id:** 15  ·  **task-id:** 15.4  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.3, 15.5

## Goal
`/cross-execute` shows its agent estimate and waits for the user's answer before any agent starts, limits the run with `Agents alive at once` and slot budgets, warns when the run far exceeds the estimate, opens the live run page, and still works where agents cannot start agents.

## Why
- **Why the user wants this:** It is unclear which agent does what and who starts whom, and they want sub-agents used to their maximum reasonable capacity.
- **Why this result:** Multi-agent runs cost about 15x the tokens of a chat, so the user sees the size of a run first and hears when it grows past that.
- **Why this approach:** A shared counter would be race-prone, so slots are handed down as budgets (ADR 0019). The main agent and the Execution Agent already talk by Return and resume, so flat mode uses the same channel.

## Out of scope
- How an Execution Sub-agent uses its slots, and how it asks for a Judge when it has no Agent tool (15.3).
- The live run page itself (15.5) and the status file rules (15.1, 15.2).
- The estimate formula, the limits and the exact wording of the messages, which are in the Sub-agent Standard (15.1).
- `docs/` and the ADRs (15.8).

## Permissions
- Inherited from the plan.

## Final State
Before a run, the user sets `Agents alive at once`, sees "This run will start about N agents." with a line per Task, and answers. Only then are old status files cleared, `run.json` written, the live run page opened and the Execution Agent started. The Execution Agent shares its free slots between the entries that are ready, and messages the main agent once when the run passes the warning limit. Where agents cannot start agents, the main session starts each one the Execution Agent asks for, a fresh Judge included, and the user is told once. The final report lists everything any agent left undone.

### Final Verification
- `plan/plan-15/task-4-demos/01-what-you-see-in-chat.html` (+ `01-what-you-see-in-chat.spec.md`): the chat at the start of a run, at the warning and in flat mode, beside the messages the agents exchange. Playbook: `interactive-prototype`.
- **The estimate comes first** (rule 7, NN f). No agent starts, no status changes and no old status file is deleted before the user has seen the estimate and answered. **Verify by:** the order of the transcript, for a yes and for a no.
- **The estimate is right** (rule 7). It follows the standard, its cap on Helpers per Task included. Its total equals the standard's formula for the Tasks in the run, including Tasks added because others depend on them, and the breakdown adds up to it. **Verify by:** the demo's sample plan gives 15: 4 for the run, 9 for Task 21.1 and 2 for Task 21.2. A Task whose files sit in 7 separate folders gets 5 Helpers.
- **`Parallel entries` is gone** (plan `How`, "Counting"). **Verify by:** a search of `skills/` and `agents/` finds it nowhere, and the run asks for `Agents alive at once`, naming the standard's default.
- **The ceiling holds** (rule 4, NN d). Judges, Verification Handlers and the Execution Agent count. An entry with no slot for its sub-agent and that sub-agent's Judge stays `pending` and starts when slots free up. **Verify by:** a sample run with 5 ready entries on the default setting; the status files never show more alive than the setting.
- **Equal shares** (plan `How`, "Counting"). The Execution Agent counts as 1 of the default 10, so its Brief gives it 9 slots. With 2 ready entries, each Execution Sub-agent's Brief gives it 3 slots. **Verify by:** all three Briefs.
- **One warning, and the run goes on** (rule 7). The user sees the standard's warning line once, after the first count past the limit, and no entry stops or waits because of it. **Verify by:** a sample run given an estimate of 2.
- **The live page is open** (rule 8). The page opens after the answer and before the first agent starts, and shows no agent of an older run. If it cannot start, the user gets one line and the run goes on. **Verify by:** a run with an old status file and an old claim of the same name in `agents-live/`, and a run with the tool made to fail.
- **The page knows the limits** (plan `How`, "Live view"). After the answer and before the first agent starts, `agents-live/` holds only `run.json`, with the estimate and the alive limit the user saw, and the warning limit the standard gives for that estimate. It is never counted as an agent. **Verify by:** read the folder at the first Agent call, and compare the count in a warning with the number of other files.
- **Flat mode works** (rule 13, NN e). With nesting off, the run completes, every agent is started by the main session, "Nesting is off on this install; agents work flat." appears exactly once, and every verification is run by a fresh Judge. **Verify by:** the transcript of a run with nesting disabled.
- **Names give nothing away** (plan `How`, "No leaks"). The names of Judges, Verification Handlers and their Helpers never say what a Check tests, in start requests and on the live page. **Verify by:** every name in `agents-live/` after the sample runs.
- **The main agent only carries messages in flat mode** (ADR 0003). Each Brief it starts and each Return it passes on is word for word the one it was given. **Verify by:** comparing them in the same transcript.
- **Research is started by the Execution Agent** (plan `How`, "Research during a run"). When a sub-chef Returns `blocked` on an outside fact, the Execution Agent gets it researched, then starts a fresh sub-chef with the findings on the same branch. No Research Agent is ever below a sub-chef. **Verify by:** a sample run, only once the user says `/cross-research` is ready. Until then, give the Execution Agent findings written in advance, and check what it starts next.
- **Undone work reaches the user** (rule 12, NN g). The final report lists every "Not done" line of every Return that nobody handled. **Verify by:** the `ui/toast.js` case of 15.3's demo, run to the end.
- **Briefs** (rule 10). Every Brief this Task's files describe has the five labelled parts. **Verify by:** every Brief the main agent and the Execution Agent wrote in the sample run.
- **One home for the numbers** (NN i). **Verify by:** a search of this Task's files for the limits, the default and the warning factor finds none. `Fix attempts` is a different setting and keeps its value.
- **Older layer tests this may break:** the same snapshot guards as 15.3 (`test/plan_1/test_task_1_agent.py`, `test/plan_5/test_plan_level.py`), which skip themselves once plans 1 and 5 are `done`, and any Check plans 6, 7 and 9 add for `skills/cross-execute/SKILL.md` or the Run Settings table. Only a Verification Handler changes them.

## Current Delta
- `SKILL.md` step 0 and `agents/cross-execute-chef/AGENT.md` ask for and define `Parallel entries`, which counts entries and not agents.
- `SKILL.md` step 1 goes from confirming the ids straight to setting statuses and starting the Execution Agent. There is no estimate, page or clean-up of status files.
- `SKILL.md` step 1.4: the main agent "only passes the Execution Agent's questions to the user, resumes it with the answers". It cannot pass on a warning or start an agent for the Execution Agent.
- `AGENT.md`, "**You never ask the user.**": the Execution Agent reaches the main agent only by ending.
- `SKILL.md` step 3.2, "**Parallel entries.**" and step 1: leave Judges, Verification Handlers and fix sub-agents uncounted.
- `SKILL.md` non-negotiable 5 and `AGENT.md`, "**You are the only writer**": forbid a starter to write its Helpers' file lists and an agent to write its own status file.
- `SKILL.md` step 4.4: the report has no list of undone work from Returns.
- Nothing says what happens when the Execution Agent has no Agent tool.
- Plan 7 lets an Execution Sub-agent call `/cross-research`. Nothing lets the Execution Agent do it.

## How
Edit only the lines below. They are quoted as they read before plans 6, 7, 9, 14 and 17. Where one of those reworded a line, make the same change to the new wording and keep what it added: plan 6's dependency check, plan 7's `.V` PR, merge check on every message and cleanup, and plan 9's snapshot step. `playbooks/handle-plan.md` needs no edit: a `plan` entry is "carried out exactly like a `task` entry", so it gets slots and a Brief the same way.

**How the two agents talk**

| Direction | When | How |
|---|---|---|
| Execution Agent → main | it needs the user, or it is finished | It ends with a Return, as today. |
| Execution Agent → main | the warning, or nesting found off lower down | `SendMessage` to `main`. It does not end, and waits for no answer. |
| Execution Agent → main | it has no Agent tool and needs an agent | It ends with a Return that holds start requests. |
| main → Execution Agent | the user answered, or an agent it asked for returned | The main agent resumes it with `SendMessage`, as today. |

**`skills/cross-execute/SKILL.md`**
- Non-negotiable 5: after "Every other agent reports to it.", add: "Three exceptions: every agent writes its own status file in `plan/plan-<id>/agents-live/`, the main agent writes `run.json` there, and an agent that starts Helpers writes their file lists."
- Non-negotiable 6: after "not in any other file.", add: "One exception: the main agent copies `Agents alive at once` into `agents-live/run.json` for the live run page. No agent reads its settings from there." In step 0.4, after "or any other file", add ", except `run.json` (step 1)".
- Step 0 goals: "The user has set `Parallel entries` explicitly." becomes "The user has set `Agents alive at once` explicitly."
- Step 0.2 becomes: "Ask the user explicitly how many agents may be alive at once (`Agents alive at once`), and tell them the default from the Sub-agent Standard (`../standard-sub-agents/SKILL.md`). Every agent of the run counts. If the number has no room for the Execution Agent, one Execution Sub-agent and its judge, say so and ask again."
- Step 1: after step 2 and any check plan 6 or 7 added to it, and before "Update the state of the plan", add this step and renumber the ones after it:
  > 3. **Show the estimate and wait.** Work it out from the Road Map and the Sub-plans of every Task that will run, as the Sub-agent Standard says. Show its estimate line, then a table with one row for the run itself and one per Task, and ask whether to start. Start no agent, change no status and delete nothing before the user answers. If they change what runs, show the new estimate and ask again. If they say no, stop here.
- Step 1, before "Hand over to the Execution Agent", add:
  > 5. **Open the live run page.** Delete the whole folder `plan/plan-<id>/agents-live/`, create it again and write `run.json` there: `{"estimate": <N>, "alive_limit": <Agents alive at once>, "warn_past": <the warning limit the Sub-agent Standard gives for N>}`. Then start `python3 <skill-dir>/tools/serve-run.py <project-root>` in the background. The first line it prints is the URL. Run `open "<printed-url>?run=plan-<id>"`. If it does not start, tell the user in one line and go on. Do this once per run, never when you resume the Execution Agent.
  The whole folder goes because 15.2 keeps the claims on status files in `agents-live/.claims/`. An old claim would stop the next run's agent of the same name from writing its file.
- "Hand over to the Execution Agent": "Its brief holds the goal, the absolute path to this file, the project root, the confirmed ids, and the Run Settings changes from step 0." becomes:
  > Its Brief has the five parts of the Sub-agent Standard. Goal: the goal of the plan. Files: the project root, this file's absolute path and the confirmed ids. Rules: its Nesting Depth, its slots (`Agents alive at once` less one for itself), and the Run Settings changes from step 0. Return: the report of step 4.4, or a question. Already ruled out: what the user ruled out in this chat, or "none". It also holds the estimate.
- Same step: "it only passes the Execution Agent's questions to the user, resumes it with the answers, and runs steps 4.5 and 4.6." becomes:
  > it only passes the Execution Agent's questions to the user, resumes it with the answers, shows the user its warning as soon as it arrives, without stopping anything, starts agents for it when nesting is off (["When Nesting Is Off"](#when-nesting-is-off)), and runs steps 4.5 and 4.6.

  Update the step numbers in this sentence and elsewhere only if they changed.
- Step 3.2 rules: replace "**Parallel entries.**" and its text with:
  > * **Agents alive at once.** You hold the slots in your Brief, and every agent you start takes one, whatever its kind. When you start entries, divide your free slots between their Execution Sub-agents as "Slot budgets" in the Sub-agent Standard says, and put each budget in its Brief. Entries that do not fit stay `pending`. The slots come back when the sub-agent ends. A judge, Verification Handler or fix sub-agent you start yourself waits for a free slot too.
  > * **Count what the run has started.** Each time you start an agent or one reports, count the `.json` files directly in `plan/plan-<id>/agents-live/`, without `run.json`. The first time the count passes the warning limit of the Sub-agent Standard, send the standard's warning line to `main` with `SendMessage` and carry on. Send it once per run.
- Step 3.2, step 1: "as far as `Parallel entries` allows" becomes "as far as your slots allow".
- Step 3.2, step 3: after "add its notes and the choices it made to `road map evolution` as dated lines", add "Do the same with every \"Not done\" line. A `partly done` Return changes no status by itself: the entry's status is the one its \"Entries\" line gives. A Return that is `blocked` for lack of slots leaves its entry `running`: resume the sub-agent with a bigger budget as soon as you have it, before you start any other entry."
- Step 3.2, after step 5, add this step and renumber "**Repeat**":
  > 6. **Get a fact from outside the repo.** When an Execution Sub-agent Returns `blocked` with such a question, its entry stays `running`. Run `/cross-research` as an agent caller, with the question and its options as the request and `Save: no`. You start the Research Agent yourself. It is a role, so it waits for free slots, and its budget must hold at least one researcher. It and the agents below it belong to this run, so their status files go in this plan's `agents-live/`. Then start a fresh Execution Sub-agent, under a new name, with `playbooks/handle-task.md` step 9, the findings word for word and the earlier Return. The worktree, the branch and the file list stay. If the research needs the user, the entry becomes `needs-human` (step 4).

  Add this step only if plan 7 has wired `/cross-research` in. If it has not, leave it out and say so in the Return.
- Step 4.4: after the bullet "every entry not `done`", add: "everything any agent left undone that nobody handled, each with its reason and who reported it, or \"nothing\";".
- "Handle An Unlabeled Entry": "Its brief opens with the goal, then holds the absolute path" becomes "Its Brief has the five parts of the Sub-agent Standard and opens with the goal. It holds the absolute path".
- Add this section before "## Handle An Unlabeled Entry":
  > ## When Nesting Is Off
  >
  > An agent that should be able to start agents but has no Agent tool says so in its Return, and whoever gets that Return passes it up. The main agent tells the user the Sub-agent Standard's notice the first time it hears this, and never again in the run. The estimate does not change.
  >
  > **The Execution Agent without an Agent tool** still runs steps 2 to 4.4, and still never writes code, runs Checks or edits the Verification Layer. Wherever a step says to start or resume an agent, it ends with a Return that holds one start request for each agent that may run now, inside the same ceilings:
  >
  > ```md
  > ### Start request: <agent name>
  > - **Action:** start <agent type>, on <model> | resume
  > - **Brief:** <the whole Brief, or the message to resume it with>
  > ```
  >
  > The name of a judge or Verification Handler is neutral, such as `T1-judge-1`, as the Sub-agent Standard says.
  >
  > **The main agent** starts or resumes each one in the background with exactly that text. It adds nothing, does none of the work, and starts nothing the Execution Agent did not ask for. Each time one returns, it resumes the Execution Agent with the Return, word for word. The Execution Agent records it and answers with the next start requests, or with none while others are still running.
  >
  > **Every verification still gets a fresh judge.** An Execution Sub-agent stops at a verification point and asks for one (`playbooks/handle-task.md` step 8). The Execution Agent briefs a new judge as `playbooks/handle-verification.md` says, saves its verdict, and asks for the sub-agent to be resumed with it.
  >
  > If only an agent further down has no Agent tool, the agent that started it starts the judge for it in the same way.

**`agents/cross-execute-chef/AGENT.md`**
- "**You are the only writer**": "and the file lists in `plan/plan-<id>/file-scopes/`" becomes "and the entries' file lists in `plan/plan-<id>/file-scopes/`. An agent that starts Helpers writes theirs".
- "**The agents you start:**": "Start every brief with the goal, then give facts and paths only." becomes "Follow the Sub-agent Standard (`~/.claude/skills/standard-sub-agents/SKILL.md`) for every Brief, and give a judge facts and paths only. If you have no Agent tool, follow \"When Nesting Is Off\" in `SKILL.md`."
- In the same bullet, after "(Verification Handlers)", add "and, for a fact from outside the repo, `cross-research-chef` through `/cross-research` (`SKILL.md` step 3.2)", under the same condition. Wherever plan 7 has the `Undecided choices` row say that an Execution Sub-agent calls `/cross-research`, say that the Execution Agent does.
- "**You never ask the user.**": after "It resumes you with the answers.", add "Only two things go to `main` with `SendMessage` while you carry on: the warning that the run has outgrown its estimate, and that an agent below you found nesting off."
- Replace the `Parallel entries` row with:
  > | Agents alive at once | the Sub-agent Standard's default | The most agents of this run that may be alive at once. Every agent counts, you included. You share it out as slots (`SKILL.md` step 3.2). The user is always asked for this one. |

### How out of scope
- A shared counter file, a version check for nesting, or a separate limit on Execution Sub-agents.
- Taking slots back from a running agent.
- Pausing or stopping a run because of the warning.
- A second estimate when nesting turns out to be off.
- Running `/cross-research`, in the work or in a Check, before the user says it is ready.

## Context
None.

## Other Specs
- ADR 0019 (slot budgets), ADR 0004 (Run Settings are written nowhere) and ADR 0003.
- `run.json` is only for the page (plan `How`, "Live view"). The Execution Agent gets the estimate and its slots in its Brief.
- Global demo `plan/plan-15/demos/03-watch-a-run.html` shows the live page that this Task opens.
