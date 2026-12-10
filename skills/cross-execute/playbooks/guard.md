# Guard

## When To Use
Run by the Execution Sub-agent of a guard entry: an unlabeled Queue Entry the Execution Agent adds when a proven cause is the same kind of mistake as an earlier one (`SKILL.md` step 3.2, "A mistake made twice"). Its brief holds the two mistake lines of `plan/plan-<id>/mistakes.md`, their fix commits and the branch the run started from.

## Steps

You own the guard. The two mistakes are already fixed: your job is to make the third one impossible, or caught. (`principle-encode-lessons-in-structure`)

1. Read both mistake lines and their fix commits.
2. Pick the highest level that works, in this order: a change of structure that makes the mistake impossible; a type; an automatic check whose error names the file, type or function to use instead; a test, which a Verification Handler writes (`./handle-task.md` step 4.1). A warning, a comment or a written rule alone is never a guard. Say why each higher level did not work.
3. Ask for its files with `needs-files`. Your file list starts empty.
4. Build it on `cross/plan-<id>-guard-<n>`, started from the branch the run started from, in `.cross-worktrees/cross-plan-<id>-guard-<n>` (`./new-branch.md`, with `-guard-<n>`).
5. Prove it: in a detached throwaway worktree of the commit just before the first fix, it must fail and name the fix; in one of the fix commit, it must pass. Keep both outputs for the PR.
6. Run the entry's own verification of the whole layer, as every code entry does.
7. Push, and open one PR into the branch the run started from, with the layout of `../templates/pr.md`: `## Why` names both mistakes, `## What you'll see` shows the two proof outputs as before and after, and `## Not included` says it is separate from plan `<id>` and closing it changes nothing else. Title: `<plan id> chore(<scope>): guard against <kind of mistake>`. Never merge it, in either Mode.

## Report

The PR link, the level you chose and why each higher level did not work, and both proof outputs.
