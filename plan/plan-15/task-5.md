# Sub-plan: The live run page

**plan-id:** 15  ·  **task-id:** 15.5  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.1


## Goal
A local page shows every agent of a run, what it is doing and the rules it is under, and how the run compares with its limit and estimate. It reads the files the agents write, and only reads.

## Why
- **Why the user wants this:** Inherited from plan 15: it is unclear which agent does what and who starts whom.
- **Why this result:** Inherited from plan 15: the user sees which agents are running.
- **Why this result:** The user decided that the live page shows what global demo 03 showed.
- **Why this approach:** Inherited from plan 15 (ADR 0019): one file per agent needs no shared counter, so no two agents write the same file. The Plan View belongs to `/cross-plan`, which this plan does not change, so this is a page of its own.

## Out of scope
- Writing or clearing status files and `run.json`, and starting or opening the page (15.1 to 15.4, 15.6).
- The estimate before the run, the warning in the chat and the nesting notice. The main agent gives them (15.4).
- Any change to `skills/cross-plan/`, including `serve-plan.py` and `plan-view.html`.
- A view for skills that run in the main session. They use chat lines only.

## Permissions
- Inherited from the plan.


## Final State
`serve-run.py` serves `run-view.html`, which shows the agents of one `/cross-execute` or `/cross-research` run as a tree that follows the status files within 2 seconds. Each agent has its rules with their sources. Above the tree are the agents alive out of the run's limit, and the agents started against the estimate, with a warning past the run's warning limit. It stays correct with no run, a finished run, a broken status file, a missing or broken `run.json` and a stopped server. Git ignores the status files in this repo.

### Final Verification
- `plan/plan-15/task-5-demos/01-live-run-page.html` (+ `01-live-run-page.spec.md`): the real page with fake status files: no run yet, a run in progress, a finished run, a half-written file, a run past its estimate, `run.json` missing and broken, a research run and a stopped server. Playbook: `interactive-prototype`.
- **Every live agent is listed with its activity** (rule 8). **Verify by:** a folder of sample status files four levels deep, opened in a browser; the rows, nesting and counts match the files.
- **Each agent's rules are shown with their sources** (rules 5 and 8). **Verify by:** the panel of each sample agent gives every entry of its `rules`, word for word, and its row starts with the same entries.
- **The counters are right** (rules 4, 7 and 8). **Verify by:** sample folders below, at and past the limit of the warning; the counts match the files, and the banner shows only past it, in the standard's words.
- **`run.json` missing or broken** (rule 8). **Verify by:** delete it, cut it off and restore it with the page open; the page shows what the spec says and the tree never changes.
- **One home for the numbers** (NN i). **Verify by:** read both files for the standard's numbers; then change `warn_past` in a sample `run.json`, and the page warns at the new limit.
- **A change shows within 2 seconds** (plan default). **Verify by:** add, change and delete a status file while the page is open, and time each until it shows.
- **A broken file never breaks the page** (rule 8). **Verify by:** cut one file off mid-JSON, then repair it; the agent keeps its place, the yellow line comes and goes, and the other rows do not change.
- **A finished run stays on screen** (rule 8). **Verify by:** set every sample file to `done` or `failed`; the tree stays, with the "No agent is running" line.
- **It only reads** (How, "Live view"). **Verify by:** the list, content and modification times of the project's files are the same before and after the page has run.
- **It reads nothing else.** **Verify by:** the two 404 rows of the spec, and a `run` value with `..`, encoded and plain.
- **Standard library only, no outside request** (plan default). **Verify by:** the imports of `serve-run.py`, and the browser's request list with the page open.
- **Status files are ignored by git** (plan default). **Verify by:** `git check-ignore` on a sample file in each of the two folders; a plan file next to them is not ignored.
- **The Plan View is untouched** (NN h). **Verify by:** the diff of `skills/cross-plan/` is empty, and `serve-plan.py` and `serve-run.py` run side by side for one project.
- Every other line of the spec's `Behaviors`, `Rules` and `Examples`.



