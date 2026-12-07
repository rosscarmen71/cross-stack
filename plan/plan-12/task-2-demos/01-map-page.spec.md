# Spec: The map page on real files

## Behaviors
- **Given** a map folder with the page copied in as `index.html`, **when** you open `/plan/map-<id>/index.html` on the Plan View server, **then** the page shows the title, status line, counts, destination, notes, decisions so far, tickets by state, fog and out of scope.
- **Given** the page is open, **when** a ticket file or `map.md` changes, **then** the page shows the change within 3 seconds, without a reload, and highlights it.
- **Given** the page is open, **when** you click a ticket's name, **then** a panel shows its type, status, question, blocking tickets, answer, earlier answers and links, and Esc closes it.
- **Given** the page is open, **when** you switch to Graph, **then** every ticket is a box with arrows to the tickets it blocks, and takeable tickets stand out.
- **Given** a map with no closed tickets, **when** you open it, **then** Decisions so far says nothing is decided yet.
- **Given** the page is open, **when** the server stops or a file cannot be read, **then** the last good map stays on screen with a message saying what is wrong.
- **Given** every ticket is closed, **when** you open the map, **then** the status line says the map is done and its plans are listed with links to their decisions.

## Rules
- The page never writes a file.
- Tickets are shown by name, never by number alone.
- Text from the files is shown as text: HTML inside a ticket is never run.

## Examples
| Input | Expected output |
|-------|-----------------|
| A ticket goes from takeable to claimed | It moves to the Claimed group and the counts change within 3 seconds |
| A ticket named `<b>x</b>` | The name is shown with its brackets |


## Not shown in the demo
n/a
