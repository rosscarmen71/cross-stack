# Plan: Tool to open a saved survey as the email reads

**id:** 52  ·  **Date:** 2026-12-11  ·  **Status:** in progress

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
- plan 49 (Tool to make a new blank survey): its survey server, template and `new-survey` are what `read-survey` opens surveys with.
- plan 51 (Tool to open a saved survey for editing): its file-version check keeps the read view current, and `read-survey` finds surveys with the code `edit-survey` uses.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
A tool the user runs themselves, without Claude, `read-survey <name>`, that opens a saved survey in read mode: no editing controls, just the email as the people it goes to will read it, with "Copy email text" and "Download all pictures" to send it. It never changes any file.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." The user wants to open a saved survey "in non-edit mode so in the format that you would actually like send in an email or something", without Claude.
- **Why this result:** the user took every recommendation ("assume that i say yes to all of your recomendations"), with no reasons beyond that.
- **Why this approach:** the same standing yes.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Editing a survey: plan 51's `edit-survey`. The read view only names it.
- Making a new blank survey: plan 49.
- Claude sending the email: the user copies the email text and sends it themselves.
- Replies: the skill stops once the survey is sent 🟡 (agreed, but unsure).
- Changing `/cross-survey`: only the user opens the read view; the skill's steps stay as plan 51 leaves them.
- Moving an old-editor survey to the new editor: only `edit-survey` does that.
- Seeing how a particular mail app (Gmail, Outlook) will draw it: the read view shows the email the way the survey's own Preview does.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.

## Final State
Anyone who installs cross-stack can run `read-survey <word>` in a terminal, on Mac, Linux or Windows with only Python 3 and a browser, and get the saved survey open as the email reads within 3 seconds: subject line, every page and question kept in, tick boxes, answer boxes and pictures, and nothing to edit. "Copy email text" and "Download all pictures" work as in edit mode. The view keeps in step with its file, shows when it was sent, reads old-editor surveys and surveys outside `survey/` as they are, and never changes a file.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-52/demos/01-read-saved-survey.html` (interactive-prototype, with `01-read-saved-survey.spec.md`): terminal and browser side by side through nine stories: open by name, several match, no name, no match, edited while you read, already sent, old-editor survey, file in Downloads, no browser.
- `read-survey login` opens the one survey whose file name contains "login" (ignoring case) in read mode within 3 seconds of Enter on a normal laptop with nothing else running; it prints "Opened <path> to read."
- The read view shows exactly what the survey's "Preview email" shows in edit mode, from the same content: the subject line, then every page, section and question that is ticked "Include this in the survey", in order, with its pictures, `[ ]` options, answer boxes, follow-ups and sources. Pages and options that are not ticked are not shown.
- The read view has no box to type in, no sidebar of pages, no add, delete, move or upload buttons, and no "Save draft" or "Load draft". Its only buttons are "Copy email text" and "Download all pictures", which do what they do in edit mode; "Copy email text" gives the same text, byte for byte, as in edit mode.
- A line on top reads "Read only. To change it, run edit-survey <name>." with the survey's own name.
- Matching, lists and where it looks are as `edit-survey`'s: two or more matches give a numbered list and "Which one? (1-n):"; no word lists every survey in `survey/`, newest first; no match prints "No survey matches "<word>"." with the list and opens nothing; an empty or out-of-range answer opens nothing and says so.
- A full path to any survey file opens it, inside a `survey/` folder or not (for example `~/Downloads/pricing.html`), with no offer to copy it; a file that is not a survey prints "<path> isn't a survey." and opens nothing.
- With the read view open, a change to its file (an `edit-survey` tab, Claude, a text editor) shows in the view within 2 seconds with "Updated: this survey was changed." for a few seconds.
- A survey whose block starts with `// Sent: <date>` shows "Sent on <date>." on top.
- An old-editor survey (it has `STORE_KEY`) is shown in read mode from its file's content, with "This survey uses the old editor. edit-survey <name> moves it to the new one." on top; its file is not changed.
- The file deleted or renamed while open: "This survey's file is gone." on top, and the view keeps what it last showed. The survey tool not running while a view is open: "The survey tool stopped. Run read-survey <name> to see changes." on top.
- No browser can be opened: it prints the link and which survey it shows.
- A read view cannot save: the server refuses every save that comes with a read link's key.
- It changes no file at all; it needs no internet, account or Claude, only Python 3's standard library and a browser, on macOS, Linux and Windows.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.

