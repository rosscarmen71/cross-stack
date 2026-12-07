# Sub-plan: Research follows the standard

**plan-id:** 15  ·  **task-id:** 15.6  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.5


## Goal
`/cross-research` starts its agents within the Sub-agent Standard's ceilings, with its Briefs and Returns. The user can watch the agents work, and is told about every piece of research nobody finished.

## Why
- **Why the user wants this:** Inherited from plan 15: it is unclear which agent does what and who starts whom, and they want sub-agents used to their maximum reasonable capacity.
- **Why this result:** Inherited from plan 15: the split rule does the real work and the ceilings are a safety net. Today nothing limits how many researchers start.
- **Why this approach:** Inherited from plan 15: slots are handed down as budgets (ADR 0019). Research agents have no hook, so their rules are in their Briefs (ADR 0018).

## Out of scope
- How research is done: the search method, Findings, confidence, source counts, word caps and Output Types. Plans 11 and 18 own these.
- Every `conjure-<type>.md` and every template.
- The live run page and this repo's `.gitignore` (15.5).
- How an Execution Agent takes up a question that an Execution Sub-agent returned.

## Permissions
- Inherited from the plan.


## Final State
The Research Agent, each researcher, the Link Checker and their Helpers get a five-part Brief and send a four-part Return. Researchers wait for a slot when the ceiling is reached. Every agent has a status file that the live run page shows. The report opens with its result, the files changed and what was not done. The research method is unchanged.

### Final Verification
- `plan/plan-15/task-6-demos/01-one-research-run.slides.html` (+ `01-one-research-run.spec.md`): one request with six Output Types, before and after, with the real proposed text of a Brief, a Return, the report's first lines and the status files. Playbook: `slides`.
- **Researchers are capped, and wait** (rule 4, NN d). **Verify by:** a fresh Judge that has read only the standard and a scope playbook says what starts, and when, for each slot row in the spec's Examples. Its answers match.
- **Every Brief has five parts** (rule 10). **Verify by:** the researcher prompt, the Link Checker prompt and `SKILL.md` step 5 each have all five labels. Each rule line has a source, its own or the one its heading gives.
- **Every Return has four parts** (rule 11). **Verify by:** both prompts and the report's first lines name the result, the files changed, the findings and what was not done.
- **Undone research reaches the user** (rule 12, NN g). **Verify by:** follow the spec's "undone link" example through the text: Helper, Link Checker, Research Agent, chat. Each step says to finish the line or pass it on.
- **The agents are visible** (rule 8). **Verify by:** in a throwaway project that is not this repo, do step 6.1 of `SKILL.md`, put the spec's sample status files in the folder and open the page. Every agent is shown under its starter, `run.json` holds exactly `estimate`, `alive_limit` and `warn_past`, and `git status` shows nothing new.
- **Two research runs do not clear each other's files.** **Verify by:** do step 6.1 again in that project while the first run's Research Agent says `running`. Its files stay, the new run has its own name, and `run.json` holds both estimates and both alive limits added up, and the warning limit for the sum. Once the first says `done`, the next run deletes its files.
- **The estimate comes first, with no question** (rule 7, NN f). **Verify by:** in step 6 the estimate line comes before the first start, and no line waits for an answer.
- **Pasted context still stays private** (rule 5). **Verify by:** neither prompt has a place for `Context:` or the caller's answers, and the rule on 8 consecutive words is unchanged.
- **The research method is unchanged.** **Verify by:** the diff of the four files holds only the edits in `How`, and the two scope playbooks gained the same lines.
- **No number is repeated** (NN i). **Verify by:** the added lines state no split, depth, alive, children, warning or estimate number.
- No Check starts `/cross-research` or `cross-research-chef` until the user says it is ready. The plan's "in a captured run" proofs of rules 8 and 10 to 12 wait until then for research.

**Older tests this may break**
- `test_skill_md_is_the_baseline_with_exactly_the_five_line_edits` in plan 4's `test/plan_4/test_task_3_research.py` compares all of `SKILL.md` and is not run-scoped. It will fail.
- `aspect_captured_verbatim_with_no_write_attempt` in `test/plan_5/research_run_checks.py` allows no write, so a status file fails it. It is part of the Evidence run, which is not started now.
- Checks that plans 8, 11 and 18 add for these files may compare them with a snapshot.
- On a scratch copy with these edits, `test/plan_1/test_task_1_agent.py`, `test/plan_1/test_task_2_skill.py`, `test/plan_5/test_task_1_scope.py` and `test/plan_5/test_task_2_conjure.py` pass. They allow no path and no "researcher" in `AGENT.md`, and no "researcher" in `SKILL.md`.



