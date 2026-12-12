
# Plan: Prototypes and map research saved in folders

**id:** 53  ·  **Date:** 2026-12-11  ·  **Status:** in progress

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
When `/cross-prototype` saves a pick (or only its note), it saves it in the project's `prototype/<name>/` folder on this computer instead of on a `prototype/<name>` branch, and everything that finds saved prototypes (`show-prototype`, `/cross-execute`, map prototype tickets) reads that folder. When a map's research ticket finishes, its report is also saved in `research/` like a "save that" report, while the ticket keeps the full text.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** No reason given (asked twice, the user skipped it).
- **Why this result:** No reason given beyond the choices in Final Verification.
- **Why this approach:** No reason given; the pick is packed (Q5 A) because it is the only way that keeps every project's tests, lint and build from reading a prototype.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Changing how `/cross-research` saves outside a map: "save that" and `Save:` keep working as today.
- Moving any existing `prototype/*` branch into the folder (none exist in this project; old branches elsewhere stay where they are and stay listed).
- Sending prototypes or research to GitHub.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- A branch test may be deleted only when the behaviour it checks is gone. Every other rule it protected gets a test for the folder.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is a choice the Execution Agent's builders make as a top professional would, asking first only about a `Major Change` in `Hands-on` and anything that cannot be undone. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Saved prototypes live in `prototype/<name>/` and map research reports in `research/<nn>-<topic>.md`, both on this computer only, never on a branch, in a PR or on GitHub, and never seen by the project's own tests, lint or build.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-53/demos/01-where-things-are-saved.slides.html` (+ `01-where-things-are-saved.spec.md`): a 10-slide before/after walk through the calendar and "undo" example: picking, rejecting, git and GitHub staying clean, the project's checks passing, listing saved prototypes, `/cross-execute` reuse, map tickets, and a project without git. Made with the Slides playbook.
- You prototype a calendar and pick B: `prototype/calendar/` holds `note.md` and `pick.zip` (B, packed). No branch is made and nothing is pushed. (skill run: /cross-prototype)
- `prototype/` and `research/` stay on this computer only: `git status` shows nothing new, and they never reach a PR or GitHub. (skill run: /cross-prototype)
- A saved prototype with errors in it never makes the project's tests, lint or build fail, checked on a small sample code project. (skill run: /cross-prototype)
- "Show my saved prototypes" lists and opens the ones in `prototype/`, and old `prototype/<name>` branch ones too, labelled "old branch". (skill run: /cross-prototype)
- When a plan is built, `/cross-execute` still finds a saved prototype's decision, now in `prototype/`. (skill run: /cross-execute)
- A map prototype ticket links to its `prototype/<name>` folder. (skill run: /cross-map)
- A finished map research ticket saves its report as `research/<nn>-<topic>.md` with its `.html` page beside it; the ticket keeps the full text and adds a "Saved:" line. (skill run: /cross-map)
- A second calendar prototype goes in `prototype/calendar-2`. (skill run: /cross-prototype)
- A project without git still saves to `prototype/`, with no question asked. (skill run: /cross-prototype)
- **Non-negotiable N1:** a saved prototype never makes the project's tests, lint or build fail. **Verify by:** a sample project with `tsc`, jest and ESLint; save a calendar prototype whose fake part does not compile; all three still pass. (skill run: /cross-prototype)
- **Non-negotiable N2:** nothing in `prototype/` or `research/` is ever committed, pushed or in a PR. **Verify by:** after a save, `git status` is clean and `git log --all` and the remote show nothing new. (skill run: /cross-prototype)
- **Non-negotiable N3:** an existing prototype folder is never replaced or changed. **Verify by:** save "calendar" twice, the second time over an empty `prototype/calendar/`; you get `calendar-2`, and the first folder is untouched. (skill run: /cross-prototype)
- **Non-negotiable N4:** `/cross-prototype` changes nothing in the project but adding `prototype/<name>/` and the one `info/exclude` line. **Verify by:** every other file, the git index and the branches are the same before and after a save. (skill run: /cross-prototype)
- **Non-negotiable N5:** old branch prototypes stay listed and openable. **Verify by:** a project with an old `prototype/todo` branch lists it as "old branch" and opens it. (skill run: /cross-prototype)
- **Non-negotiable N6:** a map research ticket's comment still holds the full report text, unchanged. **Verify by:** the comment's text equals the saved `.md` body. (skill run: /cross-map)
- **Non-negotiable N7:** research outside a map works exactly as today. **Verify by:** a research run without "save that" writes nothing in the project; "save that" saves to `research/` as today. (skill run: /cross-research)
- **Non-negotiable N8:** a chat that ends with no verdict saves nothing. **Verify by:** after such a chat, `prototype/` and the git exclude file are unchanged. (skill run: /cross-prototype)

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-prototype` | normal, hard, hold back | 3 | 3 | 6 | 12 | 24 |
| `/cross-execute` | normal, hard, hold back | 3 | 3 | 0 | 6 | 12 |
| `/cross-map` | normal, hard, hold back | 3 | 3 | 1 | 7 | 14 |
| `/cross-research` | normal, hard, hold back | 3 | 3 | 1 | 7 | 14 |
| **Total** | | | | | **32** | **64** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

