# Spec: Cross-map: one example from start to finish, as slides

`06-cross-map-journey.html` is a 12-slide deck that follows one example from `/cross-map verification layer redesign` to approved plans. The rules come from specs 01, 02, 03 and 08, and the deck must never contradict them.

## Behaviors
- **Given** the deck is open, **when** you press the right or left arrow key, **then** the next or previous slide shows, with its number. The right key does nothing on the last slide, and the left key does nothing on the first.
- **Given** a rough idea, **when** you start cross-map (slides 2 and 3), **then** it grills you first for the destination and then for what is undecided, and only then decides whether a map is needed.
- **Given** too much is undecided for one chat, **when** the map is made (slides 4 and 5), **then** it has six tickets, no decisions, one vague question in the fog and one thing out of scope. The research starts in the background and cross-map stops.
- **Given** the research ticket, **when** the facts are found (slide 6), **then** it closes without you and decides nothing.
- **Given** the errand ticket, which you named, **when** the agent cannot do it (slide 7), **then** you get a checklist, and the ticket closes when you say it is done.
- **Given** the errand is still open in its own chat, **when** you open another chat without naming a ticket (slide 8), **then** cross-map asks whether to free up the errand, takes the first ready ticket, and grills you until you decide. The new question that comes up becomes a ticket.
- **Given** the prototype ticket, **when** you pick a way, ask for a change and say the result is right (slide 9), **then** it closes with your pick and why. The vague question is now exact, so it becomes a ticket.
- **Given** a closed decision, **when** you say it was wrong (slide 10), **then** it is reopened with its old answer kept, and the decision that relied on it is shown. In the next chat you decide it again, and cross-map asks whether the other one still holds.
- **Given** everything is decided, **when** the last decision is recorded (slide 11), **then** cross-map adds one ticket for each plan, and each plan is written with you in its own chat.
- **Given** both plans are approved, **when** the map is done (slide 12), **then** cross-map sums it up with links and reminds you to open a new chat for `/cross-execute`.

## Rules
- The deck is one self-contained HTML file that makes no outside requests, follows the light or dark setting, and fits every slide in 1280 by 800.
- Tickets are named, never shown by number alone.
- The ticket names and answers match `07-cross-map-chat.html` and `08-cross-map-map-file.spec.md`.
- Ticket states are ready, taken, waiting, running (research only) and closed.

## Examples
| Input | Expected output |
|-------|-----------------|
| Slide 4 | Six tickets: one running, two ready, three waiting |
| Slide 10 | The old answer struck through on the map, with the new answer below it |
| Slide 12 | Ten closed tickets: six from the first chat, two that came up on the way, and two plans |

## Not shown in the demo
- The chats for "Where do retired tests go?", "Which tests are too slow to keep?", "Who can delete tests?" and "What happens to tests of finished plans?". They are grill tickets and work like slide 8.
- GitHub's real look. Slide 5 is a simplified drawing.
- All questions, answers, findings and plans are made up. They decide nothing about the real Verification Layer.