## Current Delta
- Both scope playbooks, step 4: "Spawn one `general-purpose` sub-agent per Output Type of the part, all at once in the background". There is no ceiling and no slot budget.
- The researcher and Link Checker prompts have no labelled goal, files or ruled-out part, no Nesting Depth, and no source for their rules. They say nothing about Helpers.
- Neither prompt asks what was not done, and the report has no place for it. An agent that fails leaves no trace in the report.
- `SKILL.md` step 5 and the Research Agent's definition use their own five-item brief (ADR 0008), which lacks the standard's parts.
- `SKILL.md`, `AGENT.md` and both prompts forbid writing any file but the saved result, so no agent may write a status file.
- `SKILL.md` step 6 gives no estimate, opens no page and says nothing about an install without nesting.



## How
- **Make exactly these edits.** Each quoted text occurs once in its file today.
- **If an earlier plan reworded a quoted line,** make the same change to the new wording and keep what that plan added.
- **The five-item brief stays** (ADR 0008), in its order. The standard's five parts go above it.

**`skills/cross-research/SKILL.md`**
- Change:
  ```md
  The brief holds exactly the five items of step 5, in that order,
  ```
  to:
  ```md
  The brief opens with the five parts of the [Sub-agent Standard](../standard-sub-agents/SKILL.md), then holds exactly the five items of step 5, in that order,
  ```
- Change:
  ```md
  No file is written unless `Save:` says so.
  ```
  to:
  ```md
  No result file is written unless `Save:` says so.
  ```
- Change:
  ```md
  except the one saved result when the brief says save. Not even
  ```
  to:
  ```md
  except the one saved result when the brief says save, and each agent's own status file. Not even
  ```
- Change:
  ```md
  * **Rules for the playbooks to obey.**
  ```
  to:
  ```md
  * **Never below an Execution Sub-agent.** During a `/cross-execute` run, only the Execution Agent starts research. An agent further down puts its question in its final message instead.
  * **Rules for the playbooks to obey.**
  ```
- Change:
  ```md
  The Research Agent's final message, unchanged: one section
  ```
  to:
  ```md
  The Research Agent's final message, unchanged: its result, the files it changed and what was not done, then one section
  ```
- Change:
  ```md
  * Build the brief for the Research Agent: exactly five items,
  ```
  to:
  ```md
  * Build the brief for the Research Agent: the standard's five parts, then exactly five items,
  ```
- Change:
  ```md
  **The absolute paths** to this file and to only the playbooks
  ```
  to:
  ```md
  **The absolute paths** to this file, to the Sub-agent Standard and to only the playbooks
  ```
- Change:
  ```md
  Absolute paths are given for these files only.
  ```
  to:
  ```md
  Apart from the save path and the status file, absolute paths are given for these files only.
  ```
- Change:
  ```md
  2. **Pass the brief inline**
  ```
  to:
  ```md
  2. **Put the standard's five parts above the five items:**
     * **Goal:** one sentence on what the findings are for.
     * **Files:** may edit: the save path, or none, and its status file. Read only: the files in item 5.
     * **Rules you inherit:** every rule you are under yourself that binds it, its Nesting Depth, its slot budget, its name, the absolute path of its status file and, if step 6 gives one, the estimate, each with its source.
     * **Return:** the findings, opened by the three lines its definition names.
     * **Already ruled out:** what gate 3 of step 2 found, or "none".
  3. **Pass the brief inline**
  ```
- Change:
  ```md
  1. **Spawn `cross-research-chef` once, as a background agent**, with the brief from step 5 as its whole prompt.
  ```
  to:
  ```md
  1. **Get the live run page ready.** During a `/cross-execute` run, use that run's status folder and page, and skip to step 3. Otherwise, in the project root, make `.cross-research/agents-live/`, and put a `.gitignore` that holds only `*` in `.cross-research/`, which keeps the folder out of git in any project. Name this run `research-<slug>`, with `-2`, `-3` and so on if a status file already has that name. Delete the files of every earlier run (`<its name>.json` and `<its name>.*.json`), unless its Research Agent's file says `running` and was written in the last day. Start `../cross-execute/tools/serve-run.py` as the top of that file says, and open its page for research. If it does not start, say so in one line and go on.
  2. **Say the estimate** in one chat line, in the standard's words, and go on without waiting for an answer. Count the Research Agent and every agent the playbooks of each part start. Write `run.json` beside the status files, as the standard says. If another run's files are still there, add your estimate and your alive limit to the ones `run.json` holds, and work out its warning limit again.
  3. **Spawn `cross-research-chef` once, as a background agent**, with the brief from step 5 as its whole prompt. Its name is the name of the run. During a `/cross-execute` run it is `research-<slug>`. Give it all your free slots except the one it takes. It needs at least one for the agents it starts.
  ```
- Change:
  ```md
  2. **When it reports it is stuck**
  ```
  to:
  ```md
  4. **When it reports it is stuck**
  ```
