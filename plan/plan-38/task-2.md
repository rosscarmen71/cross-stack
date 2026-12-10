# Sub-plan: The build notices merges and tidies up

**plan-id:** 38  ·  **task-id:** 38.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 38.1

**After this you can:** merge a Task PR and then the Plan PR on GitHub, say nothing, and within a minute see each merge reported, the run's branches gone except the Pictures Branch, and the plan that waited for it offered.
**Worth attacking:** a branch must never be deleted while it holds a commit its merged PR does not, and `tools/pr-watch` must never change a file or a ref.

## Goal
The build notices what happens to its PRs by itself: a PR Watcher while the chat is open, and a catch-up at the next `/cross-execute`. When a Task PR or the Plan PR is merged with any button, it takes the merge in, deletes its own branches safely, cleans up after the plan, tells the user their folder is behind, and offers or starts a plan that waited for it.

## Why
- **Why the user wants this:** "The user keeps having to report merges and delete stale branches" (goal 3 of the map).
- **Why this result:** rules 8 to 15 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`, and ADR 0015: no work may be lost to a deletion, and branches the user made are never touched. Plan 36 requires that a Pictures Branch is never deleted.
- **Why this approach:** one read-only command works out the events, so the watcher, the catch-up and the Execution Agent see the same thing and it can be tested without GitHub. One playbook holds what to do for each event.

## Out of scope
- Building on waiting PRs, drafts, comments and main moving (38.3). Closed PRs (38.4).
- Everything in the plan's `Out of scope`.

## Permissions
- The plan's permissions.

## Final State
`tools/pr-watch` exists and does what its spec says. `pr-events.md` has the sections "Noticing", "A Task PR Is Merged", "The Plan PR Is Merged", "Deleting A Branch" and "Starting A Waiting Plan". The chat runs the PR Watcher while a run has an open PR, and `/cross-execute` catches up first. A merged PR's branch is gone within about a minute, unless it holds work the PR does not.

### Final Verification
- `plan/plan-38/task-2-demos/01-can-this-branch-go.html` (+ `.spec.md`): when the build may delete a branch, 7 paths. Made with the decision-tree playbook.
- `plan/plan-38/task-2-demos/02-pr-watch.spec.md`: the command, its events, output and exit codes. Made with the spec playbook.
- Rules 8 to 15 of `plan/plan-38/demos/01-a-run-with-merges.spec.md`, and the "merge on GitHub" and "merged on GitHub" paths of demos 02 and 03.
- Tests of `tools/pr-watch` against a fixture repo with a bare `origin` and a fake `gh` on `PATH` give every row of its spec's Examples, and a hash of every file and a list of every ref before and after each command show no change.
- Practice runs 1 and 2: each merge is in `pr-events.md` within 120 seconds with no word from the user (Must-have 2); after each Plan PR merge, only the Pictures Branch is left (Must-have 3); C.2's branch with an extra local commit is kept and the commit named (Must-have 4); `my-idea` is untouched (Must-have 7).
- Practice run 1 offers plan B; practice run 2 starts plan D by itself. Practice run 4 notices plan F's merge at the next `/cross-execute`.

## Current Delta
- No `tools/pr-watch`, no `pr-events.md`, no handled-events log.
- `SKILL.md` step 1 starts with plan 31's reminders and has no catch-up; step 3.2.4 looks at PRs only when the user answers; nothing runs in the background.
- `merge.md` "After A Merge" (L24–26) uses `git branch -d` only, locally only.
- `handle-verification.md` "After The User Merges Task PRs" (L57–64) is for `hands-on` only.
- `shipping.md` L13 keeps the Plan Branch "until its PR is merged", and nothing removes it after.
- `docs/branches.md` says nothing about when branches go.

## How
- `tools/pr-watch` as its spec says, with a short docstring like `tools/show-plan`'s.
- `pr-events.md` "Noticing" holds rules 8 to 11 and the log format. "A Task PR Is Merged" points to `handle-verification.md` "After The User Merges Task PRs", which now holds for both modes and every merge button. "The Plan PR Is Merged" holds rule 13 and the message of the chat. "Deleting A Branch" holds rule 14 and the tree. "Starting A Waiting Plan" holds rule 15 and calls `tools/plan-waits reminders` and `skills/cross-plan/plans-that-wait.md`.
- `SKILL.md`: step 1 gains the catch-up first; step 3.2 gains the PR Watcher for the main agent, and "continue" for a run that waits only for the user; non-negotiable 5 and "One writer" gain `pr-events.md`; step 4.6 points to "The Plan PR Is Merged".
- `AGENT.md` (`cross-execute-chef`): its list of files only it writes gains `pr-events.md`, and one line says that with `continue` in its brief it skips steps 2 and 3.1.
- `merge.md` "After A Merge": a branch with a PR is deleted as `pr-events.md` "Deleting A Branch" says; a branch with no PR keeps today's `git branch -d`.
- `README.md`: `tools/pr-watch` in the list of tools.
- `docs/branches.md`: one paragraph on when each kind of branch goes, from the tree. `docs/workflow.md`: you never report a merge; what happens after you merge the Plan PR.

### How out of scope
- What a reply, a draft or a catch-up looks like (38.3).

## Context
- [auto-yes] The PR Watcher checks every 60 seconds; practice runs pass at 120 seconds. 🟡 guess, no research: a background command that ends re-wakes the chat.
- [auto-yes] Before deleting a branch other PRs go into, they are moved onto the Plan Branch with `gh pr edit --base`. 🟡 guess, no research.
- [auto-yes] Hands-off starts by itself only a plan queued in the same chat. 🟡
- [auto-yes] Run-only files in the project folder are deleted after the Plan PR is merged.

## Other Specs
- The chat's line after a Task PR merge: "<task id> is merged. Its branch is deleted here and on GitHub." When kept: "<task id> is merged. I kept its branch `<branch>`, because it has <n> commits the PR doesn't: <short ids and subjects>."
- After the Plan PR merge: "Plan <id> is in main. Your folder is on `<branch>`, <n> commits behind main on GitHub. Nothing in it was changed."
- When `pr-watch` exits 2: one line, once per chat: "I can't check GitHub (<reason>), so I won't notice merges until that works. Tell me when you merge, or run /cross-execute again later."
