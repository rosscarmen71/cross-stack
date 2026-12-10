# PR Events

## When To Use
Read whenever something happens to a PR of the run on GitHub: by the main agent of `/cross-execute`, which runs the PR Watcher and the catch-up (`../SKILL.md` steps 1 and 3.2), and by the Execution Agent, which handles each event. It is the one place that says what the build does for each event. `../SKILL.md`, `./handle-task.md`, `./handle-verification.md`, `./merge.md` and `./shipping.md` point to its sections and copy none of it.

## Description
The facts come from `tools/pr-watch`, run from the project root as `python3 <stack>/tools/pr-watch`, where `<stack>` is the folder that holds `skills/` and `tools/`. Never work them out by reading GitHub by hand: the watcher, the catch-up and the Execution Agent must see the same events. The command only reads.

## Noticing

1. **The PR Watcher** (the main agent). While the chat that ran `/cross-execute` is open and the run has a PR that is open or waits, run `python3 <stack>/tools/pr-watch wait <id>` from the project root with `run_in_background`. It asks GitHub every 60 seconds and ends as soon as something new happened, printing what. Start it as soon as you hand the run to the Execution Agent, since it waits quietly until the run has a PR, and again whenever one of its reports names a PR that is open or waits. When it ends:
   * **Exit 0:** hand its output, word for word, to the Execution Agent: resume it, or, in a new chat that has none, start a `cross-execute-chef` whose brief holds what `../SKILL.md` step 1.4 says and `continue` (item 4). Then start the watcher again.
   * **Exit 3,** `nothing left to watch`: every PR of the run is merged or closed and every event is handled. Do not start it again until a report names a new PR.
   * **Exit 2,** `cannot check GitHub: <reason>`: say once per chat: "I can't check GitHub (<reason>), so I won't notice merges until that works. Tell me when you merge, or run /cross-execute again later." Start it again the next time the user writes or an agent reports, never right away, so a watcher that cannot read never runs in a loop.
   * When the run ends with no PR open, stop the watcher.
2. **Catching up** (the main agent). When `/cross-execute` starts, in this project, for any plan, first run `python3 <stack>/tools/pr-watch check --all` and handle everything it prints, before anything else, plan 31's `plan-waits reminders` included: a merge just noticed can end a wait. For each plan that has events, start a `cross-execute-chef` with `continue` and that plan's events, and wait for its report. Exit 0 means nothing happened. On exit 2, say the line of item 1 and go on.
3. **What is an event.** A PR merged, a PR closed without merging, a PR reopened, a review submitted, a single comment, a comment on a line, commits pushed to a run branch by someone other than the run, and, while the Plan PR is open, the branch the run started from moving on GitHub. Review comments that are still pending are invisible and never acted on. Every comment and reply the build writes ends with the hidden marker `<!-- cross-execute -->`, so it never takes its own words for the user's, even though it posts from the user's account.
4. **A run that waits only for the user is continued, never restarted.** When nothing else can start and every remaining entry waits for a PR, the Execution Agent reports "waiting for you" with the links and ends. On an event, the main agent resumes it, or, in a new chat, starts a new one with `continue` in its brief. With `continue`, the Execution Agent skips steps 2 and 3.1 of `../SKILL.md` and goes on from the existing queue file, Plan Branch and worktrees.
5. **The log.** `plan/plan-<id>/pr-events.md` lists the events the run has handled. Only the Execution Agent writes it, in the project root, like the queue file. `pr-watch` only reads it: an event is new until its id starts a line. Write:
   * one line for every event once it is handled: `- <event id> · <date> · <what was done>`, such as `- merged:41 · 2026-12-10 · 7.1 done, branch deleted here and on GitHub`;
   * `- pushed:<sha>` for every commit the run pushes to a branch that has a PR, or will have one, such as a Task Branch, a fix branch or the Plan Branch, so the push is not taken for someone else's;
   * `- base:<sha>` for the commit of the branch the run started from that the Plan Branch last took in: once when the Plan Branch is made, and again each time it takes in that branch;
   * `merged:<pr>` as soon as the run merges a PR itself (`Hands-off`), so it is not handled twice.
   Every date is today's, as `YYYY-MM-DD`.

## A Task PR Is Merged

For the Execution Agent, on a `merged:<pr>` event for a Task PR or a fix PR, whatever button merged it: merge, squash or rebase.

1. **Take it in** as `./handle-verification.md`, "After The User Merges Task PRs", says. Its branch is deleted as "Deleting A Branch" below says.
2. **Log it** (`merged:<pr>`), and tell the main agent one line to say, with the Task's id:
   * deleted: "<task id> is merged. Its branch is deleted here and on GitHub."
   * kept: "<task id> is merged. I kept its branch `<branch>`, because it has <n> commits the PR doesn't: <short ids and subjects>."

## The Plan PR Is Merged

For the Execution Agent, on a `merged:<pr>` event for the Plan PR (its head is `cross/plan-<id>`), on GitHub or after "merge it" in the chat.

