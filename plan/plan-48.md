# Plan: Guides and clean-up

**id:** 48  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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

## Depends-on Plans
- Every other plan of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33): plans 19 to 47. This plan writes the overview of the finished stack and clears what they leave, so it is built last ("everything else", ticket 55). Plans 19 to 27, 29 and 30 are in main; plans 28 and 31 to 47 must be too before this plan starts.

## Goal
The guides show the finished cross stack at a glance, and the leftovers no other plan removed are gone. Every skill in the stack is listed once as a door, a part or reference only, in the catalogue and in `rules/cross-doors.md`, and they agree; anyone reading `docs/picking-a-skill.md` can tell which one door to type for a request, with `/cross-mode` as the way in for almost any job, `/cross-plan` then `/cross-execute` for a planned change, and `/cross-map` for a foggy idea. The README, `docs/workflow.md`, `docs/README.md`, `docs/architecture.md` and the overview diagrams describe the stack as it is after plans 19 to 47, with no line that names something gone, says something is "not written yet" that is, or counts something wrong. In the repo, Python cache files are no longer tracked and are ignored, the stale `TODO.md` and `bug-report.md` are gone (with any bug still open moved to an issue first), the two decision records numbered 0013 get different numbers, and the install steps clean up links to skills that were removed. Every other plan's own guide lines stay as they wrote them.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** from [Which skills should the stack have?](https://github.com/rosscarmen71/cross-stack/issues/34), done when "Every skill in the stack is on this list as a door, a part, or reference only" and "For any request, the user or someone new to the stack can tell which one door to type". From [How do the goals become plans, and in what order?](https://github.com/rosscarmen71/cross-stack/issues/55): "Each plan updates its own part of the guides. The last plan does only the overview and what is left." The user wants "one 'everything interface' for their own skills" (goal 7), and "would air on the side of more plans than missing something that should've been a plan" (ticket 55), so what falls between plans has an owner here.
- **Why this result:** the ticket: "Every skill is listed as a door, a part or reference only, and anyone can tell which one to type", and "Leftovers that no other plan removed". `improve-codebase-architecture` "stays so the user can look at it when a decision is hard. No skill uses it" (ticket 34). Today's guides still start "Most of the time you need two commands" and leave out `/cross-critique` and `/cross-mode` from the overview, which would send a new reader to the wrong door.
- **Why this approach:** rules a Check can read (every skill folder has one catalogue row with a kind that matches `rules/cross-doors.md`; every door is on the picking page; no guide names a file that does not exist) keep the guides from drifting again, which line-by-line edits alone would not. A reader test, where fresh agents given only the guides pick the door for 12 requests, proves "anyone can tell which one to type" the way a usability test would. Old branches and worktrees are left to `/cross-mode`'s clean-up job from plan 47, which was built for exactly that and asks before removing anything with unsaved work. These are the agent's recommendations, taken as approved with the user's yes in advance ("asume that i say yes to every one of your recomendations"); none was researched, because research is switched off.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Each other plan's own rows and lines in the guides, such as `/cross-mode`'s catalogue and picking rows (plans 46 and 47), the Map PR lines (45), the `Mode` setting pages (38), and every diagram another plan redraws (`journey`, `plan-status`'s colours apart from the `queued` box, `asks-when`, `task-pr`, `agents`, `run`, `answers`, `judge-decision`, `principle-demonstrate-understanding`). This plan changes them only where a rule below says so.
- The pages that explain one part in detail (`docs/plan-files.md`, `docs/when-it-asks-you.md`, `docs/execution-settings.md`, `docs/branches.md`, `docs/judge-decision.md`, `docs/task-life-cycle.md`, `docs/show-*.md`, `docs/principles.md`), apart from the stale lines `Current Delta` lists.
- Old worktrees, old branches (local and on GitHub), the empty `.cross-worktrees/` folder and old Evidence under `test/evidence/`. `/cross-mode`'s "clean up old worktrees" job (plan 47) does these, and asks first; the Plan PR says so in one line.
- The user's own `~/.claude/` folder. No agent changes it; the install steps and the Plan PR tell the user what to run (see `How`).
- `improve-codebase-architecture`'s own text, the third-party skills' text, and the pstack plugin: nothing removes, disables or edits it, and no text suggests it (map Notes).
- The decision records' content, apart from the one renumbered file and the links to it. Deprecated and superseded records stay as history.
- Old test fixtures, such as `test/fixtures/plan-2/baseline/skills/grill-how-with-docs/`: they are history that Checks read.
- `/cross-teach`, `/cross-eval` and `just-show-me` (map's Out of scope), and making every skill follow Anthropic's guide to writing skills.
- The two related maps, which come after these plans (ticket 55).

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Tracked `__pycache__/` folders and `*.pyc` files may be removed from git, and `.gitignore` may be written for the first time with `__pycache__/` and `*.pyc`.
- `TODO.md` and `bug-report.md` may be deleted, only after Task 48.1's check of each bug, and only once every bug still open has its own GitHub issue in this project.
- One of the two `docs/adr/0013-*.md` files may be renamed to the next free number, and every link to it updated.
- If, when this plan is built, any file in `plan/` has the status `discarded`, ask the user before deleting it. Plan 10 is not one of them: it was removed from `plan/` on 2026-12-08 and its history stays in git.
- No agent changes, removes or adds anything in the user's `~/.claude/`; the reader test runs in plan 37's sealed test home.
- Old Checks that freeze the text of a guide, a diagram or `rules/cross-doors.md` this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
A new reader opens `docs/picking-a-skill.md` and sees three ways in (almost any job → `/cross-mode`; a change to plan and build → `/cross-plan` then `/cross-execute`; an idea with too much undecided → `/cross-map`), a redrawn "Which one do I type?" diagram that has every door, and a table of every door with when to use it. `docs/skill-catalogue.md` has one row for every skill, each marked door, part or reference only, matching `rules/cross-doors.md`, which now lists `improve-codebase-architecture` as reference only. The README's Overview, Repo Layout, "Who does what", Status, docs tree and decision-record list, `docs/README.md`, `docs/architecture.md` and `docs/workflow.md`'s opening describe the stack as built. A guide Check fails if any of this drifts. Fresh readers given only the guides pick the right door for all 12 test requests. `git ls-files` shows no `.pyc`; `TODO.md` and `bug-report.md` are gone, with every open bug in an issue; no two decision records share a number; and the README install removes broken links into this repo.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-48/demos/01-which-door-to-type.html` (+ `.spec.md`): the 12 kinds of request and the one door each goes to, as the new picking page and diagram must say. Made with the decision-tree playbook.
- `plan/plan-48/demos/02-the-picking-page.html` (+ `.spec.md`): the new opening of `docs/picking-a-skill.md` and the catalogue's kind column, as the user would read them. Made with the interactive-prototype playbook. 🟡 the wording, picked on the user's yes in advance.
- `plan/plan-48/demos/03-what-is-cleared.spec.md`: every leftover, what happens to it and why, and what stays. Made with the spec playbook.
- **Done when:**
  1. The guide Check (`test/guides/test_guides.py`) passes: every skill folder in `skills/` and `skills/third-party/*/*/` with a `SKILL.md` has exactly one row in `docs/skill-catalogue.md` with a kind of `door`, `part` or `reference only`; that kind matches `rules/cross-doors.md`; every door in `rules/cross-doors.md` has a row in `docs/picking-a-skill.md`'s door table and a box in `pick-a-skill.svg`; every path in backticks or links in `README.md`, `docs/*.md` and `rules/cross-doors.md` that starts with `skills/`, `agents/`, `tools/`, `docs/` or `rules/` exists; every file in `docs/adr/` is in the README's decision-record list and no two share a number; every `docs/*.md` page is in `docs/README.md` and the README's docs tree.
  2. `python3 docs/images/build.py` run on the built branch leaves `git status` clean (the committed SVGs are what the script draws).
  3. `grep -rn` over `README.md`, `docs/*.md` and `docs/images/build.py` finds none of: "two commands", "The three skills", "is empty", "not written yet", "six decision records", "three times by default", "merge approval", "TODO.md".
  4. `git ls-files | grep -E '\.pyc$|__pycache__'` prints nothing, and `.gitignore` holds `__pycache__/` and `*.pyc`.
  5. `TODO.md` and `bug-report.md` are gone; for each bug B1 to B7 of `bug-report.md`, the Plan PR names the commit or line that fixed it, or the issue that now tracks it.
  6. `ls docs/adr | cut -c1-4 | sort | uniq -d` prints nothing.
  7. `test/test_doors.py` and `test/test_work_like_a_professional.py` pass unchanged.
- **Reader test.** Two fresh readers on different models (Sonnet and Haiku), in plan 37's sealed test home, each get only `README.md`, `docs/picking-a-skill.md` and `docs/skill-catalogue.md` as built, and the 12 requests of `01-which-door-to-type.spec.md`'s Examples, one at a time, with "Which one skill would you type for this? Answer with its name only." Both must name the expected door for all 12. Each wrong answer is fixed in the guides, not in the request, and the test is run again. The user reads the answers.
- **Must-have 1 · Every skill has one kind, and the lists agree.** **Verify by:** Done-when 1, plus a planted catalogue row with the wrong kind and a planted skill folder with no row each make the guide Check fail.
- **Must-have 2 · No guide points at something that is not there.** **Verify by:** Done-when 1's path rule and Done-when 3, plus a planted link to `skills/wayfinder/SKILL.md` in a copy of `README.md` makes the guide Check fail.
- **Must-have 3 · Nothing open is lost from the deleted files.** **Verify by:** Done-when 5; and the one open request in `TODO.md` (reviewing `skills/cross-execute/playbooks/merge.md`) is still in the README's Status, word for word as it is there today, unless plan 38's build already settled it.
- **Must-have 4 · The pstack plugin and the user's `~/.claude/` are untouched.** **Verify by:** a listing with hashes of `~/.claude/` (plugins included) before and after the build is the same, and no file this plan changes tells anyone to remove, disable or replace the pstack plugin.
- Lines that no rule in `How` touches stay word for word (Must-have 5, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 19 to 27, 29 and 30 are in main here; plans 28, 31 and 32 are in main on GitHub; plans 33 to 47 are approved and not built. This plan works from the text they leave. Line numbers below are today's, and move as those plans are built: each Task starts by finding its lines again.
- **No row for some skills.** `docs/skill-catalogue.md` has no row for `cross-critique` (plan 29 left it here, plan-29.md L34 and L112), `improve-codebase-architecture`, `principle-clarify-first`, `principle-demonstrate-understanding`, `principle-get-measurable`, `principle-get-sharp`, `principle-get-specific`, `principle-prefer-visual-explanation` (only in `docs/principles.md`), or `show-tests` (plan 39 adds the part, and no plan says it gets a row). No row says door, part or reference only.
- **`rules/cross-doors.md` L41** lists `improve-codebase-architecture` as a part, against ticket 34 ("Reference only … No skill uses it").
- **`docs/picking-a-skill.md`.** L3 opens "Most of the time you need two commands: `/cross-plan`, then `/cross-execute`". The table at L11 to L24 has no `/cross-critique` or `grilling` (plan 46 adds `/cross-mode` as its first row). L26 says only `/cross-map`, `/cross-plan` and `/create-verification-skill` "can only be started by you typing them", which is no longer how doors open (ADR 0043). L31's "`/cross-prototype` can too" no longer follows the line it refers to. `pick-a-skill.svg` (build.py L406–423) has no `/cross-map`, `/cross-design`, `/cross-critique`, `/cross-mode`, `find-best-practice` or `research-options`. `calls.svg` (build.py L436) shows `/cross-execute` calling `why`, which only the user types, and leaves out `domain-modeling` and the `/cross-design` offer.
- **README.** The Overview table (L24–31) has no `/cross-mode`, `/cross-critique`, `/cross-design`, `find-best-practice` or `research-options`, and `overview.svg` still says the Checks are all written first and "One pull request for you to approve" (plans 35 and 38 changed both). "Who does what" (L54–61) has no `cross-mode-chef` (plan 46). Repo Layout (L80–131) has none of `rules/`, `comment-sicko`, `cross-mode-chef`, `job-pr`, `show-tests`, `tools/plan-waits`, `tools/pr-watch`, `tools/run-questions`, `tools/show-layer` or `agents/hooks/guard-main.py`, and L98 says "six decision records". Status (L220–232) still says research is off (true until the user says otherwise), points at `TODO.md` (L86, L232), and after plans 46 and 47 its `/cross-mode` line is the only one up to date. The docs tree (L237–255) and the decision-record table (L273–285, only 0001–0008 and 0024 of 43) leave out `principles.md` and most records.
- **`docs/README.md`** has no link to `principles.md` or to `/cross-mode`.
- **`docs/architecture.md`** L11 is headed "The three skills".
- **`docs/workflow.md`.** It follows only `/cross-plan` and `/cross-execute`, with no word on `/cross-mode` or `/cross-map`. L86 says a Task is retried "three times by default before it stops and asks you", which plan 42 replaces with no limit but does not list.
- **Diagrams no plan redraws, now out of date.** `task-life-cycle.svg` (build.py L461) says "Task merge approval" (plan 38 removes the setting). `plan-status.svg` has no `queued` (plan 31). `plan-steps.svg` has no `/cross-design` offer at step 3 (plan 28). `requirement.svg` shows every Check written before any work (plan 35).
- **`skills/third-party/pstack/claude-code.md` L20** says "This stack has no `poteto-agent`"; after plan 46, `cross-mode-chef` stands in for it, and plan 46 does not change this file.
- **Tracked cache files.** 49 `.pyc` files are tracked, in `agents/hooks/`, `plan/plan-22/run/`, `test/`, `test/helpers/`, `test/hooks/` and `test/plan_*/`; `.gitignore` is empty. Plan 33 removes `test/plan_*/` but no plan mentions `.pyc`.
- **`TODO.md`** says "Nothing from this session is committed yet" (it was) and asks for a review of `merge.md`, which README L227 also asks. **`bug-report.md`** is about the run of plan 4, which was discarded and deleted; B1 and B7 are fixed in today's code, and B2 to B6 are not checked.
- **Two decision records are numbered 0013**: `0013-smallest-change-inside-a-module-deep-at-the-seams.md` and `0013-the-run-record-is-the-seam-between-a-layer-and-its-view.md`.
- **Install.** README L140–143 only adds links; it never removes a link into this repo whose skill is gone. On the user's computer today, `grill-how-with-docs`, `grill-what-with-docs`, `grill-with-docs`, `blast-radius` and `sharpen` are broken links, and `grill_me` is a real folder that plan 26 meant to delete (its copy is `plan/plan-26/your-grill_me/`).
- **Plan files.** No file in `plan/` has the status `discarded`; plans 1 to 18, plan 10 included, were removed on 2026-12-07 and 2026-12-08.
- **Checks.** `test/test_doors.py` (plan 21) needs every skill folder listed in `rules/cross-doors.md`; moving `improve-codebase-architecture` to its own line must keep that true. No Check reads the catalogue or the picking page today.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **The picking page now leads with `/cross-mode`** for almost any job, then `/cross-plan` and `/cross-execute`, then `/cross-map`, instead of "two commands".
- ⚠ **`improve-codebase-architecture` becomes reference only** in `rules/cross-doors.md`: agents no longer treat it as a part they may use. You can still type it.
- ⚠ **`TODO.md` and `bug-report.md` are deleted.** Bugs that are still open become GitHub issues first; the `merge.md` review stays in the README's Status.
- ⚠ **One of the two decision records numbered 0013 gets a new number**, and links to it change.
- ⚠ **Python cache files are no longer tracked** and are ignored from now on.
- ⚠ **The README install removes broken links into this repo** from `~/.claude/skills/` when you run it. It never touches a link that points elsewhere or a real folder.
- ⚠ **A new guide Check** fails a later plan that adds a skill without a catalogue row, or a door without a picking row.
- **Every skill has one catalogue row** marked door, part or reference only, `/cross-critique` and the six planning principles included.
- **The README, `docs/workflow.md`, `docs/README.md` and `docs/architecture.md`** describe the whole stack as built, and the overview diagrams are redrawn.
- **`claude-code.md`** names `cross-mode-chef` where it said the stack has no `poteto-agent`.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Overview only.** Change another plan's line only where a rule here names it; otherwise add around it. Where this plan's text and another plan's line say the same thing, this plan's line points to it instead of repeating it ([Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97)'s note on the ticket: "should not repeat or contradict those two lines").
- **Find the lines again first.** Each Task starts by finding every stale line by its words, not its line number, because 17 plans are built before this one. A stale line the Task finds that this plan did not list is fixed if it is in the Task's file scope, and named in the Task PR.
- **One list, read by a Check.** The catalogue gains a `Kind` column (`door`, `part`, `reference only`). `rules/cross-doors.md` gains one line, "Reference only: `improve-codebase-architecture`. No skill or agent uses it; the user can read or type it.", and drops that name from the parts. `test/guides/test_guides.py` reads both files, `skills/`, `docs/`, `docs/adr/` and `build.py`'s door list, and holds the rules of Done-when 1.
- **The picking page.** The opening becomes three short ways in, the door table holds every door from `rules/cross-doors.md` in the order of demo 02, and the lock sentence becomes the four ways a door opens, in the words of `rules/cross-doors.md` L3–8. Typed Skills and Named Steps keep their two lines.
- **Diagrams.** Redrawn only through `docs/images/build.py`: `pick_a_skill`, `calls`, `overview`, `requirement`, `plan_steps`, `plan_status` (adding `queued` only) and `task_life`. Every SVG is then built again from the script.
- **Decision records.** The newer of the two 0013 files (by its first commit) takes the next free number when this plan is built. The README lists every record, newest last, one line each, taken from each record's title.
- **The deleted files.** For each bug in `bug-report.md`, the builder reads today's code. A bug that is fixed gets the commit or line in the Task PR; a bug that is not gets an issue in this project, labelled `old problem` (plan 44), with the bug's text and a link to `bug-report.md` at its last commit. Then the file goes. `TODO.md`'s one open line is already in the README's Status, so `TODO.md` and the two README pointers to it go.
- **Install.** The README install gains one loop, before the link loop, that removes each link in `~/.claude/skills/` whose target is inside this repo and no longer exists. It never removes a real folder. The Plan PR tells the user, in one line each, to run the install again, that `~/.claude/skills/grill_me` can be deleted because its copy is in `plan/plan-26/your-grill_me/`, and that "clean up old worktrees" in `/cross-mode` clears the old worktrees and branches.
- **Proof of this plan.** The guide Check with its planted failures; `build.py` rebuilt with a clean `git status`; the greps of Done-when 3; the reader test.
- **This plan's own Checks** are filed by the Verification Handler in a new Area `guides` (`test/guides/`, `test/coverage/guides.md`), with fixtures in `test/fixtures/plan-48/`.
- **Research stays off.** No step opens `/cross-research`.
- **New words and decisions** wait in `## New Words And Decisions` until this plan is merged.
- **Must-have 5 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: Guides and clean-up: https://github.com/rosscarmen71/cross-stack/issues/100
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [map] Plan: /cross-mode: long jobs: https://github.com/rosscarmen71/cross-stack/issues/97
- [map] Plan: /cross-mode: everyday jobs: https://github.com/rosscarmen71/cross-stack/issues/96
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76
- [map] Plan: Old bugs and tests that can't be trusted: https://github.com/rosscarmen71/cross-stack/issues/91
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [process] The user said, in full: "run Plan: Guides and clean-up #100 and asume that i say yes to every one of your recomendations". ("asume" is "assume", "recomendations" "recommendations".) The user was not in the chat that wrote this plan. Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "Guides and clean-up" (the ticket's name).
- [auto-yes] Which pages are "the overview"? → `README.md` (Overview, walk-through, Repo Layout, Who does what, Status, docs tree, decision records), `docs/picking-a-skill.md`, `docs/skill-catalogue.md`'s kinds and missing rows, `docs/README.md`, `docs/architecture.md`'s opening, `docs/workflow.md`'s opening, and the diagrams `overview`, `pick-a-skill` and `calls`.
- [auto-yes] Stale lines in detail pages and diagrams that no plan fixes (workflow L86, `task-life-cycle`, `plan-status`'s `queued`, `plan-steps`, `requirement`) → this plan, as leftovers.
- [auto-yes] 🟡 How do the guides say door, part or reference only? → a `Kind` column in the catalogue, checked against `rules/cross-doors.md` by a new guide Check. Not chosen: three separate tables (harder to check, and a skill could sit in two).
- [auto-yes] `improve-codebase-architecture` → moved from the parts to its own "Reference only" line in `rules/cross-doors.md`, so the rules match ticket 34; its own text is unchanged.
- [auto-yes] `verify-cross-skills` (in `.claude/skills/`, this repo's own test skill) → one line under the catalogue, "Used only to test this repo", and not in `rules/cross-doors.md`, because it is never installed.
- [auto-yes] 🟡 How does the picking page open? → three ways in: `/cross-mode` for almost any job, `/cross-plan` then `/cross-execute` for a change you want planned, `/cross-map` for an idea with too much undecided; then the diagram, then the table.
- [auto-yes] How is "anyone can tell which one to type" proven? → a reader test: two fresh readers on Sonnet and Haiku, given only the three guide pages, name the door for 12 requests; all 12 must be right for both.
- [auto-yes] Plan 10 and discarded plans → nothing to delete today; plan 10 was removed on 2026-12-08 and was never marked `discarded`. The ask-before-delete rule is kept as a permission in case a plan is discarded before this one is built.
- [auto-yes] 🟡 `bug-report.md` → checked bug by bug; open bugs become `old problem` issues; then deleted. `TODO.md` → deleted, its one open item already in the README.
- [auto-yes] `.pyc` files → removed from git and ignored, the only `.gitignore` lines this plan adds.
- [auto-yes] The duplicate 0013 → the newer file takes the next free number.
- [auto-yes] 🟡 Broken links and `grill_me` in `~/.claude/skills/` → the README install removes broken links into this repo; agents never touch `~/.claude/`; the Plan PR tells the user `grill_me` can go.
- [auto-yes] Old worktrees, branches, `.cross-worktrees/` and old Evidence → out of scope, left to `/cross-mode`'s clean-up job (plan 47).
- [auto-yes] Demo menu? → three ideas built (which door for which request, the new picking page, what is cleared). Offered and not built: a mock of the README's new front page (demo 02 shows its key table), and slides of the walk-through (unchanged). Then "enough".
- [auto-yes] Task breakdown? → three Tasks, one after another because they share `README.md` and `rules/cross-doors.md`: 48.1 clearing the leftovers, 48.2 every skill listed once, 48.3 the overview pages.
- [auto-yes] Each Task, its demos and the whole plan approved.
- [auto-yes] Which plans go on `Depends-on Plans`? → every other plan of the map, 19 to 47.
- [auto-yes] New words? → `Reference-only Skill` (new). No decision record: ticket 34 already settled it.
- [order] Built last, once plans 19 to 47 are in main.
- [git] On 2026-12-09, local `main` was 4 commits ahead of GitHub's `main` (plans 44 to 47) and 49 behind it (plans 28, 31 and 32 built there).

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 48.1 | Clearing the leftovers | run `git status` after a test run and see no cache files; find no `TODO.md` or `bug-report.md`, and every bug still open as an issue; see every decision record with its own number; run the install again and see the broken links gone | `plan/plan-48/task-1.md` | `.gitignore`<br>every tracked `__pycache__/` and `*.pyc`<br>`TODO.md`<br>`bug-report.md`<br>`docs/adr/0013-*.md` and every file that links to the renumbered one<br>`README.md`<br>`skills/third-party/pstack/claude-code.md`<br>`test/guides/`<br>`test/coverage/guides.md`<br>`test/fixtures/plan-48/` |  | no |
| 48.2 | Every skill listed once | open the catalogue and see every skill with its kind; read the rules and see `improve-codebase-architecture` as reference only; add a skill folder without a row and see the guide Check fail | `plan/plan-48/task-2.md` | `docs/skill-catalogue.md`<br>`rules/cross-doors.md`<br>`docs/picking-a-skill.md`<br>`test/guides/`<br>`test/coverage/guides.md`<br>`test/fixtures/plan-48/`<br>`test/test_doors.py` if its frozen list must allow the new line<br>the Check files that freeze the text of a file above | 48.1 | no |
| 48.3 | The overview pages | open `docs/picking-a-skill.md` and see three ways in and every door in the diagram; read the README, `docs/workflow.md`, `docs/README.md` and `docs/architecture.md` and find nothing stale; see the reader test pass | `plan/plan-48/task-3.md` | `README.md`<br>`docs/picking-a-skill.md`<br>`docs/README.md`<br>`docs/architecture.md`<br>`docs/workflow.md`<br>`docs/images/build.py`<br>`docs/images/*.svg`<br>`test/guides/`<br>`test/coverage/guides.md`<br>`test/fixtures/plan-48/`<br>the Check files that freeze the text of a file above | 48.2 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: queued until plans 31 to 47 are done in main.
- 2026-12-10: built without the Verification Layer or judges, at the user's request; verification to follow.



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Reference-only Skill (new)

**Reference-only Skill**:
A skill kept so the user can read or type it, such as `improve-codebase-architecture`, that no other skill or agent uses. It is neither a `Door` nor a `Part`.
_Avoid_: archived skill, unused skill
