# Spec: How a cross skill uses sub-agents (the standard)

## Behaviors
- **Given** the finished plan, **when** the user opens the standard, **then** it is one short page with seven parts: when to split, ceilings, writing a brief, rules pass down, what comes back, visibility and cost, no nesting on this install.
- **Given** any skill or agent in scope that starts sub-agents, **when** its file is read, **then** it follows the standard and does not restate different numbers or rules.
- **Given** an agent writes a brief for a sub-agent, **when** the brief is read, **then** it states the goal in one sentence, the files the sub-agent may touch and the ones it may only read, the rules it inherits with where each came from, what to return and in what shape, and what is already ruled out.
- **Given** a sub-agent finishes, **when** its final message reaches its parent, **then** it contains: result (done / partly done / blocked), files changed as a list, findings with `file:line` or a source rather than paraphrase, and what it did not do and why.
- **Given** `/why` is asked about a target whose trail spans commits, PR discussions and docs, **when** it runs, **then** it starts one reader per source (3 readers); **given** a trail of 1 commit, **then** it reads it alone.

## Rules
- Split only into 3 or more independent pieces that can each have their own files; never split step-by-step work or same-file edits.
- The split rule covers Helpers only. Judges, Verification Handlers, sub-chefs, researchers and arena or interrogate agents are roles, started when their skill says so. "Separate files" applies only to Helpers that write. Every agent counts toward the ceilings.
- Depth at most 4 below the main session; at most 10 agents alive at once per run; at most 5 children alive at once per agent. With no free slot, a Helper's starter does the piece itself. A role (a sub-chef, judge or Verification Handler) with no free slot waits for the next one, because its starter may not do its work.
- A sub-agent never has fewer rules than its parent, except that a judge or verification-chef started by a sub-chef has its own rules and returns only its verdict.
- Before a run, an agent-count estimate; a soft warning past 2× the estimate; visibility of which agents are alive and what each is doing.
- Without nesting support, work runs flat, the main session starts the sub-chefs and a fresh judge when the execute-chef asks, and the user is told once per run.

## Examples
| Input | Expected output |
|-------|-----------------|
| Task: 1 line in 1 file | No sub-agents |
| Task: 8 files in 3 areas | 3 helpers, separate files |
| 40 Checks | 4 read-only helpers × 10 |
| `/why` over commits, PRs and docs | 3 readers, each returning quotes with links |

## Not shown in the demo
- The standard's exact wording, file location and length; the slides preview its shape only.
- How skills are made to follow it, and how following it is checked, are `how` decisions.