## Skill Runs
none

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.

## Current Delta
- No `read-survey` command exists. Plan 49 (being built) adds `tools/new-survey`, `skills/cross-survey/tools/serve-survey.py` and the saving editor; plan 51 (approved, not built) adds `tools/edit-survey`, the file-version check and the "Updated" note.
- The template's edit mode already has "Preview email" (the `preview()` view), "Copy email text" (`toText()`) and "Download all pictures"; nothing opens a survey straight into that view with the editing controls gone.
- The survey server opens surveys only for editing, with one token that allows saves, and only for files in a `survey/` folder; it has no link that shows a survey but cannot save it, and none for a file outside `survey/`.
- An old-editor survey's own editor knows nothing of read mode; only `edit-survey` rewrites it.
- The README and `docs/` have no `read-survey` entry.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.

## What Changes From Before
- ⚠ **The survey server shows files outside `survey/`:** today it serves only surveys in a `survey/` folder. After: `read-survey` can have it show any survey file it is given, read only; saving is still only in `survey/`.
- ⚠ **The server lays old-editor surveys into the current layout when it shows them:** in memory only, for the read view; the file stays as it is.
- **A new command:** `read-survey <word>` opens a saved survey as the email reads.
- **A read mode in the survey page:** the email only, with "Copy email text" and "Download all pictures", a "Read only" line, and the Updated, Sent, old-editor, file-gone and tool-stopped notes.
- **README and docs:** the tools tree, a `read-survey` section, and `docs/read-survey.md`.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.

## How 
- `skills/cross-survey/templates/survey.html` is the edit mode. (from initial request)
- The tool works without Claude. (from initial request)
- **One page, two modes** (decided by Claude, a small design choice with one clearly right way): the read view is the same `survey.html`, drawn in read mode, not a second page or an exported file. It draws only what `preview()` draws, and its "Copy email text" and "Download all pictures" call the same code as edit mode, so what you read is what you send. (your standing yes)
- `tools/read-survey`, a Python 3 script using only the standard library, run through an alias as `new-survey` and `edit-survey` are; the README gives the line for zsh, bash and Windows PowerShell. It finds surveys with the same code `edit-survey` uses, not a copy of it. (your standing yes)
- The tool starts the survey server if it is not running, asks it for a read link for the file, and opens that link. A read link carries a key that lets the page fetch that one survey and its version and nothing else; the server refuses any save made with it. The edit token is never in a read link. (your standing yes)
- The server serves a read link for any `*.html` file `read-survey` names that has a `SURVEY CONTENT` block, wherever it is; files outside `survey/` are never saved to. (your standing yes)
- An old-editor survey (its block has `STORE_KEY`) is shown by laying its `SURVEY`, `FIGURES` and `OPTIONS` into the current template in memory; its file is never rewritten. The editor already reads both survey forms (plan 51.1). (your standing yes)
- The read view keeps current with plan 51's once-a-second version check: a new version redraws the email and shows "Updated: this survey was changed." The file-gone and tool-stopped notes come from the same check. (your standing yes)
- "Sent on <date>." comes from the `// Sent: <YYYY-MM-DD>` first line of the block, as in edit mode. (your standing yes)
- **Non-negotiable:** `read-survey` and the read view change no file, and a read link can never save. **Verify by:** the user's own use.
- **Non-negotiable:** the read view's email and its "Copy email text" are the same as edit mode's "Preview email" and "Copy email text" for the same file. **Verify by:** the user's own use.
- **Non-negotiable:** only Python 3's standard library and a browser; no install step beyond the alias. **Verify by:** the user's own use.
- No Checks, judges or skill runs: the user builds plans in this repo without verification unless they ask.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.

