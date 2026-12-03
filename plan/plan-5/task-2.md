# Sub-plan: Write the conjure playbooks

**plan-id:** 5  ·  **task-id:** 5.2  ·  **Date:** 2026-12-02  ·  **Status:** done

>Note: marked `done` by the user on 2026-12-02. The 105 Evidence-run Checks (`test/plan_5/test_research_run.py`) were not run because `/cross-research` is not ready yet; run them once it is.


**depends-on:** none


## Goal
Write the 7 conjure playbooks (`skills/cross-research/playbooks/conjure-{principles,best-practices,standards,examples,options,explanation,answer}.md`) so that each holds its Output Type's search method ("look first / then") and its section shape.

## Why
- **Why the user wants this:** not given (plan 5, step 1.1)
- **Why this result:** not given
- **Why this approach:** shared rules live in the scope playbooks (ADR 0009), so each conjure playbook holds only what is specific to its type. The user accepted this without giving a further reason.


## Out of scope
- `conjure-prototypes.md` (plan 4 removes the `prototypes` Output Type).
- The scope playbooks and every shared rule (Task 5.1).
- `skills/cross-research/SKILL.md` and `agents/cross-research-chef/AGENT.md`.

## Permissions
- Inherited from plan 5.



## Final State
The 7 conjure playbooks exist, each with `## When To Use`, `## Steps`, `## Output Shape` and `## Checks`. A researcher sub-agent given one of them searches the agreed sources first and returns a section in that type's agreed shape.

### Final Verification
- **Demo** `plan/plan-5/task-2-demos/01-section-shapes.slides.html` (+ `01-section-shapes.spec.md`): 9 slides, one per conjure playbook, each with its trigger phrases, look-first sources, Output Shape skeleton and a filled-in snippet, plus an overview and a done slide. Made with `slides`.
- The 7 files are non-empty and each has exactly the 4 sections, in order.
- `## When To Use` in each file matches that type's trigger wording in `skills/cross-research/SKILL.md` step 3.4 (for example, `options` ← "what are my choices", "which approach").
- `## Steps` in each file names the "look first / then" sources from plan 5 `how` → "Where each type looks first", for its own type.
- `## Output Shape` in each file matches its row in `plan/plan-5/demos/01-sample-reports.spec.md` → Rules (the counts, contents and ending).
- Item minimums in `Output Shape` apply only in broad parts; in a narrow part each section needs ≥ 1 item, and the maximums hold in both.
- A closest-fit type's heading reads `### <type> (closest fit)`.
- No shared rule from Task 5.1 (Finding format, notices, source bar, stale, confidence, TL;DR, caps, Link Checker) is restated in any conjure file. A conjure file may point to "the scope playbook" for them.
- Behaviour: plan 5's Evidence run shows each used type (standards, examples, principles, best-practices, options, explanation) in its agreed shape. `answer` is checked by example 5.



## Current Delta
- The 7 files are 0 bytes.



## How 
- Search targets per type: plan 5 `how` → "Where each type looks first".
- Tools: `WebSearch` (standard first, extended when thin) and `WebFetch`, never `deep-research`.
- Each file is written for a researcher sub-agent that receives only the part's question, Output Type, scope and this file's text.

### How out of scope
- How researchers are started and how the Link Checker runs (Task 5.1).



## Context
- [examples] Example 5 ("Which Python version should this repo's test helpers target? Just tell me.") is the only one using `answer`.




## Other Specs
- `plan/plan-5/demos/01-sample-reports.spec.md` → Rules → Section shapes.
