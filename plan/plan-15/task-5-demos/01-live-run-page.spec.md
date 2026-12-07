# Spec: The live run page

## Behaviors
- **Given** `serve-run.py <project-root>` is running, **when** the user opens `/run-view.html?run=plan-7`, **then** the page shows one row for every `.json` file directly in `<project-root>/plan/plan-7/agents-live/`, except `run.json`.
- **Given** `?run=research`, **then** it shows the files in `<project-root>/.cross-research/agents-live/` in the same way.
- **Given** no `run`, or one that is neither `research` nor `plan-<id>`, **then** the page says "No run chosen" and gives the two forms of the address.
- **Given** the folder is missing or empty, **then** the page says "No agents yet" and names the folder it watches. An agent that writes its first file appears without a reload.
- **Given** a run is live, **when** a status file is added, changed or deleted, **then** the page shows it within 2 seconds, without a reload. The selected agent and the scroll position stay as they were.
- **Given** a row, **then** it shows the agent's name, depth, status (`● running`, `✓ done`, `✗ failed`), its `doing` line, the files it may edit (or "edits no files"), its rules, each with its source as the file gives it, and how long ago its file was written. Files and rules take one line each, cut off with "…" when too long. The panel gives them in full.
- **Given** an agent whose `parent` has a file, **then** it is nested under that parent. Agents whose `parent` is `main` are at the top, under "main session".
- **Given** an agent whose `parent` is neither `main` nor in the folder, or whose parents form a circle, **then** it is at the top with the line "Started by <parent>, which has no status file here."
- **Given** a row, **when** the user clicks it or presses Enter on it, **then** a panel shows its status and the time of its last write, its `doing` line, the chain of agents from the main session, every file it may edit, every rule with its source, the agents it started with their status and how many of them are alive, and the path of its status file.
- **Given** a whole `run.json`, **then** one counter shows the agents alive now out of `alive_limit`, and a second shows the agents started against `estimate`, each with a bar.
- **Given** more agents have started than `warn_past`, **then** the second counter turns amber and a banner says, with the real numbers, the standard's warning sentence. It stays while that is true. Exactly at `warn_past` there is no warning. The "…×" in the sentence is `warn_past` divided by `estimate`.
- **Given** `run.json` is missing, **then** the counters show the two counts alone, with no bars and no warning, and a yellow line says that the limit and the estimate are not known because the file is missing. The tree is not affected.
- **Given** `run.json` cannot be read and was read before, **when** 2 checks in a row fail, **then** the last limit and estimate stay, and a yellow line says so with the reason. **Given** it never was readable, **then** the page shows what it shows for a missing file, with the reason.
- **Given** `run.json` appears or is repaired, **then** the numbers are back at the next check.
- **Given** no agent is running and at least one has a file, **then** the tree stays on screen with "No agent is running. The run has finished, or it is waiting for your answer in the chat." and the time of the last change.
- **Given** a file that says `running` while the agent that started it is `done` or `failed`, **then** the row says "? stopped without saying so" and is not counted as running.
- **Given** a file that cannot be read and was read before, **when** 2 checks in a row fail, **then** the agent stays in its place with what it last said, and a yellow line gives the reason and the time of that last version. On the first failed check nothing changes on screen, because the file was probably caught mid-write.
- **Given** a file that cannot be read and never was, **when** 2 checks in a row fail, **then** a row with the file's name says "? cannot be read" and gives the reason.
- **Given** an unreadable file becomes whole, **then** its yellow line is gone at the next check. Every other agent is shown normally throughout.
- **Given** the server stops, **then** the page keeps the last tree, says "not connected" with the time of the last check, and gives the command that starts the server. It connects again by itself when the server is back.

## Rules
- The server and the page only read. They create, change and delete no file in the project.
- Python 3 standard library only. The page is one file with its CSS and JavaScript inline, and makes no request to any other host.
- The server listens on `127.0.0.1` only. It serves `run-view.html` and the status files' content, and no other file. A `run` value can never reach another folder.
- A status file is whole when it is valid JSON, has `name`, `parent`, `depth`, `status`, `doing`, `files` and `rules`, and `status` is `running`, `done` or `failed`. Anything else is unreadable.
- `run.json` is whole when it is valid JSON and `estimate`, `alive_limit` and `warn_past` are whole numbers above 0.
- Text from a status file is shown as text. HTML in it is never run.
- The page counts for itself. Alive is the rows that say `● running`. Started is every row, whatever its status, the unreadable ones included. The main session and `run.json` are never counted.
- No number of the Sub-agent Standard is written in `serve-run.py` or `run-view.html`, in digits or in words: the limit, the estimate and the warning limit come from `run.json`, and an agent's depth limit from its `rules`.
- The sample names and `doing` lines of Judges, Verification Handlers and their Helpers are neutral, such as `T2.judge-1.checks-1` and "Running Checks, 6 of 10 done". They never say what a Check tests.
- The page has no buttons that change the run, and no demo controls.

## Examples
| Input | Expected output |
|-------|-----------------|
| `serve-run.py .`, port 8775 free | Prints `http://127.0.0.1:8775/run-view.html` and serves |
| The same command again | Prints the same address and exits 0 |
| Another program, or this tool for another project, holds 8775 | Uses the next free port and prints that address |
| `serve-run.py /no/such/folder` | Exits 2 with one line of error |
| A project with no `plan/` folder, `?run=research` | Works |
| `GET /agents-live?run=../../etc` | 404 |
| `GET /plan/plan-7.md` | 404 |
| `{"name": "T1.events", "parent": "T1", "dep` | "it is not complete JSON" |
| `{"name": "T1.runner-a", "status": "running"}` | "it lacks parent, depth, doing, files, rules" |
| `run.json` is `{"estimate": 15, "alive_limit": 10, "warn_past": 30}`, 8 of 11 agents running | "8 of 10 alive now", "11 started, about 15 estimated", no banner |
| `{"estimate": 5, "alive_limit": 10, "warn_past": 10}`, 11 started | "⚠ This run has started 11 agents, more than 2× the estimate of 5. It keeps going." |
| The same, 10 started | No banner |
| `{"estimate": 15, "warn_past": 30}` | "it lacks alive_limit" |
| No `run.json`, 8 of 11 running | "8 alive now", "11 started", and the yellow line |
| `"status": "sleeping"` | "its status is not running, done or failed" |
| `"doing": "<img src=x onerror=alert(1)>"` | The text itself; no alert |

## Not shown in the demo
- The dashed bar at the bottom is not part of the page. It picks which fake status files the demo pretends to find.
- The server: the demo builds its answers in the page. The real page asks `GET /agents-live?run=<run>`.
- The run's line-by-line estimate, the nesting notice and the event log of global demo 03. No status file holds them. The first two are in the chat.
- The "No run chosen" message, an agent with an unknown parent, and a busy port.
- Who writes the status files and when (Tasks 15.1 to 15.4 and 15.6), and who clears them before the next run (15.4 and 15.6).
- The names, files and `doing` lines are made up.
