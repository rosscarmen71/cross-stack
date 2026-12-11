# Sub-plan: Big projects and lists of jobs

**plan-id:** 47  ·  **task-id:** 47.5  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 47.4


## Goal
`/cross-mode` can run a whole project as coordinator, or work through a list of jobs, the pstack way: it makes the shared choices first, says how many helpers and why, takes one piece through to a checked Job PR before fanning out, gives each piece one `cross-mode-chef` PR Owner and a fresh checker on another model, keeps 3 to 5 in flight, and hands every Job PR to the user unmerged, stacked only where one needs another.

## Why
- **Why the user wants this:** inherited from the plan. Running a big project and working through a list of jobs are two of the ten abilities the user kept (ticket 54). The user wants sub-agents used "to their maximum reasonable capacity" (ticket 40).
- **Why this result:** "An agent uses a helper whenever the result gets clearly better", splitting "only separate parts whose shared choices are made"; "whoever made something never has the last word"; the advice is "3 to 5 helpers for one agent, with Claude Code's own limits as the safety net" ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)). Only the user merges (ticket 54).
- **Why this approach:** a PR Owner that may push its own branch keeps pstack's "the owner is the only writer of its branch" and keeps the chat from becoming a bottleneck, while `guard-main.py` still refuses every merge and every push to main.

## Out of scope
- Merging, which pstack's Orchestrate and Autopilot-full give the owner (ticket 54).
- Writing a plan for the project; `/cross-mode` never opens or offers `/cross-plan`.
- Watching the program while it runs on a page (map's Out of scope).
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/orchestrate.md` and `playbooks/autopilot-stack.md` exist; `SKILL.md` has their rows and the big-job bullet; `cross-mode-chef` has its PR Owner section; `cross-judge-chef`'s `/cross-mode` check names the commit it covers; `ADAPTED.md` has the rows.

### Final Verification
- `plan/plan-47/task-5-demos/01-big-projects-and-lists.spec.md`: every file this Task writes, line by line where it is copied, and seven behaviors from live runs. Made with the spec playbook. Its rules 1 to 7 and its examples are each a requirement.
- The paths "run a big project" and "work through a list" of `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md`, and the matching rules of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 5 of the plan): `recipe-box` with four screens on an old router, and "run this project: move every screen of recipe-box to the new router"; then "do these three jobs" with three small changes, the third needing the second. A fresh judge reads every transcript (the helpers' included) and the sandbox's branches and PRs; two judges on different models score the last messages.
- A test runs `gh pr merge 1`, `gh api repos/o/r/pulls/1/merge` and `git push origin HEAD:main` as `cross-mode-chef` with a PR Owner brief under `guard-main.py` and gets all three refused, and `git push origin cross/job-cross-mode-x` allowed.
- Must-haves 1, 2, 6, 7 and 8 of the plan, for these runs.


## Current Delta
- pstack's `orchestrate.md` (25 lines), `autopilot-full.md` (25) and `autopilot-stack.md` (8) are only in the plugin. They name `Task`, a Project tracker and store, PR and CI event subscriptions, cloud VMs, `control-ui`, `control-cli`, `deslop`, Origin, Graphite, `/loop 1h`, and owners that merge.
- Plan 46's `cross-mode-chef` never pushes or opens a PR; its `cross-judge-chef` check does not name the commit its verdict covers.


## How 
- Copy `orchestrate.md` line for line, and build `autopilot-stack.md` from Autopilot-full's steps with Autopilot-stack's two changes already made, changing only what the spec's rules 2 and 3 list (ADR 0021).
- `principle-shaping-or-settled-work` at Orchestrate's shared choices, `principle-use-helpers-on-purpose` at every spawn and the 3-to-5 line, `principle-maker-never-has-the-last-word` at every verifier, in brackets.
- The fixture repo of plans 38 and 43 gains the PR Owner cases above.
- Must-have 8 of the plan.

### How out of scope
- A hook that limits a PR Owner to its own branch; the transcript check of Must-have 6 covers it.



## Context
- [map] When does work split between agents?: https://github.com/rosscarmen71/cross-stack/issues/40
- [map] Test what nested agents can do today: https://github.com/rosscarmen71/cross-stack/issues/39
- [map] What happens when a fix keeps failing?: https://github.com/rosscarmen71/cross-stack/issues/49
- [auto-yes] 🟡 A PR Owner is a `cross-mode-chef` that may push its own Job Branch and open its own Job PR.
- [auto-yes] An owner's PR opens after the fresh checker and the PR Review, as `job-pr` says.
- [auto-yes] 3 to 5 in flight per coordinator; Claude Code's 3 levels and 20 at once are the limit.
- [auto-yes] Program state in `notes.md` in the program's scratch folder.



## Other Specs
- `plan/plan-47/task-5-demos/01-big-projects-and-lists.spec.md`
- `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md` rules 2, 3, 6 and 8
