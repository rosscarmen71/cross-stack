# Spec: The new text

## Behaviors
- **Given** `/cross-plan` settles the word "Color Tag", **when** `domain-modeling` records it, **then** `## New Words And Decisions` in the plan holds `### Glossary: Color Tag (new)` with the full entry, and `GLOSSARY.md` is byte for byte unchanged.
- **Given** another plan whose status is not `done` or `discarded` defines "Color Tag" differently, **when** it would be saved, **then** the user is asked which is right first.
- **Given** `/grill-what` with no plan settles a word, **when** the user answers "no" at the end, **then** nothing is written.
- **Given** `/cross-execute` runs a plan whose `New Words And Decisions` is not empty, **when** it lists entries, **then** one entry writes them to `GLOSSARY.md` and `docs/adr/` on the Plan Branch, records numbered with the next free number.

## Rules
- Each changed passage is the "After" text on slides 1 to 4, word for word. Every other line is unchanged and in the same order.

## Examples
| Input | Expected output |
|-------|-----------------|
| A plan with an empty `New Words And Decisions` | No extra entry in `/cross-execute`'s queue |

## Not shown in the demo
- Which PR carries the words (Plan: PRs you can review).
