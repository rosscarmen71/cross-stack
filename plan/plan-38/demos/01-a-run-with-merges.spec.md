# Spec: Merges

The full text behind `01-a-run-with-merges.slides.html`, `02-a-task-pr.html` and `03-the-plan-pr.html`. Every rule and every example is a requirement. Words in capitals (`Task PR`, `Plan PR`, `Plan Branch`, `Hands-on`, `Hands-off`, `Pictures Branch`, `PR Review`) mean what `GLOSSARY.md` and plan 36 say.

## Behaviors

- **Given** a run in `Hands-on`, **when** a Task passes its verification and the PR Review, **then** its Task PR is opened into the Plan Branch and waits for the user, and the run keeps building.
- **Given** a run in `Hands-off`, **when** a Task passes its verification and the PR Review, **then** its Task PR is opened and merged for the user right away, and stays on GitHub to look back at.
- **Given** any mode, **when** the final verification passes, **then** the Plan PR is opened and only the user brings it into main: by merging it on GitHub, or by saying "merge it" in the chat while it is open.
- **Given** an open PR of the run and the chat is open, **when** anyone merges, closes, reviews or comments on it on GitHub, **then** the build notices within about a minute without being told.
- **Given** the chat was closed, **when** the user next runs `/cross-execute` in that project, **then** it first catches up on everything that happened to every run's PRs.
- **Given** a merged PR, **when** the build notices, **then** it deletes the PR's branch on GitHub and on the user's computer, unless the branch holds work that is not in the PR, which it keeps and names.
- **Given** the Plan PR is merged, **when** the build notices, **then** the plan is `done` in main with no question in the chat, the run's branches are gone except the Pictures Branch, and a plan that waited for it is offered (`Hands-on`) or started (`Hands-off`, if the user asked for it in that chat).
- **Given** a Task PR that waits, **when** a Task that needs it is ready, **then** that Task is built on top of it, and its PR opens with "Merge 7.2 first".
- **Given** a comment or a submitted review that asks for a change, **when** the build notices, **then** the fix goes into the same PR, PRs on top become drafts until it is merged, and the build replies below the comment with before and after.
- **Given** a PR closed without merging, **when** the build notices, **then** it asks the user what to do, keeps building everything else, and deletes nothing until they answer.

## Rules

### The two modes

1. **One Run Setting, `Mode`.** Its values are `Hands-on` (the default) and `Hands-off`. It replaces `Task merge approval` and `Plan merge approval` in `agents/cross-execute-chef/AGENT.md`, which are removed. `Undecided choices` stays as it is.
   - `Hands-on`: the user merges every Task PR, every fix PR and the Plan PR.
   - `Hands-off`: every Task PR, every fix PR and every small PR for a change to the Plan PR is opened, passes the PR Review, and is merged for the user right away, by moving the base branch to the PR's last commit and pushing it (GitHub then shows the PR as merged). The Plan PR is never merged for them.
2. **Switching in the middle of a run.** The user says so in the chat ("go hands-off", "go hands-on" or the same in other words). The chat passes it to the Execution Agent, which holds it from then on. Switching to `Hands-off` also merges, for the user, every Task PR that is waiting and has no change request still open. Switching to `Hands-on` leaves PRs already merged as they are. The mode is written nowhere (ADR 0004).
3. **No agent ever merges into main.** No setting, word or flag lets an agent of the run merge the Plan PR or push to the branch the run started from. A hook, `agents/hooks/guard-main.py`, on `cross-execute-chef`, `cross-execute-sub-chef` and `cross-runner-chef`, refuses `gh pr merge`, a `gh api` call to a PR's `merge` endpoint, and any `git push` whose destination is the default branch of `origin`, `main` or `master`. Only the chat the user talks to merges the Plan PR, and only as rule 5 says.

### Saying yes

