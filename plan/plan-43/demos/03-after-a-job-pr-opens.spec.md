# Spec: After a Job PR opens

The full text behind `03-after-a-job-pr-opens.html`: every path a Job PR can take once it is open, one behavior each, copied word for word from the tree. The rules say where the facts come from and who acts. Made with the decision-tree playbook. Everything here applies to every Job PR, whichever cross skill opened it.

🟡 Picked by the agent on the user's yes in advance. It copies plan 38's rules for a Task PR in `Hands-on` wherever they fit, so the user meets one behavior everywhere.

## Behaviors

- **Given** an open Job PR whose branch holds nothing the PR lacks, **when** anyone merges it on GitHub with any button, or the chat merges it on "merge it", **then** within about a minute the branch is deleted on GitHub and on the user's computer, its worktree is removed, and the chat says it is merged, how far behind the user's folder is, and that nothing in it changed.
- **Given** an open Job PR whose local branch has commits the PR lacks, **when** it is merged, **then** the branch is kept and the chat names those commits.
- **Given** a Job PR closed without merging, **when** the user answers "keep it for later", **then** its branch and worktree are kept and the PR stays closed.
- **Given** a Job PR closed without merging, **when** the user answers "drop it", **then** its branch is deleted on GitHub and on the user's computer, and its worktree is removed.
- **Given** a Job PR closed without merging, **when** the user reopens it before answering, **then** the question is withdrawn and the PR is watched again.
- **Given** a Job PR closed without merging, **when** the user has not answered yet, **then** nothing is deleted, and the question is asked again at the next catch-up.
- **Given** a clear comment or submitted review on an open Job PR that would break nothing, **when** the build notices it, **then** the change goes into the same PR, the checker and the PR Review run again, it is pushed, the description is updated, and a reply below the comment shows before and after.
- **Given** an unclear comment on an open Job PR, **when** the build notices it, **then** it replies with what it would do and asks what the user means, and changes nothing for that comment until they answer.
- **Given** a comment on an open Job PR whose change would break something, **when** the build notices it, **then** it replies with what would break and why, asks, and changes nothing until the user decides.
- **Given** an open Job PR, **when** the default branch moves on GitHub, **then** the PR becomes a draft with the "Being updated" first line, takes in the default branch, is checked again, and is marked ready with its changes listed under "Changed since it was opened".
- **Given** an open Job PR, **when** someone else pushes commits to its branch, **then** the commits are kept and never overwritten, the PR is checked again, and the description lists them.
- **Given** a Job PR built on another Job PR, **when** the one below is merged, **then** the PR is moved onto the default branch, takes it in once, is checked again, and loses its "Merge … first" line.

## Rules

1. **Noticing.** `tools/pr-watch` (plan 38) gains Job PRs: `pr-watch check --jobs` and `pr-watch wait --jobs` report the events of every PR whose head branch matches `^cross/job-`, with the same event ids, output, exit codes and ignored text (`<!-- cross-execute -->`) as plan 38's spec `task-2-demos/02-pr-watch.spec.md`, and `check --all` reports them too. `main moved` is reported for every open Job PR, against its base.
2. **The log.** Handled Job PR events are listed in `<git common dir>/cross/job-pr-events.md` (found with `git rev-parse --git-common-dir`), one line per event id in plan 38's format, plus `- pushed:<sha>` and `- base:<sha>` lines. It lives inside `.git`, so it is never committed and is shared by every worktree. Only the chat that handles the events writes it; `pr-watch` only reads it.
3. **While the chat is open.** After a skill opens a Job PR, the chat runs `tools/pr-watch wait --jobs` with `run_in_background`, handles what it prints as the tree says, then starts it again, until it prints `nothing left to watch` (exit 3).
4. **When the chat was closed.** `/cross-verification`, and every later cross skill that opens Job PRs, first runs `tools/pr-watch check --jobs` and handles what it prints before anything else. `/cross-execute`'s `check --all` (plan 38) covers Job PRs too, and handles them by this spec.
5. **Who makes a change.** A change asked for in a Job PR is made by following the `SKILL.md` of the skill its branch names (`cross/job-<skill>-…`), for that change only, in the PR's worktree, by the same kind of agent as the job (for `/cross-verification`, one `cross-verification-chef` with the brief "one change"). Then the job's checker and the PR Review run again (`01-first-tests-pr.spec.md`, rules 8 and 9).
6. **What starts work** is plan 38's rule 22: a chat message about the PR, a single comment, or a submitted review with a comment or `changes requested`. An approving review with no comment asks for nothing. Pending review comments are never seen.
7. **Replies** follow plan 38's rule 24, and end with the hidden marker `<!-- cross-execute -->`, so the build never takes its own words for the user's. The chat also says each one in one line.
8. **Deleting a branch** follows plan 38's rule 14 for Job Branches: only `cross/job-…` branches the skill made; deleted on GitHub and locally only when the local tip is exactly the PR's last commit and nothing on it is unpushed; every open PR that goes into it is first moved onto the default branch with `gh pr edit <n> --base <default branch>`. Branches the user made are never touched.
9. **The user's folder** is never switched, pulled or reset, and the chat says how far behind it is after a merge.
10. **Nothing is deleted** for a PR closed without merging until the user answers. An unanswered question is asked again at the next catch-up.

## Examples

| Situation | What happens |
|---|---|
| The user merges #12 on GitHub with "Squash and merge" while the chat is open | Within about a minute the chat says "Merged: your first tests are in main…", and `cross/job-verification-2026-12-09-first-tests` is gone on GitHub and locally |
| The user merged #12 while the chat was closed | The next `/cross-verification` in that project starts by noticing it and deleting the branch |
| The user closes #31 and says nothing | Nothing is deleted. The next catch-up asks again: "You closed #31 (better tests). Keep it for later, or drop it?" |
| The user comments "also test the empty list" on #31 | A new test in #31, the checker and PR Review again, a push, and a reply with before and after (demo 02, "After your comment") |
| The user comments "do it like the other one" | The reply asks which one they mean, and nothing changes |
| Main moves while #31 is open | #31 becomes a draft with "Being updated", takes in main, is checked again, and is ready again with `## Changed since it was opened` |
| The move PR #30 is merged while #31 is built on it | #31 is moved onto `main`, takes it in once, is checked again, and loses "Merge #30 first" |
| The local `cross/job-verification-2026-12-09-first-tests` has one commit #12 lacks when #12 is merged | The branch is kept, and the chat names the commit |

## Not shown in the demo

- `pr-watch`'s exact output and exit codes: plan 38's spec, with the `--jobs` additions in `../task-4-demos/01-pr-watch-jobs.spec.md`.
- How long noticing takes: the watcher asks every 60 seconds; a practice run passes when the event is logged within 120 seconds.
