# Sub-plan: The build looks after a Job PR

**plan-id:** 43  ·  **task-id:** 43.4  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 43.3

**After this you can:** merge, comment on or close a Job PR on GitHub, say nothing, and within a minute see the branch gone, the change made in the same PR with a reply, or be asked whether to keep or drop it.
**Worth attacking:** deleting a branch too early (a closed PR, unpushed work, a PR built on it), and taking the build's own reply for a new comment.

## Goal
Once a Job PR is open, the build notices what happens to it on GitHub and does the rest by itself, as plan 38 does for a Task PR in `Hands-on`: it deletes the branch after a merge, makes asked-for changes in the same PR with a reply, asks about a PR closed without merging and deletes nothing before the answer, catches up when main moves, and moves a PR built on another once that one is merged.

## Why
- **Why the user wants this:** the user keeps having to report merges and delete stale branches (map goal 3), and ticket 70 carries over for PRs without a plan: "If they close a PR without merging, they are asked what they want, and nothing is deleted before they answer. Branches are cleaned up after they merge."
- **Why this result:** demo 03's spec. The same behavior as a Task PR (plan 38), so the user meets one way everywhere.
- **Why this approach:** plan 38's `tools/pr-watch` already works out every event; one `--jobs` switch and one log inside `.git` cover Job PRs without a plan folder. The handling is written once, in `job-pr`, so later skills get it for free.

## Out of scope
- Plan runs' PRs, `pr-events.md`'s handling of them, and plan 38's spec of `pr-watch` for plans, which stay as they are.
- The catch-up lines of `/cross-mode` and `/cross-map` (later plans).

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, or the user's other projects.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- Old Checks that freeze the text of a skill, agent, hook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

## Final State
`tools/pr-watch --jobs` reports Job PR events, `job-pr`'s "After It Opens" says what to do for each, `/cross-verification` catches up first, `/cross-execute`'s catch-up hands Job PR events to `job-pr`, and `docs/branches.md` explains Job Branches.

### Final Verification
- `plan/plan-43/demos/03-after-a-job-pr-opens.html` (+ `.spec.md`): 12 paths, one behavior each, and 10 rules. Made with the decision-tree playbook. Every path is walked by at least one practice run: runs 1 to 3 as the plan's `Final Verification` says, plus, in run 2, the scripted user pushing a commit from GitHub's editor and main moving once while the PR is open; and in run 1, a local commit added to the Job Branch before the merge, on a second copy.
- `plan/plan-43/task-4-demos/01-pr-watch-jobs.spec.md`: every example prints what it says, with the exit code given, against the fixture repo with a fake `gh`. Made with the spec playbook.
- Plan Must-haves 6 and 7, and Must-have 1's "merge it" part, with their **Verify by**.
- Plan 38's own `pr-watch` Checks still pass unchanged.
- `tools/pr-watch` never writes a file or changes a git ref: a Check compares `git for-each-ref` and the tree before and after each command.

## Current Delta
- `tools/pr-watch` (plan 38) reads only `^cross/plan-<id>(-.+)?$` heads, logs in `plan/plan-<id>/pr-events.md`, and reports `main moved` only for an open Plan PR.
- `job-pr`'s "After It Opens" is one line after 43.2.
- `/cross-verification` has no catch-up; `pr-events.md` "Noticing" knows nothing of Job PRs; `docs/branches.md` names no Job Branch.

## How 
- The plan's `How` item "Watching", and rules 1 to 7 of `task-4-demos/01-pr-watch-jobs.spec.md`.
- "After It Opens" in `skills/job-pr/SKILL.md` has one subsection per path group of demo 03's tree, each pointing to plan 38's rule it copies (14, 16, 19 to 24, 27 to 30) and saying only what differs for a Job PR (the default branch as base, two choices when closed, no plan status).
- This Task's Checks: `pr-watch --jobs` against the fixture repo for every example, text Checks for the new lines, and the practice-run paths above, filed by the Verification Handler in `test/job_pr/` with `test/coverage/job-pr.md`, fixtures in `test/fixtures/plan-43/`.

### How out of scope
- Changing what `pr-watch` prints for plan runs.

## Context
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [auto-yes] Watching, the log's place, a closed PR's two choices and catching up when main moves: see the plan's `Context`. 🟡 the log inside `.git` and catching up on every move of main.

## Other Specs
- none
