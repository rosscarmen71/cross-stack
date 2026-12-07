
# Plan: Rethink the agent hierarchy

**id:** 15  ·  **Date:** 2026-12-03  ·  **Status:** discarded

**depends-on plans:** 7, 9, 11, 14, 17, 18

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
Rethink the agent hierarchy of the cross skills so that every agent, the judge and runner included, can start its own sub-agents, and work fans out to sub-agents only when it divides into 3 or more independent pieces with separate files. Safety net: at most 5 children alive at once per agent, at most 10 agents alive at once, at most 4 levels deep. Every rule an agent is under binds everything it starts, at every depth, with one named exception: a judge or verification-chef started by a sub-chef runs under its own rules and only its verdict goes back up (its own helpers inherit its rules). The user sees an estimated agent count before a run, a soft warning when a run starts more than 2x that estimate, and which agents are running. The result includes a one-page "who starts whom" diagram and a short standard, "how a cross skill uses sub-agents", that every rewritten skill follows. Applies to every skill and agent except `/cross-plan`, its grill interview skills and the empty placeholder skills. Used only by the user, on their own Mac.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** The user feels their use of agents is a mess. Big jobs are done by one agent alone so quality drops near the end, it is unclear which agent does what and who starts whom, and agents that should delegate are blocked from doing so. They want sub-agents used to their maximum reasonable capacity.
- **Why this result:** Research (plan/plan-15 context, session 2026-12-03) showed that multi-agent runs cost about 15x the tokens of a chat, that every handoff loses detail, and that splitting helps parallel independent work but hurts step-by-step work. So the split rule does the real work and the numeric caps are only a safety net against accidents. Depth 4 is exactly what today's hierarchy needs for judges and runners to have helpers.
- **Why this approach:** Claude Code does not apply an agent's hook to the agents it starts, so inherited rules are carried by typed helpers (ADR 0018). A shared counter would be race-prone, so slots are handed down as budgets (ADR 0019). A test on v2.1.197 (2026-12-03) showed an agent 3 levels down still had the Agent tool, with and without the depth setting, so the platform does not stop at 4 on that version. Plans 7 and 9 are approved against today's files, so this plan runs after them. It also runs after plan 17, which edits the pstack skills in place (ADR 0021), so each of them can carry its own line pointing to the standard.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The `/cross-plan` skill: the user is happy with it, so it is not rewritten.
- The interview skills `/cross-plan` calls: `grill-what`, `grill-how`, `grill-how-with-docs`, `grill-non-negotiables`.
- Empty placeholder skills: `cross-mode` and its playbooks, `cross-critique`, `cross-design`, `cross-eval`, `cross-map`, `cross-prototype`, `find-standard`, `just-show-me`, `research-options`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Other skills may be rewritten, including how they work, to make the most of sub-agents (`/cross-plan` excepted).
- No agent changes anything in `~/.claude/` or updates Claude Code. The user follows the README's steps once the plan is merged.
- Agents may start real agents to test this plan's work, but only in throwaway projects, with copies of the new agents and the hook. Never on the user's real projects.
- No agent runs `/cross-research` or starts `cross-research-chef`, in the work, a Check or a test run, until the user says it is ready.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Every skill and agent in scope can start sub-agents, and does so only when work splits into 3 or more independent pieces with separate files, within a safety net of 4 levels deep, 10 agents alive at once per run and 5 children alive at once per agent. Rules pass down to everything an agent starts (one named exception: a judge or verification-chef started by a sub-chef), every brief and return follows one short standard, the user can see an estimate, a 2x warning and which agents are running, and skills still work flat where nesting is not available. A one-page "who starts whom" diagram matches the files. `/cross-plan`, its grill skills and the empty placeholder skills are unchanged.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification

