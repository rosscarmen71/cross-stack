### Opening a PR

## When To Use
Invoked by `./shipping.md` at the end of the run, for the plan branch, and by `./handle-task.md` step 5.3, in both `Mode` values, for a Task Branch or a fix branch. For a Task Branch, read "Task Branch" for "plan branch" below, the goal of the Task for the goal of the plan, the Task's own verification for the final verification, and the PR goes into the Plan Branch.

## Steps

Work from the plan branch in its worktree, `<project root>/.cross-worktrees/cross-plan-<id>`, and keep unrelated work out of it. Push it with `git push -u origin <plan branch>`.

**The Move PR.** When `/cross-execute` step 2.0.5 moved a project filed by plan, open its PR from `cross/move-checks` into main, with the title `Move <project>'s Checks into one set` and a body in this order: one line saying what it is and that merging it is the user's yes; real bugs; removed Checks with reasons; unclear ones; "moved, not run" with what was missing; Expected Red, by plan; the numbers with `0 missing`; the Areas and what went in each; plans that name old paths; files git ignores that name old paths; the run command changes (old to new) from the maps. Record it in `plan/plan-<id>/prs/move.md`. A run that waited for another plan's Move opens no Move PR: it records the owner's in its own `prs/move.md`, marked `owned by plan <x>`. Only the user merges it. While it is open, every other PR of the run (Task PR, fix PR, Plan PR) starts with the first line `Merge the move first: #<n>`, and the Plan PR goes into `cross/move-checks`.

**An old bug's PR.** The entry that fixes an old bug the plan needs (`./old-problems.md`, "Old bug, needed") opens its own PR: head `cross/plan-<id>-e<n>`, base the Plan Branch, title `<plan id> fix(<scope>): <subject>`, the parts of `../templates/pr.md`, `## Old Bug PR`, and the `## Why` `Already broken before plan <id>. The plan needs it because <why>.` It goes through the PR Review like any PR. `Mode` decides who merges it, as for a Task PR, and `./pr-events.md` notices its merge, a comment or a close.

A Task PR built on a Task that is `in review` goes into that Task's branch, not the Plan Branch, and its description starts with the "Merge first" line of `../templates/pr.md`. Once the PR below is merged, it is moved onto the Plan Branch (`./pr-events.md`, "Building On A Waiting PR").

The Plan PR's head is always the plan branch `cross/plan-<id>` itself, never a copy, so `tools/plan-waits` finds it. Its title is `<plan id> <type>(<scope>): <the plan's title in plain words>`, and its body is the tour `./shipping.md` step 1 writes.

Title and body: follow the PR template, `../templates/pr.md`: the title of its `## Title`, and the parts of its `## Task PR`, `## Fix PR` or `## Plan PR`, in order, every part open and an empty part left out. Write the body to a file, the description file. Its `## Tests` (or the Plan PR's `## Checked together`) copies the `Tests in plain words` block of the last verdict word for word.

Run the PR Review before the PR is opened, and again after every change to its description or code. Start a fresh judge (`cross-judge-chef`), on the judges' model: PR Review stays on Opus behind its Catch Proof (`plan/plan-58/catch-proof.md`). Its brief asks for a PR review and holds the description file, the branch, its base, the Sub-plan or plan, its demos, and `broken-lines.md` once it exists. It replies `ok`, or `send back` with each broken rule of the template's `## Never OK` and the text of the line, or the file, that breaks it. On `send back`, add each of its `Broken:` lines to `broken-lines.md` beside `pr-review.md`, never replacing earlier ones. Delete each disputed line rather than rewording it, fix the rest it names, and ask a fresh judge again. Each send-back adds a line to the Tried List. After the first `send back`, at most `fix attempts` more fresh judges review it (a Run Setting, 3 by default). When the last of them still sends back, ask no further judge: report `needs-human` with the open dispute and the lines of `broken-lines.md`. This limit is for the PR Review only: fixing a failing Check has none (ADR 0033). Open or update the PR only after `ok`.

The PR goes into the branch the plan branch started from. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Opening a PR does not merge it: `./shipping.md` decides that. If there is no remote or no PR tool, open nothing and report that the branch is ready locally.

With `gh`, open it as `gh pr create --base <base> --title "<title>" --body-file <description file>`, never as a draft, and update its description with `gh pr edit <PR> --body-file <description file>`.