- Change:
  ```md
  3. **When it reports an incomplete brief**, fix the missing item and spawn a fresh `cross-research-chef` with the full brief.
  ```
  to:
  ```md
  5. **When it reports an incomplete brief**, fix the missing item and spawn a fresh `cross-research-chef` with the full brief.
  6. **When it sends the standard's warning line**, show it to the user. The run goes on.
  7. **When it has no Agent tool**, its final message holds the full brief of each agent it needs. Start each one with exactly that text, as many at once as your slots allow, and resume the Research Agent with what they return, word for word. Tell the user the standard's nesting notice once.
  ```
- Change:
  ```md
  Never summarise, shorten or reword it.
  ```
  to:
  ```md
  Never summarise, shorten or reword it. A calling skill puts every **Not done** line it does not handle in its own final message.
  ```

**`agents/cross-research-chef/AGENT.md`**
- Change:
  ```md
  and your brief holds everything you need, in this order:
  ```
  to:
  ```md
  and your brief holds everything you need. It opens with the five parts of the Sub-agent Standard (goal, files, rules you inherit, return, already ruled out), then holds, in this order:
  ```
- Change:
  ```md
  **The absolute paths** to the skill file and to only the playbooks
  ```
  to:
  ```md
  **The absolute paths** to the skill file, to the Sub-agent Standard and to only the playbooks
  ```
- Change:
  ```md
  If any of the five brief items is missing,
  ```
  to:
  ```md
  If any of the five parts or the five items is missing,
  ```
- Change:
  ```md
  Read the skill file and the playbooks it lists,
  ```
  to:
  ```md
  Read the skill file, the Sub-agent Standard and the playbooks it lists,
  ```
- Change:
  ```md
  exactly one file, at the path the brief gives. Create
  ```
  to:
  ```md
  exactly one file, at the path the brief gives, and your own status file. Create
  ```
- Change:
  ```md
  **Your final message is the findings.** One section per
  ```
  to:
  ```md
  **Your final message is the findings.** It opens with three lines: **Result** (`done`, `partly done` or `blocked`), **Files changed**, and **Not done**, which names every piece of research nobody finished, with the reason, or says "none". Then comes one section per
  ```
- Change:
  ```md
  and pass each one only what that playbook says it gets.
  ```
  to:
  ```md
  and pass each one only what that playbook says it gets. Each takes one of your slots, and you never do its research yourself. If your brief leaves you no slot for one, end with the result `blocked` and say so.
  * **You may have no Agent tool.** Then end with the full brief of each agent you need now, and say that nesting is off. The main agent starts them and resumes you with what they return.
  * **You warn once.** If your brief holds an estimate and the status files of your run (yours, and those whose name starts with yours and a dot) first pass the standard's warning limit for it, send the standard's warning line to `main` with `SendMessage`, and carry on.
  ```

**Both `scope-narrow.md` and `scope-broad.md`**, with the same words in each (ADR 0009)
- Change:
  ```md
  per Output Type of the part, all at once in the background, on the Research Agent's own model.
  ```
  to:
  ```md
  per Output Type of the part, in the background, on the Research Agent's own model. Start as many at once as the Sub-agent Standard's ceilings and your slot budget allow, in run order, and each of the others as soon as a slot is free: you never do a researcher's work yourself. Divide the slots you have left among them as evenly as you can. When a type's playbook sets a tighter limit on agents, that limit wins, and Helpers count toward it.
  ```
- Change:
  ```md
  It gets only the part's question,
  ```
  to:
  ```md
  Beyond the standard's five parts, it gets only the part's question,
  ```
- Change:
  ```md
     You are a researcher for one part of a /cross-research run. You read no project file and write no file.

     - Question:
  ```
  to:
  ```md
     You are a researcher for one part of a /cross-research run.

     **Goal:** find sourced claims that answer this question for one Output Type.
     - Question:
  ```
- Change:
  ```md
     Rules:
  ```
  to:
  ```md
     **Files:** may edit: only your status file, <absolute path>. Read only: the Sub-agent Standard, <absolute path>. You read no project file and write no other file.

     **Rules you inherit** (from the scope playbook, unless a line names another source):
     - You are at depth <n> of <the standard's limit>, your slot budget is <n>, and your name is <name>. (from the Sub-agent Standard)
     - Never ask the user. (from the Research Agent)
     - Start Helpers only when the Sub-agent Standard says to split, such as for separate sub-questions. Each is a `general-purpose` agent on your model. Its Brief has these five parts and every rule here, each with its source. (from the Sub-agent Standard)
  ```
- Change:
  ```md
     Return, as Markdown:
  ```
  to:
  ```md
     **Already ruled out:** <for the extra researcher of step 14, the sources this part already cites; otherwise none>

     **Return**, as Markdown, with Claims to Queries as your findings:
     - Result: done, partly done or blocked.
     - Files changed: none.
  ```
