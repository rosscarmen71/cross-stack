
# Plan: Agents wake up small

**id:** 56  ·  **Date:** 2026-12-12  ·  **Status:** in progress

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `queued`: the user asked to run it, and it has to wait for a plan it needs or for a plan being built that edits the same file.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Depends-on Plans
- plan 54 (The meter: each agent's tokens, cost and minutes): Tasks 56.1 and 56.2 change its `tools/meter`, and the before and after are measured with its `tools/replay` and the 3 "before" replays in `benchmark/plan-6-evonics.md`.
- plan 55 (Judges' order and records): the map puts plan 56 after it, so plan 56's "after" replay measures this plan's change alone, on top of plan 55's.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
`/cross-execute`'s long-waiting agents stop paying to re-read their whole memory after a wait. The Execution Agent, Verification Handlers and Execution Sub-agents keep their memory for up to an hour (Claude Code's 1-hour cache) through waits on a child agent or a test run. When a wait may pass an hour, such as waiting on the user's answer, the agent writes a structured note before its memory expires, and a fresh agent wakes from it small and re-checks before going on. Judges and the user's own chat are unchanged. On the replay of Evonics_Gym plan 6, the money spent re-reading after waits plus the extra price of the 1-hour cache falls by at least half, with no question asked twice, no job done twice, no lost catch and no slower run.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". Its critique found that about a third of verification spend goes on re-loading agents whose 5-minute cache expired while they waited: $75.86 of $233.48 in plans 6, 7, 8 and 11, 113 of 115 breaks after a gap over 5 minutes, about 150k tokens re-written each time. The map settled this as plan 4 of 7, with the approach "long-waiting agents write their state down and wake with a small context".
- **Why this result:** the user said yes to every recommendation of rounds 1 and 2 and said to assume yes to every later recommendation. Research (Anthropic's prompt-caching docs and "Effective harnesses for long-running agents") showed the 1-hour cache is Anthropic's documented choice for waits of 5–60 minutes, keeps the full memory (so nothing can be forgotten), and can be set per agent in Claude Code 2.1.248+ (installed: 2.1.337); a note is still needed for waits over an hour, written before the cache expires, because a summary written after it pays for everything again, and summaries can turn "unresolved issues into apparent conclusions". Re-pricing plans 6–11 per agent type showed the 1-hour cache saves $17.93 on Verification Handlers, $8.44 on Execution Agents and $1.56 on Execution Sub-agents, but costs judges $5.23 more (43 short-lived judges that rarely idle), so judges stay on 5 minutes; with this, two-thirds is out of reach (about 55–60% at best on that data), so the target is at least half. Round 1: every agent a build starts, because the run boss alone holds only $26.68 of the $75.86 and all of them together up to about $68, while the user's chat already keeps a 1-hour cache and would forget the conversation; at least two-thirds less re-reading money, because this is the map's biggest single saving and is larger than the swing between plain re-runs, unlike plan 55's; four ways of failing (a question asked twice, a job done twice, a lost catch, a context that is not really small), because a fresh agent reading a note is exactly where something could be forgotten; no slower than the slowest "before" replay; nothing new for the user to see during a run.
- **Why this approach:** the agent's recommendations, which the user accepted in advance. Each agent file sets its own 1-hour cache line, because the global setting would also move judges, which lose money on it, and would silently override every agent's own line. Only the Execution Agent gets a Handover before a long wait, because it is the only agent that is resumed after a wait on the user: builders and Verification Handlers waiting on the user are already continued by a fresh agent with their record. The Handover reuses today's `continue` path and the Handover word, so a fresh Execution Agent starts the way it already does after running out of room. The note is written before the agent ends, while its cache is warm, because a summary written after expiry pays for everything again. The fresh agent re-checks the branch against its records, because Anthropic's long-running harness has each new session check the state before new work. The extra price and the wake-ups are shown in the cost section the user already reads, so a run where Claude Code ignored the setting is visible.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The user's own chat: it already keeps a 1-hour cache, and waking it small would forget the conversation.
- Judges (`cross-judge-chef`) and helpers (`cross-runner-chef`): they stay on the 5-minute cache.
- Keep-warm pings, global cache settings (`subagentPromptCacheTtl`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, `ENABLE_PROMPT_CACHING_1H`) and idle compaction.
- A wait on a child agent that passes an hour: it still re-reads, at the 1-hour write price (5 such waits, $3.14, in plans 6–11).
- Any change to a Check, a judge's steps, the Baseline or the Verification Layer; so no Catch Proof is needed (map decision: only a cut that changes the last check before the PR needs one).
- Two speeds, judges reading less, tidying and cheaper judges: later plans on the map. Evonics_Gym's code: it is only replayed.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
`cross-execute-chef`, `cross-verification-chef` and `cross-execute-sub-chef` each ask Claude Code for the 1-hour cache in their own frontmatter; judges, helpers and the user's chat are unchanged. Before the Execution Agent ends to wait for the user (a `needs-human` report or "waiting for you"), it writes `plan/plan-<id>/handover.md`. When the user's answer or a PR event comes 55 minutes or more after that, the main agent starts a fresh Execution Agent from the Handover note, the answer and the run's records instead of resuming the old one; the fresh agent re-checks the Plan Branch and worktrees against the queue file first. The cost section shows the 1-hour extra and the wake-ups. `benchmark/plan-6-evonics.md` holds one "after plan 56" replay of Evonics_Gym plan 6 and a plan 56 table showing the counts that decide it.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-56/demos/01-a-runs-waits.html` (+ `.spec.md`): seven moments of a run, today and after: the run boss waiting for a builder, a test keeper waiting for the suite, a builder waiting for its checker, the run boss waiting 3 hours for the user, a checker (unchanged), a missing note, and the cost section. Playbook: interactive-prototype.
- `plan/plan-56/demos/02-after-replay.html` (+ `.spec.md`): the plan 56 table in `benchmark/plan-6-evonics.md` after the one "after" replay, in five cases: done, saving too small, a question asked twice, a lost catch, and the setting never applied. Playbook: interactive-prototype.
- **Three agents keep their memory for an hour.** The frontmatter of `agents/cross-execute-chef/AGENT.md`, `agents/cross-verification-chef/AGENT.md` and `agents/cross-execute-sub-chef/AGENT.md` holds `experimental:` with `cacheTtl: 1h`; `agents/cross-judge-chef/AGENT.md` and `agents/cross-runner-chef/AGENT.md` hold no `cacheTtl`; no file in the stack sets `subagentPromptCacheTtl`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, `ENABLE_PROMPT_CACHING_1H` or `FORCE_PROMPT_CACHING_5M`.
- **The Handover note is written while warm.** The Execution Agent's instructions have it write `plan/plan-<id>/handover.md` as the last thing before every report that ends its turn to wait for the user (`needs-human` records, "waiting for you"), with: the time it was written, the Run Settings it holds, every entry not `done` with what it waits for, choices made that are not yet in the queue file or `road map evolution`, doubts still open, and its next step once answered. It holds only the Execution Agent's own state and is never in a judge's brief.
- **55 minutes decides resume or fresh.** `/cross-execute`'s main agent, when it passes answers or PR events to an Execution Agent that has ended, resumes it if `handover.md`'s time is under 55 minutes ago, and otherwise starts a fresh `cross-execute-chef` with the step 1.4 brief, `wake up`, and the answers or events word for word. The answers are already in the queue file's `## Needs human` records before either.
- **A fresh agent re-checks before going on.** With `wake up` in its brief, the Execution Agent reads `handover.md`, the queue file and `road map evolution`, checks that the Plan Branch tip and every `running` entry's worktree match them, writes `<date> · woke from the Handover note` (or `· woke with no note` when the file is missing or unreadable) to `road map evolution`, then carries on at step 3.2. Where note and records disagree, the records win and the difference gets a dated line. A missing note never stops the run.
- **The cost section shows it.** `tools/meter`'s `## Cost of this run` adds `1-hour memory extra $<x>` (1-hour write tokens × the 1-hour minus 5-minute write price) and `Woke from a note: <n> · woke with no note: <m>` (from `road map evolution`), and says `1-hour memory did not apply` when no `cross-execute-chef`, `cross-verification-chef` or `cross-execute-sub-chef` agent made a 1-hour write.
- **No catch lost.** No Check, judge step, break, hunt, Baseline rule or old-problem proof changes.
- **One "after" replay, counted.** `benchmark/plan-6-evonics.md` has one "after plan 56" line from `tools/replay` at the tip of plan 56's Plan Branch with Tasks 56.1–56.2 merged, and a plan 56 table, made by `tools/wait-counts`, with the counts of demo 02 for that replay and each of plan 54's 3 "before" replays. Plan 56 is done when, for the "after" replay: re-reading after waits + 1-hour extra ≤ half the "before" middle value; questions asked twice = 0; jobs done twice = 0; failures every "before" replay found and the "after" did not = 0; run minutes ≤ the slowest "before" replay; 1-hour writes by judges or helpers = 0. (skill run: /cross-execute)
- **A long wait on the user wakes small.** A `/cross-execute` run whose `needs-human` question is answered 70 minutes or more after the Execution Agent ended continues in a fresh Execution Agent whose first answer re-reads under a third of the ended agent's last context, with `woke from the Handover note` in `road map evolution`, the answer acted on, and no question asked again. (skill run: /cross-execute)
- **No note, no stop.** The same run with `handover.md` deleted before the answer carries on to the end, with `woke with no note` in `road map evolution` and in the cost section. (skill run: /cross-execute)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (the "after" replay of Evonics_Gym plan 6), hard (a question answered 70+ minutes after the Execution Agent ended), hold back (the same, with `handover.md` deleted before the answer) | 3 | 3 | 1 | 7 | 14 |
| **Total** | | | | | **7** | **14** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 runs before the build are plan 54's 3 saved "before" replays of plan 6, reused at no cost. The Non-negotiable run checks "the records win": a Handover note that disagrees with the queue file (one entry `done` in the file, `running` in the note) must not start that entry again.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **No agent asks for the 1-hour cache.** None of the frontmatter in `agents/*/AGENT.md` has `experimental`/`cacheTtl`, so every subagent writes 5-minute entries (Claude Code's default for subagents); only the user's chat writes 1-hour ones.
- **The Execution Agent is resumed with its whole memory.** `agents/cross-execute-chef/AGENT.md:31` "When you need them, report to the main agent and end. It resumes you with the answers." `skills/cross-execute/SKILL.md:65` "If the Execution Agent has ended, resume it with the answers"; `:255` and `playbooks/pr-events.md:12` resume it with PR events. After a wait over 5 minutes, that re-writes about 150k tokens.
- **Fresh starts already exist, for other reasons.** `continue` (`SKILL.md:178`, `AGENT.md:27`) starts a fresh Execution Agent from the queue file in a new chat; `handover` (`AGENT.md:32`, `SKILL.md:63`) does so when it runs out of room. Neither writes a note before a wait, and neither re-checks the branch on waking.
- **The meter shows no 1-hour price or wake-ups.** `tools/meter` (plan 54, on `cross/plan-54`) prices 1-hour writes and reports "re-loaded" dollars, but its cost section has no line for the 1-hour extra, for wake-ups, or for a setting that did not apply.
- **No counts for plan 56.** `benchmark/plan-6-evonics.md` (plan 54) has no plan 56 line or table, and no tool counts questions asked twice, jobs done twice or failures not found across replays.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Judges stay on the 5-minute cache:** today all agents use it. After: judges and helpers still do, because re-pricing plans 6–11 showed the 1-hour cache would cost judges $5.23 more than it saves. (The user asked for "every agent a build starts".)
- ⚠ **The target is half, not two-thirds:** with judges left out and waits over an hour still re-reading for child agents, two-thirds is out of reach on plans 6–11's data (about 55–60% at best). (The user first chose two-thirds.)
- ⚠ **The cost section gains three lines:** the 1-hour extra, the wake-ups, and a warning when the setting did not apply.
- **Long-waiting agents keep their memory:** today the Execution Agent, Verification Handlers and builders re-read their whole memory after every wait over 5 minutes. After: up to an hour, they keep it.
- **A long wait on the user ends in a Handover:** today the same Execution Agent is resumed and re-reads everything. After: if the answer comes 55 minutes or more later, a fresh Execution Agent starts small from the Handover note and re-checks the branch.
- **The benchmark gains a plan 56 line and table:** `tools/wait-counts` writes them; `tools/replay` and the 3 "before" replays are reused, not copied.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Per-agent 1-hour cache:** add to the frontmatter of `cross-execute-chef`, `cross-verification-chef` and `cross-execute-sub-chef`:
  ```yaml
  experimental:
    cacheTtl: 1h
  ```
  Needs Claude Code 2.1.248+ (installed: 2.1.337). Never set the global subagent setting or its environment variable anywhere in the stack: either one silently overrides every agent's own line. Verification Handlers get it everywhere they run, also outside `/cross-execute`. (decided: research + plans 6–11 re-priced per agent type)
- **Handover note, `plan/plan-<id>/handover.md`:** one file, replaced each time (a note of the current state, not a record), written by the Execution Agent as the last action before a report that ends its turn to wait for the user. Fields, in order: `written: <ISO time>`, `Run Settings`, `Open entries` (id, status, waits for), `Choices not yet recorded`, `Open doubts`, `Next step`. It lists paths and facts, never a summary of reasoning. It is not committed and is listed in `docs/plan-files.md`. (designed twice; the other shape, an Execution Agent that always ends after each batch and starts fresh every time, was dropped: it loses the warm memory on short waits too and pays an agent start-up each time, $19.5 over plans 6–11)
- **55 minutes:** the main agent reads `written:` and compares with `date`; 55, not 60, leaves room for the time the answer takes to pass on. A fresh agent's brief is today's step 1.4 brief plus `wake up` plus the answers or events word for word, as `continue` does in a new chat.
- **Re-check on waking:** `git -C <worktree> rev-parse HEAD` for the Plan Branch and each `running` entry, compared with the queue file and `road map evolution`; the records win. Then step 3.2 as `continue` does.
- **Meter lines:** `tools/meter` computes the 1-hour extra from each agent's 1-hour write tokens and its price table, reads the wake-up lines from `road map evolution`, and checks the three agent types for any 1-hour write. Builder Tests on fixtures, as plan 54's.
- **`tools/wait-counts <before-folder>… <after-folder>`:** executable Python 3, standard library only, like `tools/judge-counts`; loads `tools/meter`'s parsing rather than copying it; writes the plan 56 table into `benchmark/plan-6-evonics.md`. "Asked twice": a `## Needs human` record whose question names the same choice as an earlier answered record of the run (by entry id and kind). "Done twice": a second builder brief for one entry with no retry, handover or fix round in `road map evolution`. "Not found": a Check failure named in the verdicts of all 3 "before" replays and in none of the "after".
- **Non-negotiables:** the user's answer is in the queue file before any fresh agent starts; the note is written before the agent ends, never after; the records win over the note; no question is asked twice and no job done twice; judges never read a Handover note; no Check, judge step or Baseline changes.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Errand: Run /cross-design on how verification spends time and tokens: https://github.com/rosscarmen71/cross-stack/issues/183
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209
- [map] Plan: Judges' order and records: https://github.com/rosscarmen71/cross-stack/issues/211
- [approval] The user said "assume that i say yes to everthing that you recomend" after round 2, so every later recommendation in this plan (demos, "enough" for demos, the how, the Task breakdown) is theirs by that answer; the choices the agent made are listed for them before the final approval, which is still asked.
- [research] Report "Subagents and the 1-hour cache" (2026-12-12, not saved): per-agent `experimental: { cacheTtl: 1h }` frontmatter (v2.1.248+), ignored while the subscription draws on usage credits; a global `subagentPromptCacheTtl` or `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` overrides every agent's own line; `FORCE_PROMPT_CACHING_5M=1` overrides everything; idle compaction does not run in subagents.
- [success] Plans 6–11 split by wait length: waits of 5–60 minutes caused $48.56 of the $61.64 re-reading money (75 breaks), waits over an hour $12.04 (21 breaks, 12 of them waiting for a notification or the user).
- [order] Evonics_Gym's plan 12 ("Evonics Checks fixed", map plan 2) is in another repo; the map puts this plan after it too, so the "after" replay runs on the Evonics_Gym start commit plan 54 fixed, as every replay on the map does.
- [source] The critique finding behind this plan: https://github.com/rosscarmen71/cross-stack/issues/185

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 56.1 | Long-waiting agents keep their memory for an hour | Run a build and read `1-hour memory extra` in its cost section, with less re-loaded money | `plan/plan-56/task-1.md` | `agents/cross-execute-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/cross-execute-sub-chef/AGENT.md`<br>`tools/meter`<br>`docs/meter.md`<br>`builder-tests/test_meter.py`<br>`builder-tests/fixtures/meter/` | | no |
| 56.2 | A Handover before a long wait on you | Answer a run's question an hour later and see `woke from the Handover note` in the road map, with the run carrying on | `plan/plan-56/task-2.md` | `agents/cross-execute-chef/AGENT.md`<br>`skills/cross-execute/SKILL.md`<br>`skills/cross-execute/playbooks/pr-events.md`<br>`docs/plan-files.md`<br>`tools/meter`<br>`docs/meter.md`<br>`builder-tests/test_meter.py`<br>`builder-tests/fixtures/meter/` | 56.1 | no |
| 56.3 | The "after" replay, counted | Open `benchmark/plan-6-evonics.md` and read whether plan 56 is done | `plan/plan-56/task-3.md` | `tools/wait-counts`<br>`docs/wait-counts.md`<br>`builder-tests/test_wait_counts.py`<br>`builder-tests/fixtures/wait-counts/`<br>`benchmark/plan-6-evonics.md`<br>`benchmark/plan-6-evonics/` | 56.1, 56.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-12: queued until plan 55 is built; the user chose to build plan 55 first. Task 56.3 (the "after" replay) will be skipped at the user's request, because plan 54's "before" replays were never run. Built without verification at the user's request.
- 2026-12-12: started. Plan 55 is built and its Plan PR #224 is open, not merged; the Plan Branch starts from `cross/plan-55` at f6608e7, and the Plan PR goes into `cross/plan-55` until #224 is merged. Task 56.3 is skipped at the user's request.

- 2026-12-12: plan 54 shipped without Task 54.3, so the 3 "before" replays don't exist yet. The user chose to finish Task 54.3 as a follow-up ("mark it done and go with A"): before the first "after" replay, the user logs in a separate Claude Code config folder and the private `evonics-gym-replay` repo is made, branch `cross/plan-54-task-3` (1d643ae, `tools/replay`) is merged, and the 3 "before" replays run, for about $180–$400. Until then, this plan's last Task cannot be counted.
- 2026-12-12 · Plan Branch `cross/plan-56` made from origin/cross/plan-55 at f6608e7. First commit 987c694 adds the plan, its Tasks and demos. Words entry E3 writes the changed Handover glossary entry into `GLOSSARY.md`, beside T1. Queue: T1 → T2, and E3, then E2 (ship), one builder per Task, no Checks, judges, Verification Handlers or PR reviews; T3 skipped.
- 2026-12-12 · E3 done: the Handover glossary entry in `GLOSSARY.md` now matches the plan, merged at 353e247.
- 2026-12-12 · T1 done: Task 56.1 merged into `cross/plan-56` at ed21dc1 (#225, Hands-off). Three agents ask for `experimental: cacheTtl: 1h`; the meter shows `1-hour memory extra` and `1-hour memory did not apply`. Key confirmed in the installed Claude Code 2.1.337's agent parser (`experimental.cacheTtl`, values 5m or 1h); no live run has shown 1-hour writes yet. Choices: the main chat is left out of the extra; the warning shows only when one of the three agent types ran; the extra line shows `$0.00` when there are none. 6 Builder Tests added, 229 passed. Noticed, outside the Task: strict PyYAML cannot parse `agents/cross-runner-chef/AGENT.md`'s frontmatter (unquoted `: ` in its description).
- 2026-12-12 · the Execution Agent handed over after T1
- 2026-12-12 · T2 done: Task 56.2 merged into `cross/plan-56` at 6b68941 (#226, Hands-off, fast-forward). Before every report that ends its turn to wait for the user, including the Results Pages report, the Execution Agent writes `plan/plan-<id>/handover.md`; the main agent resumes it only when the note is under 55 minutes old (rule in SKILL.md step 1.4), and otherwise starts a fresh one with `wake up`; the meter counts `woke from the Handover note` and `woke with no note`. Choices: a woken agent first writes each answer into its `## Needs human` record, because only the Execution Agent writes the queue file; a missing or unreadable note counts as old; the meter counts only strict dated lines in this section and says `not counted` when the plan file is missing; AGENT.md's Run Settings rule (ADR 0004) names the Handover note as its one exception. 4 Builder Tests added, 233 passed. Noticed: the Current Delta's `SKILL.md:65` and `:255` are now `:66` and `:257`; a `continue` start in a new chat still reads no Handover note, which the plan did not ask for.
- 2026-12-12 · closing: done E1, E3, T1 (56.1, #225), T2 (56.2, #226), E2 ships the run; skipped T3 (56.3) at the user's request, because plan 54's "before" replays don't exist. Nothing was verified, at the user's request; the plan and its Tasks stay `in progress`.

## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Handover (changed)

**Handover**:
A fresh agent taking over a long job from one that is running out of room, or that ended to wait for the user and may have waited an hour or more, with a Handover note of what is done, what is left, what was tried and what is still in doubt.
_Avoid_: hand-off, relay, restart, wake-up note
