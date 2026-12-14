# PR Events

## When To Use
Read whenever something happens to a PR of the run on GitHub: by the main agent of `/cross-execute`, which runs the PR Watcher and the catch-up (`../SKILL.md` steps 1 and 3.2), and by the Execution Agent, which handles each event. It is the one place that says what the build does for each event. `../SKILL.md` and the other playbooks point to its sections and copy none of it.

## Description
The facts come from `tools/pr-watch`, run from the project root as `python3 <stack>/tools/pr-watch`, where `<stack>` is the folder that holds `skills/` and `tools/`. Never work them out by reading GitHub by hand: the watcher, the catch-up and the Execution Agent must see the same events. The command only reads.

## Noticing

1. **The PR Watcher** (the main agent). While the chat that ran `/cross-execute` is open and the run has a PR that is open or waits, run `python3 <stack>/tools/pr-watch wait <id>` from the project root with `run_in_background`. It asks GitHub every 60 seconds and ends as soon as something new happened, printing what. Start it as soon as you hand the run to the Execution Agent, since it waits quietly until the run has a PR, and again whenever one of its reports names a PR that is open or waits. When it ends:
   * **Exit 0:** hand its output, word for word, to the Execution Agent: resume it, or start a fresh one with `wake up`, by the 55-minute rule of `../SKILL.md` step 1.4, or, in a new chat that has none, start a `cross-execute-chef` whose brief holds what `../SKILL.md` step 1.4 says and `continue` (item 4). Then start the watcher again.
   * **Exit 3,** `nothing left to watch`: every PR of the run is merged or closed and every event is handled. Do not start it again until a report names a new PR.
   * **Exit 2,** `cannot check GitHub: <reason>`: say once per chat: "I can't check GitHub (<reason>), so I won't notice merges until that works. Tell me when you merge, or run /cross-execute again later." Start it again the next time the user writes or an agent reports, never right away, so a watcher that cannot read never runs in a loop.
   * When the run ends with no PR open, stop the watcher.
2. **Catching up** (the main agent). When `/cross-execute` starts, in this project, for any plan, first run `python3 <stack>/tools/pr-watch check --all` and handle everything it prints, before anything else, plan 31's `plan-waits reminders` included: a merge just noticed can end a wait. For each plan that has events, start a `cross-execute-chef` with `continue` and that plan's events, and wait for its report. Exit 0 means nothing happened. On exit 2, say the line of item 1 and go on.
3. **What is an event.** A PR merged, a PR closed without merging, a PR reopened, a review submitted, a single comment, a comment on a line, commits pushed to a run branch by someone other than the run, and, while the Plan PR is open, the branch the run started from moving on GitHub. Review comments that are still pending are invisible and never acted on. Every comment and reply the build writes ends with the hidden marker `<!-- cross-execute -->`, so it never takes its own words for the user's, even though it posts from the user's account.
   * Events of PRs whose head branch starts with `cross/job-` are handled by `../../job-pr/SKILL.md`, "After It Opens".
4. **A run that waits only for the user is continued, never restarted.** When nothing else can start and every remaining entry waits for a PR, the Execution Agent writes its Handover note, reports "waiting for you" with the links and ends. On an event, the main agent resumes it or starts a fresh one with `wake up`, by the 55-minute rule, or, in a new chat, starts a new one with `continue` in its brief. With `continue`, the Execution Agent skips steps 2 and 3.1 of `../SKILL.md` and goes on from the existing queue file, Plan Branch and worktrees.
5. **The log.** `plan/plan-<id>/pr-events.md` lists the events the run has handled. Only the Execution Agent writes it, in the project root, like the queue file. `pr-watch` only reads it: an event is new until its id stands on a line, first or in any `·` field. Write each line id first:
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
   * `Hands-on`: ask "Plan `<n>` can start now: `<why>`. Start it?", as `../../cross-plan/plans-that-wait.md`, "The reminder", says.
   * `Hands-off`: a `queued` plan the user asked to run in this same chat (they ran `/cross-execute` for it here, and it was set to `queued`) starts by itself, from the latest main: run it as if the user had asked for it, with the same Run Settings, starting with its check (`../SKILL.md` step 1.2). Any other plan is asked about, as in `Hands-on`.
3. **Every other line it prints,** such as a dropped plan with no answer, is handled as `../../cross-plan/plans-that-wait.md` says.

## Building On A Waiting PR

For the Execution Agent, while a Task PR is `in review` (`../SKILL.md` step 3.2, "Statuses").

1. **Building goes on.** A Task whose needed Task is `in review` starts from that Task's branch (`./new-branch.md`), and its PR goes into that branch, so its changes show only its own work (`./opening-a-pr.md`). Its description's first line, above `## Bad news`, is `> **Merge <task id> first.** This PR is built on the PR for <task id>.`
2. **Two waiting Tasks.** A Task that needs two Tasks whose PRs both wait starts only once at most one of them still waits, so every PR has one PR below it.
3. **The final verification** waits for every Task to be merged into the Plan Branch.
4. **Catching up once.** When the PR below is merged, move each PR on top onto the Plan Branch (`gh pr edit <n> --base cross/plan-<id>`), then a fresh Execution Sub-agent takes the Plan Branch into its branch once (`./handle-task.md` step 5.1), runs its verification and the PR Review again, removes the first line, adds `## Changed since it was opened`, pushes, and marks it ready if it was a draft (`gh pr ready <n>`). A PR on top is not updated after each round of changes below it, only once after the PR below is merged (ADR 0039).
5. **The top one merged first.** If the user merges a PR on top before the one below, its work lands in the lower PR's branch. Tell the main agent one line: "<task id> went into the PR for <lower task id>, not the Plan Branch, because you merged it first. It reaches the Plan Branch with <lower task id>."

