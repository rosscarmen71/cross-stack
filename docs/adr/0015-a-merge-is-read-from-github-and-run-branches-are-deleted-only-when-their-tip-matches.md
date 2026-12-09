# A merge is read from GitHub, and run branches are deleted only when their tip matches

The user merges PRs by rebase, which rewrites commits, so git's own "is this merged?" test says no and `git branch -d` refuses; leftover branches piled up. `/cross-execute` therefore asks GitHub whether a branch's PR is merged, and force-deletes the branch locally and on GitHub only when the local tip is exactly the PR's head commit on GitHub, so no unpushed work can be lost. Branches the user made are never touched. The branch of a PR closed without merging is kept until the user says what they want ([ADR 0039](0039-only-the-user-brings-a-plan-into-the-project.md)).

## Considered Options

- **Keep `git branch -d` and the `--merged` test.** Safe, but never deletes anything after a rebase merge, which is how every past branch was merged.
- **Force-delete every branch whose PR is merged.** Simple, but would lose commits made locally after the PR was opened.
