# Spec: What a map and a ticket look like as written

Slide 5 of `06-cross-map-journey.html` draws this.

## Behaviors
- **Given** a map has just been made, **when** you open it, **then** it has the sections Destination, Notes, Decisions so far, Not yet specified and Out of scope, in that order, and Decisions so far is empty.
- **Given** a map on GitHub, **when** you look for its open tickets, **then** you find them as issues under the map's issue, not as a list in its text.
- **Given** a ticket has just been made, **when** you open it, **then** its text is only the question. Its type is a label, what it waits for is GitHub's own "blocked by" link, and being taken is being assigned to you.
- **Given** a ticket closes, **when** you open it, **then** the answer is a comment, with links to the files it made and the decisions it relied on. The map gains one line: the ticket's name as a link, then the answer in short.
- **Given** a decision is reopened, **when** you open the map and the ticket, **then** the map's line is struck through and marked "reopened", the ticket is open, and the old answer is still in it.
- **Given** a reopened decision is decided again, **when** you open the map and the ticket, **then** the map has a new line below the struck-through one, and the ticket has a second answer below the first.
- **Given** a ticket is past the destination, **when** it is closed, **then** the map lists it under Out of scope with the reason, and not under Decisions so far.
- **Given** a project with no issue tracker, **when** a map is made, **then** the same map and tickets are written as local Markdown files.

## Rules
- A full answer is only in its ticket. The map holds the short version and a link.
- The labels are `cross-map:map`, `cross-map:grill`, `cross-map:prototype`, `cross-map:research`, `cross-map:plan` and `cross-map:errand`. Cross-map creates the ones that are missing. 🟡 (agreed, but unsure) The name "errand".
- Local files go in `maps/<map-name>/`: `map.md`, and one file per ticket in `tickets/<nn>-<ticket-name>.md`. Lines at the top of a ticket file hold its type, state and what it waits for.
- Maps and tickets are shown by name, with the link inside the name, never by number alone.
- Nothing is deleted.

## Examples
The map at the end of the chat in `07-cross-map-chat.html`. On GitHub it is an issue named "Verification layer redesign" with the label `cross-map:map`:

```markdown
## Destination
Approved plans for what happens to a plan's tests once the plan is done.

## Notes
Every chat reads `GLOSSARY.md` first.

## Decisions so far
- [How do other teams retire old tests?](<link>) Most move them out of the main run; few delete them.
- [What happens to temporary tests?](<link>) They are deleted as soon as you mark the plan as done.

## Not yet specified
- Something about the tests of plans that are already finished.

## Out of scope
- Rewriting slow tests.
```

A ticket on that map: an issue named "What happens to temporary tests?" with the label `cross-map:grill`:

```markdown
## Question
When a plan is done, what happens to the tests it added only to protect its own work?
```

The comment added when it closes:

```markdown
## Answer
A temporary test is one a plan added only to protect its own work. They are deleted as soon as you mark the plan as done.

**Relied on:** nothing
**Files:** an ADR in `docs/adr/`, not committed
```

The same ticket as a local file, `maps/verification-layer-redesign/tickets/02-what-happens-to-temporary-tests.md`, while it is being worked on:

```markdown
# What happens to temporary tests?

**Type:** grill
**State:** taken
**Waits for:** nothing

## Question
When a plan is done, what happens to the tests it added only to protect its own work?
```

The map's line after that decision is reopened and decided again:

```markdown
- ~~[What happens to temporary tests?](<link>) They are deleted as soon as you mark the plan as done.~~ (reopened)
- [What happens to temporary tests?](<link>) They are kept for 30 days, then deleted.
```

## Not shown in the demo
- The exact commands for GitHub: Task 12.1 writes them.
- All content is made up.
