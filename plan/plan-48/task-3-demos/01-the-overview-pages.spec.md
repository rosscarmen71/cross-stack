# Spec: The overview pages

## Behaviors
- **Given** the README as built, **when** a reader reads its Overview, **then** the table's first three rows are the three ways in (`/cross-mode`, `/cross-plan` with `/cross-execute`, `/cross-map`), followed by one row for every other door, and the overview diagram shows Checks written Task by Task and a Plan PR that only you merge.
- **Given** the README as built, **when** a reader reads "Who does what", **then** it has a row for `cross-mode-chef` beside the other agents, with what it may touch.
- **Given** the README as built, **when** a reader reads Repo Layout, **then** every top-level folder (`agents/`, `docs/`, `plan/`, `rules/`, `skills/`, `test/`, `tools/`) and every tool and hook in them is named, and no count of records or skills is written as a number that the folder can contradict.
- **Given** the README as built, **when** a reader reads Status, **then** it has no line about something now built, keeps the `merge.md` review and the research-switched-off line while they hold, and no longer points to `TODO.md`.
- **Given** the README and `docs/README.md` as built, **when** a reader looks for a docs page, **then** every `docs/*.md` page is in both, `principles.md` included.
- **Given** the README as built, **when** a reader reads the decision records, **then** every file in `docs/adr/` is listed once, in number order, with its title as one line.
- **Given** `docs/architecture.md` as built, **when** a reader reads its opening, **then** it is headed "The doors" and names every door, with `/cross-plan`, `/cross-verification` and `/cross-execute` as the three a plan goes through.
- **Given** `docs/workflow.md` as built, **when** a reader reads its opening, **then** one short paragraph says this page follows a planned change, and that `/cross-mode` does most other jobs and `/cross-map` comes first for a foggy idea, each linking to the picking page; and L86's retry sentence says what plan 42's build does.

## Rules
1. `pick-a-skill.svg` draws demo 01's tree: the same three questions in order, then "What do you want?", then 12 boxes.
2. `calls.svg` shows only skills a step of `/cross-plan` or `/cross-execute` names: no `why`, and `domain-modeling` and the `/cross-design` offer included.
3. `plan-status.svg` gains the `queued` status of plan 31; `plan-steps.svg` shows the `/cross-design` offer at step 3 (plan 28); `requirement.svg` shows Checks written Task by Task (plan 35); `task-life-cycle.svg` has no "merge approval".
4. Every SVG in `docs/images/` is drawn by `build.py`, and running it changes no file.
5. The greps of the plan's Done-when 3 find nothing.
6. Lines that plans 46 and 47 wrote about `/cross-mode` (README Status, catalogue row) stay word for word; the overview points to them.
7. The walk-through (the week view, plan 7) stays, apart from words that name a setting or step that no longer exists.
8. The reader test passes: both readers name the expected door for all 12 requests of `01-which-door-to-type.spec.md`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -n "The three skills" docs/architecture.md` | nothing |
| `grep -n "principles.md" docs/README.md` | one line |
| `python3 docs/images/build.py && git status --porcelain docs/images` | nothing |
| reader on Haiku, "Find everything wrong with my login folder." | `/cross-critique` |

## Not shown in the demo
n/a
