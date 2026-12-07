---
status: accepted
---

# pstack skills are edited in place, not translated at run time

pstack's skills are written for Cursor. An `Adapted Skill` keeps its source's text line for line and changes only the lines that break a rule here: Cursor names, words `GLOSSARY.md` says to avoid, and names of skills that do not exist here. We chose this so that each skill reads correctly on its own, loses no behavior, and still has a small diff against its source.

## Considered Options

- **Copy the text unchanged and have each skill read `claude-code.md` first**, which maps Cursor names while the skill runs (the method plan 7's Task 7.1 was approved with). It leaves Cursor names in the text, and a skill only works if the agent reads and applies the map.
- **Rewrite each skill in this repo's own style.** It risks losing behaviors: the shortened `why` went from 808 lines, reference files included, to 7.

## Consequences

- Taking in a newer version of a skill means applying the edits again. `skills/third-party/pstack/claude-code.md` stays as the conversion table for that work.
