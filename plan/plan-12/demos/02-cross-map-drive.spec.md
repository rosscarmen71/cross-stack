# Spec: Cross-map: what one chat does with a map

## Behaviors
- **Given** a ticket you worked on in this chat, **when** you decide it and other tickets are left, **then** cross-map records the answer, adds one line to the map's decisions, adds any new tickets, and stops. The next ticket gets a new chat.
- **Given** a ticket you worked on in this chat, **when** you decide it and only the plans are left to write, **then** cross-map records the answer, adds one ticket for each plan the map needs, and stops. Each plan gets a new chat.
- **Given** a ticket you worked on in this chat, **when** you decide it, or approve its plan, and nothing is left, **then** the map is done, and cross-map sums it up with links. If it made plans, it reminds you to open a new chat for `/cross-execute`.
- **Given** a ticket you are working on, **when** you stop before deciding, **then** cross-map keeps the notes on the ticket, leaves it open and no longer taken, and never decides for you.
- **Given** a ticket you are working on, **when** it cannot be decided until a new question is answered, **then** cross-map adds that question as a ticket, makes this one wait for it with its notes kept, and stops.
- **Given** a ticket you are working on, **when** it turns out not to be part of this map's destination, **then** cross-map closes it, lists it under out of scope and not under decisions, and stops.
- **Given** a map, **when** no ticket is ready, or the one you named is not, **then** cross-map says what it is waiting for, or that the map is done, and works on nothing.
- **Given** a map, **when** you say a past decision was wrong, **then** cross-map reopens it with its old answer kept, shows every decision that relied on it, and stops. You decide it again in its own chat.

## Rules
- One chat works on one ticket, and you talk directly to the agent working on it. Research is the exception: it runs in the background.
- A ticket is ready when it is open, everything it waits for is closed, and no chat has taken it.
- You may name a ticket. Otherwise cross-map takes the first ready one in map order.
- A ticket is marked as taken before any other work, and other chats skip it. You may work on several tickets at once in separate chats.
- When a map has taken tickets, cross-map lists them and asks which to free up. It never frees one without your answer.
- A new question goes under out of scope if it is past the destination, into the fog if it cannot be stated exactly yet, and otherwise becomes a ticket. Cross-map does not ask first. Fog that has become exact becomes tickets in the same way.
- A research ticket starts in the background as soon as nothing blocks it. If research fails, cross-map says so and asks whether to retry.
- Once a reopened decision is decided again, cross-map asks about each decision that relied on it whether it still holds, and reopens it if not. A map is not done while any of these is unanswered.
- If it is unclear which decision you mean, cross-map asks.
- If you say a past decision was wrong while working on a ticket, cross-map reopens it. The current ticket carries on, unless it relied on that decision. Then it waits, with its notes kept.
- A ticket that stops mattering is closed with the reason. Nothing is deleted.
- Cross-map never writes product code.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-map <map>`, with one ticket still taken from yesterday | Cross-map names that ticket and asks whether to free it up, then takes the first ready ticket |
| You decide where tests live, and "who can delete tests?" comes up | The answer is recorded, the new question becomes a ticket, and cross-map stops |
| You cannot decide where tests live until you know who can delete them | "Who can delete tests?" becomes a ticket, and the current ticket waits for it |
| "The decision about guards was wrong" | That decision is reopened, the decisions that relied on it are listed, and cross-map stops |
| The only open tickets wait for research that is still running | Cross-map names the research it is waiting for |

## Not shown in the demo
- What happens inside each kind of ticket: see `03-cross-map-sessions.html`.
