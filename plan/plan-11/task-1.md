# Sub-plan: Route standard-practice requests

**plan-id:** 11  ·  **task-id:** 11.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** none (plan 18 must be done first)


## Goal
`/cross-research` recognises requests about standard practice, picks the `standards` Output Type, and marks the part `compare` when the caller wants their plan compared.

## Why
- **Why the user wants this:** The user often has to decide what to build and wants to compare their idea with standard practice, or learn the standard practice while brainstorming. Many topics have a few common approaches, not one, so the research must sort them into schools of thought.
- **Why this result:** The tables are for a quick overview, and the text must explain everything as if the tables weren't there.
- **Why this approach:** Plan 18 owns the shared parts, because it already covers the other Output Types. ADR 0016 records the Camp Challenger, and ADR 0020 the separate template files.

## Out of scope
- `conjure-standards.md` and `templates/standards.md` (Task 11.2).
- The scope playbooks, and the `best-practices` triggers and `situation: S<n>` marks (plan 18).
- Making other skills offer standard-practice research.

## Permissions
- None beyond the plan's.


## Final State
A caller who writes "what's standard for…" or "compare this with standard practice" gets a `standards` part without naming the type. The Research Agent can tell from the brief whether to compare the caller's plan.

### Final Verification
- `plan/plan-11/task-1-demos/01-routing.html` (+ `01-routing.spec.md`). Walks a request to one of five results: existing rules, plain report, comparison, ask for the plan, or state an assumption. Made with the `decision-tree` playbook.
- `SKILL.md` step 3.4 infers `standards` from "compare with standard practice", "compare this with standard practice", "standard practice" and "what's standard for…".
- A part is marked `compare` only when the request asks to compare and the plan is in `Request:` or `Context:`.
- When the user asks to compare and gives no plan, they are asked for it before the Research Agent starts. Another skill is asked nothing, and the missing plan is stated as an assumption.
- **N6 (non-negotiable).** The text says that researchers never see the plan: a part's question may name the aspects to look into, never the plan's choices. **Verify by:** a text check on the Compare Mode step.
- **N11 (non-negotiable).** Nothing else in `SKILL.md` changes: the gates, the five-item brief, the background run, saving and the Output Types stay as plan 18 leaves them. **Verify by:** a text check, plus a diff against the Baseline taken after plan 18.


## Current Delta
- `skills/cross-research/SKILL.md` step 3.4 has no "standard practice" trigger. Plan 18 edits the same step first, so re-read it before starting.
- Step 2 never asks for a plan to compare.
- Step 5, brief item 3, has no `compare` mark.


## How 
- Add the triggers as a line in the step 3.4 list, next to the existing `standards` triggers, which stay.
- Add the missing plan to what step 2's existing gates check. Do not add a fourth gate.
- Write the `compare` mark in brief item 3, next to the part's Research Scope. The brief keeps exactly five items.
- Change only the lines this Task needs. Do not reword the rest of the file.
- **N5 (non-negotiable).** No Check or Evidence run calls `/cross-research` or starts `cross-research-chef`. Checks read text. **Verify by:** a Judge confirms that no Check starts either one.

### How out of scope
- How the comparison is written (Task 11.2).


## Context
- [scope] Typical trigger: the user is deciding what to build and wants to compare their idea with standard practice.
- [scope] Also used while brainstorming, to learn the standard practice for different things.


## Other Specs
- A request that names both "standard practice" and "best practice" gets both Output Types.
