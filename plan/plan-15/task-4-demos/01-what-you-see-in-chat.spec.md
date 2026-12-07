# Spec: What you see in chat

## Behaviors
- **Given** a user starts `/cross-execute`, **when** the Run Settings are shown, **then** the user is asked for `Agents alive at once` and told its default, and `Parallel entries` is not mentioned.
- **Given** the plan is confirmed, **when** the estimate is shown, **then** it reads "This run will start about N agents.", with one row for the run and one per Task that add up to N, and asks whether to start.
- **Given** the estimate is on screen, **when** the user has not answered, **then** no agent has started, no status has changed and no status file has been deleted.
- **Given** the estimate is on screen, **when** the user changes what runs, **then** a new estimate is shown and the question is asked again.
- **Given** the estimate is on screen, **when** the user says no, **then** nothing is started, changed or deleted.
- **Given** the user says yes, **when** the run starts, **then** the main agent sets the statuses, deletes the plan's old `agents-live/` folder, writes `agents-live/run.json`, opens the live run page and starts the Execution Agent, in that order.
- **Given** the page cannot be started, **when** the run starts, **then** the user is told in one line and the run goes on.
- **Given** two entries are ready, **when** the Execution Agent starts them, **then** it takes one slot per sub-chef and divides the rest equally, rounding down.
- **Given** the number of started agents is more than 2 times the estimate for the first time, **when** the Execution Agent counts, **then** it sends the warning to `main` without ending, and the main agent shows it to the user and stops nothing.
- **Given** the warning was sent, **when** more agents start, **then** no second warning is sent.
- **Given** an Execution Agent with no Agent tool, **when** it needs agents, **then** it ends with one start request per agent, and the main agent starts each with exactly the Brief it was given.
- **Given** the first Return that says nesting is off, **when** the main agent reads it, **then** the user sees "Nesting is off on this install; agents work flat." once. Later Returns that say so show nothing.
- **Given** an agent the main agent started in flat mode returns, **when** the Execution Agent is resumed, **then** it gets that Return word for word.
- **Given** a sub-chef in flat mode asks for a Judge, **when** the Execution Agent handles it, **then** a new Judge is started, and the sub-chef is resumed with the verdict word for word.
- **Given** a sub-chef Returns `blocked` on a fact from outside the repo, **when** the Execution Agent reads it, **then** it keeps the entry `running`, starts the Research Agent itself, and then starts a fresh sub-chef with the findings word for word. The user is not asked.
- **Given** an agent left something undone that nobody handled, **when** the run ends, **then** the final report lists it with its reason and who reported it.

## Rules
- The estimate is worked out once the Tasks are known, and does not change after the run starts, in flat mode either.
- `run.json` holds the estimate, the alive limit and the warning limit, for the live page only.
- Agents started are counted from the files in `plan/plan-<id>/agents-live/`, without `run.json`. Each agent has its own file, and a resumed agent keeps its file.
- Every agent counts toward `Agents alive at once`, the Execution Agent included.
- Every sub-chef's share holds at least 1 slot for its Judge. An entry with no room for that stays `pending`.
- Judges, Verification Handlers and their Helpers have neutral names that never say what a Check tests. In flat mode the main session starts the Judge, so its name has no starter in front: `T1-judge-1`.
- In flat mode the main agent starts nothing the Execution Agent did not ask for, and the Execution Agent never runs a Check.

## Examples
| Input | Expected output |
|-------|-----------------|
| 21.1: 3 areas, 40 `final verification` items. 21.2: 1 file | 15 = (1 + 2 + 1) + (1 + 1 + 3 + 4) + (1 + 1) |
| A Task with files in 7 separate folders | 5 Helpers in its row |
| "only run 21.2" | 6 = 4 + 2, and the question again |
| 10 alive at once, 2 ready entries | 10 − 1 − 2 = 7 free: 3 slots each, 1 kept |
| 10 alive at once, 5 ready entries | 4 start with 1 slot each; the fifth waits |
| Estimate 15, 10 alive at once | `run.json`: `{"estimate": 15, "alive_limit": 10, "warn_past": 30}` |
| Estimate 15, 30 started | No warning |
| Estimate 15, 31 started | "⚠ This run has started 31 agents, more than 2× the estimate of 15. It keeps going." |
| Nesting off | The notice once; all agents started by the main session |

## Not shown in the demo
- The sample plan, the PR number, the commit, and the research findings are made up.
- The questions about uncommitted changes, plans that must run first (plan 6), the `.V` PR and Task PRs (plan 7). They stay as they are.
- The flat scene leaves out the messages for the Verification Layer, Task 21.2, the final verification and shipping. They work the same way.
- The live run page itself (15.5 and global demo 03).
- The Execution Agent counts only when it starts an agent or one reports, so the number in a real warning can be higher than the first one past the limit.
- Global demo 03 shows a smaller estimate before a flat run. In a real run, nesting is found to be off only after the estimate, so this demo keeps the one estimate.
- Research works only once plan 7 has wired `/cross-research` in and the user says it is ready.
