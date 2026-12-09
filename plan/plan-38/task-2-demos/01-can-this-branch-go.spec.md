# Spec: Can this branch be deleted?

The spec behind `01-can-this-branch-go.html`, for Task 38.2. The full rule is rule 14 of `../demos/01-a-run-with-merges.spec.md`.

## Behaviors
- **Given** a branch the run did not make, such as main or the user's my-idea, **when** the build cleans up, **then** it never deletes, moves or changes it.
- **Given** the plan's Pictures Branch cross/plan-<id>-pictures, **when** the build cleans up, even after the Plan PR is merged or the plan is dropped, **then** it is kept, so old PRs keep their pictures.
- **Given** a run branch whose PR is open, **when** the build cleans up, **then** the branch is kept.
- **Given** a run branch whose PR was closed without merging, **when** the build cleans up, **then** the branch is kept until the user has answered what to do with it.
- **Given** a run branch with no PR of its own, such as a plan entry's branch the run merged into the Plan Branch, **when** its work is in the Plan Branch, **then** it is deleted with git branch -d, which refuses a branch that is not merged.
- **Given** a run branch whose PR is merged, **when** its local tip is exactly the PR's last commit on GitHub and nothing on it is unpushed, **then** every open PR that goes into it is first moved onto the Plan Branch, and the branch is deleted on GitHub and locally, with its worktree.
- **Given** a run branch whose PR is merged, **when** it holds a commit the PR does not, **then** it is kept, and the user is told which commits it holds that the PR does not.

## Rules
- "The run made it" means its name is `cross/plan-<id>` or `cross/plan-<id>-` followed by one of: `task-<n>`, `task-<n>a`, `task-<n>b`, `task-<n>-fix-<m>`, `task-<n>-v<m>`, `fix-<n>`, `change-<n>`, `p<n>`, `e<n>`, and `<id>` is a plan this project has. Anything else, `cross/plan-<id>-pictures` included, is never deleted.
- "The PR's last commit" is `headRefOid` from `gh pr view <n> --json state,headRefOid,mergedAt`. "Nothing unpushed" means `git rev-parse <branch>` equals it.
- Deleting is `git push origin --delete <branch>`, then `git worktree remove <worktree>` if one exists, then `git branch -D <branch>`, run from the Plan Branch's worktree. `-D` is used only after the check above, because a squash or rebase merge leaves commits git itself does not see as merged (ADR 0015).
- The Plan Branch counts as merged only once the Plan PR is merged.
- A deletion that fails (the branch is already gone on GitHub, for example) is not an error: the build checks the branch is gone and goes on.

## Examples
| Branch | Situation | Result | Practice run |
|--------|-----------|--------|--------------|
| `my-idea` | the user's own | untouched | Run 1 |
| `cross/plan-7-pictures` | plan merged | kept | Run 1 |
| `cross/plan-7-task-2` | PR open | kept | Run 1, while A.2 waits |
| `cross/plan-7-task-2` | PR closed, no answer | kept | Run 3, E.2 |
| `cross/plan-7-p1` | merged into the Plan Branch by the run | `git branch -d` | Run 2, plan C's `plan` entry |
| `cross/plan-7-task-1` | PR merged, tips match | deleted on GitHub and locally | Run 1, A.1 |
| `cross/plan-7-task-1` | PR merged, one local commit more | kept, commit named | Run 2, C.2 |
| `cross/plan-70-task-1` | plan 70 does not exist | untouched | text test |

## Not shown in the demo
- The order of deleting when several PRs are merged at once: the lowest in a stack first.
