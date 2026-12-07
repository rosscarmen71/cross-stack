# Spec: The frontier moving through a map, as a video

`05-cross-map-walk.webm` is a 52-second recording of the 10-step walk in `04-cross-map-plan-view.html`, on the verification-layer map. Each step shows its caption at the bottom left and the chat at the bottom right.

## Behaviors
- **Given** a map with three closed tickets, one claimed, one takeable and one research ticket running, **when** you open it, **then** the map shows each ticket under its state and the status line names what is being worked (step 1).
- **Given** a claimed prototype ticket, **when** you pick variant B, **then** the ticket closes, a line with your pick appears in Decisions so far, and the next takeable ticket is claimed (step 2).
- **Given** a fog item that a closed ticket has made sharp enough, **when** that ticket closes, **then** the fog item leaves Not yet specified and appears as a new ticket, with its blocking wired (step 3).
- **Given** a closed decision, **when** you say in the chat that it was wrong, **then** its ticket is marked reopened and back on the frontier, its old answer is struck through in Decisions so far, and every ticket that relied on it is flagged "needs a re-check" (step 4).
- **Given** a reopened ticket, **when** a fresh agent claims it and you decide it again, **then** its line in Decisions so far shows the new answer (steps 5 and 6).
- **Given** a research ticket running in the background, **when** it finishes, **then** you make the decision on its findings, the ticket closes, and any ticket it blocked becomes takeable (step 7).
- **Given** nothing is running or claimed and only the plan ticket is left, **when** its blockers are closed, **then** cross-map says "Waiting: none" and the plan ticket is takeable (step 8).
- **Given** a plan ticket flagged "needs a re-check", **when** a fresh agent claims it and re-reads the decisions it relied on, **then** the flag clears (step 9).
- **Given** every ticket is closed, **when** the final plan step runs, **then** the map is marked done and lists its plans, each linking back to the decisions it came from (step 10).

## Rules
- The map always shows the current state: every close, claim, reopening and new ticket appears on the map as soon as it happens.
- The order of the walk is the order of the frontier: the next ticket worked is always the first takeable one in map order.

## Examples
| Input | Expected output |
|-------|-----------------|
| You say "the decision about run-scoped guards was wrong" while the map has 5 closed tickets | "Run-scoped guards at plan done" is REOPENED and takeable; "Graduation step at plan done" needs a re-check |
| The last ticket closes | Status line "Map done: running the final plan step", 8 closed, three plans listed |

## Not shown in the demo
- Real timing: each step takes seconds in the video. In a real map, a grill or prototype session can take an hour, and research minutes to hours.
- Charting the map and the first session: the walk starts on a map that is already half done. The slides demo covers the start.
- Error cases: a research agent that fails, or a session you stop partway.
- Everything faked in the prototype, listed in `04-cross-map-plan-view.spec.md`: the chat wording, file paths, linked files, sample numbers and the plans.
- The video shows dark mode because the recording machine uses it. The prototype follows the viewer's light or dark setting.
