# Shipping

## When To Use
Run by the Execution Sub-agent of the entry that ships the run, after the final verification passed.
In a one-set project, a Verification Handler has already deleted the plan's run-only Checks on the Plan Branch (**When A Plan Finishes**), so they never reach main.

## Steps

1. **Open one PR** from the Plan Branch into the branch the run started from, following `./opening-a-pr.md`.
2. **Act on `Plan merge approval`** in your brief:
   * `hands-on`: do not merge it. The user merges it, after approving the run in `/cross-execute` step 4.5.
   * `hands-off`: the final verification passed, so merge the PR with a merge commit: `gh pr merge <link> --merge`. Never squash or rebase, so every verified commit is kept.
   * If no PR could be opened, merge nothing and report that the Plan Branch is ready locally.
3. **Leave the rest in place.** The worktree and branch of every `done` entry are already removed (`./merge.md`, "After A Merge"). Keep every other worktree for the user. Keep the Plan Branch and its worktree: `/cross-execute` step 4.6 may still commit to it, and both can be removed once its PR is merged.
4. **Report** the PR link and whether it was merged.
