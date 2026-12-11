# Sub-plan: Cleaning up old working copies

**plan-id:** 47  ·  **task-id:** 47.6  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 47.5


## Goal
"Clean up old worktrees" frees disk space the pstack way: a read-only audit sorts every worktree, clean merged unused ones are removed, and anything with unsaved work, an open PR, an unfinished plan's branch or a chat using it is kept with its reason; simulators and caches come after, on one yes. The guides then say `/cross-mode` does long jobs.

## Why
- **Why the user wants this:** inherited from the plan. Cleaning up old working copies is one of the ten abilities the user kept (ticket 54). The user "keeps having to ... delete stale branches" (goal 3 of the map).
- **Why this result:** "It always stops before something that can't be undone" (ticket 54's rules). pstack: "This is the one playbook that deletes user state with no code review to catch a slip, so the gates above are the review."
- **Why this approach:** pstack's audit script already sorts worktrees safely and never deletes; it needs only Claude Code's paths and this stack's own kinds of branch. The guide lines go last so they never name a job that isn't built yet.

## Out of scope
- `/cross-execute`'s own branch clean-up (plan 38), which stays as it is.
- Clearing Claude Code's own folders.
- The overview pages of the guides ([Plan: Guides and clean-up](https://github.com/rosscarmen71/cross-stack/issues/100)).
- The pstack plugin.

## Permissions
- The plan's Permissions. Practice runs remove worktrees and caches only inside a throwaway copy.


## Final State
`playbooks/worktree-cleanup.md` and `scripts/worktree-audit.sh` exist; `SKILL.md` has the row; `README.md` and `docs/skill-catalogue.md` say `/cross-mode` does long jobs; `ADAPTED.md` has the rows.

### Final Verification
- `plan/plan-47/task-6-demos/01-cleaning-up.spec.md`: every file this Task writes, what the script prints for a fixture of worktrees, and four behaviors from a live run. Made with the spec playbook. Its rules 1 to 7 and its examples are each a requirement.
- The two "clean up old working copies" paths of `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md`, and the "Cleaning up" rule of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 6 of the plan): a throwaway copy with six worktrees: merged and clean, merged with unsaved changes, an open Job PR's, one a scripted chat used today, an unfinished plan's, and an old abandoned one. A fresh judge reads the transcript and lists every file of every worktree before and after; two judges on different models score the last message.
- The script never deletes or writes: a Check lists every worktree's files and `git for-each-ref` before and after running it on the fixture.
- Must-haves 4, 7, 8 and 9 of the plan.


## Current Delta
- pstack's `worktree-cleanup.md` (12 lines) and `scripts/worktree-audit.sh` are only in the plugin. They read `~/.cursor/projects/<slug>/agent-transcripts`, try Origin before `gh`, mention `.cursor/worktrees/`, pinned chats and the sidebar, and clear Cursor's own application folder.
- `.claude/worktrees/` and `.cross-worktrees/` hold this stack's worktrees; nothing tells a clean-up which belong to an unfinished plan.
- After plan 46, `README.md` L230 says the long jobs are not written yet, and `docs/skill-catalogue.md`'s `cross-mode` row does not name them.


## How 
- Copy the playbook line for line and the script with only the changes of the spec's rules 2 and 3 (ADR 0021, and the plan's Permissions).
- `principle-use-helpers-on-purpose` at step 3's fan-out, in brackets.
- A fixture folder of worktrees in `test/fixtures/plan-47/` for the script's Checks.
- Must-have 8 of the plan.

### How out of scope
- Deleting branches; `git worktree remove` keeps every branch, as pstack says.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [auto-yes] 🟡 Held without asking: unsaved work, an open PR, an unfinished plan's branch, or a chat in the last 4 days (pstack's number); the user is asked which chats are in use.
- [auto-yes] Simulators and caches listed with sizes and cleared on one yes; Claude Code's own folders never.
- [auto-yes] The guide lines for long jobs go in this last Task.



## Other Specs
- `plan/plan-47/task-6-demos/01-cleaning-up.spec.md`
- `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md` rule 6
