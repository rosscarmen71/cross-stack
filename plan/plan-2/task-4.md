# Sub-plan: Rewire cross-plan

**plan-id:** 2  ·  **task-id:** 2.4  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 2.1, 2.2


## Goal
cross-plan names and announces principles at every step, runs the demo menu loop, mines long messages into the plan with a visible table and a `context` section, opens the Plan View at step 0, and points at clarify-first and prefer-visual-explanation.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they must elaborate constantly and rant to be understood; cross-plan claims to apply principles but does not act like it; demos and visuals are the user's preferred way to understand.
- **Why this result:** cross-plan today names zero principles, builds one demo and asks "satisfied?", has no extraction step and no `context` section, and nothing renders the plan.
- **Why this approach:** Per-step `Principles:` lines plus an end section, because cross-execute's end-only list was never followed. Rules live in principles with one pointer line each so they do not drift.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Section 4 breakdown logic (decomposition) beyond adding `Principles:` lines.
- Any step checklist, to-do requirement or hook.
- grill-how calls in sections 3 and 5 stay as they are.

## Permissions
- Inherited from the plan: `build.py` must leave existing SVGs byte-identical (stop and ask otherwise); in `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only, never delete or reword without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/cross-plan/SKILL.md` keeps its step numbering 0–6 and gains: a `Principles:` line on every step in sections 0–6; three Non-Negotiables (read each named principle and print `📖 Applying principle-<name>` before the step; show the extraction table after any multi-point message and ask about unplaced points; apply `principle-clarify-first` and `principle-prefer-visual-explanation` whenever the user asks to explain/elaborate/get options); a `## Principles` section at the end in cross-execute's format; step 0 runs `serve-plan.py` and opens the Plan View; step 1.1 gains the extraction step writing to `context`; steps 1.2/1.3 become the demo menu loop (≥3 ideas with playbooks, build the first, ≥2 new ideas after each approval, "another, or enough?", end only on explicit "enough"); sketches saved as `sketch-<nn>-<slug>.html` are excluded from Final Verification. `templates/plan.md` and `templates/sub-plan.md` gain `## Context` with its note.

### Final Verification
- `plan/plan-2/demos/01-mock-cross-plan-run.html` + spec (global demo, reused): the whole section-1 behavior.
- `plan/plan-2/task-4-demos/01-cross-plan-text.spec.md` (spec playbook): where each addition goes, with the exact Non-Negotiable wording.
- Rule: every `### n.n` and `## n.` step in sections 0–6 has a `Principles:` line (grep count equals step count).
- Rule: the `## Principles` end section lists every principle named in any step, with the steps it applies to.
- Rule: both templates contain `## Context` and a note explaining the `- [tag] text` format.
- Rule: no to-do, checklist or hook text is added; step 0.0 (copy steps to the to-do list) is left as is.



## Current Delta
- `SKILL.md` names zero principles; 1.2/1.3 build one demo and ask "satisfied?"; no extraction step; step 0 does not open any view; templates lack `## Context`.



## How 
- Follow `skills/cross-execute/SKILL.md` lines 215–230 for the `## Principles` format.
- Step 0 command: `python3 <skill-dir>/tools/serve-plan.py <project-root>` then `open <printed-url>?plan=plan/plan-<id>.md`.
- Keep every existing line; add, do not rewrite (user preference: adapt existing text minimally).

### How out of scope
- Everything in the plan's `out of scope`.



## Other Specs
- Non-negotiables from the plan apply in full.