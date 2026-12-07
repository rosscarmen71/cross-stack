# Spec: The Sub-agent Standard, word for word

## Behaviors
- **Given** the finished Task, **when** `skills/standard-sub-agents/SKILL.md` is compared with the demo's `standard` block, **then** they are identical. The same holds for `docs/sub-agents.md` and the `docs` block.
- **Given** the finished Task, **when** the diffs of the `SKILL.md` of `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall` and `figure-it-out` are read, **then** each adds only the green line on slide 3 or 4, at the place shown there, with one blank line after it, and removes nothing.
- **Given** the finished Task, **when** the diffs of the two principles are read, **then** each adds only the green clause on slide 5 and removes no word.
- **Given** an agent that has read only the standard, **when** it is given a row of the Examples table, **then** it answers with that row's expected output.
- **Given** any of those seven skills, **when** it is about to start an agent, **then** its added line sends it to the standard first. `/architect` gets there through `/arena`.
- **Given** `/why` with sources in commits, PR discussions and docs, **when** it follows the standard, **then** it starts one reader per source; **given** one commit, **then** it starts no reader.
- **Given** a Helper and no free slot, **when** its starter follows the standard, **then** the starter does the piece itself; **given** a role and no free slot, **then** the starter waits.
- **Given** an agent at depth 4, or an `Explore` agent, with no `Agent` tool, **when** it follows part 7, **then** it does not report that nesting is off.

## Rules
- The standard has at most 120 lines, `disable-model-invocation: true`, and exactly seven numbered parts in this order: When To Split, Ceilings, Writing A Brief, Rules Pass Down, What Comes Back, Visibility And Cost, No Nesting On This Install.
- The split, depth, alive, children, warning and estimate numbers are in the standard only. The seven added lines, the two clauses and `docs/sub-agents.md` state none of them, in digits or in words.
- A status file holds exactly `name`, `parent`, `depth`, `status`, `doing`, `files` and `rules`. `status` is `running`, `done` or `failed`. `rules` is a list of strings, each a rule with its source.
- `run.json` holds exactly `estimate`, `alive_limit` and `warn_past` (the warning limit, worked out from the estimate), all whole numbers. The main agent writes it before the first agent starts. No agent is named `run`.
- A status file of a Judge, a Verification Handler or one of their Helpers says nothing about what a Check tests: its `name`, and so its file name, is neutral, such as `T1.judge-1.checks-1`, `doing` is neutral, `rules` names no Check, and `files` is `[]` or `["the Verification Layer"]`.
- An Execution Sub-agent, `cross-runner-chef` or `cross-helper-chef` never reads another agent's status file.
- Starting an agent with budget B takes 1 + B slots from its starter's budget until it returns.
- These sentences are exact: "This run will start about N agents.", "⚠ This run has started X agents, more than 2× the estimate of N. It keeps going.", "Nesting is off on this install; agents work flat."
- Every relative link in the new and changed text opens an existing file.

## Examples
| Input | Expected output |
|-------|-----------------|
| A Task of 1 line in 1 file | No Helpers |
| 8 files in `src/api/`, `src/ui/` and `tests/`, 4 slots free | 3 Helpers with separate files |
| 5 pieces, 2 of which edit the same file, 5 slots free | 3 Helpers; the agent does the 2 itself |
| 7 pieces with separate files, 9 slots free | At most 5 Helpers; the rest grouped or done by the agent; no waiting |
| 2 independent pieces | Done alone |
| `/why` with 7 sources, 10 slots free | 5 readers with one source each; the other 2 sources read by `/why` itself |
| `/arena` with 6 candidates, 10 slots free | 5 candidates start; the sixth starts when one returns |
| `/swarm` with 20 workers, 10 slots free | 5 workers start; each of the rest starts when one returns |
| A Judge with 40 Checks, budget 4 | 4 `cross-check-helper-chef`, 10 Checks each |
| A Judge with 40 Checks, budget 0 | It runs all 40 itself |
| `Agents alive at once` is 10, 2 entries ready | The Execution Agent has budget 9. Each Execution Sub-agent takes 4 slots: itself and a budget of 3. 1 slot stays free. |
| `Agents alive at once` is 10, 5 entries ready | 4 Execution Sub-agents start with a budget of 1 each. The fifth waits. |
| A runner needs Helpers | `cross-helper-chef` |
| `/poteto-mode`, outside a `/cross-execute` run, needs Helpers | `poteto-agent`, on the model its skill names |
| A skill outside a `/cross-execute` run names no type or model | `general-purpose`, on its starter's model |
| A Judge started outside a `/cross-execute` run needs Helpers | `cross-check-helper-chef`, on the Judge's model |
| A Judge has run 12 of its 40 Checks | `doing`: "Running Checks, 12 of 40 done"; `files`: `[]` |
| A `cross-helper-chef` wants its work judged | It may not start a Judge. It returns to its starter. |
| Estimate for Task A (`src/api/`, `src/ui/`, `tests/`; 40 `final verification` items) and Task B (1 file; 5 items) | A: 1 + 1 + 3 + 4 = 9. B: 1 + 1 = 2. Run: 1 + 2 + 1 = 4. "This run will start about 15 agents." |
| Helpers in the estimate for a Task with files in 2, 3 and 7 top-level folders | 0, 3 and 5 |
| Check Helpers in the estimate for 29, 30, 35 and 80 items | 0, 3, 4 and 5 |

## Not shown in the demo
- The final text around the seven added lines. Plan 17 writes it. The demo shows pstack 0.15.36's wording.
- Whether agents follow the text in a real run. Tasks 15.2 to 15.7 wire it in, and the plan's own `final verification` covers it.
- The three Helper types. Task 15.2 creates them, so the standard names them before they exist.
- The exact source is in the demo file's `<script type="text/markdown">` blocks with the ids `standard` and `docs`. The added line and clauses are on slides 3 to 5. The line break straight after each opening tag is not part of the text.
- The link in `~/.claude/skills/`, which is made by the README's install step after the work is merged.