## Main Moves While The Plan PR Waits

For the Execution Agent, on a `main moved` event (`base:<sha>` differs from the branch the run started from on GitHub) while the Plan PR is open.

1. **Say it first.** Make the Plan PR a draft (`gh pr ready <n> --undo`) and give its description the first line `> **Being updated** with the latest main. Wait for this line to go before you merge.`
2. **Take in main.** A fresh Execution Sub-agent follows `./merge.md`, "While The Plan PR Waits", in the Plan Branch's worktree, and pushes. Log `base:<sha>` and `pushed:<sha>`.
3. **Check again.** Run the final verification again (`./handle-verification.md`). A conflict whose fix is not clear, or a Check that fails because two approved results cannot both hold, is a `## Needs human` record, and the PR stays a draft.
4. **Ready again.** Remove the first line, list what came in under `## Changed since you approved`, mark it ready (`gh pr ready <n>`), and post `Updated: <one line per change>. <!-- cross-execute -->`.
5. **Never out of date without saying so.** A PR the build is changing is a draft with a first line saying why. Every push to a PR after it was opened is listed in its description and announced in a comment with the marker. A "merge it" said before such a push does not count after it (`../SKILL.md` step 4.5).

## A Change Is Asked For

For the Execution Agent, on a `comment`, `line comment` or `review` event, or a chat message about a PR.

1. **What starts the work.** A chat message about a PR, a single comment, or a submitted review with at least one comment or `changes requested` starts work right away. An approving review with no comment asks for nothing: log it and go on.
2. **An open Task PR.** Spawn a fresh Execution Sub-agent with `./handle-task.md` step 7, the PR link, the event's text and the Task's paths, in the Task's worktree. One fix round for all comments of one review. Every PR on top becomes a draft with `> **Waiting:** <task id> is being changed.` before the push. New Tasks that need it do not start until it is merged. Everything else keeps building.
3. **Replies.** The build replies below each comment it acted on: what it changed, with before and after (`../templates/pr.md`), ending with `<!-- cross-execute -->`, and updates the description. A line comment is answered with `gh api repos/<owner>/<repo>/pulls/<pr>/comments/<id>/replies`; any other comment with a PR comment that quotes it. Tell the main agent one line per comment to say in the chat.
   * **Unclear:** reply "Do you mean <best guess>? I would <what it would do>. Nothing changes for this comment until you say." and change nothing for it.
   * **Would break something:** reply "<what> would break, because <why>. <Option the user asked for> anyway, or <keep it as it is>? You decide." and change nothing for it.
4. **A Task PR that is already merged** (always so in `Hands-off`) gets a fix PR (`../templates/pr.md`, `## Fix PR`) from `cross/plan-<id>-task-<n>-fix-<m>` into the Plan Branch, merged by the user in `Hands-on` and for them in `Hands-off`. The reply below the comment links it.
5. **The Plan PR.** A change gets a small PR of its own, from `cross/plan-<id>-change-<n>` into the Plan Branch, through the PR Review, merged by the user in `Hands-on` and for them in `Hands-off`. Then the final verification runs again, and the Plan PR's `## Changed since you approved` lists it.
6. **Commits someone else pushed** to a run branch (a `push` event) are kept and never overwritten. Verify the branch again and list them in its description.
7. **Log it.** Every event handled, every `pushed:<sha>` and every reply posted goes into `plan/plan-<id>/pr-events.md`.

## A PR Closed Without Merging

For the Execution Agent, on a `closed` event for a PR of the run. Nothing is deleted until the user answers, and everything that does not need the closed PR keeps building.

1. **Ask.** Write a `## Needs human` record for the PR's entry (`../SKILL.md` step 3.2), whose question the main agent asks word for word, with no other fixed options. Log the event as `closed:<pr> · <date> · waiting for the user`, so `tools/pr-watch check --all` reports it again at the next `/cross-execute` until it is answered.
   * **A Task PR:** "You closed the PR for <task id>. Drop <task id>, or build it differently? Without it, <what the plan would not do>." Tasks that need it wait.
   * **The Plan PR:** "You closed the Plan PR for plan <id>. Change something, keep it for later, or drop the plan?"
