# Sub-plan: Write /cross-prototype and its builder

**plan-id:** 4  ·  **task-id:** 4.1  ·  **Date:** 2026-12-02  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** —


## Goal
Write the `/cross-prototype` skill, its README template, its two shape playbooks and the background `cross-prototype-chef` agent, so a run follows the flow of the plan's demos 01–03.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- Every edit to another skill or doc (Tasks 4.2–4.5).
- The worked sample run (Task 4.6).
- `GLOSSARY.md` and ADR 0010 (already written in step 3.1).

## Permissions
- None beyond the plan's.


## Final State
`skills/cross-prototype/` holds `SKILL.md`, `templates/prototype-readme.md`, `playbooks/shape-logic.md` and `playbooks/shape-visual.md`, and `agents/cross-prototype-chef/AGENT.md` exists. Together they define every rule of the plan's Final Verification that concerns the skill itself.

### Final Verification
- `plan/plan-4/task-1-demos/01-skill-files.slides.html` (+ `.spec.md`): one slide per file, giving its purpose and required sections, the brief, the three builder phases and the SKILL.md steps. Playbook: `slides`.
- The plan's global demos 01, 02 and 03 hold for this Task: every path and moment in them is defined in these files.
- Plan non-negotiables N1–N9 and N12–N16 are each stated in `SKILL.md`, `AGENT.md` or a playbook, as the task demo's spec maps.



## Current Delta
- `skills/cross-prototype/` is empty; `agents/cross-prototype-chef/` does not exist.



## How 
- Plan `how` items Q1–Q6, Q10, Q13–Q18, Q20, Q21, N8, N9, N12, N13, N16 and the two preferences (cleanup, opus/medium) apply here.
- `AGENT.md` frontmatter mirrors `agents/cross-research-chef/AGENT.md`: `name`, `description`, `model: opus`, `effort: medium`, `background: true`.
- `SKILL.md` frontmatter: `name: cross-prototype`, a `description` that holds the Q21 trigger phrases, `disable-model-invocation: false`.

### How out of scope
- Installing the agent into `~/.claude/agents/` (the README install loop is Task 4.5).



## Context
- [future] Later, the user wants agents to be able to run and judge prototypes on their own; the always-ask rule holds for now only.



## Other Specs
- none
