# Spec: What cross-map does in the chat

## Behaviors
- **Given** no unfinished maps, **when** you type `/cross-map <idea>`, **then** it asks for the destination, then for the open decisions across the whole idea, and charts a map.
- **Given** charting is done, **when** the map is written, **then** the map page opens in the browser, the chat names the first ticket, and every research ticket that is not blocked starts in the background.
- **Given** unfinished maps, **when** you type `/cross-map <idea>`, **then** it lists all of them, newest first, with their destinations, and asks whether to continue one or start new.
- **Given** you continue a map with claimed tickets, **when** it opens, **then** it shows each claimed ticket and asks whether to release it.
- **Given** you type `/cross-map plan/plan-<id>.md`, **when** the map is charted, **then** the map's destination is the plan's goal and the plan's status is `discarded`.
- **Given** you give it neither an idea nor a plan, **when** it starts, **then** it asks for a rough idea in one line and does nothing else.
- **Given** a ticket's agent ends with questions, **when** the chat receives them, **then** it shows them word for word and resumes the same agent with your answer.
- **Given** you say a decision was wrong, **when** cross-map is driving, **then** it names the decision it understood, reopens it, and says what needs a re-check; if two could be meant, it asks which.
- **Given** a ticket's agent fails, **when** the chat receives the failure, **then** it releases the ticket, says what went wrong, and asks whether to try again.
- **Given** every ticket is closed and the destination is one or more plans, **when** the final plan step runs, **then** each plan is written with `/cross-plan`, one at a time, and links back to its decisions.
- **Given** every ticket is closed and the destination is a decision, an ADR or a change, **when** the map is done, **then** it sums up the result with links and writes no plan; a change is handed to `/cross-plan`.
- **Given** a reopened decision has been decided again, **when** closed decisions that relied on it are still marked "needs a re-check", **then** the chat asks about each one whether it still holds, clears the mark on yes, and reopens it on no.

## Rules
- The chat never works a ticket itself.
- Fog is only turned into a ticket when its question can be stated exactly and the map has fewer than 7 open tickets.
- Tickets that need you run one at a time. Research runs alongside.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-map rename one README heading` | "You already know the way there, so this needs no map. Use `/cross-plan`, or a grill skill to talk it through." |
| "the guards decision was wrong" | "Reopened: Run-scoped guards at plan done. Needs a re-check: Graduation step at plan done." |


## Not shown in the demo
n/a
