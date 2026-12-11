# Sub-plan: Looking after a PR

**plan-id:** 47  ·  **task-id:** 47.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 47.1


## Goal
"Look after PR 12" works the PR to ready the pstack way, in the mode the request asks for, and stops there for the user to merge. A plan's PR opens `/cross-execute`; someone else's PR is asked about before the first push. `tools/pr-watch` gains `--pr <number>` so any PR can be watched, and bot comments are triaged with pstack's rubric.

## Why
- **Why the user wants this:** inherited from the plan. Looking after a PR is one of the ten abilities the user kept (ticket 54).
- **Why this result:** "Babysitting never authorizes merging" in pstack, and here nothing does: only the user merges (ticket 54, [Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70)). A plan's PRs are already looked after by its run (plan 38).
- **Why this approach:** one watcher for every PR, the one the stack already has, rather than a second 4,000-line program in another language.

## Out of scope
- Merging, landing or shipping (pstack's Shipping playbook).
- A plan's Task and Plan PRs, which `/cross-execute` looks after (plan 38).
- What `tools/pr-watch` prints for plan runs and `--jobs`, which stays as plans 38 and 43 say.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/babysit.md` and `references/bugbot-triage.md` exist; `SKILL.md` has the row; `tools/pr-watch check --pr` and `wait --pr` work for any open PR and change nothing; `ADAPTED.md` has the rows.

### Final Verification
- `plan/plan-47/task-2-demos/01-look-after-a-pr.spec.md`: every file this Task writes, what `pr-watch --pr` prints, and six behaviors from live runs. Made with the spec playbook. Its rules 1 to 6 and its examples are each a requirement.
- The three "look after a PR" paths of `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md`, and the "Looking after a PR" rule of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 2 of the plan): in the sandbox, a Job PR with one failing test, one review comment from the scripted user and one planted bot comment that is noise; a PR the scripted user opened by hand; a PR opened by a second made-up account; a Task PR of a made-up plan run. A fresh judge reads the transcripts and the PRs' state; two judges on different models score the last messages.
- `tools/pr-watch` never writes a file or changes a git ref with `--pr`: a Check compares `git for-each-ref` and the tree before and after each command, as plan 43's does.
- Plan 38's and plan 43's `pr-watch` Checks pass unchanged.
- Must-haves 1, 2, 7 and 8 of the plan, for these runs.


## Current Delta
- After plans 38 and 43, `tools/pr-watch` reads only `cross/plan-*` and `cross/job-*` heads.
- pstack's `babysit.md` (23 lines) and `references/bugbot-triage.md` (142) are only in the plugin. They name Cursor's built-in babysit skill, Origin, Graphite, `scripts/watch-pr/watch-pr`, Cursor's `/loop`, Shipping and Autopilot-full.
- Plan 46 removed poteto-mode's Babysit bullet from `## Working Rules`, saying looking after a PR is ticket 97.


## How 
- Copy `babysit.md` line for line and `bugbot-triage.md` word for word, changing only what the spec's rules 2 and 3 list (ADR 0021).
- `pr-watch --pr` reuses the event code plans 38 and 43 wrote; the fixture repo with a bare `origin` and a fake `gh` gains cases for any PR, a stack of two, a merge queue, a closed PR and someone else's PR.
- `principle-maker-never-has-the-last-word` at step 8's red-first proof, in brackets.
- Must-have 8 of the plan.

### How out of scope
- Copying pstack's `watch-pr`.
- Any change to `job-pr`'s "After It Opens".



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [auto-yes] 🟡 `tools/pr-watch --pr` in place of pstack's `watch-pr`.
- [auto-yes] 🟡 A plan's PR opens `/cross-execute`; someone else's PR is asked about once before the first push.
- [auto-yes] Bot comments triaged with `bugbot-triage.md` copied word for word; people's comments on a Job PR as `job-pr` says.



## Other Specs
- `plan/plan-47/task-2-demos/01-look-after-a-pr.spec.md`
- `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md` rules 3 and 8
