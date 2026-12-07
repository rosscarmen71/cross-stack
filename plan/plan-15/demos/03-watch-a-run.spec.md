# Spec: Watch a /cross-execute run (plan 15, agent hierarchy)

## Behaviors
- **Given** a plan whose queue holds Task 15.1 (8 files, 3 areas), its 40 Checks, and Task 15.2 (1 line), **when** the user starts `/cross-execute` and before any agent starts, **then** an estimate screen shows exactly "This run will start about N agents." with one row per piece of work (run, each Task, each Checks entry) and the agent count for each row, a total equal to N, and a Start button. In the demo N is 12 (1 + 4 + 6 + 1, where the judge row is the sub-chef, the judge and 4 judge helpers).
- **Given** the estimate screen, **when** the user presses Start, **then** no agent starts before that press, and the screen changes to a live tree of running agents.
- **Given** a run is live, **when** any agent starts or ends, **then** the tree shows every agent as a node nested under the agent that started it, up to 4 levels below the main session (depth 0): cross-execute-chef (1), sub-chefs (2), helpers, judge, verification-chef, runner (3), their helpers (4).
- **Given** a node, **then** it shows its name, depth, status (running, done or failed), a one-line "what it is doing now", the files it may touch, and the rules it has, each with where it came from (for example "read-only (from judge)", "never sees the Verification Layer (from sub-chef)").
- **Given** a node, **when** the user clicks it (or presses Enter on it), **then** a detail panel shows its depth, status, current line, chain of parents, whether it can still start agents, children alive out of 5 (for example "3 / 5 alive (3 started)"), for sub-chefs the split rule, all files, all rules with sources, and the agents it started.
- **Given** a node at depth 4, **then** it is marked "depth 4: cannot start anyone" and the detail panel says the same. No node at depth 5 ever exists.
- **Given** a live run, **then** a counter shows agents alive now out of the ceiling of 10, and a second counter shows total started against the estimate.
- **Given** the split rule "split only when the work divides into 3+ independent pieces with separate files; never split step-by-step work or same-file edits", a sub-chef holding Task 15.1 (8 files, 3 areas), **when** it works, **then** it starts 3 helpers with separate file lists (3 + 3 + 2 files, no file on two lists), waits for them, merges, and ends done.
- **Given** a sub-chef that needs its Task's 40 Checks judged, **when** it asks for a judge, **then** the sub-chef never sees the Verification Layer or the Checks, and only the judge's verdict returns to it. The judge is a named exception to rule inheritance and shows the rule "own rules (judge exception): runs Checks; only the verdict returns to sub-chef". A verification-chef started by a sub-chef is the same exception.
- **Given** a judge holding 40 Checks, **when** it works, **then** it starts 4 read-only helpers inheriting "read-only (from judge)" with 10 Checks each; all 40 Checks pass and the judge ends with "verdict: 40 of 40 pass".
- **Given** a sub-chef holding a 1-line Task, **when** it works, **then** it starts no helpers, its node shows the note "did it alone: too small to split" with the split rule (needs 3+ independent pieces with separate files), and it ends done.
- **Given** a run, **when** total agents started becomes greater than 2 times the estimate, **then** a warning banner appears reading exactly "⚠ This run has started X agents, more than 2× the estimate of N. It keeps going.", the counter turns amber, and the run keeps going to the end. The warning can be dismissed and does not stop anything.
- **Given** "nesting unavailable on this install" is on, **when** the run starts, **then** no agent starts any other agent: the main session starts the execute-chef, and, when the execute-chef asks, each sub-chef and a fresh judge. All of them are at depth 1 under the main session, and no node exists at depth 2 or deeper. The execute-chef never runs Checks; the fresh judge runs all 40 Checks itself, one by one, with no helpers. The notice "Nesting is off on this install; agents work flat." appears once per run. The estimate screen is the same as with nesting (12 in the demo), because nobody knows yet that nesting is off, and the estimate does not change when it is found out.
- **Given** a start would pass 10 agents alive in the run, or 5 children alive for the would-be parent, or the depth floor, **when** the start is requested, **then** it is not delayed and no agent starts: the would-be parent does that piece itself, the log says "no free slot (reason): <parent> does this piece itself", and the parent's node shows "did N piece(s) itself: no free slot".
- **Given** a live run, **when** the user presses Pause, **then** no further event happens until Resume or Step; Step runs exactly one event that changes the screen.
- **Given** a finished or live run, **when** the user presses Reset, **then** the estimate screen returns, with all counters, banners and the notice back to their starting state. The two toggles keep their setting.

## Rules
- The estimate is computed before Start and does not change during the run. The warning limit is 2× that number (soft: warn only).
- "Alive" counts agents with status running, except the main session. Done and failed agents are not alive.
- The ceiling is 10 agents alive at once. A start that would pass it never waits and never starts: the would-be parent does that piece itself and the log says so.
- Maximum depth is 4. A depth-4 agent cannot start any agent.
- At most 5 children alive at once per agent. A start that would pass it never waits and never starts: the would-be parent does that piece itself and the log says so.
- A sub-chef never sees the Verification Layer. The judge (and a verification-chef) a sub-chef starts is the only exception to rule inheritance: it runs under its own rules, and only its verdict goes back to the sub-chef.
- Split only when the work divides into 3+ independent pieces with separate files; never split step-by-step work or same-file edits.
- A role (a sub-chef, judge or Verification Handler) with no free slot waits for the next one, because its starter may not do its work. There is no separate limit on sub-chefs: the 5-children and 10-alive ceilings cover them. The "does that piece itself" rules above hold for Helpers.
- In flat mode every agent is at depth 1 and only the main session starts agents; the execute-chef never runs Checks.
- A child inherits the rules of its parent and shows them with the source, except the judge exception above. Judge helpers inherit "read-only (from judge)"; helpers of a sub-chef never see the Verification Layer.
- Helpers started by one parent have file lists that do not overlap.
- The cost warning only warns. It never pauses, stops or blocks a run.
- The flat-mode notice shows at most once per run, even when many nested starts are refused. Its wording is exactly "Nesting is off on this install; agents work flat."
- An agent is not shown as done while an agent it started is still running.
- The demo only reads and writes its own page state; it starts no real agent and touches no file.

