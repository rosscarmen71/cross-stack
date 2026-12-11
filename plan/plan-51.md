
# Plan: Tool to open a saved survey for editing

**id:** 51  ·  **Date:** 2026-12-11  ·  **Status:** in progress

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
- plan 49 (Tool to make a new blank survey): its survey server, saving editor and `new-survey` are what `edit-survey` opens surveys with, and what this plan changes.
- plan 50 (The cross-survey skill): this plan rewrites its "Where Surveys Live" section and the playbook steps that point to it.

>Note: the `depends-on plans` field lists, one line per plan as `- plan <id> (<title>): <why it is needed>`, every plan whose output this plan uses and every plan the user names, or says `- none`. Plans that only edit the same files never go on it. `/cross-execute` builds this plan only once every plan listed is `done` in main. A line about a dropped plan is struck through once answered: `- ~~plan <id> (<title>)~~: dropped on <date>. <answer>.` Approving the plan approves this list. The rules are in `skills/cross-plan/plans-that-wait.md`.

## Goal
A tool the user runs themselves, without Claude, `edit-survey <name>`, that opens a saved survey in edit mode (`skills/cross-survey/templates/survey.html`), saving every edit into its file, and keeps the tab in step when the file changes outside it. It also moves old-editor surveys to the new editor, and changes `/cross-survey` to make surveys with `new-survey` and open them with `edit-survey`.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." The user wants to start, edit and read surveys themselves, with no need for Claude; plan 49 leaves no way to reopen a survey so that edits save.
- **Why this result:** the user gave no reason beyond the choices themselves; they took the recommended answer each time ("yes to all").
- **Why this approach:** the user gave two rules, the template is the edit mode and the tool works without Claude, and took every recommendation after that ("assume that i say yet to all your recomendations").

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Opening a saved survey as the email reads: its own plan, [Plan: Tool to open a saved survey as the email reads](https://github.com/rosscarmen71/cross-stack/issues/159).
- Making a new blank survey: plan 49.
- Claude sending the email: the user copies the email text and sends it themselves.
- Replies: the skill stops once the survey is sent 🟡 (agreed, but unsure).
- Rescuing edits an old-editor survey kept only in the browser and never downloaded: a page served by the survey tool cannot read them.
- Merging two people's edits to the same box at the same moment: the later keystroke wins for that one box.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- none

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Anyone who installs cross-stack can run `edit-survey <word>` in a terminal, on Mac, Linux or Windows with only Python 3 and a browser, and get the saved survey open in edit mode within 3 seconds, saving every edit into its file. The tab keeps in step with its file when Claude or another tab changes it, without losing anything typed. Old-editor surveys are moved to the new editor, files outside `survey/` can be copied in, and sent surveys say so. `/cross-survey` makes surveys with `new-survey`, opens them with `edit-survey`, and reads the user's edits from the file.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-51/demos/01-edit-saved-survey.html` (interactive-prototype, with `01-edit-saved-survey.spec.md`): terminal and browser side by side through ten stories: open by name, several match, no name, no match, Claude changes it while open, old-editor survey with a Downloads draft, already sent, file in Downloads, file gone and tool stopped, no browser.
- `plan/plan-51/demos/02-what-edit-survey-does.html` (decision-tree, with `02-what-edit-survey-does.spec.md`): the 9 paths from the survey named to what you get, each with its Given/When/Then.
- `plan/plan-51/demos/03-cross-survey-before-after.slides.html` (slides, with `03-cross-survey-before-after.spec.md`): a survey job in /cross-survey today and after this plan.
- `edit-survey login` opens the one survey whose file name contains "login" (ignoring case) in edit mode, ready to type within 3 seconds of Enter on a normal laptop with nothing else running; it prints "Opened <path> for editing."
- Typing in the tab is in the file at once: close the tab, run `edit-survey login` again, and the text is there.
- Two or more matches: a numbered list and "Which one? (1-n):"; no word: every survey in `survey/`, newest first, numbered. A full path to a survey in a `survey/` folder opens it. No match: "No survey matches "<word>"." with the list, and nothing opened. An empty or out-of-range answer opens nothing and says so.
- It looks in `survey/` in the project's top folder, also from a subfolder; outside any project, in `survey/` in the current folder.
- With the survey open, a change to its file from outside the tab (Claude, another tab, an editor) shows in the tab within 2 seconds with "Updated: this survey was changed outside this tab."; what was typed in the tab before and after is kept, and the outside change is kept. Two tabs on one survey each show the other's typing within 2 seconds.
- An old-editor survey (it has `STORE_KEY`) is moved to the new editor: the `SURVEY`, `FIGURES` and `OPTIONS` content and any `// Sent:` line are unchanged, the tool says "<path> used the old editor. It now uses the new one: your questions, pictures and wording are unchanged.", and it opens.
- With a "Save draft to file" download from that survey in the Downloads folder (named from its subject line) newer than the file, the tool names it and its time and asks "Use the draft? (y/n)"; `y` moves it with the draft's content, `n` with the file's; the download is left unchanged.
- A survey whose block starts with `// Sent: <date>` opens with "Sent on <date>. Changes here change the copy you sent." on top, and edits save as usual.
- A survey file outside any `survey/` folder: "Only surveys in a survey/ folder can be edited." and "Copy it to survey/<today>-<name>.html and open the copy? (y/n)"; `y` copies and opens (the next free `-2`, `-3` name if taken), `n` does nothing; the original's bytes never change.
- The file deleted or renamed while open: "This survey's file is gone. Changes here aren't saved." on top, and nothing is written.
- The survey tool not running while a tab is open: "Not saved: the survey tool stopped. Run edit-survey <name> to go on." on top, and the bar shows "Not saved".
- No browser can be opened: it prints the link and which survey it edits.
- The warning on a survey opened from disk reads "Changes here aren't saved. To edit it, run edit-survey <name>." with the survey's own name.
- `skills/cross-survey/SKILL.md` and its playbooks no longer mention `STORE_KEY`, drafts in Downloads, "Save draft to file" or the system's open command; generate makes the file with `new-survey`, every job that ends with a survey to look at opens it with `edit-survey`, and before any change Claude reads the survey's file as it stands. New copies follow `new-survey`'s names.
- It changes no file but the named survey (by typing, a move to the new editor, or a copy into `survey/` said yes to); it needs no internet, account or Claude, only Python 3's standard library and a browser, on macOS, Linux and Windows.

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
none

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- No `edit-survey` command exists. Plan 49 (approved, not built yet) adds `tools/new-survey`, `skills/cross-survey/tools/serve-survey.py` and the saving editor; `serve-survey.py <path>` can already open one survey by hand.
- Plan 49's editor never re-reads its file: a change made outside the tab is overwritten by the tab's next save. Its server has no way to tell a tab the file changed, and takes any save with the token whatever the file holds now.
- Plan 49's editor has no "Sent on" note, no "file is gone" or "tool stopped" warning, and its from-disk warning says "open it with the edit tool".
- Surveys made before plan 49 carry the old editor (`STORE_KEY`, `localStorage`, "Save draft to file"); nothing moves them to the new one. Drafts it downloaded are the editor's whole state as JSON, named from the subject line (`<subject with non-word runs as ->.json`), with `keep` flags and options as `{t,keep}`.
- `skills/cross-survey/SKILL.md` step 3 "Where Surveys Live" (on main since plan 50) copies the template, sets `STORE_KEY`, reads drafts from Downloads, names files `survey/<name>.html`, and opens with the system's open command; `playbooks/generate.md`, `change.md`, `add-question.md`, `combine.md` and `save.md` point to its items 1 to 6, and `add-question.md` and `save.md` set `STORE_KEY`.
- The README and `docs/` have no `edit-survey` entry.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Old surveys are rewritten once:** today a survey made before plan 49 keeps its old editor. After: the first `edit-survey` on it replaces its editor part with the new one, keeping its content; only git can undo that.
- ⚠ **The survey server refuses out-of-date saves:** today (after plan 49) the last save wins. After: a save made against an older copy of the file is refused, and the tab loads the new copy and puts the user's own typing back on top.
- **A new command:** `edit-survey <word>` opens a saved survey, ready to edit.
- **Open tabs keep in step with their file**, with an "Updated" note, a "Sent on" note, and "file is gone" and "tool stopped" warnings.
- **The from-disk warning names the command:** "To edit it, run edit-survey <name>."
- **/cross-survey uses the tools:** makes surveys with `new-survey`, opens them with `edit-survey`, reads edits from the file; no more `STORE_KEY`, Downloads drafts or "Save draft to file".
- **README and docs:** the tools tree, an `edit-survey` section, and `docs/edit-survey.md`.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- `skills/cross-survey/templates/survey.html` is the edit mode. (from initial request)
- The tool works without Claude. (from initial request)
- Reuse plan 49's survey server, `skills/cross-survey/tools/serve-survey.py`: start it if it is not running, then open the survey's URL. (from initial request: plan 49's note on the ticket)
- `tools/edit-survey`, a Python 3 script using only the standard library, run through an alias as `new-survey` is; the README gives the line for zsh, bash and Windows PowerShell. It finds the project and `survey/` folder the same way `new-survey` does, and shares that code rather than copying it where the two scripts can. (your standing yes)
- Matching: a survey matches when its file name contains the word, ignoring case; an exact file name or path wins over partial matches. Lists are sorted newest first by the date in the file name, then by the file's change time. (your standing yes)
- ⚠ **Saves carry the version they were made from** (decided by Claude, a small design choice with one clearly right way): the server gives the tab a version of the file (its hash) with every load; a save names that version; the server refuses a save when the file changed since, and answers with the new content. The tab then loads it, puts back the boxes the user changed since the last save, and saves again. The tab also asks the server about once a second whether the file changed, so an outside change shows within 2 seconds. Why: plan 49's last-save-wins would wipe out Claude's change (Q3).
- The tab learns the file is gone, or the server stopped, from that same once-a-second question, and shows the matching warning; it stops saving until it hears back. (your standing yes)
- Moving an old-editor survey: `edit-survey` keeps the `SURVEY CONTENT` block's `SURVEY`, `FIGURES`, `OPTIONS` and any `// Sent:` line, drops `STORE_KEY`, and puts everything else from the current template around it, writing a temporary file and renaming it over the old one. With the draft: its JSON goes in as `SURVEY`. The new editor reads both the template's form and the editor's saved form (`keep` flags, options as `{t,keep}`). (your standing yes)
- The "Sent on" note comes from the `// Sent: <YYYY-MM-DD>` first line of the block, as `/cross-survey`'s save writes it. (your standing yes)
- `/cross-survey` changes: step 3 "Where Surveys Live" is rewritten for the tools (make with `new-survey`, find with `edit-survey`'s matching, open with `edit-survey`, read the file before any change; a new copy takes `new-survey`'s next free name), and each playbook step that points to items 4 to 6 or sets `STORE_KEY` is changed to match, keeping every other line (adapt minimally). (your standing yes)
- **Non-negotiable:** `edit-survey` changes no file but the survey named, and only by typing, a move to the new editor, or a copy said yes to; the original of a copied file and a Downloads draft are never changed. **Verify by:** the user's own use.
- **Non-negotiable:** no words typed in a tab and no outside change to the file are lost when both happen within the same 2 seconds, except two edits to the very same box, where the later wins. **Verify by:** the user's own use.
- **Non-negotiable:** moving a survey to the new editor leaves its content byte for byte the same (with no draft used), and a stop partway leaves the old file whole. **Verify by:** the user's own use.
- **Non-negotiable:** only Python 3's standard library and a browser; no install step beyond the alias. **Verify by:** the user's own use.
- No Checks, judges or skill runs: the user builds plans in this repo without verification unless they ask.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Tool to open a saved survey for editing: https://github.com/rosscarmen71/cross-stack/issues/158
- [map] Plan: Tool to make a new blank survey: https://github.com/rosscarmen71/cross-stack/issues/157
- [map] Plan: The cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/160
- [words] "Survey" means the thing sent out, never the replies that come back.
- [scope] Only the user, or a map ticket, opens /cross-survey. No other skill offers it or creates a survey.
- [privacy] The repo is public.
- [demos] The user wants an HTML page that draws every round of questions, as stories of what they see.
- [order] Plan 49's no-browser message and its "Changes here aren't saved" warning name the edit tool; this plan picks its real name.
- [what, round 1] The command is `edit-survey` (Q1 A).
- [what, round 1] Which survey: a word from its name (`edit-survey login`); several matches → a numbered list to pick from; no word → every survey, newest first; a full path also works; no match → says so and lists what is there (Q2 A).
- [what, round 1] When the file changes while it is open in a tab (Claude's change, or another tab), the tab picks up the change by itself within a couple of seconds and says "Updated: this survey was changed outside this tab."; nothing typed is lost (Q3 A).
- [what, round 1] A survey made with the old editor is moved to the new editor, every word, picture and option kept, and the tool says so; edits only ever kept in the browser are not in it (Q4 A).
- [what, round 1] A survey already sent opens for editing with "Sent on <date>. Changes here change the copy you sent." on top (Q5 A).
- [what, round 1] This plan also changes /cross-survey so Claude makes surveys with `new-survey`, opens them with `edit-survey` and reads the user's edits from the file; so it waits for plan 50 (Q6 A).
- [what, round 1] Ready to type within 3 seconds of Enter; changes no file but the named survey; never loses typed words; no internet, account or Claude; no browser → prints the link and how to open it (Q7 A).
- [what, round 2] A survey file outside a `survey/` folder: the tool offers to copy it into `survey/<today>-<name>.html` and opens the copy; the original is never changed (Q8 A).
- [what, round 2] An old-editor survey with a "Save draft to file" download in Downloads newer than the file: the tool offers to use that draft when it moves the survey to the new editor; the download is left as it is (Q9 A).
- [what, round 2] Claude's picks, approved with the read-back: where it looks and who runs it as `new-survey`; a second run opens a second tab, both kept in step; a deleted or renamed file shows "This survey's file is gone. Changes here aren't saved."; a stopped server shows "Not saved: the survey tool stopped. Run edit-survey <name> to go on."; "sent" is read from /cross-survey's `Sent:` line; Claude no longer asks for "Save draft to file".
- [answers] At the demo menu the user said: "yes to all and assume that i say yet to all your recomendations". Every choice after that marked "your standing yes" is Claude's recommendation, taken on that word.
- [answers] Round 2 and the read-back: "yes to all".
- [answers] Round 1: the user said "yes to all", taking every recommendation and the title, with no reasons given.
- [order] Plan 50 is being built and cannot be changed, so it cannot list this plan in its Depends-on Plans (the ticket's note asked for that).

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 51.1 | An editor that keeps in step with its file | Change a survey's file while it is open and watch the tab pick it up with nothing lost; see the Sent, file-gone and tool-stopped notes | `plan/plan-51/task-1.md` | `skills/cross-survey/templates/survey.html`<br>`skills/cross-survey/tools/serve-survey.py` |  | no |
| 51.2 | The `edit-survey` command | Type `edit-survey login` and go on editing it, as demos 01 and 02 show | `plan/plan-51/task-2.md` | `tools/edit-survey`<br>`tools/new-survey`<br>`README.md`<br>`docs/edit-survey.md`<br>`docs/README.md` | 51.1 | no |
| 51.3 | /cross-survey uses the tools | Ask /cross-survey for a survey or a change and never be asked to click Save draft to file, as demo 03 shows | `plan/plan-51/task-3.md` | `skills/cross-survey/SKILL.md`<br>`skills/cross-survey/playbooks/generate.md`<br>`skills/cross-survey/playbooks/change.md`<br>`skills/cross-survey/playbooks/add-question.md`<br>`skills/cross-survey/playbooks/combine.md`<br>`skills/cross-survey/playbooks/save.md` | 51.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-11: queued until plan 49 is done in main (it needs plan 49, and plan 49 is being built and edits the same files), and until plan 50 says `done` in main.
- 2026-12-11: build started on `cross/plan-51` from main e65da4b, without verification at the user's request (no Checks, judges or test runs); queue T1 → T2 → T3 → ship.
- 2026-12-11: T1 (51.1) merged into `cross/plan-51` at 0477e16 via PR #169, unverified. Server versions each load and refuses out-of-date saves; the tab asks once a second and merges. Limits left: a tab can't save after the survey server restarts (new token), and surveys with plan 49's editor don't keep in step.
- 2026-12-11: T2 (51.2) merged into `cross/plan-51` at 7d204a6 via PR #170, unverified. `edit-survey` also gives plan-49-editor surveys the current editor, so they keep in step. Not tried: a real browser tab, Windows, Linux.
- 2026-12-11: T3 file list gets `docs/new-survey.md` for a repair: it still quotes the old from-disk warning and says to run serve-survey.py by hand.
- 2026-12-11: T3 (51.3) merged into `cross/plan-51` at 335fe90 via PR #171, unverified. A new survey made by /cross-survey opens two tabs (new-survey's and edit-survey's); left as is.
- 2026-12-11: closing: T1, T2, T3 done and merged into `cross/plan-51` (PRs #169, #170, #171), all unverified at the user's request; E1 ships the Plan PR. Nothing left undone. Plan and Tasks stay `in progress` until the user checks the build.

## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.
