# Spec: A plan's waiting words

## Behaviors
- **Given** a plan is being written, **when** the user settles a new word, a changed meaning of an existing word, or a big decision, **then** its exact text is added to the plan's `New Words And Decisions` section, the last section of the plan.
- **Given** a changed glossary word, **when** it is saved in the section, **then** it is marked `(changed)` and shows the full new entry, with what changed visible.
- **Given** a big decision, **when** it is saved in the section, **then** it is the full decision record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number.
- **Given** a plan with waiting words, **when** it is written, approved or built, **then** `GLOSSARY.md` and `docs/adr/` do not change.
- **Given** a plan with waiting words is built, **when** `/cross-execute` lists the run's entries, **then** one entry adds them to `GLOSSARY.md` and `docs/adr/` on the Plan Branch (each decision record with the next free number), before the ship entry.
- **Given** the user merges the plan, **when** the merge lands, **then** the plan's waiting words and decisions are in `GLOSSARY.md` and `docs/adr/`.
- **Given** the user drops the plan, **when** it is set to `discarded`, **then** `GLOSSARY.md` and `docs/adr/` are exactly as they were.
- **Given** an interview with no plan settled new words or decisions, **when** it ends, **then** it shows each one's exact text and asks whether to add them, allowing yes, no, or only some.
- **Given** the user says yes (or names some), **when** it writes, **then** it writes those to `GLOSSARY.md` or `docs/adr/` in the user's folder, without committing. **Given** no, **then** nothing is written.

## Rules
- "Big decision" means one that meets all three tests in `domain-modeling`'s "Offer ADRs sparingly": hard to reverse, surprising without context, and the result of a real trade-off.
- The section appears only when there is something in it.
- The section is plain Markdown in the plan, so the Plan View shows it with no change to the Plan View.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 30 settles "Color Tag" | `### Glossary: Color Tag (new)` with the full entry, in plan 30 |
| Plan 30 is dropped | `GLOSSARY.md` has no "Color Tag" |
| No plan, user says "only the word" | Glossary entry written, decision record not written |

## Not shown in the demo
- Plan 30, its words and its decision are invented.
- The `/cross-execute` entry is a stopgap. Which PR carries the waiting text, and how two plans avoid the same record number, belongs to Plan: PRs you can review, which replaces it.
- Until a map's own PR exists (Plan: One PR for each map), a `/cross-map` ticket chat counts as an interview with no plan.
