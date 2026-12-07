# Spec: Cross-map: the chat of one grill ticket, as slides

`07-cross-map-chat.html` is a 7-slide sample chat for the grill ticket "What happens to temporary tests?", with the map changing beside it. It is slide 8 of `06-cross-map-journey.html` in full. The rules come from specs 01, 02, 03 and 08, and the deck must never contradict them.

## Behaviors
- **Given** the deck is open, **when** you press the right or left arrow key, **then** the next or previous slide shows, with its number. New messages are full size, earlier ones are small and dimmed, and what changed on the map is yellow.
- **Given** a map with a taken ticket, **when** you give it to cross-map in a new chat (slide 1), **then** cross-map names that ticket and asks whether to free it up.
- **Given** you say no and name no ticket (slide 2), **when** cross-map goes on, **then** it leaves the taken ticket alone, takes the first ready one, and marks it as taken before any other work.
- **Given** the ticket is taken (slide 3), **when** the grill starts, **then** every question you can already answer comes together, each with a recommended answer.
- **Given** you answer round 1 (slide 4), **when** a question depended on those answers, **then** it comes in round 2.
- **Given** you decide, and raise a separate question this ticket does not need (slide 5), **when** it can be stated exactly, **then** cross-map adds it as a ticket without asking first.
- **Given** you have decided (slide 6), **when** the ticket closes, **then** your decision is recorded in it, the map gains one line, the lasting decision gets an ADR, and the ticket that waited for it is ready.
- **Given** the ticket is closed (slide 7), **when** cross-map stops, **then** it names the tickets that are ready and says how to go on in a new chat.

## Rules
- You make every decision in the chat. A `➡️` is only a recommendation.
- You talk to one agent, the one working on the ticket.
- The ADR is saved in the project and not committed.
- The deck is one self-contained HTML file that makes no outside requests, follows the light or dark setting, and fits every slide in 1280 by 800.

## Examples
| Input | Expected output |
|-------|-----------------|
| Slide 3 | Q1 and Q2 together, each with a `➡️` |
| Slide 5 | "Who can delete tests?" appears on the map as a ready grill ticket |
| Slide 6 | "How should old tests be retired?" changes from waiting to ready |

## Not shown in the demo
- Stopping before you decide, or a ticket that cannot be decided yet: see `02-cross-map-drive.html`.
- The chats of the other kinds of ticket: see `03-cross-map-sessions.html`.
- "Which tests are too slow to keep?" is left out of the map beside the chat.
- The wording of the messages is an example, not a script.
