
## Settings for a run

The plan says what to build. How a run behaves is chosen when it starts and belongs to the Execution Agent, so the same plan can be run cautiously or freely without rewriting it ([ADR 0004](adr/0004-run-settings-belong-to-the-execution-agent.md), [ADR 0006](adr/0006-problem-handling-belongs-to-the-execution-agent.md)). The full table is in [`cross-execute-chef/AGENT.md`](../agents/cross-execute-chef/AGENT.md).

| Setting | Default | In short |
|---|---|---|
| Parallel entries | 2 | How many Tasks run at once. You are always asked. |
| Fix attempts | 3 | Fixes per verification point before it stops for you. |
| Undecided choices | `hands-off` | What happens when the plan leaves something open. |
| Task merge approval | `hands-off` | Whether each Task merges by itself or waits for you. |
| Plan merge approval | `hands-on` | Whether you merge the final pull request yourself. |
| Models | `opus`, effort `medium` | One setting per kind of agent. |

| | `hands-off` | `hands-on` |
|---|---|---|
| The work needs a library the plan never mentioned | adds it and lists the choice in its report | stops and asks you |
| A Task passes its verification | opens its pull request and merges it into the Plan Branch right away | opens its pull request and waits for you to merge it |
| The work needs a file outside the Task's file list, or would break a `Permissions` line | stops and asks you | stops and asks you |

Whatever the settings, every Task that works opens one pull request of its own, and the run ends with one last pull request, the Plan PR, a tour of every Task. Before any of them is opened, a **PR Review** (a fresh Judge that sends the pull request back if it is unclear, unproven or holds something the plan did not ask for) reads it first.
