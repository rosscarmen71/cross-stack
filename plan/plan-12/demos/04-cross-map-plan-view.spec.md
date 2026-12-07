# Spec: Cross-map: the map in the Plan View

## Behaviors
- **Given** a map in `plan/`, **when** it is opened in the Plan View, **then** the page shows, in this order: the map's title, a "now" line, the ticket counts by state, Destination, Notes, Decisions so far, Tickets, Not yet specified, Out of scope, and (only when the map is done) Plans from this map.
- **Given** a map with closed tickets, **when** the page is shown, **then** Decisions so far has one line per closed ticket: the ticket's name as a link, then the gist of its answer.
- **Given** a map with open tickets, **when** the Tickets list view is shown, **then** the open tickets are grouped as takeable (the frontier), claimed, running in the background, and blocked, each group with its count; closed tickets are listed in a separate "Closed" group.
- **Given** an open ticket, **when** every ticket that blocks it is closed and no session has claimed it, **then** the page shows it as takeable; otherwise it shows as blocked.
- **Given** any ticket name or Decisions so far link, **when** you click it, **then** a detail panel opens with the ticket's type, state, question, the tickets that block it and the tickets it blocks (each by name, each clickable); for a closed ticket also its answer and its linked assets; for a claimed or running ticket who holds it.
- **Given** the Tickets section, **when** you switch from List to Graph, **then** every ticket is drawn as a node in a dependency graph, with an arrow from each blocking ticket to the ticket it blocks, and every takeable ticket is drawn with a thick green outline and the label "FRONTIER: TAKEABLE NOW"; switching back shows the list again.
- **Given** a closed prototype ticket, **when** you pick a variant in the chat, **then** the ticket closes with your pick, its variants are linked from it, a line is added to Decisions so far, and the next takeable ticket in map order is claimed.
- **Given** a closed ticket whose answer makes a Not yet specified item sharp enough, **when** the ticket closes, **then** a new ticket for it appears on the map marked "new, graduated from fog", and the item is removed from Not yet specified.
- **Given** a closed decision, **when** you say in the chat that it was wrong, **then** its ticket shows REOPENED and is takeable again, its Decisions so far line shows the old answer struck through with REOPENED, and every open ticket that relied on it shows "needs a re-check".
- **Given** a reopened ticket, **when** it is decided again, **then** its Decisions so far line is replaced in place by the new answer and marked "decided again", and REOPENED is removed.
- **Given** a research ticket running in the background, **when** it finishes and you make the decision, **then** the ticket closes with your decision and its findings file linked, and the tickets it was blocking become takeable.
- **Given** no ticket is takeable but some are still running or claimed, **when** cross-map reports in the chat, **then** the "now" line starts with "Waiting:" and names what it waits for.
- **Given** nothing is running or claimed and one ticket is takeable, **when** cross-map reports in the chat, **then** the "now" line says "Waiting: none" and names the ticket that is takeable.
- **Given** every ticket is closed, **when** the page is shown, **then** the "now" line says "Map done: running the final plan step", all counts except closed are 0, and Plans from this map lists each plan with the names of the decisions it comes from, each a link to that ticket.
- **Given** the map changes while the page is open, **when** the page re-renders, **then** each changed block is highlighted in yellow and fades after about 2 seconds, as in the Plan View.
- **Given** the "Walk the map" stepper at step n of 10, **when** you press Next, **then** the page shows step n+1 and exactly the changes listed for that step below; **when** you press Back it shows step n-1; **when** you press Reset it shows step 1 and closes the detail panel. Next is disabled at step 10 and Back at step 1.
- **Given** the stepper, **when** each step is shown, **then** one caption line says what changed and the chat strip shows what you and cross-map say, with that step's lines highlighted.

## Rules
- A ticket is always shown by its name, never by a number, id or slug alone.
- A ticket that is open, has every blocker closed and is unclaimed is takeable; a ticket that is claimed is never also shown as takeable.
- Every closed ticket has exactly one line in Decisions so far; the line gists the answer and links to the ticket, and the answer itself lives in the ticket.
- Not yet specified never lists an item that is already a ticket, a decision or out of scope.
- Out of scope is never turned into tickets.
- The Tickets graph and list show the same states for the same tickets.
- The page only shows the map; it never changes a ticket, a decision or a file. Tickets change only by the chat, as described in the Behaviors above.
- The "Walk the map" stepper is demo tooling and is not part of the Plan View.
- Every state of the page after step n is the same whether it was reached by pressing Next n times or by Back from a later step.

## Examples
Steps of "Walk the map" (the fake Verification Layer redesign map; tickets by name):

