# Spec: The "is this a mess?" page

## Behaviors
- **Given** the user asks `/cross-design` about what exists, **when** it has looked, **then** it opens one page in the browser by itself and tells the user the page is temporary.
- **Given** the page, **when** the user names no part, **then** its first section lists where it looked, with the most changed parts first and the most weight on them.
- **Given** the page, **when** the user named a part, **then** it says which part it looked at, and looks at nothing else.
- **Given** the page, **when** it shows the project, **then** it has one big-picture drawing of the main parts and what uses what, with the parts that have improvements marked.
- **Given** it finds improvements, **when** it lists them, **then** there are at most 5, most important first, each with a one-line title, the trouble it causes today, a now and after drawing, and a short story of one concrete change and what it would touch.
- **Given** it finds nothing worth improving, **when** the page opens, **then** it says "Nothing is wrong" and lists no improvements.
- **Given** the page, **when** the user has read it, **then** it asks in the chat which improvement to talk through, and that conversation follows demo 01's "What exists" tab.

## Rules
- The page is written to the system's temp folder, never inside the project, and is not committed.
- At most 5 improvements, never padded to reach a number.
- Every improvement names the real files or folders it is about.
- It changes nothing in the project while making the page.
- Plain words, from the user's own project: no architecture jargon a user hasn't used.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-design is this repo a mess?` in Cross_Skills | Where it looked (most weight on skills/cross-execute, docs/adr, skills/cross-plan), the big picture, up to 5 numbered cards |
| `/cross-design is skills/cross-plan a mess?` | The page says it looked only at skills/cross-plan |
| The same request on a tidy repo | "Nothing is wrong", no cards |

## Not shown in the demo
- The 3 improvements are made-up examples; the folder names and change counts are real (last 30 days on 2026-12-09).
- How it decides what is most important; that is its own judgment, following its principles.
- The real file name and location of the temp page.
