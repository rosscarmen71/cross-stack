# Spec: Guides and words

## Behaviors
- **Given** someone reads `docs/picking-a-skill.md`, **when** they want to know how a thing is usually done, **then** a row sends them to `find-best-practice`. When they are choosing between ways, a row sends them to `research-options`. Otherwise the research row sends them to `/cross-research`.
- **Given** someone reads `GLOSSARY.md` "Output Type", **then** it lists exactly the six kinds, and says which skill does best-practice and options.

## Rules
- No file outside `plan/` and `test/fixtures/` says research has seven kinds, or names `conjure-best-practices.md`, `conjure-standards.md` or `conjure-options.md`.
- `GLOSSARY.md` has no "Kind" entry.
- The README's /cross-research row reads: "Findings as one or more Output Types, in chat; saved to `research/` on request, which git skips on this computer".
- `docs/adr/0016-…` and `docs/adr/0037-…` each gain one line, and nothing else in them changes.
- The pick-a-skill diagram is unchanged.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -rn "seven" GLOSSARY.md docs README.md` about research | nothing |
| `docs/skill-catalogue.md` | rows for `find-best-practice` and `research-options` |

## Not shown in the demo
- The full overview of the stack belongs to Plan: Guides and clean-up.