>Note: the `skill runs` field is this table, or `none` when no `final verification` item ends with `(skill run: /<name>)`. Each skill or agent those items name gets one row, counted once however many items name it: 3 runs after the build, 3 before it if the skill exists today, and 1 per Non-negotiable its runs check. Judge answers are twice the runs. An item that only checks a skill's text is not a skill run, and a research skill adds 0 runs while research is switched off. The count is runs and judge answers only, never minutes or money. `/cross-plan` recounts it whenever the `final verification` changes and repeats the totals in the final approval question.



## Current Delta
- **Saving** (`skills/cross-prototype/tools/prototype.py`): `save_on_branch` (:543-574) commits the pick and note to a one-commit orphan branch `prototype/<name>` (files under `prototypes/<name>/`), and `finish`/`push` (:617-628, :760-804) push it to `origin`. Branch-only helpers: `commit_files` :517, `taken_names` :482, `private_ref` :463, `undo_save`/`already_saved` :239, :603. A no-git project must pass `--to DIR` (:723-731) and SKILL.md:157 asks the user where. `save_in_folder` (:577-600) already saves into a folder with the `-2` rule, but `os.rename` can replace an empty existing folder. The project root is `--project` or the cwd (:642, :665), not the git top level. Nothing writes `.git/info/exclude`.
- **The note** (`render_note` :314-345, `templates/note.md`): "Open it again" gives a `git archive prototype/<name>` recipe for git projects.
- **Finding** (`tools/show-prototype`): lists only `prototype/*` branches, local and `origin/` (:38-95), and says "not in a git project" without git (:272). Docs: `docs/show-prototype.md`.
- **Skill text that names the branch:** `skills/cross-prototype/SKILL.md` :3, :21-22 ("never touch the project"), :150-160, :180, :186, :190, :194; `skills/cross-execute/playbooks/prototype.md`:12; `skills/cross-map/playbooks/prototype.md`:20, :30; `skills/cross-map/SKILL.md`:28; `skills/cross-map/trackers/github.md`:56-58 and `trackers/local.md`:49-51; `README.md`:35; `docs/skill-catalogue.md`:17; `GLOSSARY.md`:301; `docs/adr/0010-…`.
- **The map hook** (`agents/hooks/guard-cross-map.py` :10-19, :41, :58-59, :68, :72) allows `prototypes/` paths and commits on `prototype/*` branches.
- **Map research** (`skills/cross-map/playbooks/research.md` step 3-4): calls `/cross-research` without `Save:`, so nothing is saved; an agent caller gets only the text, with no Report Page (`skills/cross-research/SKILL.md` §7.1).
- **Project checks:** `.git/info/exclude` hides `prototype/` from git and gitignore-aware tools only. Test runners, linters and builders (pytest, jest, tsc, ESLint, …) may still read it; nothing today keeps them out. (Unverified for each tool.)
- **Tests:** `test/test_prototype.py` and `test/test_show_prototype.py` assert the branch model throughout (snapshot that the project never changes :158, pushes :623-690, `--to` :342-398, taken names :401); `test/hooks/test_guard_cross_map.py`:98, :341-368.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **`/cross-prototype` writes into the project:** today it never touches the project's folder. After: it adds `prototype/<name>/` and one line to `.git/info/exclude`.
- ⚠ **Nothing is pushed:** today the branch is pushed to GitHub, so a prototype survives this computer. After: it lives only on this computer; deleting the folder loses it.
- ⚠ **Decision record 0010 is replaced** by a new record, and the glossary's `Prototype` entry changes from "a branch of its own" to "the `prototype/` folder".
- ⚠ **The map hook** stops allowing commits on `prototype/*` branches and allows writes under `prototype/` instead.
- ⚠ **The `push` command and the `--to` option go away.**
- **Saving a prototype:** today `prototype/<name>` branch. After: `prototype/<name>/` folder, `-2`, `-3` when taken, never overwriting.
- **No git:** today it asks where to put the files. After: `prototype/<name>/`, no question.
- **Showing saved prototypes:** today branches only, git only. After: folder ones, plus old branches labelled "old branch"; works without git.
- **`/cross-execute`:** today reads `prototype/<name>` branches. After: reads `prototype/` first, then old branches.
- **Map prototype ticket:** today links to the branch on GitHub. After: names the `prototype/<name>/` path, "this computer only".
- **Map research ticket:** today the report is only a ticket comment. After: also `research/<nn>-<topic>.md` and `.html`, and the comment adds a "Saved:" line.
- **Tests:** the branch tests in `test/test_prototype.py`, `test/test_show_prototype.py` and `test/hooks/test_guard_cross_map.py` are rewritten for the folder.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- The pick is saved packed as `prototype/<name>/pick.zip` beside a readable `note.md`; opening it unpacks to a temporary folder, never into `prototype/`. (user, Q5 A)
- `prototype/` is placed at the git top folder (`git rev-parse --show-toplevel`), or the given/current folder without git.
- Git skips it on this computer only: append `/prototype/` to the file `git rev-parse --git-path info/exclude` names, only if missing, as `/cross-research` does for `research/`. No tracked file changes.
- The folder save reuses `save_in_folder` and `numbered()` (`-2`, `-3`); a name whose folder exists, even empty, is skipped, so nothing is ever replaced.
- The branch save, `push` command, `--to` option and their helpers are removed; old `prototype/*` branches are only read, by `show-prototype` and `/cross-execute`, labelled "old branch".
- The map research playbook calls `/cross-research` with `Save: yes`, runs `make-page.py --saved` on the saved file, and adds `Saved: research/<nn>-<topic>.md (and .html), this computer only` to the findings comment.
- `agents/hooks/guard-cross-map.py` allows writes under `prototype/` and no longer allows commits on `prototype/*` branches.
- A new decision record replaces 0010; the glossary's `Prototype` entry is changed (see New Words And Decisions).

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [why] On 2026-12-07 decision record 0010 chose the side branch over a `prototypes/` folder because the folder "makes the user answer the same hard question each time and fills the project with prototypes"; the user chose to go back to a folder without giving a reason.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 53.1 | Save prototypes packed in prototype/ | Pick B of a calendar and find `prototype/calendar/note.md` and `pick.zip`, nothing on GitHub, checks still passing | `plan/plan-53/task-1.md` | `skills/cross-prototype/tools/prototype.py`<br>`skills/cross-prototype/templates/note.md`<br>`skills/cross-prototype/SKILL.md`<br>`test/test_prototype.py`<br>`GLOSSARY.md`<br>`docs/adr/0010-building-to-learn-lives-in-cross-prototype-not-research.md`<br>`docs/adr/<new>-*.md`<br>`README.md`<br>`docs/skill-catalogue.md` |  | yes |
| 53.2 | Show and reuse saved prototypes from the folder | See folder prototypes and old branches ("old branch"); `/cross-execute` reuses a pick from `prototype/` | `plan/plan-53/task-2.md` | `tools/show-prototype`<br>`docs/show-prototype.md`<br>`test/test_show_prototype.py`<br>`skills/cross-execute/playbooks/prototype.md` | 53.1 | no |
| 53.3 | Map tickets use the folder, and map research is saved | Map prototype tickets show `prototype/<name>/`; map research saves `research/<nn>-<topic>.md` + `.html` with a Saved line | `plan/plan-53/task-3.md` | `skills/cross-map/SKILL.md`<br>`skills/cross-map/playbooks/prototype.md`<br>`skills/cross-map/playbooks/research.md`<br>`skills/cross-map/trackers/github.md`<br>`skills/cross-map/trackers/local.md`<br>`agents/hooks/guard-cross-map.py`<br>`test/hooks/test_guard_cross_map.py` |  | yes |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for. `After this you can` is one line on what the user can use or see once the `Task` is done.