4. **What counts as a yes.** A merge on GitHub, by the user or by anyone they work with, or "merge it" (or the same in other words) said in the chat about a PR that is open. Either is final: the user is not asked again.
5. **"merge it" for the Plan PR.** The chat merges the Plan PR with a merge commit (`gh pr merge <n> --merge`) only if the PR was open when the user said it and its last commit has not changed since. Otherwise it merges nothing, says what changed since (or that a yes given before the PR was open does not count), and asks again. "Merge it when it's ready" said before the Plan PR exists never counts.
6. **Merging the Plan PR marks the plan done.** Just before the Plan PR is opened, one last commit on the Plan Branch sets the plan and every Task of the run that is merged to `done`, and holds the plan and Sub-plan files, `verdicts/` and `prs/`. So main says `done` exactly when the Plan PR is merged. There is no approval question in the chat. The run's report ends with: "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done."

### Starting from main

7. **Every plan starts from the latest main on GitHub.** The Plan Branch is made from `origin/<default branch>` right after `git fetch origin`, never from the branch the user's folder is on. Without a remote, it starts from the local default branch, and the report says so. Uncommitted changes in the user's folder raise no question: one line says they stay in the folder and are not part of this build. The user's folder is never switched, pulled or reset.

### Noticing

8. **The PR Watcher.** While the chat that ran `/cross-execute` is open and the run has a PR that is open or waits, the chat runs `tools/pr-watch wait <id>` in the background. It asks GitHub every 60 seconds and ends as soon as something new happened, printing what. The chat hands the events to the Execution Agent, then starts the watcher again. So the build notices within about a minute, and the user never has to say that they merged or commented.
9. **Catching up.** When the chat was closed, the next `/cross-execute` in that project, for any plan, first runs `tools/pr-watch check --all` and handles everything that happened to every run's PRs, before anything else. It sits next to plan 31's `plan-waits reminders`: catching up comes first, so a merge just noticed can end a wait.
10. **What is an event.** A PR merged (with who merged it and how), a PR closed without merging, a PR reopened, a review submitted, a single comment, commits pushed to a run branch by someone other than the run, and, while the Plan PR is open, the branch the run started from moving on GitHub. Review comments that are still pending (not submitted) are invisible and never acted on. Every comment and reply the build writes ends with the hidden marker `<!-- cross-execute -->`, so it never takes its own words for the user's, even though it posts from the user's account. Handled events are listed in `plan/plan-<id>/pr-events.md`, which only the Execution Agent writes.
11. **A run that waits only for the user is continued, never restarted.** When nothing else can start and every remaining entry waits for a PR, the Execution Agent reports "waiting for you" with the links and ends. On an event, the chat resumes it, or, in a new chat, starts a new Execution Agent that continues from the queue file and the existing Plan Branch (it skips steps 2 and 3.1).

### After a merge

12. **A Task PR is merged,** whatever button the user used (merge, squash or rebase). The Plan Branch's worktree takes it with `git pull --ff-only`. If the result has the same tree as a commit a verdict passed, nothing more is checked; otherwise the whole layer runs again on it before anything that waits for that Task starts. The Task's entry is `done`, and its branch is deleted (rule 14).
13. **The Plan PR is merged.** The plan is `done` in main (rule 6). Every branch the run made is deleted (rule 14), every worktree under `.cross-worktrees/cross-plan-<id>*` is removed, and the run-only files the run left in the project folder (`execution-queue.md` and `file-scopes/`) are deleted. The chat says: "Plan `<id>` is in main. Your folder is on `<branch>`, `<n>` commits behind main on GitHub. Nothing in it was changed." Then waiting plans follow rule 15.
14. **Deleting branches** (ADR 0015).
    - Only branches the run made: `cross/plan-<id>` and the names in `new-branch.md` that follow it (`-task-<n>`, `-task-<n>a`, `-task-<n>b`, `-task-<n>-fix-<m>`, `-task-<n>-v<m>`, `-fix-<n>`, `-change-<n>`, `-p<n>`, `-e<n>`). Never `cross/plan-<id>-pictures`, and never any other branch.
    - A branch whose PR is merged is deleted on GitHub and locally right away, but only when the local tip is exactly the PR's last commit on GitHub and nothing on it is unpushed. Otherwise it is kept, and the user is told which commits it holds that the PR does not.
    - A branch with no PR of its own (a `plan` or unlabeled entry, merged into the Plan Branch by the run) is deleted with `git branch -d` once it is in the Plan Branch, as today.
    - A branch whose PR is open, or was closed without merging, is kept.
    - Before a branch is deleted, every open PR that goes into it is moved onto the Plan Branch (`gh pr edit <n> --base cross/plan-<id>`).
    - The Plan Branch itself is deleted only after the Plan PR is merged.