- Change:
  ```md
     - Queries: every web query you ran, marked standard or extended.
  ```
  to:
  ```md
     - Queries: every web query you ran, marked standard or extended.
     - Not done: each piece of this you or a Helper did not finish, with the reason, or none.
  ```
- Change:
  ```md
  Merge two claims that say the same thing into one Finding with all their sources.
  ```
  to:
  ```md
  Merge two claims that say the same thing into one Finding with all their sources. Keep every `Not done` line of every agent you started, and count an agent that returned nothing as a whole piece not done. What no later step gets done goes in the report's first lines (step 17), with its reason. An Output Type left with no Finding keeps its section, which says so in one line.
  ```
- Change:
  ```md
  and it gets only the claims and their links,
  ```
  to:
  ```md
  and beyond the standard's five parts it gets only the claims and their links,
  ```
- Change:
  ```md
     You are the Link Checker for one /cross-research part. You read no project file and write no file.
  ```
  to:
  ```md
     You are the Link Checker for one /cross-research part.

     **Goal:** say for every link below whether its page says what its Finding claims.

     **Files:** may edit: only your status file, <absolute path>. Read only: the Sub-agent Standard, <absolute path>. You read no project file and write no other file.

     **Rules you inherit** (from the scope playbook, unless a line names another source):
     - You are at depth <n> of <the standard's limit>, your slot budget is <n>, and your name is <name>. (from the Sub-agent Standard)
     - Never ask the user. (from the Research Agent)
     - Start Helpers only when the Sub-agent Standard says to split, with all links of one Finding in one batch. Each is a `general-purpose` agent on your model. Its Brief has these five parts and every rule here, each with its source. (from the Sub-agent Standard)

     **Already ruled out:** none.

     **Return:** Result (done, partly done or blocked). Files changed: none. Your findings, as asked below. Not done: each link nobody opened, with the reason, or none.
  ```
- Change:
  ```md
  Remove every source that is not `ok`,
  ```
  to:
  ```md
  A link nobody opened is not `ok`. Remove every source that is not `ok`,
  ```
- Change:
  ```md
  17. **Return the part** in the Output Shape below, and go on to the next part of the brief.
  ```
  to:
  ```md
  17. **Return the part** in the Output Shape below, and go on to the next part of the brief. After the last part, write the report's first lines.
  ```
- Change:
  ```md
  * **One part**, in Markdown, in this order:
  ```
  to:
  ````md
  * **The report's first lines**, above the first part:

    ```md
    - **Result:** <done, partly done or blocked>
    - **Files changed:** <the path of the saved result, or none>
    - **Not done:** <each piece of research nobody finished: the part and Output Type, what, and why; or none>
    ```

    A point with a `No reliable source found` or `⚠ The brief lacked the facts needed` notice is not repeated here.

  * **One part**, in Markdown, in this order:
  ````
- Change:
  ```md
  - [ ] No project file was created, edited or deleted by you or your sub-agents.
  ```
  to:
  ```md
  - [ ] The report opens with `Result`, `Files changed` and `Not done`, and every `Not done` line from an agent below you was finished or is listed there.
  - [ ] No project file was created, edited or deleted by you or your sub-agents, except the saved result and each agent's own status file.
  ```

**Where plans 11 and 18 meet these edits**

| Text | What they change | What to do |
|---|---|---|
| Scope step 4, first sentences | 18.1 adds an exception for a type with a `## Researchers` section | Keep it. The ceilings and waiting apply to those researchers too. |
| Researcher prompt | 18.1 pastes the type's template and asks for camps | Keep both under **Goal**. |
| Camp Challenger prompt, new in 18.1 | A role between the researchers and the Link Checker | Give it the same **Files**, **Rules you inherit**, **Already ruled out** and **Return** lines. It keeps its own model. |
| `conjure-best-practices.md` (18.3) | At most 8 agents in a part, or 10 with the top-up | That tighter limit wins, and Helpers count toward it. |
| `SKILL.md` step 5, items 3 and 5, and `AGENT.md` item 5 | 18.4 adds the situation and the templates. 11.1 adds the `compare` mark. | Keep them in the items. Never put the caller's plan in a researcher's **Already ruled out**. |

### How out of scope
- Running `/cross-research`, in a Check, a demo or an Evidence run.
- A new agent type or a hook for research agents.



## Context
None.



## Other Specs
- ADRs 0008, 0009, 0018 and 0019.
- A status file that has said `running` for more than a day is from a run that crashed. The limit is only there so that such a file does not stay forever.
- `.cross-research/` gets its own `.gitignore`, because research also runs in projects whose `.gitignore` this plan does not change.
