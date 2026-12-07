# Sub-plan: Write /cross-prototype

**plan-id:** 4  ·  **task-id:** 4.1  ·  **Date:** 2026-12-02  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** —


## Goal
Write the `/cross-prototype` skill, its README template, and its two shape playbooks, and delete the background `cross-prototype-chef` agent, so a run follows the flow of the plan's demos 01–03.

## Why
- **Why the user wants this:** Inherited from the plan: a prototype mainly strengthens the how, by proving with real code how something could be built; it is expensive, so it always asks first.
- **Why this result:** Inherited from the plan: a saved prototype is a useful reference; the decided part must be real because the decision rests on it; smaller is better.
- **Why this approach:** Inherited from the plan: shaped like `/cross-research` (initial request); research stays read-only (ADR 0010).

## Out of scope
- Every edit to another skill or doc (Tasks 4.2–4.5).
- The worked sample run (Task 4.6).
- `GLOSSARY.md` and ADR 0010 (already written in step 3.1).

## Permissions
- (From the plan.) This Task may delete `agents/cross-prototype-chef/AGENT.md`.


## Final State
`skills/cross-prototype/` holds `SKILL.md`, `templates/prototype-readme.md`, `playbooks/shape-logic.md` and `playbooks/shape-visual.md`, and `agents/cross-prototype-chef/` does not exist. Together they define every rule of the plan's Final Verification that concerns the skill itself.

### Final Verification
- `plan/plan-4/task-1-demos/01-skill-files.slides.html` (+ `.spec.md`): the files, the SKILL.md steps, who does what, the two playbooks and the README template. Playbook: `slides`.
- The plan's global demos 01, 02 and 03 hold for this Task: every path and moment in them is defined in these files.
- Plan non-negotiables N1–N9 and N12–N17 are each stated in `SKILL.md` or a playbook, as the task demo's spec maps.



## Current Delta
- On `cross/plan-4`, the four skill files and `agents/cross-prototype-chef/AGENT.md` exist and follow the design from before the 2026-12-07 revision. `SKILL.md` hands proposing, building and revising to the background agent, always runs `/grill-what` with no demo, saves every option, asks "link or specs?" and edits only `how`. `shape-logic.md` prints to the terminal only, `shape-visual.md` allows a variant switcher, and the README template is a full record. None of them is on `main`.



## How 
- Plan `how` items Q2–Q6, Q15–Q18, Q20, Q21, every item marked 2026-12-07 that concerns the skill itself, N8, N9, N12, N13 and N16 apply here.
- Start from the files on `cross/plan-4`: change what the revision changes and keep the rest.
- `SKILL.md` frontmatter: `name: cross-prototype`, a `description` that holds the Q21 trigger phrases, `disable-model-invocation: false`.

### How out of scope
- none



## Context
- [future] Later, the user wants agents to be able to run and judge prototypes on their own; the always-ask rule holds for now only.



## Other Specs
- none
