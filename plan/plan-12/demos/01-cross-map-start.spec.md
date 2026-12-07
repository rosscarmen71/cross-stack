# Spec: Cross-map: starting a run

## Behaviors
- **Given** a rough idea of a few words or more, **when** unfinished maps exist and you choose one from the list of every unfinished map, newest first, **then** cross-map picks that map up where it stopped and drives it.
- **Given** a rough idea while unfinished maps exist, **when** you choose to start new and the way to the destination is already clear, **then** no map is made and cross-map points you to `/cross-plan` or a grill session.
- **Given** a rough idea while unfinished maps exist, **when** you choose to start new and the way to the destination is not clear, **then** a charting session makes a new map and cross-map drives it.
- **Given** a rough idea and no unfinished map, **when** the way to its destination is already clear, **then** no map is made and cross-map points you to `/cross-plan` or a grill session.
- **Given** a rough idea and no unfinished map, **when** the way to its destination is not clear, **then** a charting session grills you for the destination and the frontier, writes a map in `plan/` shown in the Plan View with up to 7 tickets and their blocking wired, lists the fog, starts every unblocked research ticket in the background, resolves no ticket, and cross-map drives the map.
- **Given** an existing plan from `plan/` that is too big to be one plan, **when** you give it to cross-map, **then** a charting session makes a map whose destination is that plan's goal, the plan's status is set to `discarded`, and cross-map drives the map.

## Rules
- The only inputs are a rough idea (a few words or more of plain text) or one existing plan from `plan/` that is too big to be one plan. Cross-map never takes a ticket as input.
- Before charting from an idea, cross-map looks for an unfinished map that matches it and asks whether to continue that map.
- A map lives as files in `plan/` and is shown in the Plan View.
- A charting session leaves the map's "decisions so far" empty, resolves no ticket, and opens at most 7 tickets; everything else in scope stays in "not yet specified".
- A map made from a too-big plan has that plan's goal as its destination, and the plan's status becomes `discarded`.
- Cross-map works in any project that uses the cross skills.
- A too-big plan is set to `discarded` as soon as its map is charted.
- When the input is an idea and unfinished maps exist, cross-map lists every unfinished map, newest first, each with its destination, and asks "continue one of these, or start new?". It never picks a best match itself.
- When you continue a map that has claimed tickets, cross-map shows each one and asks whether to release it, because it cannot tell a closed chat from a busy one. It never releases a claim without your answer.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-map verification layer redesign`, no map exists yet | A charting session; a map in `plan/` with a destination such as "approved plans for the redesign", up to 7 tickets (for example a research ticket on how other teams retire acceptance tests), the rest as fog; research starts in the background; then cross-map drives the map |
| `/cross-map verification layer` the next day, the map above is half done | Cross-map lists every unfinished map, newest first, with the verification-layer map among them, and asks "continue one of these, or start new?"; on choosing it, it picks up at the next takeable ticket |
| `/cross-map rename one README heading` | No map; cross-map says the way is already clear and points to `/cross-plan` or a grill |
| `/cross-map` with `plan/plan-4.md`, a plan too big to be one plan | A map whose destination is plan 4's goal; plan 4's status becomes `discarded`; cross-map drives the map |

## Not shown in the demo
- What the map looks like in the Plan View: see the interactive prototype demo.
