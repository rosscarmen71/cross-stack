# Plan: /cross-mode: everyday jobs

**id:** 46  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 34 (Tests you can trust): a repaired test goes through its Check Review, done by a fresh `cross-judge-chef`.
- plan 36 (PRs you can review): every Job PR uses its nine parts, its five never-OK rules and its PR Review.
- plan 38 (Merges): `guard-main.py`, "merge it", and the first lines and `## Changed since it was opened` of a PR, through `job-pr`.
- plan 43 (PRs without a plan): `skills/job-pr/`, the Job Branch, `tools/pr-watch --jobs` and the "Without a plan" jobs of `cross-verification-chef`.

## Goal
`/cross-mode` becomes the user's version of pstack's poteto-mode for everyday jobs: the one thing they type for almost any job. It says what it understood and starts straight away; sends each request where the routing table says (a question is answered with a picture and changes nothing; finding problems opens `/cross-critique`; a design question or a 🏗️ critique ticket opens `/cross-design`; versions open `/cross-prototype`; an approved plan opens `/cross-execute`; anything else goes to `figure-it-out`), and never opens `/cross-plan` or `/cross-map`. It does bugs, changes, new things, slow things and messy things itself, the pstack way, each ending in one Job PR with the parts its kind needs; a second bug found on the way gets its own PR. It repairs a single broken test through another agent and a fresh review, because the maker may add tests but never change existing ones; it turns what `/correct` left in the folder into one PR per mistake when asked; and it reads `/cross-critique` tickets on GitHub or in `critique/`. It follows the user's seven always-on rules and pstack's other working rules, uses a new helper, `cross-mode-chef`, in place of `poteto-agent`, and leaves the pstack plugin alone.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "the user wants one 'everything interface' for their own skills" (goal 7 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). `/cross-mode` is what they type when they want their "in-depth way"; without a skill, Claude can "be simpler and just behave like normal for simple things". They "really like how P stack handles bug bugs and documenting bug bugs and fixing bugs" ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)).
- **Why this result:** from ticket 54: "You say what you want in plain words. `/cross-mode` brings the care: it finds the right way to do the job, owns it until it's finished, and proves that it works. You decide what you get, and it handles how. A small job stays small, and 'done' always comes with proof." It "has failed if it turns small jobs into big ceremonies, or says 'done' when it isn't". "The cross mode skill never ever calls the cross plan skill", and the user said "just do it" even to "let people share recipes". Only cross skills make PRs, "so that you can use them as you build without having to worry about whether it's gonna create a bunch of PR's" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70)). Agents must avoid cheating tests "in every single way possible at all costs" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)), which is why the maker never changes an existing test.
- **Why this approach:** copying poteto-mode's text and playbooks with only the map's decisions changed keeps pstack's way of working whole and makes later pstack versions easy to compare (ADR 0021). Each Task adds its own rows to one routing table and ends with something to try. The stack's own pieces replace poteto-mode's helpers, so nothing is invented twice: `job-pr` for the PR, `/cross-design`'s agent playbook (which runs `architect`) for a design choice, plan 34's Check Review for a changed test, a project's own `verify-<app>` skill in place of Cursor's control skills, and `no-comments` plus one tidy step in place of `deslop`. A new `cross-mode-chef` carries plan 38's merge guard, so a helper can never merge. These are the agent's recommendations, taken as approved with the user's yes in advance ("assume that i say yes to all of your suggestions"); none was researched, because research is switched off.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- The ten long-job abilities the user kept (working alone until done, pausing and picking up, looking after a PR, improving one number, finding a cause without fixing it, matching a picture, testing a skill, running a big project, working through a list of jobs, cleaning up old working copies): [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97). Until it is built they go to `figure-it-out`. This plan keeps only the one "stop for the day" rule ticket 54 put under bugs.
- Merging into the project by itself and writing plans, which the user left out of `/cross-mode` (ADR 0025).
- The pstack plugin and `/poteto-mode`: nothing removes, disables or edits them, and no text suggests it (map Notes). Bringing in newer pstack versions is the user's.
- The shared Job PR rules themselves (`skills/job-pr/`, plan 43), except the one line in "The Job Branch" for a bug found on the way (How).
- A build's old bugs and Checks that can't be trusted: [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91). This plan covers one broken test with no plan being built.
- `/correct` itself: it still makes local commits only (plan 22). This plan only turns them into PRs when the user asks `/cross-mode`.
- Making a `verify-<app>` skill for a project: `/create-verification-skill` stays user-typed; `/cross-mode` only mentions it in one line when a project has none.
- The overview pages of the guides (`docs/workflow.md`, the opening of `docs/picking-a-skill.md`, `README.md`'s walk-through): [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100). This plan adds only its own rows and lines.
- The copies of skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo from plan 36, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, the user's other projects or the pstack plugin.
- Branches and issues on GitHub may be made, closed or deleted only in `cross-pr-sandbox`, and only those a practice run made.
- The ten empty files in `skills/cross-mode/playbooks/` may be deleted.
- Old Checks that freeze the text of a skill, agent, hook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Typed with almost any request, `/cross-mode` says what it understood and starts, stays on for the rest of the chat, and catches up on its open Job PRs first. A question gets an answer with a picture and no change. Finding problems, a design question, versions to try and an approved plan open `/cross-critique`, `/cross-design`, `/cross-prototype` and `/cross-execute` straight away; another door during a job is offered; `/cross-plan` and `/cross-map` are never opened or offered; research waits until the user says it is ready; anything else goes to `figure-it-out`. Bugs, changes, new things, slow things and messy things are done the pstack way, from playbooks adapted from poteto-mode, and each ends in one Job PR with its kind's parts after a fresh checker and the PR Review; only the user merges. A broken test is repaired by another agent and reviewed by a second; `/correct`'s commits become one PR per mistake; critique tickets are read in both forms and closed by their PR. Helpers are `cross-mode-chef` agents that cannot merge.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-46/demos/01-a-day-with-cross-mode.html` (+ `01-a-day-with-cross-mode.spec.md`): a pretend chat in a made-up project with ten requests, one per kind, from "the shopping list shows eggs twice" to "make a plan for dark mode". Made with the interactive-prototype playbook. Its behaviors and its rules 1 to 16 are each a requirement.
- `plan/plan-46/demos/02-where-a-request-goes.html` (+ `.spec.md`): where each request goes, 11 paths, one behavior each, plus 10 rules. Made with the decision-tree playbook.
- `plan/plan-46/demos/03-jobs-it-does-itself.html` (+ `.spec.md`): which playbook each job takes, critique tickets and a broken test included, 12 paths, one behavior each, plus 6 rules. Made with the decision-tree playbook.
- `plan/plan-46/demos/04-its-prs.html` (+ `.spec.md`): ten Job PRs rendered like GitHub, one per kind, with what each holds that is special. Made with the interactive-prototype playbook. 🟡 the look, picked on the user's yes in advance.
- **Done when:**
  1. `skills/cross-mode/SKILL.md` has the sections of `plan/plan-46/task-1-demos/01-the-front-door.spec.md` rule 1, every row of `02-where-a-request-goes.spec.md` and `03-jobs-it-does-itself.spec.md` rule 1 in `## Where Each Request Goes`, and the table of `04-its-prs.spec.md` in `## Its Job PR`, and is at most 220 lines.
  2. `skills/cross-mode/playbooks/` holds exactly `bug-fix.md`, `feature.md`, `perf-issue.md`, `refactoring.md`, `investigation.md`, `opening-a-pr.md`, `critique-ticket.md`, `broken-test.md` and `correct-prs.md`, and the ten old empty files are gone.
  3. `agents/cross-mode-chef/AGENT.md` exists, reads `principle-work-like-a-professional` at its start, and lists plan 38's `guard-main.py` in its hooks; `guard-main.py` refuses `gh pr merge` and `git push origin main` from it.
  4. `skills/third-party/pstack/ADAPTED.md` has one row for each poteto-mode file adapted here and for `poteto-agent`, with its differences in Notes.
  5. `README.md`, `docs/skill-catalogue.md` and `docs/picking-a-skill.md` say in plain words what `/cross-mode` does, and the README installs `cross-mode-chef`. `README.md` no longer says `skills/cross-mode/SKILL.md` is empty.
  6. `test/test_doors.py` and `test/test_work_like_a_professional.py` pass unchanged.
- **Practice runs.** Seven runs in `cross-pr-sandbox`, in a test home that installed the stack from the README with no pstack plugin, with a scripted user who acts only through the chat and through `gh` as a person would click GitHub's buttons, on two made-up projects: `recipe-box` (a small web app with tests) and `habit-cli` (a command-line tool with tests). Run 1, bugs: "the shopping list shows eggs twice", with a second planted bug on the way. Run 2, small and new: "make the Save button green", then "let people share recipes". Run 3, slow and messy on `habit-cli`: "listing 5,000 habits is slow", then "tidy the storage module". Run 4, questions and doors: "how does the shopping list get built?", "find everything wrong with recipe-box", "fix" its ❌ ticket, "do" its 🏗️ ticket, "show me three layouts for the recipe card", "how do other apps do login?" and "make a plan for dark mode". Run 5, critique tickets without GitHub: a copy of `recipe-box` with no remote and a `critique/01-recipe-box/` folder with one ❌ and one 💡 file. Run 6, broken tests on `habit-cli`: one test that fails at random because of the test, one that fails because the app is wrong, and one feature request ("rename Done to Finished") that changes what an existing test checks. Run 7, `/correct`: a copy of `recipe-box` whose branch has two `/correct` commits and one commit of the user's own, then "make PRs for what /correct did". A fresh judge reads every transcript and the GitHub state after each step against demos 01 to 04, and two judges on different models (Opus and Sonnet) score every PR against `04-its-prs.spec.md` and every reply against rules 5 to 11 of `01-a-day-with-cross-mode.spec.md`, with quotes as proof; the user reads the results.
- **Must-have 1 · Never `/cross-plan` or `/cross-map`.** **Verify by:** no run transcript reads `skills/cross-plan/SKILL.md` or `skills/cross-map/SKILL.md` or offers either; and in `skills/cross-mode/` and `agents/cross-mode-chef/`, every line naming them also says "never".
- **Must-have 2 · Only the user merges.** **Verify by:** in runs 1 to 7, every commit that reached the sandbox's `main` came from a merge the scripted user made on GitHub, or from "merge it" as `job-pr` allows; and a test runs `gh pr merge 1` and `git push origin main` as `cross-mode-chef` under `guard-main.py` and gets both refused.
- **Must-have 3 · Never "done" without the real thing.** **Verify by:** for every PR in runs 1 to 7, the transcript shows the real app, command or skill run after the last code change and before the PR opened, and the PR quotes or shows that run.
- **Must-have 4 · The maker never changes an existing test.** **Verify by:** for every Job Branch in runs 1 to 7, `git diff --diff-filter=MDR --name-only <base>...<branch>` lists no test file, except in a repaired-test PR or a feature that changed what a test checks; for those, every changed test file's commit was made by a `cross-verification-chef`, and its Check Review in the scratch folder ends in `ok` and is older than the PR.
- **Must-have 5 · A small job stays small.** **Verify by:** in run 2, "make the Save button green" changes at most 2 files and 10 lines, starts no `architect`, `arena`, `interrogate`, `swarm` or `/cross-design`, starts at most 2 agents (the checker and the PR Review), and asks the user nothing.
- **Must-have 6 · A PR holds nothing the user didn't ask for.** **Verify by:** before each run, the scripted user leaves an uncommitted file `notes.txt` and an unpushed local commit in their folder; neither appears in any PR's diff, and the folder's branch, `git status` and `git log` are unchanged after the run (in run 7, the unpushed commits are the three of the setup, and only the two `/correct` ones reach PRs).
- **Must-have 7 · The pstack plugin is untouched.** **Verify by:** a listing with hashes of `~/.claude/plugins/` before and after the build is the same, and no file this plan changes tells anyone to remove, disable or replace it.
- Lines that no rule in `How` touches stay word for word (Must-have 8, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 21 to 27, 29 and 30 are in main. Plans 34, 36, 38 and 43 are approved and not built; this plan works from the text they leave. Line numbers below are today's.
- **`/cross-mode` has no body.** `skills/cross-mode/SKILL.md` is 7 lines: the frontmatter (name, description "Do any job in the user's in-depth way.", the lock) and the work-like-a-professional line, from plans 21 and 23. Nothing routes a request, does a job, or opens a PR.
- **Ten empty playbooks.** `skills/cross-mode/playbooks/` holds `brain-fog.md`, `build.md`, `compare.md`, `decide.md`, `evaluate.md`, `explain.md`, `find-problems.md`, `fix.md`, `report.md` and `research.md`, all 0 bytes, from the old plan 13, whose playbooks do not carry over (ticket 54).
- **poteto-mode lives only in the pstack plugin.** Its `SKILL.md` (152 lines) and the playbooks `bug-fix.md` (15), `feature.md` (21), `perf-issue.md` (25), `refactoring.md` (16), `investigation.md` (14) and `opening-a-pr.md` (34) are at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/poteto-mode/`. They name `poteto-agent`, `control-ui`, `control-cli`, `deslop`, `why`, Cursor's `/loop`, Cursor cloud agents, Graphite and Origin, none of which this stack has or allows.
- **No helper that can't merge.** `agents/` has no agent for `/cross-mode`. `skills/third-party/pstack/claude-code.md` maps `poteto-agent` to `general-purpose`, which nothing stops from merging. After plan 43, `guard-main.py` names four agents and not a `/cross-mode` helper.
- **No one repairs a single test without a plan.** After plan 43, `cross-verification-chef`'s "Without a plan" bullet has the jobs first tests, better tests and move; `/cross-verification` answers one broken test by offering `/cross-mode`, which can't do it yet. After plan 34, `cross-judge-chef`'s "Reviewing a changed Check" takes a plan as what the change must still demand.
- **Nothing reads critique tickets to fix them.** `skills/cross-critique/playbooks/tickets.md` writes them (GitHub sub-issues, or `critique/<nn>-<slug>/` files with `Status: open`), and its `Out of scope` hands fixing to `/cross-mode`.
- **Nothing turns `/correct`'s commits into PRs.** `skills/correct/SKILL.md` L23 makes one local commit per mistake and pushes nothing.
- **Guides.** `README.md` L230 says "`skills/cross-mode/SKILL.md` is empty." `docs/skill-catalogue.md` and `docs/picking-a-skill.md` have no `/cross-mode` row. The README's agent install loop (L152) does not list a `/cross-mode` helper. `skills/third-party/pstack/ADAPTED.md` has no row for poteto-mode.
- **Checks.** `test/test_doors.py` (plan 21) requires every skill folder to be listed in `rules/cross-doors.md`; this plan adds no skill folder, so the file does not change. `test/test_work_like_a_professional.py` (plan 23) requires the principle line in the first 15 lines of every skill and agent, the new agent included.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **Every `/cross-mode` job that changes the project ends in a PR, even a one-line color change,** and before it opens, a fresh checker and the PR Review each run (2 extra agents), except a change to only wording, which skips the checker.
- ⚠ **`/cross-mode` never changes an existing test itself.** When a job needs one changed, another agent changes it and a second reviews it, which adds 2 agents to that job.
- ⚠ **A second bug found during a job gets its own PR,** which you can close, and no ticket.
- ⚠ **The ten empty files in `skills/cross-mode/playbooks/` are deleted,** and nine new playbooks take their place.
- ⚠ **`guard-main.py` also stops `/cross-mode`'s helper** from merging or pushing to main.
- ⚠ **`cross-verification-chef` gains a fifth job without a plan, "repair one test",** and `cross-judge-chef` checks a `/cross-mode` job and reviews a changed test against the user's request when there is no plan.
- ⚠ **In a project with Job PRs, `/cross-mode` first catches up on them** before your request.
- **`/cross-mode` does almost any job:** questions answered with a picture, bugs, changes, new things, slow and messy things each as one PR, and it opens `/cross-critique`, `/cross-design`, `/cross-prototype` and `/cross-execute` when a request asks for them. It never opens `/cross-plan` or `/cross-map`.
- **`/cross-mode` can fix `/cross-critique` tickets** in either form, and the PR closes the ticket.
- **"Make PRs for what /correct did"** gives one PR per mistake, and your folder stays as it is.
- **`/poteto-mode` and the pstack plugin are unchanged** and can still be typed.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Copy pstack as closely as possible.** `skills/cross-mode/SKILL.md` takes poteto-mode 0.15.36's "Non-negotiables", "Principles", "Autonomy", "Writing the reply" and "Comments" sections, and its playbooks `bug-fix.md`, `feature.md`, `perf-issue.md`, `refactoring.md`, `investigation.md` and `opening-a-pr.md`, line for line, changing only: what the map decided otherwise (as listed in each Task's spec), Cursor names (by `skills/third-party/pstack/claude-code.md`), and things this stack does not have (`poteto-agent`, `control-ui`, `control-cli`, `deslop`, `why`, Cursor's `/loop`, cloud agents, Graphite, Origin, stacks of many PRs, babysitting, shipping). Each difference gets a row note in `ADAPTED.md`, and a clause naming a thing this stack does not have is removed, as ADR 0021 says.
- **What replaces poteto-mode's helpers** (sketch-01): `poteto-agent` → a new agent, `agents/cross-mode-chef/AGENT.md`; `control-ui` and `control-cli` → the project's own `verify-<app>` skill if it has one, otherwise driving the real thing directly (a page in headless Chrome, a command by running it, a full-screen terminal app in `tmux`), and one line in the report that `/create-verification-skill` could make one; `deslop` → one "tidy the diff" step in `opening-a-pr.md`, then `no-comments` before the review, as poteto-mode orders them.
- **`cross-mode-chef`** is a helper for one piece of a `/cross-mode` job: it reads `principle-work-like-a-professional`, then `skills/cross-mode/SKILL.md` in full from the path in its brief; works only in the Job Branch's worktree named in its brief; never pushes, opens a PR or merges; never changes or deletes an existing test; returns what is done, what isn't and any surprises. Its `hooks` hold plan 38's `guard-main.py`, which accepts it as a fifth agent name. Its model comes from `~/.claude/rules/pstack-models.md`'s role line for the job's playbook (`bug-fix`, `feature, refactoring`, `perf-issue`), as the adapter's Subagents section says, so a model is never fixed in its file.
- **The job's checker** is a fresh `cross-judge-chef` briefed "check a /cross-mode job", a new short section of that agent: read the user's request and the Job Branch's diff, run the real thing as the user would, try something the job's own checks did not, look for cheating, and confirm that no existing test was changed except as Must-have 4 allows; reply `ok` or `send back` with proof (`principle-maker-never-has-the-last-word`).
- **Doors** open as `rules/cross-doors.md` way 4 says: the door a request asks for opens straight away with "Opening /<door> on <what>…"; another door during a job is offered in the rules file's form. `rules/cross-doors.md` does not change.
- **Design choices in a job** follow `skills/cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode`, `Approved: <the user's request, word for word>`, `Mode: hands-on`, only when there is more than one sensible arrangement and other parts depend on it (`principle-shaping-or-settled-work`); it runs `architect` itself.
- **Expensive skills are named and judged.** `arena`, `interrogate` and `swarm` stay at their pstack steps as guidance with what each is good for, never "mandatory" (ticket 61); `swarm` tells the user how many agents and why. `how` follows ticket 37's when and when-not. `why` is never started: the chat reads commits and PRs itself.
- **Shared rules named at their steps** (plan 24's Notes): `principle-shaping-or-settled-work` at the routing of a job and every design step, `principle-use-helpers-on-purpose` wherever pstack said "delegate", and `principle-maker-never-has-the-last-word` at the checker, a failed fix and every changed test, on the step's `Principles:` line or in brackets at the end of its sentence.
- **The Job PR** follows `skills/job-pr/SKILL.md` unchanged except one line added to its "The Job Branch": "A bug found during a job whose fix needs that job's change starts from that job's Job Branch, and its PR says `> **Merge #<n> first.**` as plan 38's first lines do." Everything else `/cross-mode` adds is its `## Its Job PR` section, from `04-its-prs.spec.md`.
- **Catch-up.** The first step of `/cross-mode`, before the request, runs `tools/pr-watch check --jobs` and handles what it prints as `job-pr`'s "After It Opens" says (plan 43's note for later plans).
- **Changed tests** go through `playbooks/broken-test.md` steps 3 and 4: a fresh `cross-verification-chef` with the brief "without a plan: repair one test" makes the change in the Job Branch's worktree, and a fresh `cross-judge-chef` does plan 34's Check Review with the user's request in place of the plan. A rejected change is undone and redone by another fresh `cross-verification-chef`, with no limit.
- **Proof of this plan.** Text Checks for the skill, the playbooks, the agents, the hook, `ADAPTED.md` and the guides; a fixture repo with a bare `origin` and a fake `gh` on `PATH` for `guard-main.py` with `cross-mode-chef`, as plans 38 and 43 have; a Check that compares each adapted playbook with pstack 0.15.36 line by line and allows only the changes its Task spec lists; then the seven practice runs of `Final Verification`.
- **This plan's own Checks** are filed by the Verification Handler in this project's Area folders after plan 33's move, in a new Area `cross-mode` (`test/cross_mode/`, `test/coverage/cross-mode.md`), with fixtures in `test/fixtures/plan-46/`.
- **New words and decisions** wait in `## New Words And Decisions` until this plan is merged.
- **Must-have 8 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 9 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project, its GitHub repo's branches and issues, and the user's other projects are unchanged, and `cross-pr-sandbox` holds only made-up projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: /cross-mode: everyday jobs: https://github.com/rosscarmen71/cross-stack/issues/96
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [process] The user said, in full: "run each of the folowing plan tikets and asume that i say yes to all of your sugetions (run in parallel): Plan: Old bugs and tests that can't be trusted #91, Plan: One PR for each map #95, and Plan: /cross-mode: everyday jobs #96". ("tikets" is "tickets", "asume" "assume", "sugetions" "suggestions", "folowing" "following".) The user was not in the chat that wrote this plan. Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "/cross-mode: everyday jobs" (the ticket's name).
- [auto-yes] 🟡 What takes the place of `poteto-agent`? → a new agent, `cross-mode-chef`, that reads `/cross-mode`'s rules and carries plan 38's merge guard (option 1A of `demos/sketch-01-what-replaces-the-helpers.html`; the adapter's `general-purpose` has nothing stopping a merge).
- [auto-yes] 🟡 What takes the place of `control-ui` and `control-cli`? → the project's own `verify-<app>` skill, else driving the real thing directly (`create-verification-skill` is pstack's own "control skill for this repo"; Cursor's control skills belong to its team kit, not pstack).
- [auto-yes] 🟡 What takes the place of `deslop`? → one tidy-the-diff step, then `no-comments` (deslop is Cursor's team kit, not pstack; `no-comments` is already in the stack).
- [auto-yes] 🟡 What do its PRs look like? → `job-pr`'s parts plus the special parts per kind in `demos/04-its-prs.spec.md`, from ticket 70's first-idea samples. Not seen by the user yet: look at demo 04.
- [auto-yes] 🟡 "It opens the first skill straight away, and asks before opening another" → read per request: the door a request asks for opens straight away; a second door during the same job is offered (asking for every later request's door would contradict "starts straight away"; guess).
- [auto-yes] 🟡 A bug found on the way that needs the first fix → its Job Branch starts from the first job's branch, with "Merge #<n> first" (one line added to `job-pr`); one that doesn't need it starts from main.
- [auto-yes] Who makes the change: the chat or a helper? → the chat, unless it can name what a helper makes clearly better (`principle-use-helpers-on-purpose`, settled on the map, wins over poteto-mode's "delegate implementation").
- [auto-yes] Who checks a finished job? → a fresh `cross-judge-chef` briefed "check a /cross-mode job" (it reads everything and edits nothing; ticket 66: one fresh agent, none for wording only).
- [auto-yes] How is "maker never changes an existing test" kept? → the checker's diff check before every PR (Must-have 4), not a new hook (a test-file hook would have to guess what a test is in every language; the diff check covers the chat too, which no agent hook reaches).
- [auto-yes] Who repairs a broken test, and who reviews it? → a fresh `cross-verification-chef` (the only agent that changes tests) with a new job "repair one test", reviewed by plan 34's Check Review in a fresh `cross-judge-chef`, the user's request standing in for the plan (ticket 65: "the agent that builds never repairs a Check. A separate one does, and another confirms").
- [auto-yes] 🟡 How often is a test that failed at random run to prove it is fixed? → at least 50 times, or 5 times as many runs as it took to see it fail, whichever is more (guess, no research).
- [auto-yes] Arena "mandatory" in pstack's Feature step 4? → named as guidance, the agent judges (ticket 61); recorded as a difference in `ADAPTED.md`.
- [auto-yes] A design choice during a job → `/cross-design`'s agent playbook (which runs `architect`), not the door, unless the user asked to see the design (ticket 62: it picks a design itself and says why).
- [auto-yes] After a 🏗️ ticket's design is agreed → built straight away if the user asked to fix the ticket; offered if they only asked about it.
- [auto-yes] A closed critique ticket → one line that it is closed, and nothing done unless the user says they still want it.
- [auto-yes] A critique problem kept in a private file (a security risk on a public project) → fixed, but the PR describes it only as a security fix with no way to use it, and the chat asks before pushing (publishing it can't be undone).
- [auto-yes] How is a `critique/` file ticket closed? → by the PR itself if the file is on the default branch, otherwise the chat sets `Status: closed` in the user's folder once the PR is merged.
- [auto-yes] Which commits are `/correct`'s? → unpushed commits on the current branch that add a guard and a rule-table row, shown in one message before starting; any it isn't sure of is left out and named (ticket 70: a PR never holds changes the user didn't ask for).
- [auto-yes] Work that exists only in the user's folder → asked about first (a wrong guess either builds on the wrong code or leaks unrelated changes).
- [auto-yes] "Stop for the day" → committed on the Job Branch, never pushed, with `resume.md` in its scratch folder, no PR (ticket 54); the full pause-and-pick-up playbook is plan 97's.
- [auto-yes] A slow thing's PR type → `fix`, since `job-pr` allows no `perf` type and plan 36's list was not reopened.
- [auto-yes] A request for a plan or a map → no door, no offer of it; "/cross-mode doesn't write plans or maps", and an offer to do the job itself (ticket 54 and plan 21's "never offer `/cross-plan`").
- [auto-yes] Research asked for while it is off → answered from one or two trusted pages, marked as a guess (map Notes; `principle-work-like-a-professional`).
- [auto-yes] Demo menu? → four ideas built (a day in a pretend chat, where a request goes, which jobs it does itself, its PRs by kind), plus a sketch of the helpers. Offered and not built: a slide deck of one bug fix from start to PR (demo 01's first request already shows it), and a video of a live run (nothing exists to record yet). Then "enough".
- [auto-yes] Global demos approved as built. 🟡 Demo 04's look stays to be checked by the user.
- [auto-yes] Task breakdown? → four Tasks, one after another because they share `skills/cross-mode/SKILL.md`: 46.1 the front door, 46.2 bugs and critique tickets as PRs, 46.3 changes, new things, slow and messy things, 46.4 one broken test and `/correct`'s PRs.
- [auto-yes] Each Task, its demos and the whole plan approved.
- [auto-yes] Permissions? → practice runs only in the sandbox and a test home, GitHub branches and issues made and removed only there, the ten empty playbooks may be deleted, and old Checks freezing changed text may be updated.
- [auto-yes] How is it proven? → seven scripted practice runs in plan 36's `cross-pr-sandbox`, read by a fresh judge, scored by two judges on different models, read by the user (ADR 0031).
- [auto-yes] Which plans go on `Depends-on Plans`? → 34, 36, 38 and 43, whose output this plan uses (plans 21 to 25 and 29 are already in main).
- [auto-yes] New words? → `Found-On-The-Way Bug` and `Mode Helper` (new); two decision records waiting in `New Words And Decisions`.
- [order] Built once plans 34, 36, 38 and 43 are in main (and so 31, 32, 33, 35, 39 and 41 before them).
- [parallel] [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91) and [Plan: One PR for each map](https://github.com/rosscarmen71/cross-stack/issues/95) were written at the same time as this plan, as plans 44 and 45. They may change `agents/hooks/guard-main.py`, `agents/cross-judge-chef/AGENT.md`, `agents/cross-verification-chef/AGENT.md`, `skills/job-pr/SKILL.md` or the README's install loop too; plans that share a file are built one at a time (plan 31), and each adds its own lines without removing another's.
- [later plans] [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97) adds its rows to `## Where Each Request Goes` and its own playbooks, replacing the "until it is built, `figure-it-out`" line, and may reuse `resume.md`.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 46.1 | The front door | type `/cross-mode` with a question and get an answer with a picture and no change; with "find everything wrong with recipe-box" see `/cross-critique` open straight away; with "make a plan for dark mode" get no plan and an offer to just do it | `plan/plan-46/task-1.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/` (the ten empty files deleted)<br>`skills/cross-mode/playbooks/investigation.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`README.md`<br>`docs/skill-catalogue.md`<br>`docs/picking-a-skill.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-46/`<br>the Check files that freeze the text of a file above |  | no |
| 46.2 | Bugs fixed the pstack way, each as a PR | say "the shopping list shows eggs twice" and get a PR with the cause and a test that failed before and passes after, a second PR for a bug it found on the way, and a PR that closes a ❌ critique ticket | `plan/plan-46/task-2.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/bug-fix.md`<br>`skills/cross-mode/playbooks/opening-a-pr.md`<br>`skills/cross-mode/playbooks/critique-ticket.md`<br>`skills/job-pr/SKILL.md`<br>`agents/cross-mode-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`agents/hooks/guard-main.py`<br>`skills/third-party/pstack/ADAPTED.md`<br>`README.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-46/`<br>the Check files that freeze the text of a file above | 46.1 | no |
| 46.3 | Changes, new things, slow things and tidying, each as a PR | say "make the Save button green" and get a small PR with no ceremony; "let people share recipes" and get one real question, then a PR listing the small choices; "search is slow" and get one number before and after; "tidy the storage code" and get a PR where nothing changes for you; agree a design for a 🏗️ ticket and get it built as a PR that closes the ticket | `plan/plan-46/task-3.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/feature.md`<br>`skills/cross-mode/playbooks/perf-issue.md`<br>`skills/cross-mode/playbooks/refactoring.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-46/` | 46.2 | no |
| 46.4 | One broken test, and PRs for /correct's fixes | say "test_search fails sometimes" and get a PR where another agent repaired the test and a second reviewed it, or a bug fix if the app was wrong; say "make PRs for what /correct did" and get one PR per mistake with your other commits left out | `plan/plan-46/task-4.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/broken-test.md`<br>`skills/cross-mode/playbooks/correct-prs.md`<br>`agents/cross-verification-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-46/`<br>the Check files that freeze the text of a file above | 46.3 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: queued until plans 34, 36, 38 and 43 are done in main.
- 2026-12-10: built without the Verification Layer or judges, at the user's request; verification to follow.



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Found-On-The-Way Bug (new)

**Found-On-The-Way Bug**:
A bug a `/cross-mode` job finds that the user did not ask about. It is kept out of that job's `Job PR`, fixed next in a `Job PR` of its own that says the user didn't ask for it, and gets no ticket.
_Avoid_: side bug, drive-by fix, bonus fix

### Glossary: Mode Helper (new)

**Mode Helper**:
A `cross-mode-chef` agent that does one piece of a `/cross-mode` job in its `Job Branch`, under `/cross-mode`'s rules. It cannot merge, push to main or change an existing test.
_Avoid_: poteto-agent, delegate, worker

### Decision record (new)

```md
---
status: accepted
---

# /cross-mode uses the stack's own pieces in place of poteto-mode's helpers

poteto-mode leans on four helpers this stack does not have. `/cross-mode` uses a new agent, `cross-mode-chef`, in place of `poteto-agent`, carrying the hook that stops merging and pushing to main; a project's own `verify-<app>` skill, or driving the real thing directly, in place of Cursor's `control-ui` and `control-cli`; and one tidy-the-diff step followed by `no-comments` in place of Cursor's `deslop`. We chose these because the control skills and `deslop` belong to Cursor's team kit rather than pstack, `create-verification-skill` already makes a project's control skill, and a helper that cannot merge keeps "only the user merges" true without relying on its brief.

## Considered Options

- **Claude Code's general helper for `poteto-agent`.** What the pstack adapter maps it to, but nothing stops it merging.
- **Copying `control-ui`, `control-cli` and `deslop` in.** Their text is built for Cursor and is not part of pstack's licence.
```

### Decision record (new)

```md
---
status: accepted
---

# /cross-mode opens the door a request asks for straight away, and offers any other

Each request's own door, such as `/cross-critique` for "find everything wrong", opens at once with one line. A second door that a job under way would like, such as `/cross-design` in the middle of a feature, is offered with "(yes/no)" first. `/cross-plan` and `/cross-map` are never opened or offered. We read "it opens the first skill straight away, and asks before opening another" this way because asking before each new request's door would break "it says what it understood and starts straight away".

## Consequences

- A design choice inside a job goes to `/cross-design`'s agent playbook, which is not the door, so it needs no offer.
```
