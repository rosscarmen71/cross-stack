# Sub-plan: The Sub-agent Standard

**plan-id:** 15  ·  **task-id:** 15.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** none


## Goal
One page, `skills/standard-sub-agents/SKILL.md`, holds every rule and number for starting agents, and the seven pstack skills that can break a ceiling or the split rule each point to it with one line.

## Why
- **Why the user wants this:** Inherited from plan 15: the user's use of agents is a mess, it is unclear who starts whom, and they want sub-agents used to their maximum reasonable capacity.
- **Why this result:** Inherited from plan 15: the split rule does the real work and the numeric ceilings are only a safety net.
- **Why this approach:** Inherited from plan 15 (ADRs 0018 and 0019). Plan 17 edits the pstack skills in place (ADR 0021), so each can carry its own line pointing to the standard.

## Out of scope
- Changes to the cross skills, the verification skills and the agents (Tasks 15.2 to 15.7).
- `skills/third-party/pstack/claude-code.md`: plan 17 stops the skills from reading it.
- The three Helper types and the guard hook (Task 15.2).
- The live run page (Task 15.5).
- `docs/README.md`, `docs/skill-catalogue.md`, `docs/principles.md`, `README.md` and the ADRs. Task 15.8 links the new pages where its file scope allows.
- Any other text of `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out`, and all of `architect`, `/cross-plan` and the four grill skills.

## Permissions
- Inherited from the plan.


## Final State
`skills/standard-sub-agents/SKILL.md` exists with the seven parts of global demo 04, in at most 120 lines. `docs/sub-agents.md` explains it for people without its numbers. `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out` each have one added line that points to the standard, and two principles each have one added clause that does.

### Final Verification
- Demo `plan/plan-15/task-1-demos/01-the-standard.slides.html` (+ `01-the-standard.spec.md`): the exact text of the standard, the line added to the seven pstack skills, each in its place, the two clauses, and the page for people. Playbook: `slides`.
- **The standard is complete** (rule 15). It has the seven parts in order, in at most 120 lines, with `disable-model-invocation: true`, and its text is the demo's. **Verify by:** compare the file with the demo's `standard` block, count its lines and list its headings.
- **The standard can be followed on its own** (rules 2, 3, 4, 5, 7, 10, 11, 13). An agent that has read only this page gives the expected output for every row of the spec's Examples table. **Verify by:** give a fresh agent the page and the table's inputs, and compare its answers.
- **The pstack skills reach it** (rule 15, NN h). `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out` each gain the demo's line, at the demo's place, and nothing else changes in them. **Verify by:** the diff of the seven folders against the commit before this Task.
- **`/why` uses one reader per source** (demo 04). **Verify by:** a fresh agent that has read the `why` skill and the standard is asked which agents it would start for a target with commits, PR discussions and docs (3 readers), and for a target with one commit (no reader).
- **The principles point to it.** Each of the two principles gains only its clause from the demo. **Verify by:** a word diff shows one insertion in each file and no deletion.
- **The status files are defined once** (rule 8, NN a). The standard gives the exact fields of a status file and of `run.json`, reserves the name `run`, and forbids leaks about Checks, in agent names too. **Verify by:** give a fresh agent only the page and ask it to write `run.json`, an Execution Sub-agent's status file and a Judge's, then compare each with the spec's Rules.
- **One home for the numbers** (NN i). The seven added lines, the two clauses and `docs/sub-agents.md` state none of the standard's numbers, in digits or in words. **Verify by:** read the added lines of each.
- **Every link works.** **Verify by:** open each relative link in the added text from the folder of the file that holds it.
- **Untouched skills** (NN h, rule 16). **Verify by:** this Task's diff is empty for the folders that rule 16 lists and for `skills/third-party/`.



