# Spec: A run's waits, today and after

## Behaviors
- **Given** a `/cross-execute` run, **when** the Execution Agent, a Verification Handler or an Execution Sub-agent waits 5 to 60 minutes for a child agent, a background command or a notification, **then** its next turn reads its context from the cache instead of writing it again (its cache writes are 1-hour writes, and the turn after the wait shows cache-read close to its previous context).
- **Given** a judge (`cross-judge-chef`) or a helper (`cross-runner-chef`), **when** it runs, **then** its cache writes stay 5-minute, as today.
- **Given** the Execution Agent ends its turn to wait for the user (a `needs-human` report, or "waiting for you" on a PR), **when** it ends, **then** it has first written a Wake-up Note to the plan's folder, while its memory is still warm.
- **Given** a Wake-up Note exists and the user's answer comes more than about 55 minutes after the Execution Agent ended, **when** the main agent passes the answer on, **then** it starts a fresh Execution Agent from the note, the answer and the run's records instead of resuming the old one; the fresh agent first checks that the Plan Branch, worktrees and queue statuses match the note, then carries on.
- **Given** the answer comes within about 55 minutes, **when** it is passed on, **then** the same Execution Agent is resumed, as today (its memory is still in the 1-hour cache).
- **Given** a fresh Execution Agent finds no Wake-up Note, or one it cannot read, **when** it starts, **then** it carries on from the run's records the full way, as a `continue` does today, and the run never stops for this.
- **Given** a run ends, **when** its cost section is written, **then** it also shows the extra price of the 1-hour cache and how many wake-ups came from a note and how many had no note.

## Rules
- Nothing the user sees during a run changes: the same questions, answers, reports and PRs.
- A Wake-up Note holds only the agent's own state, never another agent's reasoning, and is never read by a judge.
- No Check, judge step, break, hunt or Baseline rule changes.
- A user answer is used word for word, as today, and is in the queue file's `## Needs human` record before any fresh agent starts.

## Examples
| Input | Expected output |
|-------|-----------------|
| Execution Agent waits 25 min for a builder | Next turn: cache-read ≈ previous context, no large write |
| Verification Handler waits 40 min for the whole suite | Next turn: cache-read ≈ previous context |
| Judge waits 12 min for a layer run | Its writes are 5-minute; re-read as today |
| Execution Agent asks Q2, user answers 3 h later | Wake-up Note written before it ended; fresh Execution Agent with ~25k context carries on with the answer |
| User answers 20 min later | Same Execution Agent resumed, warm |
| Fresh Execution Agent finds no note | Carries on from the records the full way; cost section: "1 wake-up had no note" |

## Not shown in the demo
- All dollar figures are examples at 150k tokens; the per-type savings ($17.93, $8.44, $1.56, −$5.23) are re-priced from plans 6–11's logs.
- The 1-hour setting is ignored by Claude Code while the subscription draws on usage credits; such a run simply behaves as today.
- A wait on a child agent that passes an hour still re-reads at the 1-hour write price (5 such waits, $3.14 in plans 6–11): accepted, the agent cannot know beforehand.
- Execution Sub-agents and Verification Handlers waiting on the user already end and are continued by a fresh agent with their record (today's handover); their notes are left as they are.
- Where the note is saved and its exact fields are decided in the `how`.
