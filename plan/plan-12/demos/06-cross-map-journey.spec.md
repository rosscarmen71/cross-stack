# Spec: Cross-map: the whole journey, as a slide deck

`06-cross-map-journey.html` is an 11-slide deck on the Verification Layer redesign map. It shows one run from `/cross-map verification layer redesign` to approved plans. It adds no new behavior: every behavior below is already decided in specs 01, 02, 03, 04, 05 and 08, and the deck must never contradict them.

## Behaviors
- **Given** the deck is open, **when** you press the right or left arrow key, **then** the next or previous slide shows, only one slide is visible at a time, and the slide number ("n / 11") is visible on every slide; the right key does nothing on slide 11 and the left key does nothing on slide 1.
- **Given** slide 1, **when** it is shown, **then** it draws one flow: rough idea in, a charted map, one fresh agent per ticket, approved `/cross-plan` plans out, with the five session types named.
- **Given** slide 2, **when** it is shown, **then** you type `/cross-map verification layer redesign`, there are no unfinished maps, the way is not clear, and so cross-map charts a new map. The two other outcomes (unfinished maps exist, the way is already clear) are shown as side notes only.
- **Given** slide 3, **when** it is shown, **then** the charting grill is shown as three short question cards (destination, frontier, out of scope), each in the repo's format (`❓ Q`, then `➡️` a recommended answer), and says that charting resolves no ticket.
- **Given** slide 4, **when** it is shown, **then** the charted map has the destination, 7 tickets with the blocking drawn as arrows, the two research tickets running in the background, Decisions so far empty, the fog, and 0 closed tickets.
- **Given** slides 5 to 9, **when** each is shown, **then** it shows one session type, what went in (the ticket and its question), what the session does, and what it left behind (ticket closed with the answer, the assets linked, a one-line gist on the map).
- **Given** slide 5 (research), **when** it is shown, **then** research runs in the background and you make the decision while grilled on the findings; if you do not decide, the ticket stays open with the findings kept.
- **Given** slide 6 (grill), **when** it is shown, **then** you answer every question, the agent never answers for you, and the lasting decision leaves an ADR.
- **Given** slide 7 (prototype), **when** it is shown, **then** 3 variants stand side by side, you pick B, the variants are kept and linked, and they are never merged into product code.
- **Given** slide 8 (errand), **when** it is shown, **then** the agent does the real-world work itself without touching product code and records the facts; if it cannot, it gives a checklist and the ticket closes when you say it is done.
- **Given** slide 9 (plan), **when** it is shown, **then** both kinds are named: a plan ticket in the middle of the map runs `/cross-plan` on a part that is already clear, and the final step turns the finished map into plans that link back to their decisions.
- **Given** slide 10, **when** it is shown, **then** you say a decision was wrong, the ticket is marked reopened and put back on the frontier, its old line in Decisions so far is struck through, and the plan ticket that relied on it needs a re-check.
- **Given** slide 11, **when** it is shown, **then** every ticket is closed ("8 of 8"), "Map done" shows, 3 plans are listed each linking back to the decisions it came from, and the list of things that never happen is shown.

## Rules
- The deck is one self-contained HTML file: inline CSS and JavaScript, no external requests.
- It follows the viewer's light or dark setting, with the colors of `04-cross-map-plan-view.html`.
- Every slide fits 1280 by 800 without scrolling.
- Tickets are always named, never numbered. The ticket names, questions and answers are those of `04-cross-map-plan-view.html`.
- Charting leaves at most 7 tickets and no closed ticket.
- The list of things that never happen is exactly: no product code in any session; the agent never picks for you and never answers its own questions; no two sessions edit one ticket; prototype variants are never merged into product code; you never name a ticket.
- The deck is throwaway demo tooling: nothing in it reads or writes the project.

## Examples
| Input | Expected output |
|-------|-----------------|
| Press the right key 10 times from slide 1 | Slide 11 shows, "11 / 11" is visible, and a further right key press changes nothing |
| Look at slide 4 | 7 tickets, "FRONTIER: TAKEABLE NOW" on "Run-scoped guards at plan done" and "Checks that pin exact wording", the two research tickets dashed and running, "(empty: nothing is decided yet)" under Decisions so far |
| Look at slide 7 | Variants A, B and C side by side, B outlined as your pick, closed with "You picked B, because it groups guards separately" |
| Look at slide 10 | Reopened line struck through in Decisions so far, "REOPENED" on "Run-scoped guards at plan done", "needs a re-check" on "Graduation step at plan done" |
| Look at slide 11 | Three plans, each with the names of the decisions it comes from; five "never" items |

## Not shown in the demo
- Real timing: a grill or prototype session can take an hour, research minutes to hours; the deck shows no time.
- The Plan View itself, the List and Graph toggle and the detail panel: see `04-cross-map-plan-view.html`. The deck draws only a simplified graph.
- The chat of a whole session: see `07-cross-map-chat.html`.
- Error cases: a research agent that fails, a session you stop partway, several chats driving one map.
- All data is fake, as in demo 04: ticket names, "61 of 241 Checks", the ADR, the findings, the variants and the three plans.
- 🟡 Slide 3's three question cards (destination, frontier, out of scope) and their recommended answers are made-up wording. The specs decide that charting grills for the destination and the frontier, not the exact questions.
- 🟡 Slide 4 shows the chart-time state: "Run-scoped guards at plan done" and "Checks that pin exact wording" takeable, "Area folders in the Layer View" and "Wording Checks that guard an agent rule" and "Graduation step at plan done" blocked, "Retiring acceptance tests elsewhere" and "Tagging work-in-progress tests" running. Demo 04 only shows the half-done state, so which tickets are blocked at the start is invented. It follows the blocking in demo 04 and `08-cross-map-map-file.spec.md`.
- 🟡 The graph on slide 4 (columns, positions, the "FRONTIER: TAKEABLE NOW" label) and its text "7, the most a charting session opens" are made up.
- 🟡 The three variants on slide 7 (A: Areas inside each plan folder; B: Areas as top-level folders, guards in their own Area; C: one flat list with Area labels) and their folder sketches are invented. Only B's wording comes from demo 04.
- 🟡 The pick reason on slide 7, "because it groups guards separately", comes from the example in spec 03; the rest of the wording is invented.
- 🟡 Slide 6's question "What happens to a guard?" and its recommended answer "Delete them. They only guard the work in progress." are invented. The decision "they are deleted, not skipped" comes from demo 04.
- 🟡 Slide 8's reason ("a decision later needs this number") and the example of an agent that cannot do an errand ("it needs a dashboard login") are invented; spec 03 uses "access to the CI dashboard".
- 🟡 Slide 9 uses "Graduation step at plan done" as the example of a mid-map plan ticket closing when its plan is approved, and says "3 plans in all" at the final step. In demo 04 this plan ticket is the last open ticket and the final step then lists 3 plans.
- 🟡 Slide 10's "What happens next" repeats the walk of demo 04 (reopened, claimed, decided again, re-check flag cleared when a fresh agent claims the plan ticket); the specs do not decide who the flag shows on or when it clears.
- 🟡 Slide 11's line "Next: you review each plan, and approve it." is invented; the specs decide only that the plans link back to decisions. "8 of 8 tickets closed" counts the ticket "Graduated vs plan Checks in the Layer View" that graduates from fog during the run, as in demo 04, although slide 4 shows only the 7 charted tickets.
- 🟡 The terminal-style chat wording on slides 2 and 10 is made up.
- 🟡 The phrase "the most a charting session opens" and the three "You / Agents / Code" boxes on slide 1 are wording invented for the deck.
