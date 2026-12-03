### Opening a PR

## When To Use
Invoked by `./shipping.md` at the end of the run, for the plan branch, and by `./handle-task.md` step 5.3 with `Task merge approval` set to `hands-on`, for a Task Branch. For a Task Branch, read "Task Branch" for "plan branch" below, the goal of the Task for the goal of the plan, the Task's own verification for the final verification, and the PR goes into the Plan Branch.

## Steps

Work from the plan branch in its worktree, `<project root>/.cross-worktrees/cross-plan-<id>`, and keep unrelated work out of it. Push it with `git push -u origin <plan branch>`.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`. `## Why` opens with the goal of the plan. `## Verification` gives the result of the final verification, the path to its Evidence, and the demos to compare against.

The PR goes into the branch the plan branch started from. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Opening a PR does not merge it: `./shipping.md` decides that. If there is no remote or no PR tool, open nothing and report that the branch is ready locally.