15. **Starting a waiting plan.** After a Plan PR is merged, the chat runs `plan-waits reminders` (plan 31). In `Hands-on`, it asks for each plan whose wait is over: "Plan `<n>` can start now: `<why>`. Start it?" In `Hands-off`, a `queued` plan the user asked to run in this same chat starts by itself, from the latest main. Any other plan is asked about. If the merged plan failed or got stuck before its Plan PR, nothing starts.

### While a PR waits

16. **Building goes on.** A Task whose needed Task has a Task PR waiting starts from that Task's branch, and its PR goes into that branch, so its changes show only its own work. Its description's first line, above `## Bad news`, is `> **Merge 7.2 first.** This PR is built on the PR for 7.2.` Once 7.2 is merged, the PR is moved onto the Plan Branch, the line is removed, and it catches up (rule 19).
17. **A Task that needs two waiting Tasks** starts only once at most one of them still waits, so every PR has one PR below it.
18. **The `in review` status.** A Queue Entry whose Task PR waits for the user is `in review`, not `needs-human`. An entry that waits for it may start (rule 16). The final verification waits for every Task to be merged into the Plan Branch.
19. **Catching up once.** A PR on top takes in the Plan Branch once, after the PR below it is merged, and not after every round of changes below it. Its own verification and the PR Review run again, and its description gains `## Changed since it was opened`. If it was a draft (rule 23), it is marked ready.
20. **Main moves while the Plan PR waits.** The Plan PR becomes a draft whose first line is `> **Being updated** with the latest main. Wait for this line to go before you merge.` The Plan Branch takes in the branch the run started from, the renumber check of plan 36 (its rule 18) runs, and the final verification runs again. Then the line is removed, the PR is marked ready, and `## Changed since you approved` lists what came in. The user is asked only about a conflict whose fix is not clear, or a Check that fails because two approved results cannot both hold.
21. **Never out of date without saying so.** A PR the build is changing is a draft with a first line saying why. Every push to a PR after it was opened is listed in its description and announced in a comment with the marker.

### When the user wants a change

