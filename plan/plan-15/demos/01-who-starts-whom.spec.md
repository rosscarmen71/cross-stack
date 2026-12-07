# Spec: Who starts whom

## Behaviors
- **Given** any agent of the cross skills (execute-chef, sub-chef, judge, runner, verification-chef, research-chef, or a helper below any of them) at depth 3 or less, **when** it has work that divides into 3 or more independent pieces with separate files, **then** it may start up to 5 sub-agents.
- **Given** an agent at depth 4, **when** it has any work, **then** it does the work itself and starts no sub-agent.
- **Given** a run with 10 agents alive, **when** another agent would start, **then** it does not start, and the would-be parent does that part itself instead of waiting. This holds for Helpers. A role (a sub-chef, judge or Verification Handler) with no free slot waits for the next one, because its starter may not do its work.
- **Given** a parent under a rule (for example read-only, never sees the Verification Layer, edits only its file list, never asks the user, changes only the Verification Layer), **when** it starts a sub-agent at any depth, **then** the sub-agent is under the same rule.
- **Given** a sub-chef (which never sees the Verification Layer), **when** it starts a judge or verification-chef, **then** that agent runs under its own rules (it reads and runs Checks), only its verdict goes back to the sub-chef, and the judge's own helpers inherit the judge's rules.
- **Given** step-by-step (sequential) work, or parts that edit the same file, **when** an agent decides whether to split, **then** it does not split those parts.
- **Given** a sub-chef with a Task's file scope, **when** it splits the Task across helpers, **then** each helper gets a part of that file scope and no two helpers get the same file.
- **Given** a judge with many Checks, **when** it starts check helpers, **then** every check helper is read-only.
- **Given** a run is about to start, **when** the user starts it, **then** the user first sees an estimate of how many agents the run will start.
- **Given** a running run, **when** the number of agents started passes 2× the estimate, **then** the user sees a warning and the run continues.
- **Given** a Claude Code install that cannot nest sub-agents, **when** a skill runs, **then** every agent does its own work flat, the main session starts the sub-chefs and a fresh judge when the execute-chef asks for them, and the user is told once per run that nesting is off.
- **Given** a Task too small to split (for example 1 line in 1 file), **when** a sub-chef gets it, **then** the sub-chef does it alone with no helpers.

## Rules
- Every agent may start sub-agents; no agent definition blocks the `Agent` tool except where the depth ceiling applies.
- Work splits only into 3 or more independent pieces with separate files.
- The split rule covers Helpers only. Judges, Verification Handlers, sub-chefs, researchers and arena or interrogate agents are roles, started when their skill says so. "Separate files" applies only to Helpers that write. Every agent counts toward the ceilings.
- Maximum depth is 4 below the main session. Maximum 10 agents alive at once per run. Maximum 5 children per agent.
- A sub-agent never has fewer rules than the agent that started it, except the named exception: a judge or verification-chef started by a sub-chef has its own rules and returns only its verdict.
- No two agents edit the same file in the same run at the same time.
- A one-page "who starts whom" diagram covers every skill and agent in scope and matches what their files say.
- A standard, "how a cross skill uses sub-agents", exists and every rewritten skill follows it.
- Out of scope, and unchanged: `/cross-plan`, `grill-what`, `grill-how`, `grill-how-with-docs`, `grill-non-negotiables`, and the empty placeholder skills.

## Examples
| Input | Expected output |
|-------|-----------------|
| Sub-chef gets a Task touching 8 files in 3 areas | 3 helpers, each with its own files (1–3, 4–6, 7–8); the Task passes the same Checks as before |
| Judge must run 40 Checks | 4 read-only check helpers × 10 Checks |
| Sub-chef gets a Task that changes 1 line in 1 file | Done alone, no helpers |
| Runner (arena) starts a helper | The helper never sees the Verification Layer |
| Run estimated at 14 agents has started 29 | Warning shown, run continues |
| An install where agents cannot start agents | Flat run, one notice "Nesting is off on this install; agents work flat." |

## Not shown in the demo
- The exact estimate numbers and the trees for /why, /maintain-verification-skill and the other skills are illustrative, not final.
- How the estimate is computed, how the warning reaches the user, and how rules are passed down are `how` decisions, not shown.
- Live updating of the visibility view (demo 03 shows it).
