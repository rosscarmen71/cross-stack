# Spec: Task 25.2: is this a mess?

## Behaviors
- **Given** a request about what exists with no part named, **when** it looks, **then** it weighs parts by how often git history shows them changing.
- **Given** a named part, **when** it looks, **then** it looks only there.
- **Given** what it found, **when** it makes the page, **then** it shows at most 5 improvements, most important first, or "nothing is wrong".
- **Given** the user picks an improvement, **when** they talk it through, **then** it ends with the agreed picture plus a story, as `new.md` does.

## Rules
- It never offers glossary words or decision records.
- `improve-codebase-architecture` is unchanged.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-design is this repo a mess?` here | 1 to 5 cards |
| The same on a tiny tidy project | "Nothing is wrong", 0 cards |

## Not shown in the demo
- The real improvements for a real project.
