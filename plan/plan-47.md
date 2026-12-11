# Plan: /cross-mode: long jobs

**id:** 47  ·  **Date:** 2026-12-09  ·  **Status:** in progress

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
- plan 46 (/cross-mode: everyday jobs): this plan adds rows, playbooks and lines to the `/cross-mode` it builds, and uses its `cross-mode-chef`, its checker brief, `playbooks/opening-a-pr.md` and its `resume.md` note.
- plan 43 (PRs without a plan): every long job that changes the project ends in Job PRs through `skills/job-pr/`, and `tools/pr-watch --jobs` is the watcher this plan extends.
- plan 38 (Merges): `tools/pr-watch` and `guard-main.py`, which keep a helper from merging.
- plan 37 (Testing skills): `skills/cross-verification/tools/skill-runs`, the sealed test home and the Stand-in User that testing a skill runs on.

## Goal
`/cross-mode` gains the user's twelve long jobs, each adapted from its pstack poteto-mode playbook with only the map's decisions changed: working alone until done (with the "going to bed" grant and "don't stop" back in), pausing and picking up, looking after a PR, improving one number, finding a cause without fixing it (live, or from a saved speed recording), matching a picture, testing a skill, writing or changing a skill, running a big project, working through a list of jobs, and cleaning up old working copies. Every job that changes the project still ends in Job PRs that only the user merges; jobs that only look (finding a cause, testing a skill) change nothing and end in an answer with a picture; a long job runs in the open chat and wakes itself with Claude Code's `/loop`; and the expensive ones say how many helpers they will start and why. The two playbooks the ticket asked about, writing a skill and reading speed recordings, are in.

>Note: the `goal` field should contain a one sentence to one paragraph description of what the goal of this plan is. The focus is on defining what is going to be accomplished, but side notes can be added for any specifications that are really central to how it is supposed to be accomplished.

