# Shipping

## When To Use
Run by the Execution Sub-agent of the entry that ships the run, after the final verification passed.
In a one-set project, a Verification Handler has already deleted the plan's run-only Checks on the Plan Branch (**When A Plan Finishes**), so they never reach main.

## Steps

1. **Open one PR** from the Plan Branch into the branch the run started from, following `./opening-a-pr.md`.
   This last PR, the Plan PR, is a tour of the whole plan. Its head is the Plan Branch `cross/plan-<id>` itself, so `tools/plan-waits` finds it. Work in the Plan Branch's worktree, and keep the description in your scratch folder, `<project root>/.cross-worktrees/scratch-cross-plan-<id>/`.
   1. **Check the record numbers** (`./merge.md`, "Record Numbers"). A record that moved goes under `## Changed since you approved`.
   2. **Write the tour** as `pr.md`, from `## Plan PR` of `../templates/pr.md`, with the title `<plan id> <type>(<scope>): <the plan's title in plain words>`. Read every Task's saved description in `plan/plan-<id>/prs/`. `## The tour` has one row per Task PR, and one per part `a` and `b` of a split Task, each with its PR link, the after picture from its description and one line of what it gave. `## Checked together` copies the `Tests in plain words` block of the final verdict word for word. `## Changed since you approved` lists every fix PR, renumbering or change made after a Task PR was approved. `## New words and decisions` gives each glossary entry with its meaning and each decision record with its number and one line, from the words entry's commit. Leave out every part with nothing to say.
      Gather each Task's last `Suspicions` line from `plan/plan-<id>/verdicts/`, with its Task PR link, and the final verification's, for the Plan PR's `## Bad news`, each as `Not proven: <the line, word for word>`, the final verification's with "final check" (`principle-maker-never-has-the-last-word`).
   3. **Run the PR Review** (`./opening-a-pr.md`): a fresh `cross-judge-chef`, the one judge you run at that moment. Save each reply in your scratch folder as `pr-review.md`, replacing the one before: a first line `Reviewed: <UTC time> · <Plan Branch commit>`, then the reply verbatim. On `send back`, fix what it names and ask a fresh judge again. Each send-back counts as one of the fix attempts in your brief. When they run out, open no PR and report `needs-human` with the last reply.
   4. **Open it** only after `ok`, as `./opening-a-pr.md` says. Your report gives the path to `pr.md` and to `pr-review.md`.
2. **Act on `Plan merge approval`** in your brief:
   * `hands-on`: do not merge it. The user merges it, after approving the run in `/cross-execute` step 4.5.
   * `hands-off`: the final verification passed, so merge the PR with a merge commit: `gh pr merge <link> --merge`. Never squash or rebase, so every verified commit is kept.
   * If no PR could be opened, merge nothing and report that the Plan Branch is ready locally.
3. **Leave the rest in place.** The worktree and branch of every `done` entry are already removed (`./merge.md`, "After A Merge"). Keep every other worktree for the user. Keep the Plan Branch and its worktree: `/cross-execute` step 4.6 may still commit to it, and both can be removed once its PR is merged.
4. **Report** the PR link and whether it was merged.
   Also give `**PR description:**` with the paths to `pr.md` and `pr-review.md` in your scratch folder, and every record that was renumbered.
