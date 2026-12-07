# Sub-plan: Agent types and the guard hook

**plan-id:** 15  ·  **task-id:** 15.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.1


## Goal
Let the judge, the runner, the Verification Handler and every Helper start agents, and make the rules a hook can check hold at every Nesting Depth, through three new Helper types and an extended guard hook.

## Why
- **Why the user wants this:** Inherited from the plan. Agents that should delegate are blocked from doing so, and it is unclear who starts whom.
- **Why this approach:** Inherited from the plan. Claude Code does not apply an agent's hook to the agents it starts, so inherited rules are carried by typed Helpers (ADR 0018).

## Out of scope
- Every playbook and skill, including when to split, how a Helper's branch is made and merged, and what goes in a Brief (Tasks 15.1, 15.3, 15.4, 15.6 and 15.7).
- The definitions of `cross-execute-sub-chef` (Task 15.3), `cross-execute-chef` (Task 15.4) and `cross-research-chef` (Task 15.6).
- The install commands in `README.md` (Task 15.8).
- Counting agents and limiting depth. The first is done with slot budgets (ADR 0019), the second by Claude Code's own setting.

## Permissions
- Inherited from the plan.


## Final State
Three new agent definitions exist: `cross-helper-chef`, `cross-check-helper-chef` and `cross-verification-helper-chef`. They and the judge, the runner and the Verification Handler all have the Agent tool, and each carries the guard hook on it. The hook refuses any agent type the caller may not start, keeps every Helper to its own file list, hides the Verification Layer from everything below a sub-chef or runner, and lets each agent write one status file in `agents-live/`, its own. It tells agents of the same type apart by claims, so no Helper edits in another Helper's worktree, and no sub-chef, runner or `cross-helper-chef` reads another agent's status file. A judge or Verification Handler is exempt from the sub-chef's rules only below a sub-chef.

### Final Verification

**Demos**
- `plan/plan-15/task-2-demos/01-who-may-start-whom.html` (+ `.spec.md`): which agent type may start which, and the exact refusal for every other try. Playbook: `decision-tree`.
- `plan/plan-15/task-2-demos/02-what-a-helper-may-touch.html` (+ `.spec.md`): what happens when a Helper opens the Verification Layer, edits a file in its own or another Helper's worktree, or uses a status file, with the exact refusals. Playbook: `decision-tree`.
- `plan/plan-15/task-2-demos/03-writing-a-helpers-file-list.html` (+ `.spec.md`): which files a starter may put on a Helper's file list. Playbook: `decision-tree`.

"Sample call" below means: run `agents/hooks/guard-verification-layer.py <agent type>` with a `PreToolUse` JSON on stdin in a throwaway project, as `test/hooks/` does today. A sample call with a claim needs an `agent_id` and a real git worktree. Allowed is exit code 0. Refused is exit code 2 with the reason on stderr.

