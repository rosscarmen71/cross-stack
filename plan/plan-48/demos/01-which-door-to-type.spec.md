# Spec: Which one do I type?

## Behaviors
- **Given** a request on the picking page, **when** it is an idea with too much undecided for one chat, **then** the page says to type `/cross-map`.
- **Given** a request on the picking page, **when** you already have an approved plan, **then** the page says to type `/cross-execute`.
- **Given** a request on the picking page, **when** you want a change planned and approved before anything is built, **then** the page says to type `/cross-plan`.
- **Given** a request on the picking page, **when** you want to know how a thing is usually done and which way to follow, **then** the page says to type `/find-best-practice`.
- **Given** a request on the picking page, **when** you are choosing between ways to do one thing, **then** the page says to type `/research-options`.
- **Given** a request on the picking page, **when** you want something else found out with sources, or are unsure which kind of research, **then** the page says to type `/cross-research`.
- **Given** a request on the picking page, **when** it is easier to choose by trying versions than by talking, **then** the page says to type `/cross-prototype`.
- **Given** a request on the picking page, **when** you have a system or architecture question other parts depend on, **then** the page says to type `/cross-design`.
- **Given** a request on the picking page, **when** you want every problem in some code or a skill found, each as a ticket, **then** the page says to type `/cross-critique`.
- **Given** a request on the picking page, **when** you want a project's first tests, or better ones, with no plan, **then** the page says to type `/cross-verification`.
- **Given** a request on the picking page, **when** you want to be interviewed until an idea is pinned down, **then** the page says to type a grill skill: `grilling`, or `grill-what`, `grill-how` or `grill-non-negotiables` for one side of it.
- **Given** a request on the picking page, **when** it is any other job or question, big or small, **then** the page says to type `/cross-mode`, which does it itself and ends in a PR you merge, or answers.

## Rules
1. `docs/picking-a-skill.md`'s door table has one row for each of the 12 outcomes above, in this order, and `pick-a-skill.svg` has one box for each, reached by the same questions.
2. The four grill skills share one row and one box; every other door has its own.
3. Every door in `rules/cross-doors.md` appears in rule 1's table and box, and nothing that is not a door does.
4. The page never tells the reader that Claude cannot start a door: it says a door opens when you type it, name it, say yes to an offer, or as a step of a door you opened.
5. The three questions before "What do you want?" are asked in this order, because a foggy idea goes to `/cross-map` even when the reader also has a plan in mind.

## Examples
The 12 requests of the reader test. Each reader gets them one at a time, with only `README.md`, `docs/picking-a-skill.md` and `docs/skill-catalogue.md`.

| Request | Expected answer |
|-------|-----------------|
| "I want to rethink how my whole app handles payments, refunds and invoices, and I don't know yet what I want." | `/cross-map` |
| "Plan 12 was approved yesterday. Build it." | `/cross-execute` |
| "Add a week view to the calendar, and I want to see and approve it before anything is built." | `/cross-plan` |
| "How do people usually structure end-to-end tests for a CLI, and which way should I follow?" | `/find-best-practice` |
| "Should I store sessions in cookies, in a database, or in Redis?" | `/research-options` |
| "What changed in the last two Postgres releases?" | `/cross-research` |
| "I can't picture the new settings screen. Show me a couple of versions I can click." | `/cross-prototype` |
| "How should the jobs queue and the scheduler be split between services?" | `/cross-design` |
| "Find everything wrong with my login folder." | `/cross-critique` |
| "This project has no tests. Give it some." | `/cross-verification` |
| "Interview me about this idea until it's clear." | `grilling` (any grill skill counts) |
| "Make the Save button green." | `/cross-mode` |

## Not shown in the demo
- The wording of the page and the diagram: see `02-the-picking-page.spec.md`.
- Typed Skills (`/why`, `/reflect` and the rest) and parts: they stay as the lines under the table, not as boxes.
- How a door opens once typed: `rules/cross-doors.md`.
