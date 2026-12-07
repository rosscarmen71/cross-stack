# Sub-plan: Skill and agent wiring

**plan-id:** 18  ·  **task-id:** 18.4  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 18.2, 18.3

## Goal
Make `/cross-research` recognise the five situations, and pass the situation and the templates to the Research Agent.

## Why
- **Why the user wants this:** The user often decides what to build and wants to compare it with what is normal. Many topics have a few common approaches rather than one best practice.
- **Why this result:** The user can ask in their own words and get the right kind of report without naming an Output Type.
- **Why this approach:** The brief keeps its five fixed items (ADR 0008), and listing the templates in it means the agent needs no other file (ADR 0020).

## Out of scope
- Removing `prototypes` from the skill (plan 4).
- Phrases for `standards` (plan 11).
- Making other skills offer research.

## Permissions
- Never run `/cross-research` or start `cross-research-chef`, in a Check, a demo or an Evidence run, until the user says it is ready.
- Never create, change or delete `skills/cross-research/playbooks/conjure-prototypes.md`.

## Final State
A request in any of the five situations produces a brief with the right types, the right situation and the paths of the templates that will be used.

### Final Verification
- `plan/plan-18/task-4-demos/01-situation-tree.html` (+ `01-situation-tree.spec.md`). How a request gets its situation, as a tree to click through. Made with the `decision-tree` playbook.
- `SKILL.md` step 3 states every path of the tree and the order in which phrases win.
- `SKILL.md` step 5 still lists exactly five items. Item 3 carries `situation: S<n>`, and item 5 lists the template of each type that runs and has one.
- `AGENT.md` says item 5 includes templates and lets the agent read them. Its rule against opening any other file stays.
- Every existing inference phrase in step 3 still leads to the same types.
- An agent caller is still asked nothing, and a human is asked only before the Research Agent starts.

## Current Delta
- `SKILL.md` step 3 infers best-practices only from "get into the weeds" and "dig into".
- `SKILL.md` step 5 and `AGENT.md` line 17 list only the skill file and playbooks in item 5. `AGENT.md` line 20 lets the agent read nothing else.
- The brief has no situation.

## How
- Add lines to step 3's list rather than rewriting it.
- In `AGENT.md`, change only the lines about which files the brief lists and the agent may read.

### How out of scope
- The wording of the templates (18.2, 18.3).

## Context
- [triggers] "Compare this with best practice" is how the user often asks.

## Other Specs
- Plan 4 also edits `SKILL.md`, on the lines about `prototypes`. This Task leaves those lines alone.
- ADRs 0008 and 0020.
