# New Branch

## When To Use
Run by the Execution Sub-agent that creates the Plan Branch in `/cross-execute` step 2, by `./handle-task.md` step 2.2 for every other branch of the run that does not exist yet, and by the Verification Handler of a `checks` entry, which creates the Task's branch just before the Task (`./handle-verification.md`, "Steps, For A Checks Entry").

## Branch Names

* The Plan Branch: `cross/plan-<id>`.
* A Task Branch: `cross/plan-<id>-task-<n>`.
* The branch of a `plan` entry: `cross/plan-<id>-p<n>`. Of an unlabeled code entry: `cross/plan-<id>-e<n>`. `<n>` is the number in the entry's id, so `P1` gives `-p1`.
* A fix branch for a failed final verification: `cross/plan-<id>-fix-<attempt>`.

## Steps, For The Plan Branch

1. **Check the folder.** `/cross-execute` step 1 already asked the user about uncommitted changes. If `git status` still shows any outside `plan/`, stop and report `needs-human`.
2. **Create it** in its own worktree, from the branch the user is on, and never switch the project root's branch: `git -C <project root> worktree add -b cross/plan-<id> .cross-worktrees/cross-plan-<id> <the branch the user is on>`. Then prepare it and copy the environment files, as steps 2 and 3 of "Steps, For Every Other Branch" say.
3. **Hide the worktrees from git.** Add the line `.cross-worktrees/` to `.git/info/exclude` if it is not there, with a shell command. Never edit the project's own `.gitignore`.
4. **Push it** with `git push -u origin cross/plan-<id>`, only with `Task merge approval` set to `hands-on`, so each Task's PR can go into it.
5. **Report** the Plan Branch, its worktree and the branch it started from.

## Steps, For Every Other Branch

1. **Create it** from the tip of the Plan Branch, in its own worktree: `git -C <project root> worktree add -b <branch> .cross-worktrees/<branch name with every "/" replaced by "-"> cross/plan-<id>`. The hook finds the entry's file list by that folder name.
2. **Prepare the worktree** the way the project's README or verify skill says, such as installing dependencies, without changing tracked files.
3. **Copy the environment files.** Copy every untracked `.env*` file of the project root to the same place in the worktree.
4. Do all of your work in that worktree.