1. **Every type in this Task has the Agent tool** (rule 1, NN b). **Verify by:** in the six definitions, `Agent` is not in `disallowedTools`, and is in `tools` wherever a `tools` list exists. In a real run with copies of the definitions, each of the six starts one agent.
2. **Each type starts only the types in the `How` table** (rule 5, ADR 0018). **Verify by:** one sample call per caller and requested type, including `fork`, `general-purpose` and no `subagent_type`. The results and texts match demo 01.
3. **The hook really runs on the Agent tool.** **Verify by:** the `PreToolUse` matcher of all six definitions includes `Agent`. In a real run, a `cross-helper-chef` told to start a `cross-judge-chef` gets the refusal and no judge starts.
4. **The Verification Layer stays hidden below a sub-chef or runner** (NN a). **Verify by:** a read, a search and a Check run as `cross-helper-chef` are each refused by sample call, and again in a real run from a Helper at the third and at the fourth Nesting Depth.
5. **A judge's Helpers cannot use an edit tool** (rule 5). **Verify by:** `cross-check-helper-chef` has exactly `Read, Grep, Glob, Bash, Agent` in `tools`. Reading the layer and running Checks are allowed for it.
6. **A Helper edits only files on its own file list** (rule 6, NN c). **Verify by:** sample calls as `cross-helper-chef` in its own worktree: a listed file is allowed; a file on another Helper's list, and any file when the worktree has no list, are refused. A listed file in its starter's worktree is refused too.
7. **A starter does not edit a file while its Helper has it** (NN c). **Verify by:** sample call as `cross-execute-sub-chef` on a file named by the list of a Helper whose worktree exists: refused. The same call after that worktree is removed: allowed.
8. **File lists of Helpers never overlap and never grow** (rule 6, NN c). **Verify by:** the paths of demo 03 and the examples in its spec, as sample calls.
9. **A verification helper changes only listed files of the layer** (rule 5). **Verify by:** sample calls as `cross-verification-helper-chef`: in a Helper worktree of a Task, a listed layer file is allowed and a listed product file is refused; in a Helper worktree of the Plan Branch, a listed new path is allowed and an unlisted one is refused.
10. **Status files are allowed, and nothing else new in the plan folder** (rule 8). **Verify by:** sample calls for `plan/plan-<id>/agents-live/<name>.json` in the project root (allowed for all five types in the `How` table with edit tools, and for `cross-execute-chef`), and for a subfolder, another extension, and the same path inside a worktree (refused). `run.json` in that folder is refused for all six.
11. **The exemption holds only below a sub-chef** (rule 5). **Verify by:** sample calls that read the layer, with a different `agent_type` in the JSON than the hook's argument. Argument `cross-execute-sub-chef`: allowed for the judge, the Verification Handler and their two Helper types, refused for `general-purpose`. Argument `cross-runner-chef` or `cross-helper-chef`: refused for all of them.
12. **Today's refusals still hold.** **Verify by:** `test/hooks/test_guard_plan_files.py` and `test/hooks/test_guard_handler_plan_worktree.py` pass unchanged.
13. **No limit is repeated here** (NN i). **Verify by:** the six definitions and the hook state no split, depth, alive, children, warning or estimate number.
14. **A Helper never edits in another Helper's worktree** (NN c). **Verify by:** sample calls with two ids: B edits in its worktree, then A's edit of the same listed file there is refused and B's next edit is allowed. An A that has claimed its own worktree is refused in B's even before B's first edit. The starter is refused in B's worktree once B has claimed it.
15. **A status file has one writer** (How, "Claims"). **Verify by:** sample calls: the first id to write a file may write it again and a second id is refused. A file that exists without a claim is refused.
16. **A claim has exactly one winner.** **Verify by:** start two sample calls with different ids at the same moment, for one worktree and for one status file, many times over. Each time one is allowed and one refused, and the winner's next call is allowed.
17. **Claims end and stay out of git.** **Verify by:** after `git worktree remove` and a new worktree of the same name, a new id can claim it. After `agents-live/` is deleted, a new id can claim the same status file name. In a project with an empty `.gitignore`, `git status` shows no claim file.
18. **No `agent_id`, no claim.** **Verify by:** sample calls without the field: a Helper's edit in a worktree and any status file are refused. A sub-chef's edit in its own worktree is allowed as today.
19. **Status files do not leak Checks** (NN a; How, "Live view"). **Verify by:** as `cross-execute-sub-chef`, `cross-runner-chef` and `cross-helper-chef`, sample calls that read a judge's status file, search `agents-live/`, and `cat` a file in it are refused; reading the caller's own claimed file is allowed. The definitions of the judge, the Verification Handler and their two Helper types ask for a neutral `doing` line.
20. **A Verification Handler inside a Task has its change judged** (How, "A Verification Handler inside a Task"). **Verify by:** its definition no longer says to skip steps 6.3 and 6.4. In a real run, it starts a `cross-judge-chef` before it replies.

**Older tests this may break:** `test_agents_folder_gains_only_cross_research_chef` (`test/plan_1/test_task_1_agent.py`), `test_guard_no_new_file_outside_the_research_agent_definition` (`test/plan_1/test_plan_level.py`) and `test_guard_only_the_nine_playbooks_change_outside_the_layer` (`test/plan_5/test_plan_level.py`). All three are skipped once their own plan is `done`. Similar guards that plans 6 to 9 add may also pin `agents/`.