## Current Delta
- Nothing shows live agents. `skills/cross-execute/` has no `tools/` folder. The only status of a run is the entry-level `execution-queue.md`.
- `skills/cross-plan/tools/serve-plan.py` has the server this needs (local address, probe path, next free port, no caching). It serves files under `plan/` as they are, so it can neither list a folder nor see `.cross-research/`.
- `skills/cross-plan/tools/plan-view.html` polls every 2 seconds, which can show a change later than 2 seconds after it was made.
- `.gitignore` is empty.



## How
**`serve-run.py <project-root> [--port N]`**
- Copy the structure of `serve-plan.py`: its argument parsing, handler, `port_in_use`, the "already serves this project" probe and the loop over ports. Use its own tool name and probe path, so the two tools never take each other for themselves.
- Default port 8775. 8765 is the Plan View's and 8770 is the Layer View's (plan 9).
- It needs the project folder to exist, not `plan/` inside it, because research also runs in projects without plans.
- It prints `http://127.0.0.1:<port>/run-view.html`. Its docstring says to add `?run=plan-<id>` or `?run=research` before opening it, and holds the format of a status file with a link to the Sub-agent Standard. Tasks 15.4 and 15.6 start the tool from that docstring.
- `GET /agents-live?run=<run>` accepts only `research` or `plan-` and digits. It reads every `.json` file directly in that run's folder at each request, and answers:

  ```json
  {"run": "plan-7", "folder": "plan/plan-7/agents-live", "now": 1765000000000,
   "run_file": {"estimate": 15, "alive_limit": 10, "warn_past": 30}, "run_problem": null,
   "agents": [{"file": "T2.judge-1.json", "updated": 1764999990000, "name": "T2.judge-1", "parent": "T2",
               "depth": 3, "status": "running", "doing": "Running Checks, 12 of 40 done", "files": [],
               "rules": ["read-only (own role)"]}],
   "unreadable": [{"file": "T1.events.json", "updated": 1764999999000, "reason": "it is not complete JSON"}]}
  ```

  Times are in milliseconds, and `updated` is the file's modification time. A missing folder gives two empty lists. A file deleted between listing and reading is left out. `run.json` is never in `agents` or `unreadable`. When it is missing or broken, `run_file` is `null` and `run_problem` is the reason, such as "it is missing".
- **The warning limit** is `warn_past` in `run.json`, which the main agent works out from the standard. The page warns when more agents than that have started. The "…×" in its banner is `warn_past` divided by `estimate`. Neither file reads the standard.
- The numbers in this example are samples. The docstring gives the fields without them, and links to the standard.

**`run-view.html`**
- Start from the demo. Keep everything above its "DEMO ONLY" line, replace `getAgents()` with a `fetch` of the address above, and delete the bar, its styles and the fake data. Keep the light and dark colors, which are the Plan View's.
- It asks once a second. The memory of the last whole version of each file is in the page, so a reload forgets it.

**`.gitignore`** gets two lines: `plan/*/agents-live/` and `.cross-research/agents-live/`.

**Older Verification Layer tests.** None is expected to break. `test/plan_5/test_plan_level.py` compares `.gitignore` and the file list with a snapshot, and `test/plan_1/test_plan_level.py` the file list, but plans 1 and 5 are `done`, so their run-scoped guards are skipped.

### How out of scope
- Guessing that an agent has crashed from the age of its file. The age is shown and the user judges. The one exception is an agent whose starter has ended.
- Sound, notifications, history of earlier runs, filters and sorting controls.
- Showing the most children one agent may have, or marking the deepest level. The page shows how many children are alive, and an agent's own `rules` give its depth limit.
- The event log, the line-by-line estimate and the buttons of global demo 03.



## Context
None.



## Other Specs
- The formats of a status file and of `run.json` are in part 6 of the Sub-agent Standard (15.1). If it differs from this Sub-plan, the standard wins.
- The page shows whatever the files say. Keeping Checks out of them belongs to the agents that write them ("No leaks" in the plan).