## Examples
| Input | Expected output |
|-------|-----------------|
| Open page, no toggles | "This run will start about 12 agents."; rows 1, 4, 6, 1; Start button |
| Open page, "nesting unavailable" on | The same estimate screen: "This run will start about 12 agents."; rows 1, 4, 6, 1 |
| Run to the end, no toggles | 12 started (12 estimated), peak 7 alive of 10, deepest level 4, no banner |
| Any judge helper node | Marked "depth 4: cannot start anyone"; no depth-5 node exists |
| Sub-chef B (1-line Task) | No children; note "did it alone: too small to split" plus the 3+ pieces rule; ends done |
| Click "sub-chef A" | Detail shows "Children 3 / 5 alive (3 started)" while its helpers run, and the split rule |
| Click "judge" | Rules: "own rules (judge exception): runs Checks; only the verdict returns to sub-chef" |
| Click "sub-chef C" | Rules include "never sees the Verification Layer (own role)"; no Verification Layer files listed |
| Judge with 40 Checks | 4 children, "Checks 1-10", "11-20", "21-30", "31-40", each read-only; ends "verdict: 40 of 40 pass" |
| "simulate overrun" on, nested | Sub-chef D starts helper retries until 25 started (more than 24), never more than 10 alive; warning banner shows 25 and 12; run still ends finished; some retry helpers show failed |
| "simulate overrun" on, flat | Retry sub-chefs started by the main session (depth 1) until 25 started (more than 24); banner "⚠ This run has started 25 agents, more than 2× the estimate of 12. It keeps going."; run finishes |
| Flat run | Banner "Nesting is off on this install; agents work flat." once; 4 started against 12 estimated (execute-chef, sub-chef A, sub-chef B, fresh judge, all depth 1); deepest level 1; the fresh judge runs all 40 Checks itself and has no children |
| Test run with the ceiling lowered to 5 alive | The judge's helper starts that would pass 5 alive do not start; the log shows "no free slot (5 agents already alive): judge · 40 Checks does this piece itself" and the judge node shows "did N pieces itself: no free slot"; the run finishes |
| Test run with 2 children alive allowed | A third helper start for one parent does not start; its parent does that piece itself |
| Click helper "judge helper 1" | Detail: depth 4 of 4; chain main session > cross-execute-chef > sub-chef C > judge > judge helper 1; rules "read-only (from judge)", "runs only its 10 Checks (from judge)", "depth 4 is the floor" |
| Pause, then Step three times | Exactly three screen-changing events happen, then the run stays paused |
| Speed 4x | Events come about 4 times as often as at 1x |
| Reset | Estimate screen; started 0; no banners; toggles unchanged |

## Not shown in the demo
- Real agents: every name, file list, line of "doing now" and Check result is fake, scripted data. The order of events is fixed.
- Real estimate calculation: the number (12) is hard-coded for this one queue, which is simplified. The real formula is: 1 execute-chef; per Task, 1 sub-chef + 1 judge + helpers (the folders that directly hold files of its file scope if there are 3 or more, at most 5, else 0) + check helpers (1 per 10 final verification items, only from 30 items, at most 5); plus 2 for the Verification Layer build; plus 1 final judge. The demo leaves out the Verification Layer build and the final judge, and gives the 15.1 Checks a separate sub-chef row instead of a judge per Task.
- Real enforcement of depth, ceiling, parallel limit and inherited rules: in the real run these are enforced by the agent definitions and the hooks, not by the page.
- Detecting that nesting is unavailable: the demo uses a toggle; the real run must detect it on the install (and when) and choose flat work.
- How a real sub-chef asks for a judge and how only the verdict is returned: the demo shows a sub-chef (C) with a judge child and a verdict-file note; the real hand-off is not shown.
- How the execute-chef asks the main session to start a sub-chef or judge in flat mode: the demo shows only the log line "the execute-chef asked; main session started ...", not the real hand-off or what the main session does while it waits.
- The verification-chef and an arena or interrogate runner at depth 3 are not shown; only helpers and the judge are. A verification-chef would follow the same exception as the judge.
- Failure handling: a failed Task, a failed Check, a failed helper's effect on its parent, and retries beyond the overrun simulation.
- Real timing: the demo advances one event per tick (about 1.1 seconds at 1x); real runs are not paced like this.
- The 10-alive ceiling and the 5-children cap ("does the piece itself" path) are built in, but the plain script never reaches them and the overrun simulation reaches the 10 ceiling at most; the path is only exercised by lowering the limits in a test copy of the page. What a parent's "doing it itself" really costs or risks (for example one agent with a heavy workload) is not shown.
- Run settings that change the estimate or the 2x warning factor, a second plan or Task running at the same time, and the run's final summary beyond one finished line.
- Persistence: nothing is saved; a page reload starts over.
- Wide or narrow screens beyond a basic one-column fallback, and screen-reader behavior beyond node labels.
