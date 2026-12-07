---
status: accepted
---

# Maps live in the issue tracker, while plans are local files

`/cross-map` keeps a `Map` and its `Tickets` in the project's GitHub Issues: the map is an issue, its tickets are sub-issues, what a ticket waits for is GitHub's own "blocked by", and a chat takes a ticket by assigning it. A project without GitHub Issues gets the same map as Markdown files in `maps/`. Plans stay local files in `plan/`. We chose this because a map is worked in many chats, sometimes several at once, and the tracker already shows which tickets are ready, waiting or taken without a page or script of our own. It is also how Wayfinder, which `/cross-map` is adapted from, works. A plan is different: one chat writes it, agents read it from their own copy of the project, and it is committed with the work.

## Considered Options

- **Local files in `plan/`, with a script and a page of their own.** This was the first design. The script made it impossible for two chats to take the same ticket. But it needed a script, a page and an agent that the tracker makes unnecessary, and it moved away from how Wayfinder works.
- **Plans in the tracker too.** `/cross-plan`, `/cross-execute` and the Plan View all read plan files, and would have to change.

## Consequences

- A map in a public repository is public.
- Two chats that start at the same instant can take the same ticket.
- A plan made from a map links back to its decisions with `[map]` lines in its `context` section.
