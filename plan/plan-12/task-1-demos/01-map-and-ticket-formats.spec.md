# Spec: Map and ticket formats

What a map and a ticket look like is in `../demos/08-cross-map-map-file.spec.md`. This spec covers what the tracker files must let an agent do.

## Behaviors
- **Given** a GitHub project without the `cross-map:` labels, **when** the first map is made, **then** the missing ones are created.
- **Given** a map, **when** an agent lists its tickets, **then** it gets every ticket in map order with its kind, whether it is taken, and whether anything it waits for is still open.
- **Given** a ticket that is open, not taken, and waits for nothing open, **when** an agent takes it, **then** other chats see it as taken.
- **Given** a taken ticket, **when** it is freed, **then** it is ready again and its notes are still there.
- **Given** a ticket closes, **when** another ticket waited only for it, **then** that ticket is ready.
- **Given** a closed ticket is reopened, **when** it is decided again, **then** both answers are in it, oldest first.
- **Given** a decision, **when** an agent looks for what relied on it, **then** the `Relied on` lines of the other answers name it.
- **Given** a reopened decision is decided again, **when** a decision that relied on it still holds, **then** that ticket records the re-check.

## Rules
- Both tracker files cover the same operations.
- The map's text is read again right before it is changed, and only the chat's own lines change.
- Text sent to GitHub is never expanded by the shell.

## Examples
| Input | Expected output |
|-------|-----------------|
| A ticket with one open blocker | Waiting |
| A ticket assigned to someone | Taken |
| A local ticket with `**State:** open` that waits for a closed ticket | Ready |

## Not shown in the demo
- Two chats that claim the same ticket at the same instant. The user accepts this.