22. **What starts the work.** A chat message about a PR, a single comment, or a submitted review with at least one comment or `changes requested`, starts work right away. An approving review with no comment asks for nothing.
23. **A change to an open Task PR goes into the same PR.** A fresh Execution Sub-agent works in the Task's worktree (`handle-task.md` step 7), its verification and the PR Review run again, and it pushes. Every PR on top becomes a draft whose first line is `> **Waiting:** 7.2 is being changed.` New Tasks that need 7.2 do not start until 7.2 is merged. Everything else keeps building.
24. **Replies.** The build replies below each comment it acted on: what it changed, with before and after (plan 36's rule 13), and updates the description. If a comment is unclear, it replies with what it would do and asks what the user means, and changes nothing for that comment until they answer. If the idea would break something, it replies with what would break and why, and asks. The user decides. The chat says the same in one line per comment.
25. **A change to a Task PR that is already merged** (always the case in `Hands-off`) gets a fix PR of plan 36's rule 12, merged by the user in `Hands-on` and for them in `Hands-off`.
26. **A change to the Plan PR** gets a small PR of its own, from `cross/plan-<id>-change-<n>` into the Plan Branch, through the PR Review, merged by the user in `Hands-on` and for them in `Hands-off`. Then the final verification runs again, and the Plan PR's `## Changed since you approved` lists it.
27. **Commits someone else pushed** to a run branch are kept and never overwritten. The build verifies the branch again and lists them in the description.

### When a PR is closed without merging

28. **A Task PR.** The chat asks: "You closed the PR for 7.2. Drop 7.2, or build it differently?" with what the user would not get if it is dropped. The rest keeps building, and Tasks that need 7.2 wait.
    - **Drop it:** the Task's entry is `skipped` and its Sub-plan `discarded`, a dated line in `road map evolution` says the user dropped it, every Task that needs it is asked about the same way, and its branch is deleted. The Plan PR's `## Bad news` names what the plan no longer does.
    - **Build it differently:** a fresh Execution Sub-agent rebuilds it from the user's words on `cross/plan-<id>-task-<n>-v<m>`, from the Plan Branch, as a new Task PR. The old branch is deleted once the new PR is merged.
    - **Reopened by the user** before answering: it is open again, and the question is withdrawn.
29. **The Plan PR.** The chat asks: "You closed the Plan PR for plan `<id>`. Change something, keep it for later, or drop the plan?"
    - **Change something:** rule 26, then the Plan PR is reopened.
    - **Keep it for later:** the plan is `paused`, every branch and worktree is kept, and plan 31's rules for a paused plan apply.
    - **Drop the plan:** the plan is `discarded`, plan 31's questions are asked about every plan that needed it, and the run's branches are deleted, except the Pictures Branch.
30. **Nothing is deleted until they answer.** An unanswered question is asked again at the next `/cross-execute` in that project.

## Examples

| Situation | What happens |
|---|---|
| Plan 7, `Hands-on`, the user merges the Task PR for 7.1 on GitHub with "Rebase and merge" | Within about a minute the chat says "7.1 is merged", the Plan Branch takes it in, `cross/plan-7-task-1` is gone on GitHub and locally, and 7.1's entry is `done`. The user said nothing |
| 7.3 needs 7.2, whose PR waits | 7.3 is built from `cross/plan-7-task-2`. Its PR goes into that branch and starts with "Merge 7.2 first" |
| The user comments "make the color darker" on 7.2's PR | 7.3's PR becomes a draft with "Waiting: 7.2 is being changed". The fix is pushed to 7.2's PR, with a reply below the comment showing before and after |
| The user then merges 7.2 with "Squash and merge" | 7.3's PR is moved onto `cross/plan-7`, takes it in once, is verified again, loses both lines, gains `## Changed since it was opened`, and is ready |
| The user comments "do it like the other one" | The build replies: "Do you mean like the week view in 7.1? I'd copy its colors. Nothing changes until you say." |
| The user comments "drop the save button" and 7.4 needs it | The build replies that 7.4 would break because it saves through that button, and asks |
| The user says "merge it when it's ready" before the Plan PR exists, then the Plan PR opens | Nothing is merged. The chat says the Plan PR is open and waits for their yes |
| The user says "merge it" about the open Plan PR, but main moved and the build pushed a catch-up since | Nothing is merged. The chat says what changed since they said it, and asks again |
| The user merges the Plan PR for plan 7, and plan 9 is `queued` waiting for it, `Hands-on` | Plan 7 is `done` in main. Its branches are gone except `cross/plan-7-pictures`. The chat asks "Plan 9 can start now: it needs the week view from plan 7. Start it?" |
| Same, `Hands-off`, and the user ran `/cross-execute 9` in this chat earlier | Plan 9 starts by itself from the latest main |
| Plan 7's Task Branch `cross/plan-7-task-2` has one local commit the PR does not have when its PR is merged | The branch is kept, and the chat names the commit |
| The user's own branch `my-idea`, and `cross/plan-7-pictures` | Never touched |
| The chat was closed when the user merged the Plan PR | The next `/cross-execute` in that project starts by noticing it, deleting the branches and offering plan 9, before anything else |
| The user closes 7.2's PR without merging | The chat asks "Drop 7.2, or build it differently?". 7.1 and 7.4 keep building. 7.3 waits |
| The user closes the Plan PR and says "keep it for later" | Plan 7 is `paused`, all its branches stay |
| `Hands-off`, the user comments on the merged PR for 7.1 | A fix PR `7.1 fix(calendar): …` is opened and merged for them, and the reply below the comment links it |
| An agent of the run runs `git push origin main` or `gh pr merge 12` | The hook refuses it |

## Not shown in the demo

- The exact `tools/pr-watch` commands and output: `../task-2-demos/02-pr-watch.spec.md`.
- Branch names in full, and every case of deleting a branch: `../task-2-demos/01-can-this-branch-go.html`.
- How long a check takes: "within about a minute" means the watcher asks every 60 seconds, and a practice run passes when the build records the event within 120 seconds.
- What GitHub shows on its own pages (merge buttons, draft labels): the slides draw it, but GitHub's own look is not part of this plan.
