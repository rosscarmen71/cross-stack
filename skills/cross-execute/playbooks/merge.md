# Merge

## When To Use
Called by `./handle-task.md` step 5, whenever a branch of the run takes in the Plan Branch or is merged into it.
Its "Record Numbers" section is also run by `./shipping.md` before the Plan PR is opened, and whenever the Plan Branch takes in the branch the run started from.

## Description
The conflict rules are adapted from pstack (`babysit.md` step 5, `autopilot-full.md` steps 4 and 5). pstack reports a conflict to the owner of the branch, who rebases, and gives the result one verifier. Here the Execution Sub-agent owns its branch, so it resolves the conflict itself. It merges instead of rebasing, so the commits a judge verified are kept. Its entry's own verification is the verifier.

## Rules

* A branch merges into the Plan Branch only by fast-forward, after its own verification passed with the latest Plan Branch taken in (`./handle-task.md` step 5).
* Every commit is kept. Never squash, rebase or force-push.
* A conflict comes before everything else. Resolve it or report it. Never ask for a verification while a merge is in progress.

## When Taking In The Plan Branch Conflicts

Two entries that run at the same time never edit the same file, so this is rare.

1. **List the conflicted files:** `git diff --name-only --diff-filter=U`.
   If any of them is a Verification Layer file, follow "When Taking In The Plan Branch Conflicts In Verification Layer Files" below first.
2. **Resolve only when the fix is clear** and every conflicted file is on your file list. Keep what both sides intended. Then look for code the Plan Branch added that calls something your work moved or deleted, and update it in the same merge.
3. **Conclude the merge** with `git commit`. Your entry's own verification (`./handle-task.md` step 5.2) runs on the merged commit and is the proof of the resolution.
4. **Otherwise undo it.** If the fix is not clear, a conflicted file is outside your file list, or the same conflict comes back after a fix, run `git merge --abort` and report `needs-human` with the conflicted files and what each side changed in them.

## When Taking In The Plan Branch Conflicts In Verification Layer Files

Two Tasks that ran at the same time may both have added Checks to the same Coverage Map. A conflicted file is a Verification Layer file when it is under a path of `plan/plan-<id>/verification-layer-paths.txt`, even when it is on your file list. The builder never opens the file: you start a Verification Handler to resolve it.

1. **Start a Verification Handler** (`cross-verification-chef`), a fresh one. Its brief holds the goal, your worktree, where the merge is in progress, the conflicted Verification Layer files by name, and that it resolves a conflict while taking in the Plan Branch.
2. **The Handler** keeps every row from both sides, history rows in date order. When the conflict is only in Verification Layer files, it concludes the merge with `git commit`. Otherwise it stages only the files it resolved. It replies with only its commit and `done` or `stopped`. Its commit is `none` when it did not conclude the merge.
3. **On `stopped`,** run `git merge --abort` and report `needs-human` with the conflicted files.
4. **A conflict in a layer file and in product code:** the Verification Handler resolves the layer part and the builder the rest, in that order. You resolve the rest as "When Taking In The Plan Branch Conflicts" says. Then conclude the merge with `git commit`.

Your entry's own verification (`./handle-task.md` step 5.2) runs on the merged commit, as for any other conflict.

## Record Numbers

A decision record of this plan can lose its number after the words entry wrote it (`../SKILL.md` step 3.1 item 5): another plan that numbered at the same moment took the same number and was merged first. Run this check before the Plan PR is opened (`./shipping.md` step 1), and whenever the Plan Branch takes in the branch the run started from. Work in the Plan Branch's worktree.

1. **Find this plan's records.** They are the files the words entry's commit (`docs(<plan id>): new words and decisions`) added to `docs/adr/`, under their latest names after any earlier renumber commit. A plan with no words entry has none: stop here.
2. **Look at the branch the run started from**, freshly fetched (`git fetch`, then `git ls-tree --name-only origin/<start branch> docs/adr/`). Without a remote, read the local branch. A number of this plan's records clashes when a different record there has the same number.
3. **Move each clashing record** to the next free number, counted as the words entry counts it: after the highest number in `docs/adr/` of the branch the run started from and of every other Plan Branch. Rename the file with `git mv`, change the number in its title, and update every link to it in the project (search for the old file name and for `ADR <old>`).
4. **Commit the move in one commit**, with every link to it updated in that commit, as `docs(<plan id>): renumber decision record <old> to <new>`, and push the Plan Branch when there is a remote.
5. **Tell the user.** The Plan PR's `## Changed since you approved` says that record `<old>` is now `<new>`, and why. If the Plan PR is already open, update its description, run the PR Review again (`./opening-a-pr.md`), and update the PR only after `ok`.

## While The Plan PR Waits

When the branch the run started from moves on GitHub while the Plan PR is open (`./pr-events.md`, "Main Moves While The Plan PR Waits"). Work in the Plan Branch's worktree.

1. **Take it in:** `git fetch origin`, then `git merge origin/<start branch>`. A conflict follows the rules above: resolved when the fix is clear, otherwise asked.
2. **Run "Record Numbers"** above.
3. **Push the Plan Branch** and ask the Execution Agent for a new final verification. The Plan PR stays a draft until it passes.

## After A Merge

A branch with a PR of its own is deleted as `./pr-events.md`, "Deleting A Branch", says: on GitHub and locally, and only when nothing on it would be lost. A branch with no PR, such as a `plan` or unlabeled entry's, is deleted as follows.

Once the work of a branch is in the Plan Branch, remove its worktree and delete the branch, from the Plan Branch's worktree, so `-d` checks against the Plan Branch: `git -C <project root>/.cross-worktrees/cross-plan-<id> worktree remove <worktree>`, then `git -C <project root>/.cross-worktrees/cross-plan-<id> branch -d <branch>`. `-d` refuses a branch that is not merged. Never force it. The worktree and branch of an entry that is not `done` stay in place for the user.
