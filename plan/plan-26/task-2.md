# Sub-plan: Words wait in the plan

**plan-id:** 26  ·  **task-id:** 26.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:**

## Goal
While a plan is written, new words and big decisions wait in full in the plan's `New Words And Decisions` section, and reach `GLOSSARY.md` and `docs/adr/` only on the built plan's branch. With no plan, they are shown at the end and written only on the user's yes.

## Why
- **Why the user wants this:** the docs should be reversible and approved by merging, and a refused plan must leave no mess behind.
- **Why this result:** new words and decisions are read with the rest of the plan in the Plan View, and approved with it.
- **Why this approach:** `domain-modeling` keeps its tests for what counts as a word or a big decision, and only where the text goes changes. The `/cross-execute` entry is a stopgap until Plan: PRs you can review replaces it, so approved words don't get stuck in plans built before then.

## Out of scope
- The interview rules (Task 26.1) and removing the old interviews (Task 26.3).
- Which PR carries the waiting words, and how two plans avoid the same record number.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. This Task deletes nothing.

## Final State
`domain-modeling` records words and decisions where they wait, as `Other Specs` says. The plan template ends with a `New Words And Decisions` section. `/cross-execute` adds a plan's waiting words on its Plan Branch before shipping.

### Final Verification
- `plan/plan-26/task-2-demos/01-the-new-text.slides.html` (+ `.spec.md`). Each changed passage, today next to after. Made with the slides playbook.
- `plan/plan-26/demos/02-waiting-words.html`: every state behaves as shown.
- `plan/plan-26/demos/01-today-and-after.html` scenes 10 to 12, and `plan/plan-26/demos/04-tricky-cases.html` cases 2 to 5.
- **Try it:** a pretend plan that settles the word "Color Tag" has it in its `New Words And Decisions`, and `GLOSSARY.md` is unchanged. (Must-have 2)
- Each changed passage matches `Other Specs` word for word, and every other line is still there, in the same order. (Must-have 1)
- `skills/cross-execute/SKILL.md` gains only the stopgap bullet. (Must-have 4)

## Current Delta
- `skills/domain-modeling/SKILL.md`, "Update GLOSSARY.md inline": updates `GLOSSARY.md` "right there". "Offer ADRs sparingly" ends with "Use the format in ADR-FORMAT.md", and the ADR is written at once.
- `skills/cross-plan/templates/plan.md` ends with `### Road map evolution` and has no place for waiting words.
- `skills/cross-execute/SKILL.md` step 3.1 item 5 lists no entry for a plan's words or decisions.

## How
- Replace only the passages in `Other Specs`. Keep every other line word for word.
- The template's new section goes after `### Road map evolution`, at the very end.
- The stopgap is one more bullet in step 3.1 item 5 of `/cross-execute`, after "Any other action the run needs…". The existing rule that the final verification waits for every entry except shipping already puts it before shipping.

### How out of scope
- Any other change to `/cross-execute`, or to how the Plan View shows a plan.

## Context
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45

## Other Specs

**`skills/domain-modeling/SKILL.md`**, the section `### Update GLOSSARY.md inline` becomes `### Record words where they wait`, and its first paragraph becomes:

> When a term is resolved, write its exact entry right there, in the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). Don't batch these up. Where it goes depends on whether a plan is being written:
>
> - **While a plan is written** (in `/cross-plan`, or any interview inside it): add the entry to the plan's `## New Words And Decisions` section, under `### Glossary: <Term> (new)` or `(changed)`. If the term is already there, replace it, so only the newest text is left. Never change `GLOSSARY.md` itself. Before saving, read the same section of every other plan in `plan/` whose status is not `done` or `discarded`, and if one of them defines the term differently or has a decision that clashes, ask the user which is right first.
> - **With no plan:** keep the exact text. At the end of the session, show every new or changed entry and ask whether to add them: all, none, or only some. Write only those the user says yes to, to `GLOSSARY.md`, without committing. On a no, write nothing and don't ask again.

The paragraph "`GLOSSARY.md` should be totally devoid of implementation details…" stays.

**`skills/domain-modeling/SKILL.md`**, in `### Offer ADRs sparingly`, "Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md)." becomes:

> Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md), and record it where it waits, as for words: while a plan is written, in full under `### Decision record (new)` in the plan's `## New Words And Decisions`, with no number; with no plan, in the list shown at the end, written to `docs/adr/` only on the user's yes.

**`skills/cross-plan/templates/plan.md`**, added at the end:

```markdown


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
```

**`skills/cross-execute/SKILL.md`**, step 3.1 item 5, new bullet after "Any other action the run needs…":

> * If the plan's `New Words And Decisions` section is not empty, one entry that adds its glossary entries to `GLOSSARY.md` and its decision records to `docs/adr/`, each record with the next free number, on the Plan Branch. Its file list is those files.