## Context
- [map] Plan: Tool to open a saved survey as the email reads: https://github.com/rosscarmen71/cross-stack/issues/159
- [map] Plan: Tool to open a saved survey for editing: https://github.com/rosscarmen71/cross-stack/issues/158
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157
- [map] Plan: The cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/160
- [words] "Survey" means the thing sent out, never the replies that come back.
- [scope] Only the user, or a map ticket, opens /cross-survey. No other skill offers it or creates a survey.
- [privacy] The repo is public.
- [demos] The user wants an HTML page that draws every round of questions, as stories of what they see.
- [answers] At the start of this chat the user said: "ausume that i say yes to all of your recomendations" (probably "assume"). Every choice marked "your standing yes" is Claude's recommendation, taken on that word.
- [what] The command is `read-survey`, after the ticket's "read mode". (your standing yes)
- [what] Finding a survey works as `edit-survey`'s does, so the two commands feel the same. (your standing yes)
- [what] The view is the email only, with "Copy email text" and "Download all pictures", because those are what you need to send it; a "Read only" line names `edit-survey`. (your standing yes)
- [what] It keeps in step with the file, so it can sit beside an edit tab as a live preview. (your standing yes)
- [what] Old-editor surveys and files outside `survey/` are read as they are: reading changes nothing, so there is nothing to move or copy. (your standing yes)
- [what] One demo, the stories prototype; a decision tree would show the same few paths again. (your standing yes)
- [order] Plan 49 is being built and cannot be changed; this plan changes its server and template after plans 49 and 51.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 52.1 | Read mode in the survey page and server | Open a survey's read link and see the email only, kept current, with the Read only, Sent, old-editor, file-gone and tool-stopped notes | `plan/plan-52/task-1.md` | `skills/cross-survey/templates/survey.html`<br>`skills/cross-survey/tools/serve-survey.py` |  | no |
| 52.2 | The `read-survey` command | Type `read-survey login` and read it as the email, as demo 01 shows | `plan/plan-52/task-2.md` | `tools/read-survey`<br>`tools/edit-survey`<br>`tools/new-survey`<br>`README.md`<br>`docs/read-survey.md`<br>`docs/README.md` | 52.1 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-11: queued until plans 49 and 51 are done in main.
- 2026-12-11: build started on `cross/plan-52` from main b7d224d, without verification at the user's request (no Checks, judges or test runs); queue T1 → T2 → ship. Mode Hands-off.
- 2026-12-11: T1 (52.1) merged into `cross/plan-52` at bf243a5 via PR #174, unverified. Read links are `serve-survey.py <path> --read`, keyed per file (HMAC of the server token), and refuse every save; the server lays the file's block into the current template in memory and tells the page it is in read mode. Server PROTOCOL went 2 → 3, so an older running server is not reused. Tried by hand in headless Chrome: read view and Copy text match edit mode, every note shows, files unchanged, edit mode still saves.
- 2026-12-11: for T2: get the read link from `serve-survey.py <abs path> --read --no-open` (URL on the first stdout line); the page names `read-survey <name>` / `edit-survey <name>` from the file name without .html.
- 2026-12-11: T2 (52.2) merged into `cross/plan-52` at 30fb0df via PR #175, unverified. `read-survey` loads `edit-survey` as a module and reuses its finding code (no new shared file); `new-survey`'s server start takes `read=True`; README section with zsh, bash and PowerShell aliases, and `docs/read-survey.md`. Tried by hand: opens in 0.2 to 0.5 s, lists, no match, paths outside `survey/`, not-a-survey, no browser, files unchanged. Not tried: Windows, Linux.
- 2026-12-11: closing: T1, T2 done and merged into `cross/plan-52` (PRs #174, #175), both unverified at the user's request; E1 ships the Plan PR. Nothing left undone. Plan and Tasks stay `in progress` until the user checks the build.


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