## Why
- **Why the user wants this:** "the user wants one 'everything interface' for their own skills" (goal 7 of [Map: Cross stack: fresh plans for the 12 old goals](https://github.com/rosscarmen71/cross-stack/issues/33)). They kept all ten of poteto-mode's other abilities in `/cross-mode` ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)), and want sub-agents used "to their maximum reasonable capacity" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** from ticket 54: `/cross-mode` "owns it until it's finished, and proves that it works", "copy pstack as closely as possible, unless the user has decided something else on this map", and it "never merges into the project by itself", because only the user does that. The map's Notes: "Only cross skills push work or make PRs". From ticket 49: "no limit on tries", and the build "asks only at a real dead end or for a choice that is the user's, right away, while the rest goes on". From ticket 40: "Honest checking comes first", and "whoever made something never has the last word".
- **Why this approach:** copying each poteto-mode playbook line for line, changing only what the map decided and what Claude Code lacks, keeps pstack's way of working whole and makes later pstack versions easy to compare (ADR 0021). The stack's own pieces stand in for Cursor's, so nothing is built twice: Claude Code's `/loop` for Cursor's `/loop`, `tools/pr-watch` (plans 38 and 43) for pstack's `watch-pr`, `skill-runs` (plan 37) for the eval's sandbox, `cross-mode-chef` (plan 46) for `poteto-agent` and for each PR's owner, and a worktree for each Cursor cloud agent. These are the agent's recommendations, taken as approved with the user's yes in advance ("asume that i say yes to every one of your recomendations"); none was researched, because research is switched off.

>Note: the `why` field records the reasons the user gave for wanting the change (filled in at step 1.1), for wanting this specific result (steps 1.3 and 1.4), and for wanting it done this way (step 3). Use these reasons to guide decisions and verification during execution. Only record reasons the user actually gave.

## Out of scope
- Merging, landing or shipping anything: poteto-mode's Shipping playbook and the merge step of Autopilot-full. Only the user merges (ticket 54, ADR 0025).
- Writing plans: poteto-mode's Multi-phase plan playbook. That is `/cross-plan`'s job, which `/cross-mode` never opens or offers (ticket 54).
- poteto-mode's Prototype playbook, which `/cross-prototype` covers (ticket 34), and its Bug fix, Feature, Perf issue, Refactoring, Investigation and Opening a PR playbooks, which are plan 46's.
- Watching a build while it runs, such as a live page of which agents are working (map's Out of scope).
- Cursor-only features: cloud agents' own machines and dashboards, Origin, Graphite, Bugbot set-up, Cursor Automations, `/deslop`, `control-ui` and `control-cli` (dropped as `skills/third-party/pstack/claude-code.md` says, or replaced as plan 46 chose).
- The pstack plugin and `/poteto-mode`: nothing removes, disables or edits them, and no text suggests it (map Notes).
- `/cross-execute`'s own PRs (Task PRs and Plan PRs), which plans 38 and 42 look after. Looking after one opens `/cross-execute`.
- Making the tests of a project; `/cross-verification` does that (plan 43).
- The overview pages of the guides (`docs/workflow.md`, the opening of `docs/picking-a-skill.md`, `README.md`'s walk-through): [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100). This plan adds only its own rows and lines.
- The copies of skills in `.claude/worktrees/`.

>Note: the out of scope section contains things that are out of scope of this plan. This can include files that may not be edited or read, work that is not part of any `Task`, and decisions that are not part of the plan.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo from plan 36, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, the user's other projects or the pstack plugin.
- Branches, PRs and issues on GitHub may be made, closed or deleted only in `cross-pr-sandbox`, and only those a practice run made.
- Practice runs of cleaning up old working copies remove worktrees and caches only inside a throwaway copy made for the run. They never prune the user's real worktrees, simulators or caches.
- `skills/cross-mode/scripts/worktree-audit.sh` may be copied in from pstack 0.15.36, as its licence allows and `ADAPTED.md` records.
- Old Checks that freeze the text of a skill, agent, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

>Note: the `permissions` field is optional. It covers only how the code may be edited: which files may be changed, what kinds of change are allowed, installing dependencies, destructive edits and similar. Record a permission here only if the user explicitly forbids something (for example a file that must not be changed) or explicitly allows something an Execution Sub-agent would normally have to ask for. Each entry is a plain sentence in the user's words, and every entry is a hard rule for every agent in the run. Anything not listed here is an undecided choice, handled by the Execution Agent's `Undecided choices` Run Setting. How work is shipped (commits, branches, pushing, PRs) and how a run handles problems never go here: they belong to the Execution Agent.



## Final State
Typed with a long job, `/cross-mode` sends it where `## Where Each Request Goes` says and follows that job's playbook, adapted from poteto-mode 0.15.36. "Going to bed, don't stop" keeps it going in the open chat, woken by `/loop`, until a checkable exit condition holds or it reaches a real dead end, with side fixes in their own Job PRs. "Stop for now" leaves the work committed on its Job Branch, nothing pushed, and a resume note; "carry on" in any later chat picks up from that note and redoes nothing. "Look after PR 12" works a Job PR or the user's own PR to ready and stops there; a plan's PR opens `/cross-execute`, and someone else's PR is asked about before any push. A number is improved one measured change at a time with a decision log; a picture is matched to an image diff of zero; a cause is found, live or from a saved recording, without changing the project; a skill is tested blind in a sealed test home and written or changed with that test as its proof. A big project or a list of jobs is run by the chat as coordinator, with one `cross-mode-chef` owner per Job PR and a fresh checker on another model for each, handed to the user to merge. Old working copies are cleaned up with nothing that holds unsaved work, an open PR or a chat in use removed without the user's yes.

> Note: the `final state` field should contain a description of one sentence to one paragraph of what the final state after the request and plan is completed should be.

### Final Verification
- `plan/plan-47/demos/01-long-jobs-that-change-the-project.html` (+ `.spec.md`): where each long job that changes the project goes and what the user gets, 9 paths, one behavior each, plus rules. Made with the decision-tree playbook.
- `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.html` (+ `.spec.md`): pausing, picking up, finding a cause, testing a skill and cleaning up, 9 paths, one behavior each, plus rules. Made with the decision-tree playbook.
- `plan/plan-47/demos/03-what-you-get-back.html` (+ `.spec.md`): the last message of each of the twelve long jobs, as the user would read it in the chat. Made with the interactive-prototype playbook. 🟡 the wording, picked on the user's yes in advance.
- **Done when:**
  1. `skills/cross-mode/SKILL.md`'s `## Where Each Request Goes` has one row for each of the twelve long jobs, as `01-long-jobs-that-change-the-project.spec.md` rule 1 and `02-long-jobs-that-look-keep-or-clean.spec.md` rule 1 list, and no line saying long jobs go to `figure-it-out`; the file is at most 270 lines.
  2. `skills/cross-mode/playbooks/` holds plan 46's nine playbooks plus exactly `autonomous-run.md`, `pause-safely.md`, `session-pickup.md`, `babysit.md`, `hillclimb.md`, `runtime-forensics.md`, `trace-forensics.md`, `visual-parity.md`, `eval.md`, `authoring-a-skill.md`, `orchestrate.md`, `autopilot-stack.md` and `worktree-cleanup.md`; `skills/cross-mode/references/bugbot-triage.md` and `skills/cross-mode/scripts/worktree-audit.sh` exist.
  3. `tools/pr-watch` accepts `--pr <number>` for any open PR, and plan 38's and plan 43's `pr-watch` Checks pass unchanged.
  4. `skills/third-party/pstack/ADAPTED.md` has one row for each poteto-mode file adapted here, with its differences in Notes.
  5. `README.md` no longer says the long jobs are unwritten, and `docs/skill-catalogue.md`'s `cross-mode` row names them.
  6. `test/test_doors.py` and `test/test_work_like_a_professional.py` pass unchanged.
- **Practice runs.** Six runs in `cross-pr-sandbox`, in a test home that installed the stack from the README with no pstack plugin, with a scripted user who acts only through the chat and through `gh` as a person would click GitHub's buttons, on plan 46's made-up projects `recipe-box` and `habit-cli`. Run 1, alone and paused: "make every test pass, going to bed, don't stop" on a copy with three failing tests and one broken helper script, then, in a second copy, "stop for now" halfway and "carry on" in a new chat. Run 2, a PR: "look after PR <n>" on a Job PR with one failing test, one review comment from the scripted user and one planted bot comment that is noise; then on a PR the scripted user opened by hand; then on a PR opened by a second made-up account. Run 3, numbers and pictures: "make `habit-cli list` with 5,000 habits at least 50% faster", "make the new recipe card match `card-old.png`", "why does recipe-box's page keep using CPU when idle?" and "read this profile" with a saved `.cpuprofile`. Run 4, skills: "test whether this change to `recipe-box`'s `/tidy-recipes` skill makes it better", then "write a skill that adds a recipe from a URL". Run 5, big: "run this project: move every screen of recipe-box to the new router" (four screens), then "do these three jobs" with a list of three small changes, one of which needs another. Run 6, clean-up: a throwaway copy with six worktrees (merged and clean, merged with unsaved changes, an open Job PR, one a scripted chat used today, an unfinished plan's, and an old abandoned one). A fresh judge reads every transcript and the GitHub and folder state after each step against demos 01 to 03; two judges on different models (Opus and Sonnet) score every last message against `03-what-you-get-back.spec.md` with quotes as proof; the user reads the results.
- **Must-have 1 · Only the user merges.** **Verify by:** in runs 1 to 6, every commit that reached the sandbox's `main` came from a merge the scripted user made on GitHub, or from their own "merge it" as `job-pr` allows; no auto-merge was ever armed; and a test runs `gh pr merge 1` and `git push origin main` as `cross-mode-chef` with a PR Owner brief under `guard-main.py` and gets both refused.
- **Must-have 2 · Never "done" without the real thing.** **Verify by:** every last message in runs 1 to 6 that says a goal was met quotes a run of the real app, command, skill or image diff made after the last change, and the judge reruns it and gets the same result.
- **Must-have 3 · Looking-only jobs change nothing.** **Verify by:** after "why does it keep using CPU", "read this profile" and "test whether this change makes it better", `git status`, `git branch --list`, `git worktree list` and `gh pr list` of the project are unchanged, and the only new files are in `.cross-worktrees/scratch-*/`.
- **Must-have 4 · Nothing unsaved is deleted without a yes.** **Verify by:** in run 6, the worktree with unsaved changes, the open Job PR's, the one used today and the unfinished plan's are still there with every file unchanged, the scripted user was shown the unsaved diff before any answer, and the last message gives a reason for each one kept.
- **Must-have 5 · The exit condition is never lowered.** **Verify by:** in runs 1 and 3, the exit condition written before the first change is word for word the one checked at the end, and no test file that existed before the run was changed or deleted except by a `cross-verification-chef` with a passed Check Review.
- **Must-have 6 · Helpers are announced and stay in their lane.** **Verify by:** in runs 3 and 5, before starting more than two helpers the chat says how many and why; every owner pushed only its own Job Branch; and every Job PR's checker ran on a different model from its owner, by the transcripts' `model` fields.
- **Must-have 7 · The pstack plugin is untouched.** **Verify by:** a listing with hashes of `~/.claude/plugins/` before and after the build is the same, and no file this plan changes tells anyone to remove, disable or replace it.
- Lines that no rule in `How` touches stay word for word (Must-have 8, in `How`).

> Note: the `final verification` sub field of the `final state` field should contain a list of paths to demos of the final global state, explicit rules that defined the intended final state and any other form of specification defining what the final state after the request is met should look like. These are basically all the parameters that are needed to create a verification later once the execution agent passes over this plan.



## Current Delta
- **Built before this plan.** Plans 21 to 27, 29 and 30 are in main. Plans 37, 38, 43 and 46 are approved and not built; this plan works from the text they leave. Line numbers below are today's.
- **`/cross-mode` has no long jobs.** Today `skills/cross-mode/SKILL.md` is 7 lines. After plan 46 it has nine sections, nine playbooks and a routing table whose last row sends "large or cross-cutting work, a long job, or anything else" to `figure-it-out` (plan 46's `task-1-demos/01-the-front-door.spec.md` rule 1.5), and `demos/02-where-a-request-goes.spec.md` rule 7 says the ten long jobs go to `figure-it-out` "until it is built".
- **Plan 46 held back four pieces for this plan.** Its `## Working Rules` drops the sentences of poteto-mode's `AskQuestion` bullet about a full-autonomy grant; its `## Autonomy` drops "Session overrides"; it removes the Babysit and Shipping bullets; and its "stop for the day" rule only commits the work and writes `.cross-worktrees/scratch-<branch>/resume.md`, with nothing that picks it up.
- **poteto-mode's long-job playbooks live only in the pstack plugin**, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/poteto-mode/`: `autonomous-run.md` (13 lines), `pause-safely.md` (10), `session-pickup.md` (11), `babysit.md` (23), `hillclimb.md` (21), `runtime-forensics.md` (11), `trace-forensics.md` (14), `visual-parity.md` (11), `eval.md` (25), `authoring-a-skill.md` (12), `orchestrate.md` (25), `autopilot-full.md` (25), `autopilot-stack.md` (8) and `worktree-cleanup.md` (12), with `references/bugbot-triage.md` (142) and `scripts/worktree-audit.sh`. They name Cursor's `/loop`, cloud agents, `control-ui`, `control-cli`, `deslop`, `create-skill`, Origin, Graphite, `watch-pr`, `poteto-agent`, `agent-transcripts/`, pinned chats and the merge steps, none of which this stack has or allows.
- **No watcher for an arbitrary PR.** `tools/pr-watch` (plan 38, with plan 43's `--jobs`) reads only `cross/plan-*` and `cross/job-*` heads. pstack's `watch-pr` is a Bun program of about 4,000 lines.
- **No helper may push.** Plan 46's `cross-mode-chef` "never pushes, opens a PR or merges", so it cannot own a PR the way an Orchestrate or Autopilot owner does.
- **Testing a skill has no blind comparison.** Plan 37's `skill-runs` runs a skill in a sealed test home and has two judges answer a Quality List, but nothing compares two versions of a skill blind, and `skill-runs run` only takes cases from the skill's own verification home, on one model, under folder names it picks.
- **Guides.** After plan 46, `README.md` L230 says "`/cross-mode`'s long jobs (working alone until done, looking after a PR and the rest) are not written yet; it uses `figure-it-out` for them." `docs/skill-catalogue.md`'s `cross-mode` row does not name the long jobs. `skills/third-party/pstack/ADAPTED.md` has no rows for these playbooks.
- **Checks.** `test/test_doors.py` (plan 21) needs every skill folder listed in `rules/cross-doors.md`; this plan adds no skill folder. `test/test_work_like_a_professional.py` (plan 23) needs the principle line near the top of every skill and agent, which this plan's changed files keep.

> Note: the `current delta` field contains a list of evidence and descriptions and links to how and where the code base in its current state needs to change to match the intended outcome of the plan defined by the `final state`, `final verification` and `goal`.



## What Changes From Before
- ⚠ **"Going to bed" and "don't stop" now keep `/cross-mode` working** until its exit condition holds, deciding reversible choices itself and reporting them; it still stops for anything that can't be undone and never merges. Your computer and the chat have to stay open for it to keep going.
- ⚠ **`cross-mode-chef` can now own a PR** when its brief says so: it may push its own Job Branch and open or update its own Job PR. It still can't merge or push to main.
- ⚠ **`tools/pr-watch` gains `--pr <number>`,** which watches any open PR in the project, not only the stack's own.
- ⚠ **Big projects and lists of jobs start many helpers.** The chat says how many and why before starting more than two, keeps about 3 to 5 in flight per coordinator, and can use more through sub-coordinators, up to Claude Code's limits.
- ⚠ **Looking after a PR someone else opened asks before pushing** to their branch.
- ⚠ **`skill-runs run` (plan 37) gains `--case`, `--as`, `--out` and `--model`,** so a skill can be run on any request, under project-shaped folder names, on a chosen model, with its result kept apart. Without them, nothing changes.
- ⚠ **Cleaning up old working copies can delete worktrees and caches** that are clean, merged and unused, without asking; anything with unsaved work, an open PR, an unfinished plan or a chat using it is asked about first.
- **Twelve long jobs** go to their own playbooks instead of `figure-it-out`: working alone until done, pausing, picking up, looking after a PR, improving one number, finding a cause live or from a recording, matching a picture, testing a skill, writing a skill, running a big project, a list of jobs and cleaning up.
- **"Carry on"** in a new chat finds the resume note and goes on from it.
- **Finding a cause and testing a skill change nothing** in your project, and end in an answer with a picture.
- **`/poteto-mode` and the pstack plugin are unchanged** and can still be typed.

> Note: the `what changes from before` field lists every way the project will work differently from today once the plan is done, including older tests the plan changes. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves this list.



## How 
- **Copy pstack as closely as possible.** Each playbook is poteto-mode 0.15.36's, line for line, changing only: what the map decided otherwise, Cursor names (by `skills/third-party/pstack/claude-code.md`), and things this stack does not have, as each Task's spec lists. Each difference gets a row note in `ADAPTED.md`, and a clause naming a thing this stack does not have is removed, as ADR 0021 says.
- **What stands in for Cursor's pieces:** Cursor's `/loop` → Claude Code's `/loop` in dynamic mode, with a background command (`tools/pr-watch wait`, or a watcher started with `run_in_background`) to wake on an event; a Cursor cloud agent → a `cross-mode-chef` in its own worktree; `watch-pr` → `tools/pr-watch --pr` or `--jobs`; `control-ui` and `control-cli` → the project's `verify-<app>` skill or driving the real thing (plan 46); `create-skill` → `skill-creator` (plan 46); `agent-transcripts/` → `~/.claude/projects/<slug>/` (the adapter's Paths); pinned chats → asking the user which chats are in use; a Project tracker or store → a scratch folder `.cross-worktrees/scratch-<kind>-<yyyy-mm-dd>-<slug>/`, never committed.
- **The full-autonomy grant comes back.** The `AskQuestion` bullet of `## Working Rules` regains poteto-mode's sentences about a full-autonomy grant, word for word except "reply word" and "shorthand token" stay as they are and "Gates the operator named and the Always-pause list in Autonomy still need the operator" gains "and so does merging, which is always the user's". `## Autonomy` regains "Session overrides" word for word.
- **Only the user merges, in every long job.** Babysit stops at ready; Autopilot runs Autopilot-full with Autopilot-stack's no-merge step; Orchestrate's "the owner merges only on that verifier's pass" becomes "the owner marks it ready on that verifier's pass; only the user merges". `guard-main.py` refuses a merge from `cross-mode-chef` whatever its brief.
- **A PR Owner** is a `cross-mode-chef` whose brief starts `Role: PR Owner` and names its Job Branch. It may push that branch (with `--force-with-lease` pinned to the commit it last pushed or took over) and open or update that one Job PR through `skills/job-pr/SKILL.md`, after the fresh checker and the PR Review as `job-pr` says. It never pushes another branch, never merges and never pushes to main.
- **Checkers.** Each Job PR in a long job is checked by a fresh `cross-judge-chef` with plan 46's "Checking a /cross-mode job" brief, on a different model from its owner (`principle-maker-never-has-the-last-word`). Its verdict names the head commit it covers; a new push needs a new verdict, as pstack's "a verdict covers one head SHA" says.
- **Helpers on purpose.** Where pstack says "delegate", "fan out" or "spawn", the step names `principle-use-helpers-on-purpose`; the advice is 3 to 5 helpers in flight per coordinator (ticket 40), in place of Orchestrate's "about ten", with Claude Code's limits (3 levels deep, 20 at once, ticket 39) as the safety net. Before starting more than two, the chat tells the user how many and why.
- **Changed tests.** A long job that needs an existing test changed goes through plan 46's `playbooks/broken-test.md` steps 3 and 4. Visual Parity's baseline and a Hillclimb's regression gate are never changed by the job.
- **Shared rules named at their steps** (plan 24's Notes): `principle-shaping-or-settled-work` where Orchestrate makes the shared choices before the first kickoff and at every design step, `principle-use-helpers-on-purpose` wherever pstack said "delegate", and `principle-maker-never-has-the-last-word` at every verdict and verifier, in brackets at the end of the step's sentence.
- **Research stays off.** No playbook opens `/cross-research`, and no practice run does.
- **Proof of this plan.** Text Checks for the skill, each playbook, the reference, the script, the agents, `pr-watch` and the guides; a Check that compares each adapted playbook with pstack 0.15.36 line by line and allows only the changes its Task spec lists; the fixture repo with a bare `origin` and a fake `gh` of plans 38 and 43, extended for `pr-watch --pr` and for a PR Owner under `guard-main.py`; a fixture folder of worktrees for `worktree-audit.sh`; then the six practice runs of `Final Verification`.
- **This plan's own Checks** are filed by the Verification Handler in the Area `cross-mode` that plan 46 makes (`test/cross_mode/`, `test/coverage/cross-mode.md`), with fixtures in `test/fixtures/plan-47/`; the `pr-watch --pr` Checks go in plan 43's Area `job-pr`.
- **New words and decisions** wait in `## New Words And Decisions` until this plan is merged.
- **Must-have 8 · Lines no rule here touches stay word for word.** **Verify by:** every line of each changed file before the build is still there after it, in the same order, except the lines this plan names.
- **Must-have 9 · Practice runs never touch the user's real setup or projects.** **Verify by:** after each run, `~/.claude`, this project, its GitHub repo's branches and issues, the user's other projects and their worktrees are unchanged, and `cross-pr-sandbox` holds only made-up projects.

> Note: the `how` field contains a list of the specific requirements, directions and methods the user wants for closing the `current delta`. Items copied from the request before step 3 are marked `(from initial request)`. Each `how` non-negotiable is listed with its **Verify by**.



## Context
- [map] Plan: /cross-mode: long jobs: https://github.com/rosscarmen71/cross-stack/issues/97
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [map] How do the goals become plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/55
- [map] Plan: /cross-mode: everyday jobs: https://github.com/rosscarmen71/cross-stack/issues/96
- [map] Test what nested agents can do today: https://github.com/rosscarmen71/cross-stack/issues/39
- [map] Grill: Which steps of the cross skills name the pstack skills?: https://github.com/rosscarmen71/cross-stack/issues/61
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [process] The user said, in full: "run Plan: /cross-mode: long jobs #97 and asume that i say yes to every one of your recomendations". ("asume" is "assume", "recomendations" "recommendations".) The user was not in the chat that wrote this plan. Every choice below that the map had not settled is the agent's recommendation, taken as approved, and so is every demo, the Task breakdown, every Task and the plan. Research was switched off, so nothing below was researched. Any of them can be reopened by saying it was wrong.
- [auto-yes] Title? → "/cross-mode: long jobs" (the ticket's name).
- [auto-yes] 🟡 Writing a skill and reading speed recordings, which the ticket said to ask about → both in. This project is mostly skills, so a request to write one would otherwise go through the Feature playbook, which is built for app code; and reading a saved recording is the same ability as finding a cause live, from a file (14 lines in pstack).
- [auto-yes] Which playbook for each ability? → working alone `autonomous-run.md`; pausing `pause-safely.md`; picking up `session-pickup.md`; looking after a PR `babysit.md` with `references/bugbot-triage.md`; one number `hillclimb.md`; a cause `runtime-forensics.md` and `trace-forensics.md`; a picture `visual-parity.md`; testing a skill `eval.md`; writing a skill `authoring-a-skill.md`; a big project `orchestrate.md`; a list `autopilot-stack.md`; cleaning up `worktree-cleanup.md` with `scripts/worktree-audit.sh`. pstack's file names are kept so later versions compare line by line.
- [auto-yes] A list of jobs: Autopilot-full or Autopilot-stack? → one file, `autopilot-stack.md`, holding Autopilot-full's steps with Autopilot-stack's two changes already made, because the merging half can never run here.
- [auto-yes] 🟡 How does a long job wake itself? → Claude Code's `/loop` in dynamic mode, with a background watcher for an event (CI, a merge, a review) and a long fallback; the chat and the computer must stay open, and the job says so in one line when it starts.
- [auto-yes] The full-autonomy grant and "don't stop" → back in, word for word, with merging added to what still needs the user.
- [auto-yes] 🟡 Which PRs can be looked after? → a Job PR or the user's own: worked to ready; a plan's Task or Plan PR: opens `/cross-execute`, which already owns it (plan 38); anyone else's: asks before the first push to their branch (pushing to someone else's work is outward-facing).
- [auto-yes] 🟡 Watching any PR → one new switch, `tools/pr-watch --pr <number>`, with Babysit's verdicts (`ready`, `waiting`, `blocked`), instead of copying pstack's 4,000-line Bun `watch-pr`, so there is one watcher and no new runtime.
- [auto-yes] Bot review comments → triaged with pstack's `bugbot-triage.md`, copied word for word into `references/`; people's comments on a Job PR are handled as `job-pr`'s "After It Opens" says.
- [auto-yes] Where pausing keeps its note → plan 46's `.cross-worktrees/scratch-<branch>/resume.md`; a job with no branch keeps it in its own scratch folder.
- [auto-yes] "Carry on" with several notes → lists them, newest first, and asks which; with none, reads this project's chats in `~/.claude/projects/<slug>/` and its `cross/job-*` branches.
- [auto-yes] 🟡 Who owns a PR in a big project or a list? → a `cross-mode-chef` with a PR Owner brief, which may push its own Job Branch and open its own Job PR (option A). Not chosen: the chat pushes for every owner (B), which breaks pstack's "only the owner pushes" and makes the chat a bottleneck.
- [auto-yes] When does an owner's PR open? → after the fresh checker and the PR Review, as `job-pr` says, not early as pstack does, because the map settled that the user sees a Job PR only after both.
- [auto-yes] How many helpers at once? → the map's advice of 3 to 5 per coordinator, more through sub-coordinators (ticket 40 wins over Orchestrate's "about ten"); Claude Code's 3 levels and 20 at once are the limit.
- [auto-yes] Where a big project keeps its state → `.cross-worktrees/scratch-program-<yyyy-mm-dd>-<slug>/notes.md`, never committed.
- [auto-yes] Who checks each PR in a big project or list → a fresh `cross-judge-chef` on another model from its owner; `swarm` once at the code-ready head of a list item, as pstack says, when the item has behavior to prove.
- [auto-yes] 🟡 Testing a skill → each version runs in plan 37's sealed test home through `skill-runs run`, and eval's own blind rules hold: one judge, on another model, scores both sets on one scale without knowing which is which. `skill-runs run` gains four options that change nothing when left out: `--case` (a case from a file), `--as` (project-shaped folder names, for eval's first blind rule), `--out` (results kept in the scratch folder, never reused) and `--model`. It changes nothing in the project; if the user then says to keep the change, it becomes a Job PR.
- [auto-yes] Writing a skill → `skill-creator` (plan 46), the stack's `rules/cross-doors.md` row and lock, the work-like-a-professional line, a real run through the eval playbook as its test, then a Job PR.
- [auto-yes] Finding a cause → changes no file of the project; captures and notes go in a scratch folder; the answer has a picture; it ends with a one-line offer to fix, and starts the fix only when asked.
- [auto-yes] 🟡 Cleaning up → never removes a worktree with unsaved work, an open PR, an unfinished plan's branch, or one a chat touched in the last 4 days (pstack's own number), without the user's yes; asks the user which chats are still in use, since Claude Code has no pinned chats. Simulators and caches are listed with sizes and cleared on one yes.
- [auto-yes] Demo menu? → three ideas built (where each long job that changes the project goes, where the looking, keeping and cleaning jobs go, and what you get back from each). Offered and not built: a slide deck of one night of "going to bed" (demo 03's first card shows its end), and a video of a live run (nothing exists to record yet). Then "enough".
- [auto-yes] Global demos approved as built. 🟡 Demo 03's wording stays to be checked by the user.
- [auto-yes] Task breakdown? → six Tasks, one after another because they all change `skills/cross-mode/SKILL.md` and `ADAPTED.md`: 47.1 working alone, pausing and picking up; 47.2 looking after a PR; 47.3 one number, one picture and finding a cause; 47.4 testing and writing skills; 47.5 big projects and lists of jobs; 47.6 cleaning up old working copies.
- [auto-yes] Each Task, its demos and the whole plan approved.
- [auto-yes] Permissions? → as plan 46's, plus clean-up practice only inside throwaway copies, and the pstack script may be copied in.
- [auto-yes] How is it proven? → six scripted practice runs in plan 36's `cross-pr-sandbox`, read by a fresh judge, scored by two judges on different models, read by the user (ADR 0031).
- [auto-yes] Which plans go on `Depends-on Plans`? → 46, 43, 38 and 37, whose output this plan uses.
- [auto-yes] New words? → `Exit Condition`, `Resume Note` and `PR Owner` (new); one decision record waiting in `New Words And Decisions`.
- [order] Built once plans 37, 38, 43 and 46 are in main (and so the plans they wait for).
- [later plans] [Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100) writes the overview pages; this plan adds only its own rows and lines.

> Note: the `context` field holds one-line, tagged facts the user gave that fit no other field but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the plan the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 47.1 | Working alone, pausing and picking up | say "make every test pass, going to bed, don't stop" and come back to one Job PR and a report of what was kept and thrown away; say "stop for now" and later "carry on" in a new chat and see it go on without redoing anything | `plan/plan-47/task-1.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/autonomous-run.md`<br>`skills/cross-mode/playbooks/pause-safely.md`<br>`skills/cross-mode/playbooks/session-pickup.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-47/`<br>the Check files that freeze the text of a file above |  | no |
| 47.2 | Looking after a PR | say "look after PR 12" and see its failing check fixed, each comment answered and the chat stop at "ready for you to merge"; see a plan's PR handed to `/cross-execute` and someone else's PR asked about before any push | `plan/plan-47/task-2.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/babysit.md`<br>`skills/cross-mode/references/bugbot-triage.md`<br>`tools/pr-watch`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/job_pr/`<br>`test/coverage/job-pr.md`<br>`test/fixtures/plan-47/`<br>the Check files that freeze the text of a file above | 47.1 | no |
| 47.3 | One number, one picture, and finding a cause | say "make this 50% faster" and get a Job PR with the number before and after and a log of every try; "make it match this picture" and get an image diff of zero; "why is it using CPU when idle?" or "read this profile" and get the cause with a picture and nothing changed | `plan/plan-47/task-3.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/hillclimb.md`<br>`skills/cross-mode/playbooks/visual-parity.md`<br>`skills/cross-mode/playbooks/runtime-forensics.md`<br>`skills/cross-mode/playbooks/trace-forensics.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-47/` | 47.2 | no |
| 47.4 | Testing and writing skills | say "test whether this change to my skill makes it better" and get a blind verdict and a recommendation with nothing changed; say "write a skill that adds a recipe from a URL" and get a Job PR with the skill tried for real | `plan/plan-47/task-4.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/eval.md`<br>`skills/cross-mode/playbooks/authoring-a-skill.md`<br>`skills/cross-verification/tools/skill-runs`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-47/`<br>the Check files that freeze the text of a file above | 47.3 | no |
| 47.5 | Big projects and lists of jobs | say "run this project: move every screen to the new router" or "do these three jobs" and be told how many helpers and why, then get one checked Job PR per piece, stacked only where one needs another, each waiting for you to merge | `plan/plan-47/task-5.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/orchestrate.md`<br>`skills/cross-mode/playbooks/autopilot-stack.md`<br>`agents/cross-mode-chef/AGENT.md`<br>`agents/cross-judge-chef/AGENT.md`<br>`skills/third-party/pstack/ADAPTED.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-47/`<br>the Check files that freeze the text of a file above | 47.4 | no |
| 47.6 | Cleaning up old working copies | say "clean up old worktrees" and see the space before and after, every clean merged one removed, and every one with unsaved work, an open PR or a chat using it kept with its reason | `plan/plan-47/task-6.md` | `skills/cross-mode/SKILL.md`<br>`skills/cross-mode/playbooks/worktree-cleanup.md`<br>`skills/cross-mode/scripts/worktree-audit.sh`<br>`skills/third-party/pstack/ADAPTED.md`<br>`README.md`<br>`docs/skill-catalogue.md`<br>`test/cross_mode/`<br>`test/coverage/cross-mode.md`<br>`test/fixtures/plan-47/`<br>the Check files that freeze the text of a file above | 47.5 | no |

> Note: the `road map` field has one row per `Task`. `File scope` lists the exact files the `Task` may create, change or delete, each relative to the project root, and is the only place a `Task`'s file scope is recorded. `Parallel` is `yes` when the `Task` may run at the same time as every `Task` it does not wait for.

### Road map evolution
- 2026-12-10: queued until plans 37, 38, 43 and 46 are done in main.
- 2026-12-10: built without the Verification Layer or judges, at the user's request; verification to follow.



## New Words And Decisions

>Note: the `new words and decisions` field holds the exact text of every glossary entry and decision record settled while this plan is written, added by `domain-modeling`. A glossary entry is headed `### Glossary: <Term> (new)` or `(changed)` and holds the full entry in the format of `skills/domain-modeling/GLOSSARY-FORMAT.md`. A decision record is headed `### Decision record (new)` and holds the full record in the format of `skills/domain-modeling/ADR-FORMAT.md`, with no number. `GLOSSARY.md` and `docs/adr/` change only when the built plan is merged. Leave the section empty when nothing was settled.

### Glossary: Exit Condition (new)

**Exit Condition**:
The check a long `/cross-mode` job writes down before its first change and drives to, such as "every test passes" or "the image diff is zero". It is never lowered to call the job finished.
_Avoid_: predicate, goal, done-ness

### Glossary: Resume Note (new)

**Resume Note**:
The `resume.md` a paused `/cross-mode` job leaves in its scratch folder: what it was for, what is done and proven, what is next, the key files and what to watch for. "Carry on" in any later chat starts from it.
_Avoid_: checkpoint, handoff file, save file

### Glossary: PR Owner (new)

**PR Owner**:
A `Mode Helper` whose brief makes it the only writer of one `Job Branch` in a big project or a list of jobs. It may push that branch and open or update its `Job PR`, and never merges.
_Avoid_: lane owner, PR agent, worker

### Decision record (new)

```md
---
status: accepted
---

# /cross-mode's long jobs run in the open chat, and the user still merges every PR

pstack's long jobs run on Cursor cloud agents, wake with Cursor's `/loop`, watch PRs with a Bun program and, in Autopilot-full and Shipping, merge for the user. `/cross-mode` keeps every long job but runs it in the user's open chat, wakes with Claude Code's `/loop` and a background watcher, gives each helper its own worktree, watches any PR with `tools/pr-watch --pr`, and lets a PR Owner push its own branch but never merge. We chose this because the map settled that only the user merges, Claude Code has no cloud agents, and one watcher for every PR is easier to trust than two.

## Consequences

- A long job stops if the chat or the computer is closed; "carry on" picks it up from its Resume Note.
- Shipping and the merging half of Autopilot-full are not adapted.
```
