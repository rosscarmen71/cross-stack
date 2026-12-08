# Spec: The other two kinds of session

## Behaviors
- **Given** "Which way should it work?", **when** the user says go, **then** each version opens in its own browser tab, with the same situations to try in each.
- **Given** "Does this one idea work?", **when** the user says go, **then** one page opens with several situations to try.
- **Given** one idea, **when** it makes the proposal, **then** it proposes one version and says why there is only one.
- **Given** a change that would take a version over 600 lines or 5 files, **when** the user asks for it, **then** it builds nothing yet, says how big it would get, and offers to cut it down (and what is lost), let it grow to a named size, or drop the change.
- **Given** a version that is already too big before any change, **when** it asks, **then** the third choice is to drop that version.
- **Given** a yes to a bigger size, **when** the version would go over that size too, **then** it asks again.
- **Given** one idea, **when** the user says it works, **then** it asks once why, and the prototype and the note are saved.
- **Given** one idea, **when** the user says it doesn't work, **then** it asks what was wrong, saves only the note, deletes the prototype, and asks whether to try another way or stop.
- **Given** a plan is being written, **when** a pick is saved, **then** it shows the exact lines it would add to the plan: the decision and why, what to reuse, and where the prototype is.
- **Given** those lines, **when** the user says yes, changes them or says no, **then** exactly the agreed lines are added, or none, and the plan's interview carries on.
- **Given** the user says no to the offer of a prototype, **when** the interview goes on, **then** the question is asked in the normal way and nothing is started.

## Rules
- The page says what is fake, in every kind of session.
- The thing being decided really runs: here, when a to-do is saved, and the dragging.
- The whole flow in `plan/plan-19/demos/01-prototype-session.html` holds for these sessions too: propose first, never pick for the user, check an unclear pick, keep only the pick and the note.

## Examples
| Input | Expected output |
|-------|-----------------|
| Version A, the internet off, a to-do added | "Waiting for the internet to save", and it saves when the internet is back |
| Version B, a to-do added, the page closed and reopened without saving | The to-do is gone |
| "Let me drag between folders, and make and share folders" | "That makes it too big for a prototype", about 900 lines, and three choices |
| "Leave out the line about reusing code" | The other two lines are in the plan |

## Not shown in the demo
- The chat is scripted. A real session takes any reply in the user's own words.
- "Let it grow" adds making folders, but not sharing them.
- A session started from a map ticket. The decision goes into the ticket in the same way.
- A question with nothing to click, which shows a small results table.
- Looking at the project and searching the web for ways to do it, before the proposal.
