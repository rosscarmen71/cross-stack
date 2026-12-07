# Spec: Cross-map: what happens when you start it

## Behaviors
- **Given** a rough idea, **when** the short grill shows that what is undecided fits in one chat, or that nothing is undecided, **then** no map is made, and cross-map says so and asks how you want to proceed.
- **Given** a rough idea, **when** the short grill shows too much is undecided for one chat, **then** cross-map makes a map with a ticket for every question it can state exactly, starts the unblocked research in the background, and stops.
- **Given** an existing plan from `plan/`, **when** the short grill shows that what is undecided fits in one chat, or that nothing is undecided, **then** no map is made, the plan is left unchanged, and cross-map says so and asks how you want to proceed.
- **Given** an existing plan from `plan/`, **when** the short grill shows too much is undecided for one chat, **then** cross-map makes a map starting from the plan's goal, sets the plan to `discarded`, starts the unblocked research in the background, and stops.
- **Given** a map, with or without one of its tickets, **when** you give it to cross-map in a new chat, **then** cross-map works one ticket with you, the one you named or the first takeable one, and stops.
- **Given** no input, **when** you type `/cross-map`, **then** cross-map asks for an idea or a map and does nothing else.

## Rules
- The only inputs are a rough idea, one existing plan from `plan/`, or a map with or without one of its tickets.
- The agent always decides whether a map is needed, for an idea and for an existing plan alike, and only after the short grill.
- The short grill first settles the destination, then goes across the whole effort for what is still undecided.
- "Too much undecided" is about open decisions, not the amount of work. A lot of work with nothing left to decide needs no map.
- A plan is set to `discarded` only once its map is made.
- A new map has no decisions yet. There is no limit on its tickets, and questions that cannot be stated exactly stay in the fog.
- After making a map, cross-map works no ticket except research. Each ticket is worked in a new chat.
- Cross-map works in any project that uses the cross skills.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-map verification layer redesign` | A short grill; a map with a destination such as "approved plans for the redesign"; research starts; cross-map stops |
| `/cross-map rename a term across 60 files`, with every step known | No map: nothing is left to decide. Cross-map asks how you want to proceed |
| `/cross-map plan/plan-4.md`, and the grill shows it fits in one chat | No map; plan 4 keeps its status; cross-map asks how you want to proceed |
| `/cross-map plan/plan-4.md`, and the grill shows too much is undecided | A map starting from plan 4's goal; plan 4 becomes `discarded`; research starts; cross-map stops |
| `/cross-map <map link>` the next day | One ticket is worked with you, then cross-map stops |

## Not shown in the demo
- What happens while a ticket is worked, including tickets already marked as taken: see `02-cross-map-drive.html`.
- What the map and its tickets look like: see `08-cross-map-map-file.spec.md`.