## Current Delta
- **Spawning is blocked.** `cross-judge-chef` has `tools: Read, Grep, Glob, Bash`, lists `Agent` in `disallowedTools` and says "You start no agents." `cross-runner-chef` has `disallowedTools: Agent` and says "you start no agents". `cross-verification-chef` says "you cannot start agents of your own".
- **No Helper types exist.**
- **Nothing checks which type is started.** No matcher includes `Agent`, the hook has no branch for it, and the judge has no hook at all.
- **The exemption is by type alone.** `EXEMPT_NESTED` lets a judge or Verification Handler through under the sub-chef's and the runner's hook alike, whoever started it.
- **Nobody below the Execution Agent may write a file list.** The hook refuses a sub-chef's write to `plan/plan-<id>/file-scopes/`, and a worktree without a list is not limited at all.
- **No status file can be written.** `plan/plan-<id>/agents-live/` is refused as a plan file. Nothing stops a sub-chef from reading one.
- **Two agents of one type look the same to the hook.** It never uses `agent_id`, so an agent may edit in any worktree whose list names the file.

**Facts about the platform** (official docs, read 2026-12-06)
- Tested on v2.1.197 (see the plan): each type's own frontmatter hook fires at Nesting Depth 2, 3 and 4, can refuse a read, and can refuse an Agent call by `subagent_type`. Two agents of the same type have different `agent_id`s.
- A `PreToolUse` hook gets `agent_id` and `agent_type` when it fires inside a sub-agent. There is no field for the starter, the depth, the agent's given name or its worktree. `cwd` is only the current folder. ([Hooks, "Common input fields"](https://code.claude.com/docs/en/hooks#common-input-fields))
- `PreToolUse` matches on the tool name, and `Agent` is one of the tools, with `subagent_type` in its `tool_input`. ([Hooks, "PreToolUse input"](https://code.claude.com/docs/en/hooks#pretooluse-input)) Agent frontmatter uses the same hook format as settings. ([Hooks, "Hooks in skills and agents"](https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents)) So a frontmatter hook can match `Agent`.
- `Agent(<type>)` in a sub-agent's `tools` does not limit the types: "any type list inside the parentheses is ignored". The hook is therefore the only way to limit them per type. ([Sub-agents](https://code.claude.com/docs/en/sub-agents))
- At the depth limit Claude Code withholds the Agent tool. ([Sub-agents, "Let subagents spawn their own subagents"](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents))



## How

**Who may start whom.** The hook holds this table. A type that is not in the first column is not checked.

| Caller | May start |
|---|---|
| `cross-execute-sub-chef` | `cross-helper-chef`, `cross-runner-chef`, `cross-judge-chef`, `cross-verification-chef`, `cross-execute-sub-chef` (plan 7's fresh sub-agent per Fix Attempt) |
| `cross-runner-chef` | `cross-helper-chef` |
| `cross-helper-chef` | `cross-helper-chef` |
| `cross-judge-chef` | `cross-check-helper-chef` |
| `cross-check-helper-chef` | `cross-check-helper-chef` |
| `cross-verification-chef` | `cross-verification-helper-chef`, `cross-judge-chef` (the judge of `/cross-verification`) |
| `cross-verification-helper-chef` | `cross-verification-helper-chef` |

**The hook, `guard-verification-layer.py`**
- **Agent calls.** A missing `subagent_type` counts as `general-purpose`. A type outside the caller's row is refused with `Refused by the cross-execute guard (ADR 0018): a <caller> starts only <types>, never <type>. <what to do>`. The last sentence is "Put what you need in your Return." for `cross-judge-chef` and `cross-verification-chef`, "Return blocked with your question. The Execution Agent gets the research done." for `cross-research-chef`, else "Do this piece yourself."
- **`cross-helper-chef`** joins `SUB_AGENT_RULES`, so it gets every rule of the sub-chef. In addition, it edits only in a Helper worktree that has a file list, or in a `scratch-` folder.
- **`cross-verification-helper-chef`** may read everything and run Checks. It too edits only in a Helper worktree or a `scratch-` folder, and in a Helper worktree only files on that worktree's list. In a Helper worktree of the Plan Branch (`cross-plan-<id>-h<n>`, or a Helper of that Helper) the list is the only limit, because the layer's paths are not recorded until it is built. This mirrors today's rule for the Verification Handler. In every other worktree the file must also be in the layer.
- **`cross-check-helper-chef` and `cross-judge-chef`** use the hook only for Agent calls. Their tool lists hold no edit tool.
- **The exemption.** `EXEMPT_NESTED` applies only when the hook's argument is `cross-execute-sub-chef`, and covers the judge, the Verification Handler and their two Helper types. When the JSON's `agent_type` is itself a type with the sub-chef's rules, that type's row and rules are used. No starter field is needed: the Agent rule already stops a runner or Helper from starting a judge. This gives the right answer whether or not Claude Code applies a starter's hook to the agents it starts.
- **Helper worktrees** are named `<starter's worktree folder>-h<n>`, so the hook can find the starter's list from the name. A number is never used twice in one run.
- **Writing a Helper's file list.** A sub-chef, runner, Verification Handler or writing Helper may create `plan/plan-<id>/file-scopes/<Helper worktree folder>.txt` in the project root. Every other file list stays refused to them. The hook checks that:
  - the Helper's worktree exists, the list does not, and the tool is Write;
  - each line is a plain path, with no wildcard, no `..` and no leading `/`;
  - each line is on the starter's own list, when the starter's worktree has one. This is skipped for the two verification types, whose files are in the layer and not on the Task's list;
  - no line overlaps the list of another Helper of the same starter whose worktree still exists.
- **A file a Helper has.** An edit in a worktree is refused while a Helper worktree made from it exists and its list names that file.
- **Status files.** A write to `plan/plan-<id>/agents-live/<name>.json` directly in that folder of the project root is allowed to the agent that claims it. This check comes before the plan-file refusal and also covers `cross-execute-chef`. `run.json` is refused to every agent: the main agent writes it, and this hook does not run there.
- **Claims.** A claim is a small file that holds an `agent_id`.
  - **Worktree.** A `cross-helper-chef` or `cross-verification-helper-chef` claims a Helper worktree with its first edit that passes every other check, so a refused edit claims nothing. After that, every other agent's edit there is refused, the starter's included. A Helper that holds one worktree cannot claim another while the first exists. Other types never claim a worktree.
  - **Where, for a worktree:** `cross-claim` in git's own folder for that worktree, which the `gitdir:` line of the worktree's `.git` file names. It is never in the working tree, so git never lists it, and `git worktree remove` deletes it. No cleanup step is needed. When that folder does not exist, the edit is refused.
  - **Where, for a status file:** `plan/plan-<id>/agents-live/.claims/<name>`. The hook also writes `.claims/.gitignore` with the one line `*`, so git ignores the claims in any project. They end when `agents-live/` is deleted before the next run.
  - **Atomic.** Write the id to a temporary file in the same folder, then `os.link` it to the claim's name. The link fails if the claim exists, and a claim is never seen half-written. Then read the claim: the agent whose id is in it goes on, any other is refused.
  - **No `agent_id`.** A call that needs a claim is refused. Calls that need none work as today.
  - **Judges and check helpers** have no edit tool. They write their status file through the shell, which this hook does not check for them, so they make no claim and are stopped by none. To protect their files, a status file that exists without a claim is refused to every agent that uses an edit tool. Every other type must therefore write its status file with Write or Edit from the start. That a judge writes only its own file rests on its Brief.
- **Reading status files.** For the types in `SUB_AGENT_RULES`, everything in `plan/plan-<id>/agents-live/` is closed except the status file the caller has claimed. Read, Grep and Glob are refused, and so is a shell command that names a path in there, on the same best-effort basis as the layer. A Grep of a wider folder that holds an `agents-live/` is refused when it would show lines, as for the layer.
- **Docstring.** It lists the three new types, the Agent rule, the Helper file lists, claims and status files.
- The refusal texts are those in the three demos and their specs.

**The three new definitions.** Each is an `AGENT.md` with `effort: medium` and no `model`, like `cross-runner-chef`, so it runs on its starter's model. The hook command is the one the other definitions use, with the type's own name as its argument.

| Type | `tools` | Matcher |
|---|---|---|
| `cross-helper-chef` | not set (all) | `Read\|Edit\|Write\|MultiEdit\|NotebookEdit\|Grep\|Glob\|Bash\|Agent` |
| `cross-check-helper-chef` | `Read, Grep, Glob, Bash, Agent` | `Agent` |
| `cross-verification-helper-chef` | not set (all) | `Edit\|Write\|MultiEdit\|NotebookEdit\|Agent` |

Each body is short and says:
- who started it, and that its Brief holds its goal, files, inherited rules and what to return;
- its own limits: what it may read, edit and run, and the one type it may start;
- that when the hook refuses a call it does not look for another way in, and puts what it could not do in its Return;
- that it never asks the user;
- that it edits only inside the worktree its Brief names, and writes only the status file its Brief names;
- to follow `~/.claude/skills/standard-sub-agents/SKILL.md` for when to start Helpers, the Brief, the Return and the status file.

The bodies of `cross-check-helper-chef` and `cross-verification-helper-chef` also say: "In your status file, keep `doing` neutral, such as 'Running Checks, 12 of 40 done'. Never describe a Check there."

`cross-helper-chef` also never writes tests and never reads another agent's status file. `cross-verification-helper-chef` also never weakens a Check. `cross-check-helper-chef` also changes no tracked file through the shell, and runs only the Checks its Brief names.

**Edits to existing definitions**
- `cross-judge-chef`:
  - `tools: Read, Grep, Glob, Bash` becomes `tools: Read, Grep, Glob, Bash, Agent`, and `Agent` leaves `disallowedTools`. A `hooks` block with the matcher `Agent` is added.
  - "Checks writing their own Evidence is the only change a run makes. You start no agents." becomes "Checks writing their own Evidence, and your own status file, written with a shell command, are the only changes a run makes. Keep its `doing` line neutral, such as 'Running Checks, 12 of 40 done', and never describe a Check there."
  - New bullet: "**You may start Helpers**, only as `cross-check-helper-chef`, as `~/.claude/skills/standard-sub-agents/SKILL.md` says. Never give Checks that share state, such as a port, a database or an output file, to two Helpers at once. When they have finished, run `git status` and report any changed tracked file as a `problem`."
- `cross-runner-chef`:
  - `disallowedTools: Agent` is removed and `Agent` joins the matcher.
  - "You never write tests, and you start no agents." becomes "You never write tests. You may start Helpers, only as `cross-helper-chef`, as `~/.claude/skills/standard-sub-agents/SKILL.md` says."
  - "any edit to the plan files or outside `.cross-worktrees/`" gains "(except your status file and your Helpers' file lists)". "say in your reply what you could not do" becomes "say in your Return what you did not do and why".
- `cross-verification-chef`:
  - `Agent` joins the matcher.
  - The whole bullet "**Started inside a Task**: you cannot start agents of your own, so skip `/cross-verification`'s judge ... The Task's next verification covers your change." becomes "**Started inside a Task**: after steps 5 and 6.1 to 6.2, also run `/cross-verification`'s judge on your change (steps 6.3 and 6.4), before you commit. If a dispute is still open when the fix attempts run out, reply `stopped`. If you have no Agent tool, end with a Return that asks for the judge, as step 6.3 says, and go on when you are resumed."
  - New bullet: "**Your status file:** keep its `doing` line neutral, such as 'Running Checks, 12 of 40 done', and never describe a Check there."
  - New bullet: "**You may start Helpers**, only as `cross-verification-helper-chef`, as `~/.claude/skills/standard-sub-agents/SKILL.md` says. The judge `/cross-verification` asks for is a `cross-judge-chef`."
  - "reply with only your commit and one of `done`, `already covered` or `stopped`, and never describe the Check" keeps its meaning in the Return's four parts: "reply with a Return that holds only: result, one of `done`, `already covered` or `stopped`; files changed, your commit; findings, none; not done, the reason in words that never describe the Check".

### How out of scope
- Tests for the hook. The Verification Layer proves it (ADR 0005).
- Stopping file writes made through shell commands. They stay checked on a best-effort basis, as today.
- Limiting what `cross-execute-chef` and `cross-research-chef` start.



## Context
- None.



## Other Specs
- **What a claim cannot know.** The hook sees an id, not the worktree or name the Brief gave. An agent whose very first edit is in the wrong, still unclaimed, worktree claims it, and the rightful Helper is then refused and reports it. The same holds for status files. No work is overwritten in either case.
- **What Task 15.3 must match:** `Agent` in the sub-chef's matcher, without which the sub-chef's row is never checked; the `-h<n>` worktree names; and the order worktree, then file list, then start the Helper. A Helper that replaces another gets a new worktree, and every agent of a run has its own status file name, because a claim never passes to another agent. The Brief of a Verification Handler gives the judge model, judge requirements and fix attempts, which steps 6.3 and 6.4 need.
- **What Task 15.4 must match:** before a run it deletes the whole folder `plan/plan-<id>/agents-live/`, not only `*.json`. Otherwise the old claims stay, and the new run's agents are refused their status files.
- **Real runs use copies** (plan `How`, "Test runs use copies"). The links in `~/.claude/agents/` point at the project root, so before the merge they give the old files, and no agent may change them. Copy the new definitions into a throwaway project's `.claude/agents/`, and point their hook command at a copy of the new hook. Sample calls do not need this.
