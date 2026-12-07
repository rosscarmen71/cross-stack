# Spec: One research run

## Behaviors
- **Given** a part with more Output Types than the ceiling on agents one agent has alive, **when** the Research Agent starts researchers, **then** it starts as many as fit, in run order, and each of the others when a slot is free.
- **Given** a waiting researcher or Link Checker, **when** no slot is free, **then** the Research Agent waits and never does that work itself.
- **Given** a Research Agent whose budget leaves no slot for any researcher, **when** it starts, **then** it ends with the result `blocked` and says why.
- **Given** a researcher or Link Checker whose work meets the split rule, **when** it has a free slot, **then** it may start `general-purpose` Helpers, whose Briefs have the five parts and all of its rules with their sources.
- **Given** a link nobody opened, **when** the Link Checker returns, **then** the link is in its "Not done", it does not count as `ok`, and the report's "Not done" names it.
- **Given** an agent that returned nothing, **when** the part is written, **then** its whole piece is in the report's "Not done", and an Output Type with no Finding keeps its section, with one line that says so.
- **Given** a run started from the main session, **when** step 6 runs, **then** the estimate is said in one chat line before the first agent starts, and nothing waits for an answer.
- **Given** a run whose started agents pass the standard's warning limit, **when** the Research Agent notices, **then** the user sees the standard's warning line once and the run goes on.
- **Given** a second run while another one's Research Agent says `running`, **when** step 6 runs, **then** the first run's files stay, the second has its own name, and its estimate and alive limit are added to the ones in `run.json`.
- **Given** an earlier run that has finished, or whose Research Agent's file is more than a day old, **when** a new run starts, **then** the earlier run's files are deleted.
- **Given** an install without nesting, **when** the Research Agent needs an agent, **then** it returns the full Briefs, the main session starts those agents and resumes it with their Returns, and the user is told once.
- **Given** a `/cross-execute` run, **when** research is needed, **then** only the Execution Agent starts it, and its agents write their status files in that run's folder.

## Rules
- The report's first lines are `Result`, `Files changed` and `Not done`, in that order, above the first part. For an agent caller, `## Assumptions` is still the last section.
- A point with a `No reliable source found` or `⚠ The brief lacked the facts needed` notice is not repeated in "Not done".
- The Research Agent's brief keeps its five items in their order, below the standard's five parts.
- No researcher or Link Checker gets the caller's `Context:`, answers or plan, in any of the five parts.
- A status file holds exactly `name`, `parent`, `depth`, `status`, `doing`, `files` and `rules`. `run.json` holds exactly `estimate`, `alive_limit` and `warn_past`.
- The files of a run are `<its name>.json` and `<its name>.*.json`.
- `.cross-research/.gitignore` holds only `*`, so git shows nothing from the folder in any project.
- When a type's playbook sets a tighter limit on agents, that limit wins, and Helpers count toward it.
- Both scope playbooks gain the same lines.

## Examples
| Input | Expected output |
|-------|-----------------|
| 6 Output Types, Research Agent's budget 9 | 5 researchers start, 4 of them with a budget of 1 and one with 0. The sixth starts when one returns. |
| 6 Output Types, budget 2 | 2 researchers at a time, each with a budget of 0 |
| 2 Output Types, budget 9 | 2 researchers start at once |
| Budget 0 | No researcher. Result `blocked`. |
| Link Checker with 24 links in independent Findings, budget 8 | It may start Helpers, for example 3 with 8 links each |
| Undone link: a Helper's link times out twice, and again for the Link Checker | In the Helper's Return, the Link Checker's Return and the report's "Not done". The Finding that rested only on it is dropped. |
| Estimate for one part with 6 Output Types, as the playbooks are today | "This run will start about 8 agents." (1 + 6 + 1) |
| Everything finished, `Save:` no | `Result: done`, `Files changed: none`, `Not done: none` |
| A run estimated at 8 starts while one estimated at 4 is running | `{"estimate": 12, "alive_limit": 20, "warn_past": 24}` |

Sample status files for the page:

```json
{"name": "research-get-into-the-weeds", "parent": "main", "depth": 1, "status": "running", "doing": "Waiting for 5 researchers", "files": [], "rules": ["never ask the user (from /cross-research)"]}
{"name": "research-get-into-the-weeds.options", "parent": "research-get-into-the-weeds", "depth": 2, "status": "running", "doing": "Comparing polling with server-sent events", "files": [], "rules": ["never ask the user (from the Research Agent)"]}
```

## Not shown in the demo
- A real run. The request, links, timings and Findings are made up, because `/cross-research` may not be run until the user says it is ready.
- The Link Checker's full prompt, and every other edited line. They are in `How` of `plan/plan-15/task-6.md`.
- The real live run page (Task 15.5). Slide 6 only draws the tree.
- The text after plans 11 and 18. The slides show today's text. Those plans add a Camp Challenger, and more researchers for `best-practices`, so the estimate grows with them.
