# Spec: The picking page and the catalogue's kinds

## Behaviors
- **Given** `docs/picking-a-skill.md` as built, **when** a reader opens it, **then** the first thing under the heading is the three ways in, in this order: `/cross-mode` (almost any job or question), `/cross-plan` then `/cross-execute` (a change to plan and build), `/cross-map` (an idea with too much undecided), each with one line on when.
- **Given** the picking page, **when** the reader goes on, **then** they see the redrawn `pick-a-skill.svg`, then "The doors" table with one row per door in the order of the demo, then the sentence on how a door opens.
- **Given** `docs/skill-catalogue.md` as built, **when** a reader opens it, **then** its opening says in one sentence each what door, part and reference only mean, and every table row has a `Kind` cell holding exactly one of `door`, `part`, `reference only`.
- **Given** the catalogue, **when** a reader looks for `improve-codebase-architecture`, **then** it has one row with the kind `reference only` and says no skill or agent uses it.
- **Given** the catalogue, **when** a reader looks for `/cross-critique`, `show-tests` or any of the six planning principles (`principle-clarify-first`, `principle-demonstrate-understanding`, `principle-get-measurable`, `principle-get-sharp`, `principle-get-specific`, `principle-prefer-visual-explanation`), **then** each has one row; a principle row links to its entry in `principles.md`.

## Rules
1. The three ways in are the only text between the page's heading and "Which one do I type?", apart from one sentence saying the other doors do one job each.
2. The door table keeps every column and row that plans 45 and 46 wrote, word for word, apart from the order of rows and the `/cross-verification` and `/cross-execute` rows' "It gives you", which say what the built stack gives (Checks with a Coverage Map; Task PRs and one Plan PR that only you merge).
3. The `/cross-critique` row: "You want everything wrong with some code or a skill found" | "One parent ticket, and one ticket for each proven problem".
4. The grill row names all four grill skills, `grilling` first.
5. The lock sentence replaces today's L26 and says the four ways a door opens, as `rules/cross-doors.md` L3–8 does. No sentence on the page says Claude cannot start a skill, apart from the Typed Skills line.
6. The catalogue's groups (cross skills, interview skills, principles, pstack, Matt Pocock) stay; the `Kind` column is added to every group's table.
7. `verify-cross-skills` is named once, under the catalogue, as used only to test this repo, with no kind.
8. The README's Overview table holds the same three ways in as its first three rows, then the other doors, each row pointing to the door's `SKILL.md`; it does not repeat the picking page's "Use it when" text.

## Examples
| Input | Expected output |
|-------|-----------------|
| A reader clicks the middle way in (demo) | The `/cross-plan` and `/cross-execute` rows light up |
| A reader shows only `reference only` (demo) | Only `improve-codebase-architecture` is left |
| `grep -c '^| `' docs/skill-catalogue.md` rows with a kind, built | equals the number of skill folders with a `SKILL.md` in `skills/` and `skills/third-party/*/*/` |
| `grep -n "two commands" docs/picking-a-skill.md` | nothing |

## Not shown in the demo
- The page is Markdown on GitHub; the demo's clickable ways in and kind filter only help the user judge the content. The real page has plain links.
- The redrawn `pick-a-skill.svg` is a placeholder in the demo; demo 01 is its content.
- The catalogue shows a sample of rows; every other row keeps its text and gains a kind.
- The README, `docs/workflow.md`, `docs/README.md` and `docs/architecture.md` changes: `task-3-demos/01-the-overview-pages.spec.md`.