1. **Nothing to approve.** The plan is already `done` in main: the Plan PR's last commit set it (`./shipping.md` step 1.0). Ask nothing.
2. **Delete every branch the run made,** except the Pictures Branch, as "Deleting A Branch" says, the Plan Branch last. Find them with `git branch --list 'cross/plan-<id>' 'cross/plan-<id>-*'` and `git ls-remote --heads origin 'cross/plan-<id>' 'cross/plan-<id>-*'`.
3. **Remove the run's folders** in `.cross-worktrees/`: every worktree `cross-plan-<id>` or `cross-plan-<id>-…` with `git worktree remove`, the Pictures Branch's included (its branch stays), and every scratch folder `scratch-cross-plan-<id>` or `scratch-cross-plan-<id>-…`. Never a folder of another plan, such as `cross-plan-<id>0`.
4. **Delete the run-only files** the run left in the project folder: `plan/plan-<id>/execution-queue.md` and `plan/plan-<id>/file-scopes/`.
5. **Log it** (`merged:<pr>`), and tell the main agent the line to say. Work out `<branch>` with `git -C <project root> branch --show-current` and `<n>` with `git -C <project root> rev-list --count HEAD..origin/<default branch>` after `git fetch origin`. Never switch, pull or reset the user's folder.
   "Plan <id> is in main. Your folder is on `<branch>`, <n> commits behind main on GitHub. Nothing in it was changed."
6. **Then waiting plans** follow "Starting A Waiting Plan".

## Deleting A Branch

For whoever cleans up after a merge: the Execution Agent, or the Execution Sub-agent that merged its own PR (`./merge.md`, "After A Merge"). Rule of ADR 0015: no work is ever lost to a deletion, and only branches the run made are deleted. Ask, in order:

1. **Did the run make it?** Only if its name is `cross/plan-<id>` or `cross/plan-<id>-` followed by one of `task-<n>`, `task-<n>a`, `task-<n>b`, `task-<n>-fix-<m>`, `task-<n>-v<m>`, `fix-<n>`, `change-<n>`, `p<n>` or `e<n>`, and `plan/plan-<id>.md` exists in this project. Otherwise it is **never touched**: not deleted, moved or changed. `main`, the user's own branches such as `my-idea`, and `cross/plan-70-task-1` when there is no plan 70 are never touched.
2. **Is it the Pictures Branch** `cross/plan-<id>-pictures`? It is **kept for good**, even after the Plan PR is merged or the plan is dropped, so old PRs keep their pictures.
3. **What about its PR?** Read it with `gh pr list --head <branch> --state all --json number,state,headRefOid,mergedAt`.
   * **Open:** kept while the PR is open.
   * **Closed without merging:** kept until the user has answered what to do with it.
   * **No PR of its own,** such as a `plan` or unlabeled entry's branch the run merged into the Plan Branch: deleted with `git branch -d` once its work is in the Plan Branch (`./merge.md`, "After A Merge"). `-d` refuses a branch that is not merged.
   * **Merged:** go on to 4. The Plan Branch counts as merged only once the Plan PR is merged.
4. **Move the PRs built on it.** Every open PR that goes into it is first moved onto the Plan Branch: `gh pr edit <n> --base cross/plan-<id>`, found with `gh pr list --base <branch> --state open`.
5. **Is the local tip exactly the PR's last commit, with nothing unpushed?** Compare `git rev-parse <branch>` with the PR's `headRefOid` (`gh pr view <n> --json state,headRefOid,mergedAt`). A branch that exists only on GitHub has nothing unpushed.
   * **Yes:** delete it on GitHub and locally, with its worktree, from the Plan Branch's worktree (from the project root for the Plan Branch itself): `git push origin --delete <branch>`, then `git worktree remove <worktree>` if one exists, then `git branch -D <branch>`. `-D` is used only after this check, because a squash or rebase merge leaves commits git itself does not see as merged.
   * **No:** keep it, and tell the user which commits it holds that the PR does not: `git log --format='%h %s' <headRefOid>..<branch>`.

A deletion that fails, such as a branch already gone on GitHub, is not an error: check that the branch is gone (`git ls-remote --heads origin <branch>`, `git branch --list <branch>`) and go on. When several PRs are merged at once, delete the lowest in a stack first.

## Starting A Waiting Plan

For the main agent, once the Execution Agent has reported that the Plan PR is merged and cleaned up. If the plan failed or got stuck before its Plan PR, nothing starts. When the merge was found by the catch-up, step 1.0 of `../SKILL.md` runs the reminders next anyway: do not run them twice.

1. **Run the reminders:** `python3 <stack>/tools/plan-waits reminders` from the project root.
2. **For each plan whose wait is over:**
   * `Hands-on`: ask "Plan `<n>` can start now: `<why>`. Start it?", as `../cross-plan/plans-that-wait.md`, "The reminder", says.
   * `Hands-off`: a `queued` plan the user asked to run in this same chat (they ran `/cross-execute` for it here, and it was set to `queued`) starts by itself, from the latest main: run it as if the user had asked for it, with the same Run Settings, starting with its check (`../SKILL.md` step 1.2). Any other plan is asked about, as in `Hands-on`.
3. **Every other line it prints,** such as a dropped plan with no answer, is handled as `../cross-plan/plans-that-wait.md` says.
