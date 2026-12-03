# Merge

## When To Use
Called by `./handle-task.md` step 5, whenever a branch of the run takes in the Plan Branch or is merged into it.

## Description
The conflict rules are adapted from pstack (`babysit.md` step 5, `autopilot-full.md` steps 4 and 5). pstack reports a conflict to the owner of the branch, who rebases, and gives the result one verifier. Here the Execution Sub-agent owns its branch, so it resolves the conflict itself. It merges instead of rebasing, so the commits a judge verified are kept. Its entry's own verification is the verifier.

## Rules

* A branch merges into the Plan Branch only by fast-forward, after its own verification passed with the latest Plan Branch taken in (`./handle-task.md` step 5).
* Every commit is kept. Never squash, rebase or force-push.
* A conflict comes before everything else. Resolve it or report it. Never ask for a verification while a merge is in progress.

## When Taking In The Plan Branch Conflicts

Two entries that run at the same time never edit the same file, so this is rare.

1. **List the conflicted files:** `git diff --name-only --diff-filter=U`.
2. **Resolve only when the fix is clear** and every conflicted file is on your file list. Keep what both sides intended. Then look for code the Plan Branch added that calls something your work moved or deleted, and update it in the same merge.
3. **Conclude the merge** with `git commit`. Your entry's own verification (`./handle-task.md` step 5.2) runs on the merged commit and is the proof of the resolution.
4. **Otherwise undo it.** If the fix is not clear, a conflicted file is outside your file list, or the same conflict comes back after a fix, run `git merge --abort` and report `needs-human` with the conflicted files and what each side changed in them.

## After A Merge

Once the work of a branch is in the Plan Branch, remove its worktree and delete the branch, from the Plan Branch's worktree, so `-d` checks against the Plan Branch: `git -C <project root>/.cross-worktrees/cross-plan-<id> worktree remove <worktree>`, then `git -C <project root>/.cross-worktrees/cross-plan-<id> branch -d <branch>`. `-d` refuses a branch that is not merged. Never force it. The worktree and branch of an entry that is not `done` stay in place for the user.
