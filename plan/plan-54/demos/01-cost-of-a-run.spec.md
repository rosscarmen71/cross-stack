# Spec: Cost of a run

## Behaviors
- **Given** a `/cross-execute` run in any project reaches its end, **when** the final Plan PR description and the final report are written, **then** both end with a `## Cost of this run` section: the total in dollars, the number of agents, the number of Verification Layer runs and their minutes, the dollars and share of each of the 3 groups (verification, building, running the run), the dollars re-loaded after waits, the 5 costliest kinds of agent, and the path of the full table.
- **Given** the same run, **when** it ends, **then** `plan/plan-<id>/cost.md` in the project holds the full table: one line per agent (name with what it did, group, Task, model, new input tokens, tokens written to cache, tokens read from cache, output tokens, dollars, minutes working, minutes waiting, dollars re-loaded after a wait), a total line, and a second table with one line per Verification Layer run (number, who asked for it, which Checks ran, minutes) and a total line.
- **Given** a run that stopped and was carried on in another chat, **when** the cost is measured, **then** every chat of that plan's run is added into the one `cost.md`, and the section says it was carried on.
- **Given** an agent still running when the cost is written, **when** its line is written, **then** it counts what it used so far and is marked `still running`.
- **Given** an agent on a model with no known price, **when** the cost is written, **then** its tokens are shown, its dollars say `price unknown`, and the total says it leaves that agent out.
- **Given** a run that built nothing (queued or stopped at a clash), **when** it ends, **then** it still gets a `cost.md` and a section, which says it built nothing.
- **Given** the meter cannot read the logs or fails in any way, **when** the run ends, **then** the run still ends as it would without the meter, and the section says `Cost: not measured, because <reason>`. No number is shown.
- **Given** a finished past run whose chat logs are still saved, **when** the user asks for it to be measured, **then** `plan/plan-<id>/cost.md` is written for that plan in the same format, titled as measured afterwards from saved logs, with the date it was measured.

## Rules
- The meter never stops, fails or delays a run. A run's outcome is the same with and without it.
- No agent spends tokens reporting its own cost: every number comes from Claude Code's saved chat logs and the Verification Layer's own records.
- A run's dollar total is within 1% of the total Claude Code itself records for the same chats.
- Nothing that could not be read is left out of a total without the section saying so.
- Every agent is in exactly one group. Verification: judges, Check writers and reviewers, the Verification Handler, PR review. Building: agents that change product code. Running the run: the Execution Agent, moves of Checks, git steps and everything else. A helper started by an agent gets its own line, in its starter's group and Task.
- Waiting is time between an agent's answers. Re-loaded is the cost of writing again to the cache after a wait of more than 5 minutes.
- Counting is once per message: a message logged in several pieces is counted once.
- Works in any project `/cross-execute` runs in, cross-stack and Evonics_Gym alike.

## Examples
| Input | Expected output |
|-------|-----------------|
| Evonics_Gym plan 6's saved logs, measured afterwards | `plan/plan-6/cost.md` with 52 agents and a total within 1% of $111.51 (the critique's count, which matched Claude Code's own total) |
| A judge that waited 41 minutes between two answers | Its line shows that wait under Waiting, and the cost of loading its context again under Re-loaded |
| A run carried on in a second chat | One `cost.md`, both chats' Execution Agents listed, the section notes it |
| Logs folder missing | `Cost: not measured, because the saved chat logs for this run could not be read (<path> not found)`. The run's outcome is unchanged |

## Not shown in the demo
- All dollar figures are made up.
- The real prices come from the same source as Claude Code's own cost total, so the 1% rule can be checked.
- Planning chats (`/cross-plan`, `/cross-map`) are not measured.