### Road map evolution
- 2026-12-11 · Plan Branch `cross/plan-53` made from origin/main at 79d1edc. Built without verification at the user's request: no Checks, judges or test-suite runs.
- 2026-12-11 · Task 53.1 writes the plan's glossary entry and decision record itself (its file scope and Final Verification name them); the words entry E1 only checks them against New Words And Decisions and the record number against other plan branches.
- 2026-12-11 · T3 (Task 53.3) done: PR #202 merged into cross/plan-53 at 7c73c56 (Hands-off). Hook allows writes in `prototype/`, refuses commits on `prototype/*` branches; map research saves with `Save: yes`, `make-page.py --saved` and a Saved line. Choices: `prototypes/` dropped from the hook's allowed paths; a missing saved file still posts the text with a not-saved note; Saved line at the end of the last comment part. Tried by hand only; 55 hook Builder Tests pass (unittest, pytest missing for python3).
- 2026-12-11 · T1 (Task 53.1) done: PR #203 merged into cross/plan-53 at 63cc195 (Hands-off). Folder save with `pick.zip` and `note.md`, `/prototype/` exclude line, git top folder; `push`, `--to` and the branch save removed; ADR-0047 added, ADR-0010 superseded, glossary `Prototype` changed. 46 Builder Tests pass. N1 tried by hand with tsc, jest, ESLint. Choices: deterministic zip; mkdir claims the name before the rename; only folder names count as taken; note's "Open it again" points at `show-prototype <name>`.
- 2026-12-11 · For T2: `test/test_show_prototype.py` still saves through the old branch model and fails until 53.2; read helpers `unpack`, `write_tree`, `read_commit`, `parse_note` kept in prototype.py.
- 2026-12-11 · E1 done with no commit: GLOSSARY.md's `Prototype` entry and ADR-0047 match New Words And Decisions word for word; 0047 is free (no other `cross/plan-*` branch on GitHub); ADR-0010 says superseded by ADR-0047.
- 2026-12-11 · T2 (Task 53.2) done: PR #204 merged into cross/plan-53 at f69eb23 (Hands-off). show-prototype lists `prototype/` (git top folder, or current folder without git) and old branches marked "(old branch)"; opening unpacks pick.zip to a temporary folder; `/cross-execute` prototype playbook looks in `prototype/` first. Choices: a name in both places opens the folder one, new `--old-branch <name>` opens the branch one; links inside pick.zip kept only when they stay inside the pick; damaged zip gives a plain error. 37 Builder Tests pass. For a later look: inside a linked worktree it reads only that worktree's `prototype/`.
- 2026-12-11 · Closing: T1, T2, T3 and E1 done; E2 ships the Plan PR. Nothing was verified, at the user's request: no Checks, judges or test-suite runs, only each PR's review. The plan and its Tasks stay `in progress` until the user tries it.


## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Prototype (changed)

**Prototype**:
Working code, partly dummy where it does not matter, that shows one or more ways *how* a result could be built. Unlike a `Demo`, which shows only *what*. Made by `/cross-prototype` and kept in the project's `prototype/` folder on this computer only, with only the picked version, packed, and a note of the decision.
_Avoid_: spike, demo, mockup, proof of concept

### Decision record (new)

# Saved prototypes live packed in a local prototype folder, not on a branch

`/cross-prototype` saves the pick and its note in `<project root>/prototype/<name>/` instead of on a pushed `prototype/<name>` branch: a readable `note.md` and the code packed as `pick.zip`, hidden from git on this computer only through `.git/info/exclude`, never pushed. The user chose the folder over the branch (no reason given), and chose to pack the code because hiding a folder from git does not hide it from test runners, linters and builders, which would otherwise fail on a prototype's fake parts. Old `prototype/*` branches are still read, labelled "old branch". This supersedes ADR-0010's choice of the side branch; the rest of 0010 (only `/cross-prototype` builds to learn, research stays read-only) still holds.

## Considered Options

- **Plain files in the folder.** Easy to browse, but a broken prototype can fail the project's own checks.
- **Keep the side branch.** Safe on GitHub and invisible to the project, which is why 0010 chose it; the user replaced it.

## Consequences

- A prototype is lost if this computer or the folder is lost, and a map ticket's link to it opens only here.
- `/cross-prototype` now writes into the project's folder (one folder and one `info/exclude` line).
