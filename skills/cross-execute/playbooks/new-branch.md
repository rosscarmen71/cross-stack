# New Branch

## When To Use
Run by the Execution Sub-agent that creates the Plan Branch in `/cross-execute` step 2, by `./handle-task.md` step 2.2 for every other branch of the run that does not exist yet, and by the Verification Handler of a `checks` entry, which creates the Task's branch just before the Task (`./handle-verification.md`, "Steps, For A Checks Entry").

## Branch Names

* The Plan Branch: `cross/plan-<id>`.
* A Task Branch: `cross/plan-<id>-task-<n>`.
* The branch of a `plan` entry: `cross/plan-<id>-p<n>`. Of an unlabeled code entry: `cross/plan-<id>-e<n>`. `<n>` is the number in the entry's id, so `P1` gives `-p1`.
* A fix branch for a failed final verification: `cross/plan-<id>-fix-<attempt>`.

## Steps, For The Plan Branch

1. **Leave the folder as it is.** `/cross-execute` step 1 already told the user that uncommitted changes in their folder stay there and are not part of this build. The user's folder is never switched, pulled or reset, and never stashed.
2. **Create it** in its own worktree, from the latest main on GitHub, and never switch the project root's branch. From the project root, run `git fetch origin`, then `git worktree add -b cross/plan-<id> .cross-worktrees/cross-plan-<id> origin/<default branch> --no-track`. The default branch is what `git symbolic-ref refs/remotes/origin/HEAD` names after `refs/remotes/origin/`; if it names nothing, run `git remote set-head origin --auto` and read it again. While the run has an open Move PR (`plan/plan-<id>/prs/move.md`, which a run that waited for another plan's Move marks `owned by plan <x>`), start it instead from `cross/move-checks`'s last commit, and its Plan PR's base is `cross/move-checks`. Without a remote, start it from the local default branch (`main`, or `master` when there is no `main`) and say so in your report. Then prepare it and copy the environment files, as steps 2 and 3 of "Steps, For Every Other Branch" say.
3. **Hide the worktrees from git.** Add the line `.cross-worktrees/` to `.git/info/exclude` if it is not there, with a shell command. Never edit the project's own `.gitignore`.
4. **Push it** with `git push -u origin cross/plan-<id>` whenever the project has a remote, so each Task's PR can go into it.
5. **Report** the Plan Branch, its worktree and the branch it started from.

## Steps, For Every Other Branch

1. **Create it** from the tip of the Plan Branch, in its own worktree: `git -C <project root> worktree add -b <branch> .cross-worktrees/<branch name with every "/" replaced by "-"> cross/plan-<id>`. The hook finds the entry's file list by that folder name.
   When a Task this one needs is `in review`, its PR still waiting for the user, create it from that Task's branch in place of `cross/plan-<id>` (`./pr-events.md`, "Building On A Waiting PR").
2. **Prepare the worktree** the way the project's README or verify skill says, such as installing dependencies, without changing tracked files.
3. **Copy the environment files.** Copy every untracked `.env*` file of the project root to the same place in the worktree.
4. Do all of your work in that worktree.