## Current Delta
- No "how a cross skill uses sub-agents" standard exists, and `skills/standard-sub-agents/` and `docs/sub-agents.md` do not exist.
- `skills/principle-guard-the-context-window/SKILL.md`, in its `description`: "Route bulk to subagents; keep summaries in the main thread, not raw payloads." There is no condition.
- `skills/principle-decompose-tasks/SKILL.md`, last sentence: fan-out "is a separate decision that belongs to the executing agent and its autonomy settings, not to this principle." It does not say which rules that agent follows.
- In pstack 0.15.36's text, which plan 17 restores, `why` starts an investigator for every source it finds, and `arena` and `interrogate` start all their agents in one message.
- In the four that plan 17 adds, `swarm` starts any number of workers at once, `poteto-mode`'s Orchestrate playbook keeps about ten in flight per coordinator, and `recall` and `figure-it-out` set no number. None of the seven has a ceiling or points to a standard.



## How
- **Copy, do not rewrite.** The exact text is in the demo file, in two `<script type="text/markdown">` blocks. Every other Task links to this wording, so copy each block word for word, without the line break straight after its opening tag:
  - `standard` becomes `skills/standard-sub-agents/SKILL.md`.
  - `docs` becomes `docs/sub-agents.md`.
- **One line in each of seven skills.** Add this line, with one blank line after it, at the place given below:

  ```md
  Before you start any agent in this skill, read the [Sub-agent Standard](../standard-sub-agents/SKILL.md) and follow it. Where the two differ on starting agents, the standard wins.
  ```
  - `skills/arena/SKILL.md`: right before the paragraph that starts "Open a todolist with one entry per phase".
  - `skills/interrogate/SKILL.md`: right after the heading `## Fan out` and its blank line.
  - `skills/why/SKILL.md`: right after the heading `## Step 3. Spawn Parallel Investigators` and its blank line.
  - `skills/swarm/SKILL.md`: right after the heading `## Phase B: Fan out` and its blank line.
  - `skills/poteto-mode/SKILL.md`: right after the heading `## Subagents` and its blank line.
  - `skills/recall/SKILL.md`: right before the paragraph that starts "Your context lives in two records".
  - `skills/figure-it-out/SKILL.md`: right after the heading `## Phase B: Design the workflow` and its blank line.
- **If plan 17 changed one of these places,** put the line before the first instruction in that skill that starts an agent.
- **Plan 17's NN1 must allow this.** NN1 ("every behavior kept") must accept the added line in these seven skills and what follows from it: where a skill's own text disagrees about starting agents, the standard wins.
- **Guard the context window.** In the `description`, replace `Route bulk to subagents; keep summaries` with ``Route bulk to subagents when the Sub-agent Standard (`skills/standard-sub-agents/SKILL.md`) says to split; keep summaries``.
- **Decompose tasks.** In the last sentence, replace `its autonomy settings, not to this principle` with `its autonomy settings, under the [Sub-agent Standard](../standard-sub-agents/SKILL.md), not to this principle`. Leave its `description` alone, because `docs/principles.md` quotes it.
- **If plan 7, 9, 14 or 17 changed a quoted line of a principle,** keep their wording and insert only the added clause.
- **Older Verification Layer tests.** This Task adds files and changes a file that plan snapshots hold, so it would fail these guards if their plan were not `done`: `test_guard_no_new_file_outside_the_research_agent_definition` in `test/plan_1/test_plan_level.py` and `test_guard_only_the_nine_playbooks_change_outside_the_layer` in `test/plan_5/test_plan_level.py`. Both are skipped once plans 1 and 5 are `done`. Plan 17's layer does not exist yet. A Check there that compares one of the seven skills line by line with pstack 0.15.36 would fail on the added line, and must allow it. No other older test is expected to break.

### How out of scope
- Making the link in `~/.claude/skills/`. It must point at the merged file, not at a worktree, so it is made by running the README's existing "Install" step after the merge.
- Any version check for nesting, and any shared counter of agents.



## Context
None.



## Other Specs
- Plan 15's non-negotiables apply.