2. **Reopened** by the user before answering: it is open again, the question is withdrawn and its record removed, and the PR is handled as open.
3. **A Task PR's answers.**
   * **Drop it:** "Drop the entry" (`../SKILL.md` step 3.2.4): the Task's entry is `skipped` and its Sub-plan `discarded`, a dated line in `road map evolution` says the user dropped it, and its branch is deleted ("Deleting A Branch"). Each Task that needs it is asked about the same way: "<task id> needs <dropped task id>, which you dropped. Drop <task id> too, or build it differently?" The plan's `Goal`, `Final Verification` and Road Map do not change (non-negotiable 8). The final verification treats the dropped Task's own items as `expected: unfinished work`, and the Plan PR's `## Bad news` names what the plan no longer does.
   * **Build it differently:** "Guidance for the work", on a new branch: a fresh Execution Sub-agent rebuilds it from the user's words, which count as its instructions next to its Sub-plan, on `cross/plan-<id>-task-<n>-v<m>` from the Plan Branch, as a new Task PR. If the words ask for something the Sub-plan forbids, or something new to the plan, say so and ask first. The old branch is deleted once the new PR is merged.
4. **The Plan PR's answers.**
   * **Change something:** "A Change Is Asked For", item 5, then reopen the Plan PR with `gh pr reopen <n>`.
   * **Keep it for later:** the plan is `paused`, every branch and worktree is kept, and plan 31's rules for a paused plan apply (`../../cross-plan/plans-that-wait.md`). A later `/cross-execute <id>` continues it, catching up with main first.
   * **Drop the plan:** "Drop the plan" (`../SKILL.md` step 3.2.4): the plan is `discarded`, the main agent asks the questions of "A needed plan was dropped" in `../../cross-plan/plans-that-wait.md` about every plan that needed it, and the run's branches are deleted, except the Pictures Branch.
5. **Nothing is deleted until they answer.** An unanswered question is asked again at the next `/cross-execute` in that project, before anything else.

## The Move PR

For the Execution Agent, on an event for the plan's Move PR (`cross/move-checks`, recorded in `plan/plan-<id>/prs/move.md`; `tools/pr-watch` reports it with the plan's other PRs). The Move PR is merged only by the user, in both `Mode` values, and "merge it" in the chat counts for it exactly as for a Plan PR. Every reply the build posts on it ends with `<!-- cross-execute -->`. A run whose `prs/move.md` says `owned by plan <x>` leaves the Move PR itself to plan <x>'s run: in item 1 it skips the branch delete and the claim release, in items 2 and 3 it only treats its own PRs as they say, and in item 5 it asks nothing and carries out the user's answer to plan <x>'s question for its own PRs. This section reuses "Deleting A Branch", "Building On A Waiting PR" and "A PR Closed Without Merging" and copies none of their text.

1. **Merged** (`merged:<move pr>`).
   * Change the base of every PR on `cross/move-checks` to main, or to the Plan Branch for a PR that goes into it (`gh pr edit <n> --base ...`), take main into the Plan Branch, and remove the first line `Merge the move first: #<n>` from every PR of the plan, as "Building On A Waiting PR", item 4, does for a PR on top.
   * Delete `cross/move-checks` on GitHub and locally as "Deleting A Branch" says, then run `tools/claim release move-checks --plan <id>`.
   * When the Move PR listed git-ignored files in the user's folder that name old paths, ask once: "Update <files> in your folder to the new test paths? (yes/no)". On yes, change only those path lines, in the user's folder, uncommitted.
   * Tell the main agent one line: "You merged the Move PR. Plan <id>'s PRs now go into main and no longer wait for it."
2. **A comment or review** asks for a change, such as a removed Check back. A fresh Verification Handler makes it on `cross/move-checks` with `../../cross-verification/playbooks/move.md`, `check-move` and the fresh agent run again. Reply below the comment with the Check's old and new row, or before and after. Every PR of the plan becomes a draft with `> **Waiting:** the move is being changed.` until the Move PR is merged, then catches up once ("Building On A Waiting PR", item 4).
3. **Main moves** (`main moved`). Make the Move PR a draft with the first line `> **Being updated** with the latest main. Wait for this line to go before you merge.` Take main into `cross/move-checks`, move any new per-plan folder the same way, run `check-move` against the new base, and say in the PR what changed. It is ready again only when `check-move` passes.
4. **The Plan PR is merged** while the Move PR is open. Tell the main agent one line: "Plan <id> went into the Move PR's branch, so merging the Move PR now brings both into main." Nothing else changes.
5. **Closed without merging** (`closed:<move pr>`). Nothing is deleted. Ask, as "A PR Closed Without Merging", item 1, says, with the question: "You closed the Move PR. Change the move, keep the old way for this project, or pause plan <id>?" Log `closed:<move pr> · <date> · waiting for the user`, so it is asked again at the next `/cross-execute` until it is answered, and run `tools/claim release move-checks --plan <id>`; a redo takes the Claim again.
   * **Change the move:** redo it with the change the user names, open a new Move PR, and move the plan's PRs onto it.
   * **Keep the old way:** a fresh Verification Handler files the plan's own Checks by plan on a new Plan Branch from main (`<home>/plan-<id>/`, `<home>/plan-<id>-coverage.md`), the plan's Task work is carried over, every open PR of the plan is redone on it as a draft until verified, and `cross/move-checks` is deleted.
   * **Pause the plan:** the plan is `paused`, and every branch and PR stays.
