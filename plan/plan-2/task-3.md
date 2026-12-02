# Sub-plan: Sharpen grill-what

**plan-id:** 2  ·  **task-id:** 2.3  ·  **Date:** 2026-12-01  ·  **Status:** done

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 2.1


## Goal
grill-what shows sketches for drawable options, scopes "ok" to one question with 🟡, ends only on full coverage + confirmed read-back or an explicit stop, answers explain/elaborate with a visual and a research offer, and announces the principles it applies.

## Why
- **Why the user wants this:** Plan mode keeps failing the user: they must elaborate constantly and rant to be understood; cross-plan claims to apply principles but does not act like it; demos and visuals are the user's preferred way to understand.
- **Why this result:** grill-what today stops on "good enough" and when it runs out of questions, with text-only options; research showed no comparable tool tests whether answers are sharp.
- **Why this approach:** Additions only: the round format, frontier logic and Return shape stay, so callers (`grill-what-with-docs`, cross-plan) keep working.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- grill-how, grill-how-with-docs, grill-non-negotiables.
- Changing the ❓/➡️ round format or the Return list shape.

## Permissions
- Inherited from the plan: `build.py` must leave existing SVGs byte-identical (stop and ask otherwise); in `README.md`, `GLOSSARY.md` and `skills/cross-plan/SKILL.md`, add lines only, never delete or reword without asking.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/grill-what/SKILL.md` keeps its current text and gains: a `Principles:` line (get-specific, get-measurable, get-sharp, clarify-first, prefer-visual-explanation) and the rule to read each and print `📖 Applying principle-<name>`; sketches (ASCII in chat by default; an HTML page via `open` when >3 options or layout/color/motion matters, saved as `plan/plan-<id>/demos/sketch-<nn>-<slug>.html`); the per-question rule that "ok / fine / good enough" ends follow-ups on that question only and marks it 🟡 in the read-back; the coverage areas (users, success, failure, edge cases, examples) and the two ways the interview ends; the explain/elaborate/options/weeds/direct-question/"I don't understand" rule (visual where possible + research offer, ask before running); and 🟡 items listed in the Return under **Accepted as given**.

### Final Verification
- `plan/plan-2/demos/01-mock-cross-plan-run.html` steps 2–5 (global demo, reused).
- `plan/plan-2/task-3-demos/01-grill-what-rules.spec.md` (spec playbook): each new rule as Given/When/Then with an example exchange.
- Rule: `git diff` of the file shows no removed lines in the round format block, the frontier paragraphs, or the Return section; only additions.
- Rule: the file names all five principles and contains the `📖 Applying` instruction.



## Current Delta
- Options are text only; "Push for specific and comparable" stops on "the user explicitly says it is good enough" with no 🟡 and no per-question scoping; the session ends "when the frontier is empty" with no coverage areas and no explicit-stop rule; no principle is named; no visual or research rule.



## How 
- Add new rules as bullets under Non-Negotiables and a short **Sketches** and **Ending the interview** section; add **Accepted as given** to the Return list.
- Reference principles by name; do not copy their text.

### How out of scope
- Everything in the plan's `out of scope`.



## Other Specs
- Non-negotiables from the plan apply in full.