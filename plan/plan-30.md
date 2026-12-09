
# Plan: The research report page

**id:** 30  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Goal
When you ask for research yourself (`/cross-research`, `find-best-practice` or `research-options`), the finished report reaches you two ways. The chat gives the key points, which make sense on their own and end with a link. A drawn page opens by itself in the browser with the full report: camps side by side, each with a drawing that shows how it works, and comments on your idea beside the question they're about. The page is kept only if you say "save that", at any time in the chat. When another skill asks for research, it still gets only the text. Research stays switched off, and this plan lists every place that says so.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** the user finds drawn HTML pages far easier to follow than text, and with text alone would have a hard time understanding a report. Plan 27 writes everything a report says as text, and this plan decides how the user reads it.
- **Why this result:** the same reason: a drawn page is what the user understands best, so the full report is always a page, and the chat stands on its own for acting quickly. The user accepted every other recommendation in this plan without adding reasons.
- **Why this approach:** one fixed look, so the user learns where everything is once. Proven with sample reports, because research stays switched off until the user says it is ready.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- What a report says and its order. Plan 27 owns them, and the only change is the drawing at the top of each camp.
- Running research for real, in tests or anywhere else, and switching research on or offering it. The list of places that say it is off is kept in this plan, and nothing on it changes.
- A page that opens at the start and fills in while research runs. The user chose a page that opens when it is done.
- How the best guide for a tool is found ([Map: Research that finds the gold-standard guide](https://github.com/rosscarmen71/cross-stack/issues/60)), and how a map's research goes into its ticket ([Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95)).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Old Checks that expect the whole report pasted into the chat (in `test/plan_1/`, `test/plan_5/` and `test/helpers/research_report.py`) may be changed to expect the key points and the link. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
When you ask for research yourself, the chat gives the key points, which make sense on their own and end with the page's link and whether the report is saved. The full report opens by itself as one drawn page when the research is done: everything the text says, in the same order, with camps side by side and drawn, and your idea commented on in the margin. It is kept only if you say "save that", at any time in the chat. Another skill still gets only the text. Research stays switched off, and every place that says so is listed.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-30/demos/01-report-page.html` (+ `.spec.md`): the page itself in 6 cases (login with your idea, a tiny fact, brainstorming, choosing a way, nearly everyone agrees, hardly anyone wrote about it) and a run that stopped partway. Made with the interactive-prototype playbook.
- `plan/plan-30/demos/02-pretend-chats.html` (+ `.spec.md`): 9 pretend chats showing what the chat says, when the tab opens, "save that" later, and another skill asking with no page. Made with the interactive-prototype playbook.
- `plan/plan-30/demos/03-when-research-finishes.html` (+ `.spec.md`): a tree of who asked, whether it finished, what kind and whether you saved, with 10 paths and one behavior each. Made with the decision-tree playbook.
- `plan/plan-30/demos/04-before-and-after.slides.html` (+ `.spec.md`): today's pasted text against the chat plus the page, what stays the same, and every place that says research is off. Made with the slides playbook.
- Every report a person asks for (`/cross-research`, `find-best-practice`, `research-options`) opens a page by itself when it finishes, one-fact answers included. Nothing opens before then.
- When another skill asks for research, no page opens and it gets the text only.
- The chat message alone says what to follow and why (when brainstorming, which directions there are and why), and ends with the page's link and whether it is saved.
- The page says exactly what the text report says, in the same order. It leaves nothing out and adds nothing.
- The camps of a disagreement sit side by side, each starting with a drawing of the same kind. Each comment on your idea sits beside the question it is about. Official rules sit apart from advice. Guesses and things that are only similar are labelled and look different from facts. Every source shows its date, and old ones are marked. Nothing is folded away.
- An unsaved page is written only to the computer's temp folder. "Save that" at any time in the same chat writes `research/<nn>-<slug>.md` and `research/<nn>-<slug>.html` side by side, and neither shows in `git status`.
- A run that stops partway still opens a page. The page and the chat both name the missing part and say to ask again.
- A second request in the same chat opens its own tab. A request mixing kinds gives one page.
- The page is one file that works with no internet and loads nothing from elsewhere. In a narrow window, camps and margin comments stack and nothing is cut off.
- The list of every place that says research is off is in this plan's `current delta` and in demo 04, slide 6. Nothing on it is changed.
- No demo, test, Check or build step runs or offers research.
- **Must-have 2 · The page says exactly what the text says.** No sentence or source is missing, and nothing is added apart from drawings and labels. **Verify by:** on each of the 7 sample reports, every sentence and source link of the text is found on the page, and every sentence on the page is found in the text.
- **Must-have 3 · Another skill never gets a page.** It gets the Research Agent's text unchanged. **Verify by:** a pretend call with a `Caller:` line writes no page file and opens nothing, and the text returned equals the agent's text.
- **Must-have 4 · Nothing lands in the project unless the user says save, and a saved report never reaches GitHub.** No tracked file changes to make that so. **Verify by:** in a throwaway git project, an unsaved run leaves `git status --porcelain` empty. After "save that" the 2 files exist, `git status --porcelain` is still empty, and no tracked file changed.
- **Must-have 5 · The chat message makes sense alone.** It says what to follow and why (when brainstorming, which directions and why), and ends with the link and whether it is saved. **Verify by:** the chat message for each of the 7 sample reports has those parts, and a judge who never opens the page can say what to follow and why.
- **Must-have 6 · The page works with no internet.** **Verify by:** the page has no `http` or `https` address it loads, and with the network off it looks the same as its screenshot.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Plan 27 first.** This plan starts from the research skills as plan 27 leaves them: `find-best-practice` and `research-options` exist, every report is written in the agreed order, and saved reports go in `research/`, which `.git/info/exclude` hides. Plan 27 is being built now and is not in main yet.
- **The chat gets the whole report.** `skills/cross-research/SKILL.md` step 7 says "Paste its final message unchanged… Never summarise, shorten or reword it", for a person as well as for a skill. There are no key points, and nothing ends with a link or says whether the report is saved. `agents/cross-research-chef/AGENT.md` says its final message is the findings, passed on unchanged.
- **No page.** Nothing turns a report into a page or opens one. The closest existing pieces are `tools/show-plan` and `tools/show-prototype`, which open a page in the browser using Python's standard library only, and the Plan View and Layer View.
- **Saving is decided up front.** `Save:` is set when you ask (step 1 and the brief's item 4), and only the Research Agent writes the one `.md` file. Saying "save that" after reading does nothing today, and there is no `.html` beside the `.md`.
- **A run that stops partway** today ends with a question to the user, or as an incomplete brief that is started again (step 6). Nothing shows what was finished with the missing part marked.
- **The small skills** (plan 27) return the same findings as `/cross-research`, so they also paste the whole report and open nothing.
- **A drawing for each camp** is not in plan 27's text: each camp's text starts with "how it works". The page draws that part, and adds nothing to it.
- **Guides and old Checks** that describe or pin the report as pasted text: `README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/architecture.md`, `.claude/skills/verify-cross-skills/features/research-reports.md`, `test/plan_1`, `test/plan_5` and `test/helpers/research_report.py`. Which lines still say so is checked against main once plan 27 is in.
- **Every place that says research is off** (found 2026-12-09, read-only):
  - Skills and rules: `rules/cross-doors.md` L33 (never offer it), `skills/cross-prototype/SKILL.md` L24 ("Never run or offer", with no "until ready" exit), `skills/cross-map/playbooks/research.md` L3 (the "Switched off" note) and `skills/cross-map/SKILL.md` L59, which points to it.
  - Stand-in wording: `skills/cross-plan/SKILL.md` L26 ("Until `/cross-research` exists, research is a `general-purpose` sub-agent"), held in place by `test/plan_2/test_plan_level.py` L25–34, `test/plan-2-coverage.md` L30 and the fixture `test/fixtures/plan-3/baseline/skills/cross-plan/SKILL.md` L25.
  - Guides: `README.md` L226 (describes the switch).
  - Outside the project, in Claude's saved notes for this project: `memory/no-cross-research-until-finished.md` and its line in `memory/MEMORY.md`.
  - Plans that carry the rule into their builds: 19 (task 3, task 5), 21, 23 (must-have 6), 26 (task 1 keeps the stand-in line), 27 (must-have 1).

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## How 
- **One fixed page.** Every Report Page has the look of demo 01. It is made like the decision-tree demos: one template file with all its CSS and JavaScript inline, where only a data block is filled in. A small script (Python standard library only, like `tools/show-plan`) reads the report text and fills the block, so the page cannot say something the text does not. Nothing on the page loads from elsewhere.
- **Who draws what.** The Research Agent writes each camp's drawing while it writes the report, as a short plain-text block (its kind, such as steps or a tree, and its items) that the script draws. It shows only what that camp's "how it works" says, and reads sensibly in the saved `.md` too. Every camp in one disagreement gets the same kind of drawing.
- **Who makes the page.** The skill you typed (`/cross-research`, `find-best-practice` or `research-options`) makes the page from the Research Agent's text, writes it to the computer's temp folder, opens it, and gives the key points in the chat. When another skill asked, none of that happens, and the text is returned as today.
- **Saving.** Saying "save" when you ask still works. "save that" at any later point in the same chat writes the text and the page side by side in `research/`, using plan 27's numbering and its `.git/info/exclude` line.
- **Old Checks** that expect the whole report pasted into the chat are changed to expect the key points and the link. No other old Check is loosened.
- **Proof while research is switched off:** 6 hand-written sample reports in plan 27's layout (the 6 demo cases), plus one that stopped partway. Each is turned into a page, opened in a real browser and screenshotted against demo 01. A Check finds every sentence and source of the text on the page, and nothing else apart from drawings and labels. Pretend chats check the chat message and "save that". Two judges on different models score whether each page can be followed without the text, and the user reads the results. Real runs (3 requests per skill, two judges, read by the user) wait until the user says research is ready.
- **A new word:** Report Page, the drawn page of one research report. It is written in this plan, and goes into `GLOSSARY.md` only when the plan is merged.
- **Each Task updates its own part** of the guides.
- **Must-have 1 · Research is not run or offered.** No test, Check or build step runs `/cross-research`, `find-best-practice` or `research-options`. **Verify by:** a search of the build's tests, Checks and transcripts finds no such run.
- **Must-have 7 · What a report says, and its order, are plan 27's, unchanged.** The only change allowed to plan 27's layout files is the drawing added to each camp. **Verify by:** a Check compares plan 27's layout files and method steps before and after this build.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: The research report page: https://github.com/rosscarmen71/cross-stack/issues/99
- [map] What does a research report with camps look like?: https://github.com/rosscarmen71/cross-stack/issues/53
- [map] Are best and standard practice one thing?: https://github.com/rosscarmen71/cross-stack/issues/52
- [map] How do the small research skills work on their own?: https://github.com/rosscarmen71/cross-stack/issues/56
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: Research: https://github.com/rosscarmen71/cross-stack/issues/98
- [order] Built once plan 27 (Plan: Research) is in main. Plan 27's file paths are checked against main first.
- [id] This plan was started as plan 28, and moved to 30 because the /cross-plan chat also took 28.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | Sub-plan | File scope | depends-on | Parallel |
|----|-------|----------|------------|------------|----------|
| 30.1 | Each camp gets a drawing | `plan/plan-30/task-1.md` | `skills/cross-research/source-rules.md`<br>`skills/find-best-practice/template.md`<br>`skills/research-options/template.md`<br>`skills/cross-research/playbooks/templates/`<br>`test/plan_30/` |  | no |
| 30.2 | The Report Page | `plan/plan-30/task-2.md` | `skills/cross-research/report-page/`<br>`test/plan_30/`<br>`test/fixtures/plan-30/` | 30.1 | no |
| 30.3 | Chat, opening and saving | `plan/plan-30/task-3.md` | `skills/cross-research/SKILL.md`<br>`agents/cross-research-chef/AGENT.md`<br>`skills/find-best-practice/SKILL.md`<br>`skills/research-options/SKILL.md`<br>`test/plan_1/`<br>`test/plan_5/`<br>`test/helpers/research_report.py`<br>`test/plan_30/`<br>`README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`docs/architecture.md`<br>`.claude/skills/verify-cross-skills/features/research-reports.md` | 30.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