| Input | Expected output |
|-------|-----------------|
| Step 1, Start | "Working: a fresh agent has claimed "Area folders in the Layer View" in this chat." Counts: 1 takeable, 1 claimed, 1 running, 1 blocked, 3 closed. Decisions so far has 3 lines. Not yet specified has 2 items. |
| Step 2, you pick B | "Area folders in the Layer View" is closed; Decisions so far gains "You picked B: Areas as top-level folders, guards in their own Area"; "Wording Checks that guard an agent rule" becomes claimed. |
| Step 3, a fog item graduates | "Wording Checks that guard an agent rule" is closed with a Decisions so far line; the fog item "How the Layer View tells graduated Checks from plan Checks" leaves Not yet specified and the new grill ticket "Graduated vs plan Checks in the Layer View" appears, blocked by "Tagging work-in-progress tests"; the "now" line starts with "Waiting:". |
| Step 4, you say "the decision about run-scoped guards was wrong" | "Run-scoped guards at plan done" shows REOPENED and takeable; its Decisions so far line shows the old answer struck through; "Graduation step at plan done" shows "needs a re-check". |
| Step 5 | "Run-scoped guards at plan done" is claimed by a fresh agent. |
| Step 6 | "Run-scoped guards at plan done" is closed again with a new answer and "decided again" in Decisions so far; the "now" line says "Waiting:" for the research. |
| Step 7 | "Tagging work-in-progress tests" is closed with your decision and findings linked; "Graduated vs plan Checks in the Layer View" is claimed. |
| Step 8 | "Graduated vs plan Checks in the Layer View" is closed; the "now" line says "Waiting: none" and "Graduation step at plan done" is takeable. |
| Step 9 | "Graduation step at plan done" is claimed and its "needs a re-check" flag is gone. |
| Step 10, Map done | The "now" line says "Map done: running the final plan step"; 8 of 8 tickets closed; Plans from this map lists 3 plans, each linking to the decisions it comes from. |
| Click "Retiring acceptance tests elsewhere" | A detail panel: research, closed, the question, "Blocked by: nothing", the answer "Keep them, and move them into feature areas when the work is done.", and a linked findings file. |
| Click List / Graph | The Tickets section switches between the grouped list and the dependency graph; in the graph at Start, "Wording Checks that guard an agent rule" is the only node with the thick green outline. |

## Not shown in the demo
- Where the map and its files live: decided in `08-cross-map-map-file.spec.md`. Links to ticket assets in the demo open nothing.
- How the page is served: a map has its own page, `map-view.html`, copied into the map's folder and served by the existing Plan View server. The ticket groups, badges, List and Graph toggle and detail panel of this demo are its target (Task 12.2).
- The "Walk the map" stepper, the chat strip and the scripted run are demo tooling. A real map changes through real sessions in the chat; nothing in the demo is real.
- All data is fake: the ticket names, questions and answers (for example "61 of 241 Checks" and "the 23 Checks that stay pinned"), the ADR link, the findings, variants and list files, and the three final plans. Links to them only show a note that the file is not in the demo.
- 🟡 The new grill ticket "Graduated vs plan Checks in the Layer View" is blocked by "Tagging work-in-progress tests", and the plan ticket "Graduation step at plan done" gains it as a blocker. The specs decide that fog graduates into tickets, not what the new ticket is blocked by or that earlier tickets gain it as a blocker.
- 🟡 A reopened ticket stays in Decisions so far with its old answer struck through and REOPENED. The specs say the ticket is marked reopened and put back on the frontier; they do not say what happens to its old Decisions so far line.
- 🟡 The "needs a re-check" flag is shown on the open plan ticket that relied on the reopened decision, and it clears when a fresh agent claims that plan ticket. The specs decide the flag but not who it is shown on when the dependents are open, or when it clears.
- 🟡 A decided-again ticket keeps its place in Decisions so far and is marked "decided again", instead of moving to the end of the list.
- 🟡 The "now" line (Working / Waiting / Frontier / Map done), the ticket counts, and the wording "Waiting: none" followed by the name of the takeable ticket are shown at the top of the map. The specs decide what cross-map says in the chat, not that the map shows it.
- 🟡 When all tickets are closed, the final plan ticket closes and the three plans are listed on the map, each as a name plus links to its decisions and a plan file name left unwritten. The specs decide that the plans link back to decisions, not how they are listed on the map or how many there are.
- 🟡 The map's chat lines (for example "Unfinished maps, newest first: ... Continue one of these, or start new?", "A fresh agent is working ...", "Closed ...") are made-up wording.
- 🟡 Ticket names are short titles written for the demo, separate from the ticket's question.
- 🟡 The detail panel also shows "Blocks" and for claimed tickets who holds the claim ("this chat (a fresh agent)", "a background research agent").
- 🟡 The graph's column and row layout (columns by longest chain of blockers) and its colors are made up.
- Empty, loading and error states are not built: a map with no tickets, a missing map file, or a map file that fails to load.
- Light and dark colors follow the system setting, as in the Plan View; nothing else is responsive to screen size beyond the Plan View's own narrow layout.
- Several chats driving one map at once (a ticket claimed by another chat) is not shown.
