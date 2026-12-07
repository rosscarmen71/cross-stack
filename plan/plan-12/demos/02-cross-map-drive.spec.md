# Spec: Cross-map: driving a map

## Behaviors
- **Given** a map cross-map is driving, **when** you say in the chat that a closed decision was wrong, **then** the map marks that ticket reopened, flags every decision that depended on it as 'needs a re-check', and puts it back on the frontier.
- **Given** a closed decision flagged 'needs a re-check', **when** the reopened decision it relied on is decided again and you say this one still holds, **then** its flag is cleared and it stays closed.
- **Given** a closed decision flagged 'needs a re-check', **when** the reopened decision it relied on is decided again and you say this one no longer holds, **then** it is reopened too and goes back on the frontier.
- **Given** a map cross-map is driving, **when** at least one ticket is open, unblocked and unclaimed, **then** a fresh agent claims the first one in map order, works its session, and asks you anything it needs through this chat.
- **Given** a map cross-map is driving, **when** no ticket is takeable but some are still open, **then** cross-map says what it is waiting for: research still running, or tickets another chat has claimed.
- **Given** a map cross-map is driving, **when** every ticket is closed, **then** the map is done and cross-map runs the final plan step.

## Rules
- Cross-map drives the map from the chat you started it in, one ticket at a time, and never asks you to name a ticket.
- Each ticket is worked by a fresh agent, which asks you anything it needs through that same chat.
- A takeable ticket is open, every ticket blocking it is closed, and no session has claimed it. The agent claims it before any other work, so two chats never edit the same ticket.
- "Map order" is the order the tickets are listed on the map.
- Research tickets run in the background while other tickets are worked.
- You can reopen any closed decision by saying so in the chat; no command or ticket name is needed.
- After every closed ticket, the map's "decisions so far" gains a one-line summary, and fog that is now sharp enough becomes new tickets.
- No session of any kind writes product code.
- Research tickets run in parallel; tickets that need you run one at a time.
- A map never has more than 7 open tickets. Fog that is sharp enough waits until a ticket closes. A reopened decision is the one exception: it comes back even when 7 are open.
- Once a reopened decision is decided again, cross-map goes through each closed decision flagged "needs a re-check" and asks whether it still holds. A map is not done while any flag is left.

## Examples
| Input | Expected output |
|-------|-----------------|
| While a prototype ticket runs, you say "the decision about area folders was wrong" | The area-folders ticket is marked reopened, the tickets that relied on it are flagged "needs a re-check", and it is back on the frontier |
| The only open tickets are blocked by a research ticket still running | Cross-map says it is waiting for that research |
| Every ticket of the verification-layer map is closed | Cross-map runs the final plan step |

## Not shown in the demo
- How the map file changes as the frontier moves: see the video demo.