**Demos**
- `plan/plan-15/demos/01-who-starts-whom.slides.html` (+ `01-who-starts-whom.spec.md`): today's vs the new hierarchy for `/cross-execute` and the other skills, depth-colored to 4, rules passing down with the judge exception, ceilings, cost warning, flat fallback. Playbook: `slides`.
- `plan/plan-15/demos/02-should-i-split.html` (+ `.spec.md`): the "Should I split this?" decision tree an agent walks, 10 paths, Story 1 and Story 2 named. Playbook: `decision-tree`.
- `plan/plan-15/demos/03-watch-a-run.html` (+ `.spec.md`): a fake `/cross-execute` run with the estimate screen, live agent tree, alive/10 counter, inherited rules per node, 2x warning and flat-mode notice. Playbook: `interactive-prototype`.
- `plan/plan-15/demos/04-subagent-standard.slides.html` (+ `.spec.md`): the seven parts of the standard "how a cross skill uses sub-agents", with `/why` as an example. Playbook: `slides`.
- `plan/plan-15/demos/05-brief-and-return.slides.html` (+ `.spec.md`): a filled-in brief and return for Story 1's helper B, and undone work travelling up. Playbook: `slides`.

**Rules**
1. Every agent in scope (execute-chef, sub-chef, judge, runner, verification-chef, research-chef, and any helper) can start sub-agents. Verify by: a real run in which each agent type starts a sub-agent, captured as a transcript. For the research-chef this waits until the user says `/cross-research` is ready; until then, its definition is read.
2. Work is split only into 3 or more independent pieces that can each have their own files; step-by-step work and same-file edits are never split. This covers Helpers only: judges, Verification Handlers, sub-chefs, researchers and arena or interrogate agents are roles, started when their skill says so. "Own files" applies only to Helpers that write. Verify by: Story 1 (a Task of 8 files in 3 areas) produces 3 helpers with disjoint file lists; Story 2 (1 line in 1 file) produces no helpers.
3. No chain goes deeper than 4 below the main session; an agent at depth 4 starts no one. Verify by: a run that reaches depth 4 shows no depth-5 agent.
4. At most `Agents alive at once` (a Run Setting, default 10) agents alive at once per run, and at most 5 children alive at once per agent; at either ceiling, a Helper is not started and its would-be starter does that piece itself, while a role (a sub-chef, judge or Verification Handler) waits for the next free slot. Verify by: a run forced past each ceiling on the default setting shows the counts never exceed 10 and 5.
5. Every rule an agent is under binds every agent it starts, at every depth. The one exception: a judge or verification-chef started by a sub-chef runs under its own rules and only its verdict reaches the sub-chef; its own helpers inherit its rules. Verify by: in a nested run, no agent below a sub-chef or runner (other than the excepted judge or verification-chef) reads, searches or runs the Verification Layer, and no helper of a judge edits a file.
6. No two agents edit the same file in a run, and none overwrites another's work. Verify by: the file lists in every return within a run are disjoint.
7. Before a run the user sees an estimate of how many agents it will start (`/cross-execute` waits for the user's answer, other skills say it in one line and go on); when started agents pass 2x the estimate the user sees a warning and the run continues. Verify by: a captured run showing the estimate first and the warning after an overrun.
8. During a run the user can see which agents are alive and what each is doing. Verify by: a capture of that view mid-run listing each live agent with a one-line activity.
9. Results are not worse: the split Story 1 Task passes the same Checks as when one agent does it alone.
10. Every brief has five labelled parts: goal (one sentence), files (may edit / read only), inherited rules each with its source, what to return, what is already ruled out. Verify by: every brief in a captured run has all five.
11. Every return has: result (done / partly done / blocked), files changed, findings each with `file:line` or a source, and what was not done with the reason. Verify by: every return in a captured run has all four.
12. Undone work travels up: anything a helper did not do that its parent does not handle appears in the parent's return, up to the top. Verify by: Story 1 with helper B unable to edit an unlisted file shows that gap in the sub-chef's and execute-chef's returns.
13. Where the installed Claude Code cannot nest sub-agents, skills run flat and tell the user once per run: "Nesting is off on this install; agents work flat." The main session then starts the sub-chefs and a fresh judge when the execute-chef asks for them; the execute-chef never runs Checks itself. Verify by: a run with nesting disabled shows the notice exactly once and completes.
14. A one-page "who starts whom" diagram covers every skill and agent in scope and matches what their files say. Verify by: every edge in the diagram has a matching line in a skill or agent file, and every such line has an edge.
15. A short standard, "how a cross skill uses sub-agents", exists with the seven parts in demo 04, and every rewritten skill and agent that starts sub-agents follows it and states no different numbers or rules.
16. Unchanged by this plan: `skills/architect/`, `skills/cross-plan/`, `skills/grill-what/`, `skills/grill-how/`, `skills/grill-how-with-docs/`, `skills/grill-non-negotiables/`, and the empty placeholder skills. Verify by: no diff to those folders.

**Non-negotiables**
- **NN a · The Verification Layer stays hidden.** No agent below a sub-chef or runner, at any Nesting Depth, reads, searches or runs the Verification Layer, except a judge or Verification Handler the sub-chef itself started. **Verify by:** a read, a search and a Check run are each tried from a depth-3 and a depth-4 helper, and all are refused; so is reading a judge's status file.
- **NN b · Every agent type can start agents**, limited only by the depth limit. **Verify by:** each of the 6 current types starts one in a real run, the research-chef only once the user says `/cross-research` is ready.
- **NN c · No two agents edit the same file at the same time.** **Verify by:** a helper's edit to a file on another helper's list is refused, both in its own worktree and in the other helper's worktree.
- **NN d · The ceilings hold.** Never more than 4 deep, 5 children alive per agent, or `Agents alive at once`. **Verify by:** a run pushed past each limit: a Helper's piece is done by its would-be starter, and a sub-chef or judge waits for a slot.
- **NN e · A fresh judge runs every verification**, with nesting on or off. **Verify by:** transcripts of one run of each kind.
- **NN f · The estimate comes first.** No agent of a `/cross-execute` run starts before the user has seen the estimate and answered. Other skills state their number in one chat line before their first agent starts, and go on. **Verify by:** the order of the transcript, for one run of each kind.
- **NN g · Undone work always reaches the final report.** **Verify by:** demo 05's missing-toast case, run for real.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta

**Facts about the platform**
- Installed Claude Code is v2.1.197, with no depth or concurrency settings set. `README.md:155` records nesting three levels deep as tested and confirmed on 2.1.197. Nothing in the repo detects whether nesting is available (rule 13).
- `README.md:155` also records that Claude Code does not apply a sub-agent's hook to the agents it starts, which is why `arena`/`interrogate` agents run as `cross-runner-chef` with their own hook.

- Tested 2026-12-06: a background agent's `SendMessage` to `main` reaches the main chat while the agent is still running.
- Tested on v2.1.197 (2026-12-06): an agent type's own frontmatter hook fires when that type runs at Nesting Depth 2, 3 and 4. It can refuse a read, and it can match the `Agent` tool and refuse by `subagent_type`. A hook receives `agent_id` and `agent_type`, but not the agent's name, starter or depth.

**Spawning is blocked or limited (rules 1, 4)**
- `agents/cross-judge-chef/AGENT.md:7` (`disallowedTools: ... Agent`) and `:15` ("You start no agents").
- `agents/cross-runner-chef/AGENT.md:5` (`disallowedTools: Agent`) and `:20`.
- `agents/cross-verification-chef/AGENT.md:20`: "Started inside a Task: you cannot start agents of your own, so skip /cross-verification's judge".
- `agents/cross-execute-sub-chef/AGENT.md:20`, `skills/cross-execute/playbooks/handle-task.md:17-18`, `bug-fix.md:8`, `feature.md:8`: one judge or one Verification Handler at a time, plus one arena/interrogate batch.
- `agents/cross-execute-chef/AGENT.md:21` names only the sub-chef, judge and verification-chef as agents it starts.

**No split rule, depth or ceilings (rules 2, 3, 4)**
- No file states the 3+ independent pieces rule, a depth limit, a 10-alive ceiling or a 5-children ceiling.
- The only ceiling is `Parallel entries` (default 2), counting entries only: `skills/cross-execute/SKILL.md:40-42,146,149`, `agents/cross-execute-chef/AGENT.md:30`, `docs/execution-settings.md:8`, `docs/when-it-asks-you.md:11`, `docs/workflow.md:82`, and ADRs 0003 and 0005 ("does not count toward Parallel entries").
- Uncapped fan-outs: researchers per Output Type (`skills/cross-research/playbooks/scope-narrow.md:19`, `scope-broad.md:19`), arena runners (`skills/arena/SKILL.md:19,24`), interrogate adversaries (`skills/interrogate/SKILL.md:16`), maintain readers, one per feature file (`skills/maintain-verification-skill/SKILL.md:29`).
- Work done by one agent that meets the split rule: `/cross-verification` step 5 writes every Check alone (`skills/cross-verification/SKILL.md:99-100,108`, which leaves fan-out "decided by the executing agent"); `create-verification-skill` writes every feature file alone (`skills/create-verification-skill/SKILL.md:36-38`); `/why` reads every source alone (`skills/why/SKILL.md`).
- No agent knows the run-wide count of agents alive.

**Rules do not pass down (rules 5, 6)**
- `agents/hooks/guard-verification-layer.py:41-42,198-203`: `EXEMPT_NESTED` exempts the judge and verification-chef by type at any depth, not only when a sub-chef started them; `SUB_AGENT_RULES` covers only the sub-chef and runner. No hook or `tools:` limit makes a judge's helpers read-only.
- File lists are keyed per worktree (`guard-verification-layer.py:112-127`, `plan/*/file-scopes/<worktree>.txt`; `SKILL.md:142` writes them only for entries), so helpers sharing a worktree share one list and disjoint files are not enforced. Only entries are kept from editing the same file (`SKILL.md:105`, `merge.md:17`); there is no path for folding a helper's work into its parent's branch (`new-branch.md`).
- Rules that must reach nested agents are stated only for the agent itself: `skills/cross-verification/SKILL.md:16,21,125`, `skills/arena/SKILL.md:30`, `skills/interrogate/SKILL.md:8,18`, `skills/maintain-verification-skill/SKILL.md:21,29`, `skills/create-verification-skill/SKILL.md:13,23` (which also conflicts with `skills/cross-verification/playbooks/from-scratch.md:23` on fixing product code).
- There are no hook tests for nested agents (`test/hooks/`).

**Nothing for the user to see (rules 7, 8, 13)**
- No agent-count estimate, no 2x warning, no view of live agents, no nesting-off notice in any skill. The execute-chef never talks to the user (`agents/cross-execute-chef/AGENT.md:22`); the main agent only relays questions (`skills/cross-execute/SKILL.md:55`); the only status is the entry-level `execution-queue.md` (`SKILL.md:144`).

**Briefs and returns do not match the standard (rules 10, 11, 12)**
- Briefs lack the five labelled parts: `handle-task.md:26-31,52`, `handle-verification.md:17-24`, `SKILL.md:55,66,212`, `agents/cross-execute-chef/AGENT.md:21`, `agents/cross-research-chef/AGENT.md:11-17` and `skills/cross-research/SKILL.md:130-136` (a different five-item brief), `scope-*.md:22-30,53`, `arena/SKILL.md:24`, `interrogate/SKILL.md:18`, `maintain-verification-skill/SKILL.md:29`, `cross-verification/SKILL.md:125`. The judge's "facts and paths only" (`handle-verification.md:17`, `cross-judge-chef/AGENT.md:12`) and "never describe the Check" (`cross-verification-chef/AGENT.md:19`) may clash with a "ruled out" part.
- Returns lack the four parts: Task report (`handle-task.md:84-95`), judge verdict (`handle-verification.md:30-39`), Verification Handler ("only your commit and one of done, already covered or stopped", `cross-verification-chef/AGENT.md:19`), runner (`cross-runner-chef/AGENT.md:18`), researcher (`scope-*.md:41-45`), `/cross-verification` (`SKILL.md:126-128,137-141`), arena (`SKILL.md:24`), interrogate (`SKILL.md:18`), maintain readers (`SKILL.md:29`). `skills/cross-research/SKILL.md:47,154` pastes the chef's message unchanged. "Partly done" has no matching entry status (`SKILL.md:144`).
- Undone work goes up one level only (`handle-task.md:93-94`); nothing gathers a helper's gaps into every parent's return.

**No standard, and the diagram is out of date (rules 14, 15)**
- No "how a cross skill uses sub-agents" standard exists. `Parallel entries` text is duplicated across three files.
- `docs/images/agents.svg` (generated by `docs/images/build.py:254-275`), `docs/architecture.md:15-32` and `README.md:49-60,85-90,155` show today's hierarchy: no helpers, no depth, no judge or runner children.
- `GLOSSARY.md` needs no more work: Helper, Brief, Return, Nesting Depth and Sub-agent Standard were added while this plan was written.
- Principles that mention delegation: `principle-guard-the-context-window/SKILL.md:3` ("route bulk to subagents", unconditional) and `principle-decompose-tasks/SKILL.md:13` (fan-out "belongs to the executing agent and its autonomy settings").

**Ripple**
- New agent types need symlinks in `~/.claude/agents/` (and hooks in `~/.claude/hooks/`).
- Verification Layer tests that read the agent files may break when their text changes: `test/plan_1/test_task_1_agent.py`, `test/plan_1/test_task_2_skill.py`, `test/plan_5/*`.
- Skills needing no change: `architect`, `grill-with-docs`, `grill-what-with-docs`, `tdd`, `in-your-own-words`, `domain-modeling` (none start sub-agents and none has 3+ independent pieces).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How
- **Order.** The Sub-agent Standard first, then the agent types and the guard hook, then the skills in parallel, then docs and the diagram.
- **After plans 7, 9, 11, 14, 17 and 18.** Plans 11 and 18 change the same research files as Task 15.6, and plan 14 changes files of Tasks 15.2, 15.3, 15.4, 15.7 and 15.8. Tasks point at text, not line numbers, because those plans move the lines in `current delta`.
- **The standard** is `skills/standard-sub-agents/SKILL.md` (`disable-model-invocation: true`, installed like every other skill). Its numbers (3 pieces, 4 deep, 10 alive, 5 children, 2x) appear only there; every skill and agent links to it. `docs/sub-agents.md` explains it for people and links to it.
- **Three helper types** (ADR 0018):
  - `cross-helper-chef`: started by a sub-chef, a runner or another `cross-helper-chef`. All tools, the sub-chef's hook. Never sees the Verification Layer, edits only its own file list, may start only `cross-helper-chef`.
  - `cross-check-helper-chef`: started by a judge or another check helper. Tools `Read, Grep, Glob, Bash` plus `Agent`, no edit tools. May start only `cross-check-helper-chef`. The judge itself also gets `Agent` in its `tools` list.
  - `cross-verification-helper-chef`: started by a verification-chef. The verification-chef's hook. Edits only the Verification Layer files on its list, never product code.
- **Rules a hook can check** (Verification Layer, file list, which agent types may be started) are enforced by the hook or the tool list. Rules it cannot check, such as never asking the user, go in the Brief. A helper can never start a judge or a verification-chef.
- **Claims.** The hook tells two agents of the same type apart by their `agent_id`. The first helper to edit in a helper worktree claims it, and the first agent to write a status file claims that file; the hook refuses every other agent. Writes through shell commands stay checked on a best-effort basis, as today.
- **A Verification Handler inside a Task runs `/cross-verification`'s judge**, instead of skipping it, so a changed Check is reviewed before anything relies on it.
- **Research during a run** is started by the execute-chef, never below a sub-chef, because the research-chef carries no hook. A sub-chef that needs a fact from outside the repo returns `blocked` with its question; the execute-chef gets the research done and a fresh sub-chef continues with the findings. This applies only once `/cross-research` is wired in by plan 7, after the user says it is ready.
- **Outside `/cross-execute`** (research, arena and interrogate from the main session, maintain, create-verification, `/why`), helpers stay `general-purpose`, with their rules in the Brief.
- **Separate files.** Each writing helper gets its own worktree and branch, made from its starter's branch, and its own `file-scopes/<worktree>.txt`. The starter merges the helper branches back before any judge runs, then deletes the worktrees. Read-only helpers get no worktree.
- **Unfinished helpers.** A helper that crashed or is partly done still has its commits merged, and its starter finishes the piece. It is not started again.
- **Undone work outside a Task's file scope** stops the Task as `needs-human` only if the Sub-plan asks for it. Otherwise it is listed under "Not done" up to the final report.
- **A share that is too small.** When a sub-chef's whole budget cannot hold a role it needs, it commits and returns `blocked` with the number of slots it needs; the execute-chef resumes it once they are free.
- **Counting** (ADR 0019). The Run Setting `Agents alive at once` (default 10) replaces `Parallel entries` everywhere and is asked at the start of a run as `Parallel entries` is today. Every agent counts, the execute-chef included, so it has 9 slots to hand out by default. Each parent gives each agent it starts a slot budget out of its own, in the Brief. The execute-chef gives each running sub-chef an equal share of the free slots, always with at least 1 for its judge. For skills run from the main session, the main session holds the 10. With more than 5 pieces, the starter groups them. With no free slot, a Helper's piece is done by its starter; every role waits (a sub-chef, judge, Verification Handler, researcher, or arena or interrogate agent).
- **Nesting Depth.** Claude Code is updated to v2.1.219 or later, `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=4` is set in the `env` block of `~/.claude/settings.json`, and every Brief says "you are at depth N of 4".
- **Nesting off** is detected by a missing Agent tool, not by a version check. The first agent that finds it says so in its Return; it is passed up and the main agent tells the user once.
- **Estimate.** Before the run, the main agent computes it from the road map and shows it with a per-Task breakdown: per Task 1 sub-chef + 1 judge + helpers (the number of folders that directly hold files of its file scope and are not inside another such folder, if 3 or more, at most 5, else 0) + check helpers (1 per 10 `final verification` items, only from 30 items, at most 5, because the Checks do not exist yet); + 1 execute-chef; + 2 for the Verification Layer build; + 1 final judge. Fix rounds are not counted. There is one estimate per run: it does not change when nesting turns out to be off.
- **2x warning.** The execute-chef messages the main agent when the run passes 2x the estimate; the main agent tells the user in chat. It counts only when it starts an agent or one reports, so the warning may come slightly late.
- **Live view.** Every agent writes only its own status file, `plan/plan-<id>/agents-live/<agent-name>.json` in the project root (`name, parent, depth, status, doing, files, rules`); the guard hook allows that one file. The main agent writes one `run.json` beside them when the run starts, with the estimate, the `Agents alive at once` limit and the warning limit it works out from the standard (`estimate`, `alive_limit`, `warn_past`); the page counts the rest itself. The page shows what is happening now: the nesting notice and the estimate per Task are in chat only, and there is no event log. This is the one exception to "Run Settings are written to no file": no agent reads its settings from there, and ADR 0004 gains a line that says so. **No leaks:** Judges, Verification Handlers and their Helpers write only a neutral `doing` line, such as "Running Checks, 12 of 40 done", and never describe a Check. Their names are neutral too, which only the standard says; `/cross-verification` relies on its link to it. The hook refuses to let a sub-chef, runner or `cross-helper-chef` read another agent's status file. `/cross-research` uses `.cross-research/agents-live/`. Two research runs at once share it: each has its own limit, and `run.json` holds their limits and estimates added up. The viewer is `skills/cross-execute/tools/serve-run.py` and `run-view.html`, started and opened by the main agent. The Plan View is not changed, because it belongs to `/cross-plan`. Skills run from the main session use chat lines only.
- **pstack skills.** `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out` each gain one line that says to follow the Sub-agent Standard when starting agents, edited in place as ADR 0021 allows. Where a skill's own text disagrees about starting agents, the standard wins: `swarm` and `poteto-mode` stay within the ceilings (5 workers alive directly under one agent, 10 in the whole run) and start the rest as slots free up, and `/why` uses one reader per source and none below 3 sources. `create-verification-skill` and `maintain-verification-skill` change in how they start agents too (Task 15.7). Plan 17's NN1 (every behavior kept) must allow this exception for all nine skills, and ADR 0021 gains a line that says so. `skills/third-party/pstack/claude-code.md` is not used, because plan 17 stops the skills from reading it.
- **Tighter limits win.** Where a playbook sets a smaller limit on agents than the standard, such as plan 18's for a best-practices part, that limit holds and helpers count toward it.
- **Judge Briefs** stay "facts and paths only". Their five parts are: goal; files (read everything); the judge's own rules; the verdict format; ruled out: none.
- **"Partly done"** exists only in the Return. Queue statuses do not change; the execute-chef handles a partly done sub-chef through the existing "left unfinished" path.
- **New split points.** `/cross-verification` writes parallel-safe batches of Checks with helpers, with one writer for the Coverage Map; `create-verification-skill` uses one helper per feature file, with the starter writing the README.
- **Diagram.** Extend `agents()` in `docs/images/build.py`, regenerate `docs/images/agents.svg`, and update the tables in `docs/architecture.md` and `README.md`.
- **Principles.** One clause pointing to the standard in `principle-guard-the-context-window` and in `principle-decompose-tasks`; nothing else in them changes.
- **Smallest edits.** Only the lines that conflict are edited in existing skills and agents; nothing is rewritten wholesale.
- **Types and models.** A helper runs on its starter's model unless a Run Setting says otherwise. Outside `/cross-execute`, a skill that names an agent type or a model keeps it, such as `poteto-mode`'s `poteto-agent` and the per-role models in `pstack-models.md`. Inside `/cross-execute` the helper types are fixed, because they carry the hook.
- **Hook proof.** The new helper types' hook behavior is proven by the Verification Layer, not by tests a Task writes for itself (ADR 0005). Each Task that may break older layer tests (`test/plan_1/`, `test/plan_5/`) names them. Plan 14 moves this repo's tests into one folder per area and keeps their names, so find a named test by its name, not its path.
- **Test runs use copies.** The links in `~/.claude/` point at the project root, so before the merge they give the old files. A real test run therefore uses a throwaway project with copies of the new agents in its own `.claude/agents/`, whose hook command points at a copy of the new hook.
- **ADRs 0018 and 0019** become `accepted`, and the "does not count toward `Parallel entries`" lines in ADRs 0003 and 0005 are updated.

- **NN h · Untouched skills.** `/cross-plan`, the four grill skills and `architect` have no diff from this plan; `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out` each gain only the line that points to the standard. **Verify by:** `git diff` over the plan's commits for those folders.
- **NN i · One home for the numbers.** The split, depth, alive, children, warning and estimate numbers appear only in `skills/standard-sub-agents/SKILL.md`; the execute-chef's Run Settings link there for the default. **Verify by:** a search of `skills/` and `agents/` finds them nowhere else.
- **Check helpers never collide.** Checks that share state (a port, a database, an output file) are never run by two helpers at once. After its helpers finish, the judge runs `git status` and reports any changed tracked file as a problem.
- **Defaults, not non-negotiables.** Wording: "This run will start about N agents." / "⚠ This run has started X agents, more than 2× the estimate of N. It keeps going." The standard is at most 120 lines. The live page updates within 2 seconds and uses only the Python standard library. Status files are ignored by git and cleared when the next run starts.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- None: every point the user made is in another field.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 15.1 | The Sub-agent Standard | `plan/plan-15/task-1.md` | `skills/standard-sub-agents/SKILL.md`<br>`docs/sub-agents.md`<br>`skills/arena/SKILL.md`<br>`skills/interrogate/SKILL.md`<br>`skills/why/SKILL.md`<br>`skills/swarm/SKILL.md`<br>`skills/poteto-mode/SKILL.md`<br>`skills/recall/SKILL.md`<br>`skills/figure-it-out/SKILL.md`<br>`skills/principle-guard-the-context-window/SKILL.md`<br>`skills/principle-decompose-tasks/SKILL.md` |  | yes |
| 15.2 | Agent types and the guard hook | `plan/plan-15/task-2.md` | `agents/cross-helper-chef/`<br>`agents/cross-check-helper-chef/`<br>`agents/cross-verification-helper-chef/`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/cross-runner-chef/AGENT.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/hooks/guard-verification-layer.py` | 15.1 | yes |
| 15.3 | Sub-chefs split work | `plan/plan-15/task-3.md` | `agents/cross-execute-sub-chef/AGENT.md`<br>`skills/cross-execute/playbooks/handle-task.md`<br>`skills/cross-execute/playbooks/task-decompose.md`<br>`skills/cross-execute/playbooks/feature.md`<br>`skills/cross-execute/playbooks/bug-fix.md`<br>`skills/cross-execute/playbooks/refactoring.md`<br>`skills/cross-execute/playbooks/new-branch.md`<br>`skills/cross-execute/playbooks/merge.md`<br>`skills/cross-execute/playbooks/handle-verification.md` | 15.2 | yes |
| 15.4 | Counting, estimate and flat mode | `plan/plan-15/task-4.md` | `skills/cross-execute/SKILL.md`<br>`agents/cross-execute-chef/AGENT.md` | 15.3, 15.5 | yes |
| 15.5 | The live run page | `plan/plan-15/task-5.md` | `skills/cross-execute/tools/serve-run.py`<br>`skills/cross-execute/tools/run-view.html`<br>`.gitignore` | 15.1 | yes |
| 15.6 | Research follows the standard | `plan/plan-15/task-6.md` | `skills/cross-research/SKILL.md`<br>`skills/cross-research/playbooks/scope-narrow.md`<br>`skills/cross-research/playbooks/scope-broad.md`<br>`agents/cross-research-chef/AGENT.md` | 15.5 | yes |
| 15.7 | Verification skills follow the standard | `plan/plan-15/task-7.md` | `skills/cross-verification/SKILL.md`<br>`skills/cross-verification/playbooks/from-scratch.md`<br>`skills/create-verification-skill/SKILL.md`<br>`skills/maintain-verification-skill/SKILL.md` | 15.2, 15.3 | yes |
| 15.8 | Docs and the who-starts-whom diagram | `plan/plan-15/task-8.md` | `docs/images/build.py`<br>`docs/images/agents.svg`<br>`docs/images/asks-when.svg`<br>`docs/plan-files.md`<br>`README.md`<br>`docs/README.md`<br>`docs/architecture.md`<br>`docs/execution-settings.md`<br>`docs/when-it-asks-you.md`<br>`docs/workflow.md`<br>`docs/skill-catalogue.md`<br>`docs/adr/0003-a-fresh-judge-runs-every-verification.md`<br>`docs/adr/0004-run-settings-belong-to-the-execution-agent.md`<br>`docs/adr/0005-only-a-verification-handler-changes-the-verification-layer.md`<br>`docs/adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md`<br>`docs/adr/0018-typed-helpers-carry-inherited-rules.md`<br>`docs/adr/0019-slot-budgets-replace-parallel-entries.md`<br>`docs/adr/0021-pstack-skills-are-edited-in-place-not-translated-at-run-time.md` | 15.1, 15.2, 15.3, 15.4, 15.5, 15.6, 15.7 | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
