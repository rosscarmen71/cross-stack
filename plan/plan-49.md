
# Plan: Tool to make a new blank survey

**id:** 49  ·  **Date:** 2026-12-11  ·  **Status:** done

>Note: all plans within a project must have a unique numeric `id`.

>Note: the `date` of the plan is the date that the plan was created by the user unless otherwise specified.

>Note: the status options are as follows:
* `writing in progress`: the plan is not completed being written, you are currently in the process of writing the plan or creating the demos and verification specifications.
* `draft`: the plan is done being written, but has not been approved to be acted upon yet.
* `approved`: the plan has been approved and may be acted upon.
* `queued`: the user asked to run it, and it has to wait for a plan it needs or for a plan being built that edits the same file.
* `in progress`: one or more agents (or a person) are currently working to fulfill the plan. 
* `paused`: the plan was previously `in progress`, however, progress has been put on hold for the time being. The plan has had some work towards it, but is not complete and is not currently being worked on.
* `done`: the plan has been fully executed and approved by the user as being completed, meaning that all of the requirements have successfully been met.
* `discarded`: the plan is no longer wanted. All progress towards the plan, user or agent wise should be halted and not resumed.

## Depends-on Plans
- none

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
A tool the user runs themselves, without Claude, that makes a new blank survey from `skills/cross-survey/templates/survey.html` (the edit mode) and opens it. This plan also settles where a saved survey is kept, under what name and in what format, because the other two tools and the skill depend on it.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." The user wants to start, edit and read surveys themselves, with no need for Claude.
- **Why this result:** the user gave no reason beyond the choices themselves; they took the recommended answer each time.
- **Why this approach:** the user gave two rules, the template is the edit mode and the tool works without Claude, and took every recommendation after that ("assume that I will say yes to all of your recommendations").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Opening a saved survey in edit mode: its own plan, [Plan: Tool to open a saved survey for editing](https://github.com/rosscarmen71/cross-stack/issues/158).
- Opening a saved survey as the email reads: its own plan, [Plan: Tool to open a saved survey as the email reads](https://github.com/rosscarmen71/cross-stack/issues/159).
- The `/cross-survey` skill and its playbooks (generate, change, combine, save): [Plan: The cross-survey skill](https://github.com/rosscarmen71/cross-stack/issues/160).
- Claude sending the email: the user copies the email text and sends it themselves.
- Replies: the skill stops once the survey is sent 🟡 (agreed, but unsure).
- `skills/cross-survey/SKILL.md` and its playbooks: plan 50 is being built and is never changed here. Its "until they exist" section (copy the template, set `STORE_KEY`, read drafts from Downloads, open with the system's open command) needs replacing once this tool and the edit tool both exist; that is noted on [Plan: Tool to open a saved survey for editing](https://github.com/rosscarmen71/cross-stack/issues/158).
- Surveys made before this plan (such as `survey/login.html` from plan 50's interim way): they keep their own copy of the old editor and work as they do today.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Anyone who installs cross-stack can run `new-survey <name>` in a terminal, on Mac, Linux or Windows with only Python 3 and a browser, and get `survey/<yyyy-mm-dd>-<name>.html` in the project's top folder: one blank survey, opened in the browser in edit mode, whose every edit is saved into that file as it is typed, and which never overwrites an existing survey.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-49/demos/01-new-blank-survey.html` (interactive-prototype, with `01-new-blank-survey.spec.md`): the terminal and browser side by side. `new-survey login` makes the file and opens it blank, with grey hints; typing saves into the file; a second survey is blank; a double-clicked file shows the "Changes here aren't saved" warning; subfolder, no project, no browser, no name and odd-name cases.
- `plan/plan-49/demos/02-what-new-survey-does.html` (decision-tree, with `02-what-new-survey-does.spec.md`): the 10 paths from the name given to what you get, each with its Given/When/Then.
- `new-survey login` run in a project makes `survey/<today>-login.html` in the project's top folder, also when run from a subfolder; outside any project it makes `survey/` in the current folder and prints a line saying so.
- With no name it asks "Name for the survey:"; an empty answer makes nothing and prints "No name given. Nothing was made."; a name with no letters or digits makes nothing and says so.
- The file name keeps only lowercase letters, digits and dashes: `"Login & 2FA?"` gives `<today>-login-2fa.html`. The name fills in nothing inside the survey.
- When `<today>-<name>.html` exists, the new file is `<today>-<name>-2.html`, then `-3`, and the existing file's bytes are unchanged.
- A tab opens in edit mode on the Subject line page within 3 seconds of Enter, on a normal laptop with nothing else running.
- The new survey has the pages Subject line, Opening, How to answer, The project in short, Part 1, question 1, Anything else?, About you (optional), Sign-off and Preview email. Every `<…>` box of the template is empty with its words as a grey hint; the template's ready-made wording stays as text; there is no example picture and no example wording options.
- Typing in the tab the tool opened is in the survey's file at once, with no Save button: close the tab, open the file again, and the text is there. The top bar has no "Save draft to file" or "Load draft from file" button.
- A new survey never shows text from any older survey.
- Preview email and Copy email text never contain grey hint text.
- A survey file double-clicked in Finder (or opened from disk in any browser) shows "Changes here aren't saved. To edit it, open it with the edit tool." on top.
- When no browser can be opened, the file is still made and the tool prints its path and how to open it.
- One survey is one `.html` file, with its pictures inside it. In a project, `git status` lists it as a new untracked file; nothing adds `survey/` to an ignore list.
- It works with no internet, no account and no Claude, using only Python 3's standard library and a browser, on macOS, Linux and Windows.
- If it stops partway (an error, or Ctrl-C), no half-made file is left in `survey/`.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
none

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- No `new-survey` command exists. `tools/` holds `show-plan`, `show-layer`, `show-prototype`, `pr-watch`, `plan-waits` and `run-questions`, each a Python 3 script run through an alias the README sets up.
- `skills/cross-survey/templates/survey.html` is not on `main`: it is an untracked file in the user's folder, and plan 50's Plan Branch has a byte-for-byte copy of it (its E1). This plan takes the user's folder copy as its starting point.
- The template keeps edits in the browser (`localStorage` under `STORE_KEY`, `const STORE_KEY='survey-draft-CHANGE-ME'`), so every survey with the same key shows the same draft, and the file on disk never changes when the user types.
- Its top bar has "Save draft to file" (downloads `<subject>.json`) and "Load draft from file".
- Its blank content is literal text: `Survey: <what you are asking about>`, `<Who you are, …>`, `<The question>`, `<Option a>` and so on, which go out in the email if not typed over.
- It ships an example picture (`FIGURES.example`) and example wording and picture options for question 1 (`OPTIONS.q1`).
- Nothing serves a survey so that typing reaches its file, and nothing warns that a survey opened from disk does not save.
- The README's tools tree and its "Commands you run in your own terminal" section do not list `new-survey`, and there is no `docs/new-survey.md`.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **A small local server writes survey files:** today nothing runs. After: `new-survey` starts a survey server on this computer (only reachable from it, like the Plan View's) if one is not running, and leaves it running; it writes only `.html` files in a `survey/` folder, and only when the page proves it was opened by the tool.
- ⚠ **The template itself changes:** today it saves into the browser and has the draft buttons. After: it saves into its own file when opened by the tool, shows the warning when opened from disk, has no draft buttons, starts with empty boxes and grey hints, and has no example picture or options. Surveys already made keep their own old copy.
- **A new command:** today there is no way to start a survey without Claude. After: `new-survey <name>` makes `survey/<yyyy-mm-dd>-<name>.html` and opens it, ready to edit.
- **Typing is saved into the file:** today edits live in the browser until "Save draft to file" downloads a copy. After: what you type is in the file at once.
- **Opening a survey from disk:** today a double-clicked survey edits as normal, kept in the browser. After: it shows "Changes here aren't saved. To edit it, open it with the edit tool." and keeps nothing.
- **README and docs:** today no entry. After: the tools tree, a `new-survey` section with set-up for macOS, Linux and Windows, and `docs/new-survey.md`.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- `skills/cross-survey/templates/survey.html` is the edit mode. (from initial request)
- This plan builds the editing that saves into the file as the user types; the plan for [Plan: Tool to open a saved survey for editing](https://github.com/rosscarmen71/cross-stack/issues/158) reuses it. (decided by Claude, from Q9; the user agreed in the read-back)
- The tool works without Claude. (from initial request)
- `tools/new-survey`, a Python 3 script using only the standard library, run through an alias as `show-plan` is; the README gives the line for zsh, bash and Windows PowerShell. (Claude's recommendation, your standing yes)
- **One survey server for every survey** (decided with /cross-design: a server per tab was the other shape, and it cannot reopen a closed tab): `skills/cross-survey/tools/serve-survey.py`, started by `new-survey` when none is running and left running, like the Plan View server. The edit tool (plan for [Plan: Tool to open a saved survey for editing](https://github.com/rosscarmen71/cross-stack/issues/158)) only has to start it and open a URL. (your standing yes)
- The server listens on 127.0.0.1 only, makes a secret token each time it starts, and puts it in the URL it opens; a save without the token is refused. It saves only `*.html` files directly inside a folder named `survey/`, given by absolute path. (your standing yes)
- A save sends the survey's content; the server replaces only the `const SURVEY=…;` statement in the file and leaves every other byte, so a `// Sent:` line, `FIGURES` and `OPTIONS` stay. It writes a temporary file beside it and renames it over the old one, so a file is never half-written. (your standing yes)
- The editor knows it was opened by the tool when the server answers it with the token; otherwise it shows the warning and saves nothing. It no longer uses `localStorage` or `STORE_KEY`. (your standing yes)
- The grey hints live in one table in the editor's layout part, keyed by field (subject, a text page's body, a question's title, background, options, follow-up, source), using the template's `<…>` words without the brackets. The `SURVEY CONTENT` block of the template holds empty strings for those fields. Claude's skill still fills that block as before. (your standing yes)
- `new-survey` makes a survey by copying the template byte for byte; the template's own content is the blank survey. "In a project" means inside a git repository, found with `git rev-parse --show-toplevel`; with no `git` it counts as outside any project. The date is the computer's local date. (your standing yes)
- It opens the browser with Python's `webbrowser`; if that fails, it prints the path and "Open it with: <the command>". (your standing yes)
- **Non-negotiable:** making a survey never writes over an existing file. **Verify by:** the user's own use.
- **Non-negotiable:** the server answers only on 127.0.0.1, refuses any save without its token, and writes nothing but `*.html` files directly in a `survey/` folder. **Verify by:** the user's own use.
- **Non-negotiable:** a stop partway (an error or Ctrl-C) leaves no half-made or half-written survey file. **Verify by:** the user's own use.
- **Non-negotiable:** only Python 3's standard library and a browser; no install step beyond the alias. **Verify by:** the user's own use.
- No Checks, judges or skill runs: the user builds plans in this repo without verification unless they ask.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157
- [map] Map: cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/156
- [words] "Survey" means the thing sent out, never the replies that come back.
- [words] "Save" means keeping the survey that was sent out, not the answers that come back.
- [scope] Who answers a survey: anyone, experts or people who use the user's work; the skill works the same for both.
- [scope] Only the user, or a map ticket, opens /cross-survey. No other skill offers it or creates a survey.
- [scope] Combine builds one survey from parts of two or more existing surveys (as written to send, never filled-in replies).
- [privacy] The repo is public.
- [demos] The user wants an HTML page that draws every round of questions, as stories of what they see.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



- [answers] From the demos on, the user said: "assume that i will say yes to all of your recomendations". Every choice after that marked "your standing yes" is Claude's recommendation, taken on that word.
- [order] Plan 50 lists plan 49 in its Depends-on Plans, so plan 49 must not wait for plan 50: it adds the template to `main` itself, changed. Plan 50's branch then takes `main`'s template when it takes in `main`.
- [what, round 1] Who runs it: anyone who installs cross-stack, on Mac, Linux or Windows, with only Python 3 and a browser (Q2 B).
- [what, round 1] Where surveys live: a `survey/` folder in the project, beside `plan/` (Q3 A). Not kept out of git: it shows as new, and the user chooses whether to commit it, like `plan/` (Q3b A). From a subfolder it still goes to the project's top folder; outside any project, `survey/` in the current folder, and it says so (Q11 A).
- [what, round 1] One saved survey is one `.html` file with its pictures inside; double-clicking opens it in the browser (Q4 A).
- [what, round 1] Edits are saved into the survey's file as the user types; there is no Save button (Q5 A).
- [what, round 1] A blank survey has the template's pages (Opening, How to answer, Part 1 with one question, Anything else?, About you, Sign-off), every box really empty with a grey hint that vanishes, and no example picture or example wording options (Q6 B, Q6b yes).
- [what, round 1] The user starts it with a short name, `new-survey login`, which makes `survey/<yyyy-mm-dd>-login.html`. No name given: it asks for one. Name taken: `…-login-2.html`. It never writes over a survey (Q7 A).
- [what, round 2] Right after it is made, it opens in the browser, ready to edit (Q8 A), and typing in that first tab is saved into the file from the first keystroke; the edit-tool plan only adds opening a survey you already have (Q9 A).
- [what, round 2] A survey double-clicked in Finder opens with a warning on top: "Changes here aren't saved. To edit it, open it with the edit tool." (Q10 A).
- [what, round 2] The name only names the file, made of letters, digits and dashes (`"Login & 2FA?"` → `2026-12-11-login-2fa.html`); the subject line stays blank (Q12 A).
- [what, round 2] Never: writes over an existing survey; shows text from an older survey; sends a grey hint in the email text; needs the internet, an account or Claude; leaves a half-made file behind (Q13, all five).
- [what, round 2] No browser can be opened: it makes the file anyway and prints how to open it (Q14 A).
- [what, round 2] Done within 3 seconds of Enter: the file exists and the tab is open on the subject line, on a normal laptop (Q15).
- [what, demos] Ready-made wording in the template stays as text ("Which would you choose?", "Why?", "Other / it depends: ______", the "Anything else?" question, the "About you" bullet, "Thank you very much for your time."); only the `<…>` boxes start empty with grey hints. (Claude's pick, approved with the demos)
- [what, demos] The top bar has no "Save draft to file" or "Load draft from file" button: saving is automatic. (Claude's pick, approved with the demos)
- [what, demos] A blank survey keeps the template's "The project in short" page. (Claude's pick, approved with the demos)

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 49.1 | An editor that saves into its file | Open a survey through the survey server and see every keystroke land in the file; open it from disk and see the warning | `plan/plan-49/task-1.md` | `skills/cross-survey/templates/survey.html`<br>`skills/cross-survey/tools/serve-survey.py` |  | no |
| 49.2 | The `new-survey` command | Type `new-survey login` and get a blank survey, open and saving, as demos 01 and 02 show | `plan/plan-49/task-2.md` | `tools/new-survey`<br>`README.md`<br>`docs/new-survey.md`<br>`docs/README.md` | 49.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-11: queued until plan 50 is done, which is being built and also edits `README.md`.
- 2026-12-11: plan 50's PR #165 was merged and plan 50 marked done; plan 49 started.
- 2026-12-11 · Plan Branch `cross/plan-49` made from origin/main at 1ce2751, whose template is byte-for-byte the user's copy, so Task 49.1's copy step is already done. No verification in this run, at the user's request: no Checks, no judges, no `checks` or `verification` entries.
- 2026-12-11 · Queue: E1 writes the glossary entry "Survey" beside T1; T2 waits for T1; E2 ships the Plan PR.
- 2026-12-11 · E1 done: GLOSSARY.md already had a Survey entry from the cross-survey Map (09c23df); it was replaced in place with plan 49's text, word for word, at d38c0f6. No decision records.
- 2026-12-11 · T1 done: Task 49.1's blank template with grey hints and the survey server, PR #166 merged into the Plan Branch at ec5739a (Hands-off, unverified). The server keeps its port, token and pid in `~/.local/state/cross-survey/server.json` (`%LOCALAPPDATA%` on Windows), port 8785 then up to 20 more; `serve-survey.py <abs path> --no-open` prints the edit URL as its first line and reuses a running server, which Task 49.2 should use. Not done: "+ Add a question" and "+ Add a section" still insert "New question" and "Option 1" as real text. `skills/cross-survey/SKILL.md` still tells Claude to set `STORE_KEY` (now unused and harmless), left to the edit-tool plan (issue 158).
- 2026-12-11 · the Execution Agent handed over after T1
- 2026-12-11 · T2 done: `tools/new-survey`, the README's tools tree and `new-survey` section (zsh, bash, PowerShell), `docs/new-survey.md` and a line in `docs/README.md`; PR #167 merged into the Plan Branch at e92f0e8 (Hands-off, unverified at the user's request; PR Review ok after 2 send-backs, which removed an unrequested `--no-open` option and unproven claims). Choices: names cut to 80 characters, accents folded to base letters, unquoted words joined, the edit address printed when no browser opens, `python` on Windows, the server detached on Windows, SIGTERM handled like Ctrl-C. Tried by hand only: typing in a real tab was not tried, and a headless browser stood in for a real one. A hand trial briefly made `survey/2026-12-11-gym.html` in the user's folder; it was deleted.
- 2026-12-11 · Closing: E1, T1 and T2 done (PRs #166 and #167 merged into the Plan Branch, Hands-off); E2 ships the Plan PR. No Checks or judges ran, at the user's request: only the PR Reviews. Left open: "+ Add a question" and "+ Add a section" insert real text; `skills/cross-survey/SKILL.md` still mentions `STORE_KEY` (issue 158); the Windows set-up and a real Ctrl-C were not tried.


## New Words And Decisions

### Glossary: Survey (new)

**Survey**:
The questions sent to people for their answers: an opening, numbered questions with background and options, and a sign-off, kept as one file. Never the replies that come back.
_Avoid_: questionnaire, form, poll


>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
