# Sub-plan: Docs, glossary and ADR

**plan-id:** 1  ·  **task-id:** 1.3  ·  **Date:** 2026-12-01  ·  **Status:** done

**depends-on:** 1.2


## Goal
Make the repository describe `/cross-research` and the Research Agent wherever it describes the other cross skills and agents, accept ADR 0008, and keep the glossary consistent with the final skill.

## Why
- **Why the user wants this:** The user asked that the docs and README reflect every change made (plan `why`).
- **Why this result:** A reader who finds `/cross-research` in a report must be able to look it up the same way as the other skills. ADR 0008 records why research runs in a background agent so nobody "fixes" it later.
- **Why this approach:** Add rows and lines to existing tables and lists; never restructure a page. Minimal edits keep the other sessions' concurrent doc edits from colliding.

## Out of scope
- The diagrams (Task 1.4).
- `docs/workflow.md`, `when-it-asks-you.md`, `plan-files.md`, `task-life-cycle.md`, `judge-decision.md`, `branches.md`, `execution-settings.md`: they describe a `/cross-execute` run and do not list skills or agents.
- New glossary terms beyond the four already written.

## Permissions
- Inherited from the plan. Only the files in this Task's file scope are edited.
- Task 1.3: in `README.md`, `GLOSSARY.md`, `docs/README.md` and `docs/adr/`, only add lines; never change or remove a line this plan did not write, and read the file again right before each edit. Another session is editing those files at the same time.


## Final State
Every place that lists the cross skills or agents also lists `/cross-research` and the Research Agent. ADR 0008 is `accepted` and appears in the ADR tables. The glossary's four research entries match the final `SKILL.md` and `AGENT.md`.

### Final Verification
- `plan/plan-1/task-3-demos/01-docs.spec.md` (spec playbook): the exact rows and lines to add, and the grep checks.
- `README.md`: Overview table gains a `/cross-research` row (You: "Answer a few questions; read the findings" · Produces: "Findings as one or more Output Types, in chat; saved to `research/` on request"); "Who does what" table gains a **Research Agent** row (`cross-research-chef`; writes code: never; runs Checks: never; changes Checks: never); Repo Layout tree gains `cross-research-chef/` under `agents/` and `cross-research/` with `playbooks/` under `skills/`; the agents install loop lists `cross-research-chef`; the ADR table gains row 0008 (and 0007 if the other session's ADR is not yet listed, left to that session otherwise).
- `docs/skill-catalogue.md`: "The cross skills" table gains `cross-research`: "Answers a Research Request with sourced findings: standards, best practices, options, examples. Runs in a background Research Agent."
- `docs/architecture.md`: the agents table gains a **Research Agent** row (its job: carries out one Research Request from a fixed brief · product code: never writes it · the Checks: never · plan files: never); one sentence after the table says it reads only its brief (ADR 0008).
- `docs/picking-a-skill.md`: "The skills you call yourself" gains `/cross-research` ("You want a question answered or options compared with sources, not from memory" → "Findings as Output Types, in chat"); the sentence about skills only you can start stays true (research may also be started by an agent).
- `docs/README.md`: no change unless it lists ADRs individually (it links the folder).
- `docs/adr/0008-research-runs-in-a-background-agent-with-a-fixed-brief.md`: `status: accepted`.
- `GLOSSARY.md`: the four entries Research Request, Research Agent, Output Type, Research Scope read consistently with the final `SKILL.md` and `AGENT.md`; the intro line mentions research alongside planning and grilling.
- `grep -l "cross-research" README.md docs/skill-catalogue.md docs/architecture.md docs/picking-a-skill.md` lists all four.


## Current Delta
- `README.md`: Overview table (lines 23–27), agents table (49–55), Repo Layout tree (76–103), agents install loop (131), ADR table (190–197) lack the research skill, agent and ADR 0008.
- `docs/skill-catalogue.md` "The cross skills" lists three skills.
- `docs/architecture.md` agents table lists five agents.
- `docs/picking-a-skill.md` "The skills you call yourself" has no research row.
- `docs/adr/0008-…md` is `status: proposed`.
- `GLOSSARY.md` already has the four entries (written during planning); intro says "Custom planning and grilling skills".


## How
- Add rows and lines in place; copy the neighbouring row's style exactly.
- Use the glossary names in prose; the file name `cross-research-chef` only in the "Defined in" style columns and the install loop.
- Do not touch ADR 0007 or any line the other session changed, except to add a 0008 row below the last ADR row.

### How out of scope
- Rewriting any page or table structure.


## Other Specs
- No new files except none; this Task only edits.
