---
name: cross-execute
description: execute a plan or individual task in the format of the plans and tasks created by the `/cross-plan` skill using cross agents. 
disable-model-invocation: true
---

# Cross Execute

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Bundled skills live at `../<name>/SKILL.md` from this file, so put this file's absolute path in every prompt to an agent that you want to use this stack. The agent definitions live at `../../agents/<name>/AGENT.md` from this file's real location, and are installed in `~/.claude/agents/`.

GOALS:
* create an extensive verification layer for a cross style `plan` or individual `task` in the current project.
* complete a `plan` for the current project successfuly
* verify that the plan was completed successfully, through fresh unbiased judge agents during execution and the user's approval at the end.

## Non-negotiables

These hold in every step, for every agent of the run. The Principles section below says where each principle applies. In your reply, name each principle that shaped a decision and the specific choice it changed.

1. **Restate the goal first.** Open your first message, every agent brief, the PR's `## Why` and the final report with the goal of the plan or Task.
2. **A fresh judge runs every verification** (ADR 0003). The agent that did the work never runs Checks and never reads them or their output. It only receives a judge's verdict.
3. **Only a Verification Handler changes the Verification Layer** (ADR 0005), and never by weakening a Check (`principle-never-weaken-a-check`). Agents that write product code never open the layer and never write Checks. They write Builder Tests in the Builder Tests place (ADR 0036).
4. **Stay within the plan's `out of scope` and `Permissions`.** A repair that needs a file outside its file list asks the Execution Agent for it (step 3.2); work that would break a line of `Permissions` or `out of scope` is never done. Anything `Permissions` do not mention is a choice the agent makes as a top professional would, asked first only as `handle-task.md`, "Choices", says.
5. **One writer.** During steps 2 to 4 only the Execution Agent writes the queue file, the plan and Sub-plan files, `road map evolution`, the verdicts other than each judge's own verdict file (`playbooks/handle-verification.md`, "Verdict Files"), the Verification Layer paths file, `plan/plan-<id>/pr-events.md`, `plan/plan-<id>/mistakes.md`, `plan/plan-<id>/decisions.tsv` and `plan/plan-<id>/old-problems.md`. Every other agent reports to it.
6. **Run Settings are written nowhere** (ADR 0004). Not in the plan, not in the queue file, not in any other file.
7. **Never block on the user** (`principle-never-block-on-the-human`). Work that does not depend on an open question keeps running.
8. **Never change what the plan asks for.** No agent of the run changes the `Goal`, `Why`, `Out of scope`, `Permissions`, `Final State`, `Final Verification` or `How` of the plan or a Sub-plan, or the Tasks in the Road Map, and none creates a plan or Sub-plan file. The only changes allowed are setting statuses, adding dated lines to `road map evolution`, updating `Current Delta` on major drift (step 3.1.3), and writing the run's own files inside `plan/plan-<id>/`.
   Step 1 may also make the three changes `../cross-plan/plans-that-wait.md` asks for: writing a `Depends-on Plans` list, or a change to it, that the user confirmed; setting `queued`; and the dated line in another plan's `road map evolution` when it gives up its turn.


STEPS:

## 0. Specify Agents And Autonomy

GOALS:
* The user has seen the Execution Agent's default Run Settings and said which ones to change for this run.
* The user has set `Parallel entries` explicitly.
* The changes are ready to hand to the Execution Agent. Run Settings are written nowhere else (ADR 0004).

STEPS:
1. Read the default Run Settings from the `cross-execute-chef` agent definition (`../../agents/cross-execute-chef/AGENT.md`) and show them to the user as one table.
2. Ask the user explicitly how many entries of work may run at once (`Parallel entries`), and tell them the default.
3. Ask once whether they want to change any other setting.
   If they ask for a merge setting that is gone, such as letting the run merge the Plan PR, say so: "That setting is gone: only you merge into main. Want `Mode: Hands-off`, so each Task PR is merged for you?"
4. Keep only the changes. They are passed to the Execution Agent when it is spawned in step 1, and it holds them for the whole run. Do not write them into the plan, the Execution Queue or any other file.

## 1. Identify The Plan or Task

GOALS: 
* Identify if the user wants to execute a full plan and all of it sub tasks, a singular task, or a selection of tasks from a plan.
* Identify the specific plan, task, or plan and tasks by ID within the current project.
* Update the states of the plans and tasks to `in progress`.

STEPS:
**Catch up first.** Before anything else, step 1.0's reminders included, from the project root, run `python3 <skill-dir>/../../tools/pr-watch check --all` and handle what it prints as `playbooks/pr-events.md`, "Noticing", says, so a merge made while the chat was closed is handled before anything starts. Before you start a `cross-execute-chef` with `continue` for a plan, write this chat down for that plan (step 1.3).
0. **Reminders first.** Before step 0's table, from the project root, run `python3 <skill-dir>/../../tools/plan-waits reminders`, where `<skill-dir>` is this skill's folder. Open your first message with its lines, and answer them as `../cross-plan/plans-that-wait.md` says ("The reminder" and "A needed plan was dropped").
1. The input for this skill should include identification of the task or full plan that is to be executed. If it was not provided in the input or was unclear in any way, ask the user for the plan or plan and task ID. Additionally, if it was unclear of the user wanted to complete an entire plan or just a task of a plan ask the user explicitly.
2. Identify and explicitly confirmed with the user the ID of the plan or task that is to be executed is correct. When individual tasks were selected, also tell the user which unfinished tasks will run as well because the selected ones depend on them, directly or through other tasks. This is a notice, not a question. Also tell them that the run works on a new branch in its own copy of the folder, `.cross-worktrees/cross-plan-<id>`, and the project folder stays on its branch (see `playbooks/new-branch.md`). Run `git status` once: if it shows uncommitted changes outside `plan/`, tell the user in one line, and ask nothing: "Your folder has uncommitted changes in <files>. They stay there and are not part of this build, which starts from main on GitHub."
   * **Check the other plans.** Once the id is confirmed, run `python3 <skill-dir>/../../tools/plan-waits check <id>`, with `--tasks` and every Task id when Tasks were picked, including the ones added because they depend on them. If it reports no list, work one out as `/cross-plan` step 2 does, show it with a reason for each plan, write it into the plan once the user confirms it, and check again. Then follow `../cross-plan/plans-that-wait.md` for everything it reports. Go on to step 3 only when the check exits 0, or for the needed plan the user chose to build first, which is checked and run instead.
3. Update the state of the plan and or task/s to `in progress`.
   **Write this chat down.** Append this chat's session id, `$CLAUDE_CODE_SESSION_ID`, as one line to `plan/plan-<id>/sessions.txt` in the project root, unless the file already holds it. Every chat that carries the run on does the same before it starts a `cross-execute-chef` with `continue`. The meter reads this list at the end of the run (step 4.4).
4. Hand over to the Execution Agent. Tell the user, in one line: `Building plan <id>: <n> Task(s), up to <k> at a time. Each Task gets its own builder and a fresh checker.` `<n>` counts the Tasks of the run, with those added in step 1.2. `<k>` is the smaller of `Parallel entries` and the most Tasks of the run none of which depends on another, directly or through others. With one Task, it says `1 Task, up to 1 at a time`. Say nothing else about agents (decision record 0029). Spawn `cross-execute-chef` as a background agent. Its brief holds the goal, the absolute path to this file, the project root, the confirmed ids, and the Run Settings changes from step 0. If the user changed the Execution Agent's model, pass it as the spawn's model. The Execution Agent runs steps 2 to 4.4. The main agent runs none of them: it only passes the Execution Agent's questions to the user, resumes it with the answers, and runs steps 4.5 and 4.6. On a `handover` report, start a fresh `cross-execute-chef` with the same brief, the Run Settings from the report, and 'carry on at step 3.2 from the queue file'.
   Then start the PR Watcher (step 3.2, "For the main agent").
   While the Execution Agent runs, keep `python3 <skill-dir>/../../tools/run-questions wait <id> --after <k>` running in the background, with `k` the highest record number shown so far (0 at the start). When it ends, show the new records to the user right away, before anything else, start it again, and pass each answer to the Execution Agent with SendMessage. If the Execution Agent has ended, use **the 55-minute rule**: read the `written:` line of `plan/plan-<id>/handover.md` in the project root and compare it with `date -u`. Under 55 minutes ago, resume it with the answers. Otherwise, or when the note is missing or has no readable time, start a fresh `cross-execute-chef` with this step's brief, `wake up`, and the answers or PR events word for word; it records the answers in their `## Needs human` records before it acts on anything. When a record says `offer /cross-prototype`, offer it in one line; on a yes, open `/cross-prototype` here, in the chat, and pass its verdict on as the answer. A `news` record needs no answer: show it as it is and pass nothing back. (`principle-never-block-on-the-human`)
   When the user switches `Mode` in the chat ("go hands-off", "go hands-on" or the same in other words), pass it on when you next resume the Execution Agent, or in a fresh one's brief. It holds the new value from then on.

## 2. Update The Verification Layer

GOALS:
* Create or expand an existing cross style verification layer for the current project corresponding to the plan and or task being executed.
* The hook that keeps code-writing agents out of the layer knows where the layer is.

STEPS: 
0. get the **path/s from the root folder of the project to the `plan` and or `tasks`** of the plan and or task that is being executed.
0.5. **Move old Checks first.** Before the Plan Branch and before any Task, in a project whose Checks are filed by plan, read what main holds (the latest `origin/<default branch>` after `git fetch`, never the user's folder) and what the plan's own branch holds (`cross/plan-<id>` on GitHub, or the local one), and take the first path that fits. *Filed by plan* means a verification home holds a `plan-<n>-coverage.md` and no `coverage/layer.md`. Each move is done by a fresh Verification Handler (`cross-verification-chef`) with `../cross-verification/playbooks/move.md`, "Started by a build", and goes on only once it returns `check-move` passed with `0 missing` and the fresh agent's points settled. Start that Handler on the `Model: scripted jobs` row of the Run Settings, passed as the spawn's `model` and effort.
   * **Main is filed by plan:** take the `move-checks` Claim first ("Shared Jobs"). **A run that wins it** tells the user in one line "Your tests here are still filed by plan. I'll move them into one set first, in a PR of their own, and build plan <id> on top while it waits." The Handler moves the whole project on `cross/move-checks`, made from the latest main (**The whole project**). Open the Move PR as `./playbooks/opening-a-pr.md` says, record it in `plan/plan-<id>/prs/move.md`, release the Claim as proven with the Move PR's link as its result, and make the Plan Branch from `cross/move-checks`'s last commit (`./playbooks/new-branch.md`). **A run that loses it** writes the one wait line, starts no Handler, and waits as "Shared Jobs" says; once the job is proven it writes the owner's Move PR into its own `plan/plan-<id>/prs/move.md` marked `owned by plan <x>`, and makes the Plan Branch from `cross/move-checks`'s last commit as above. It never asks the user who owns the Move. If the plan is half built and its branch holds its own per-plan Checks, the Handler then moves those on the Plan Branch in a commit of their own (**One late plan**) before any Task. The Move PR is merged only by the user, in both modes. What happens while it waits is `./playbooks/pr-events.md`, "The Move PR".
   * **Main has both a per-plan map and `coverage/layer.md`:** stop before any work, change nothing, and tell the user "Your tests here are half moved: main has both <map> and coverage/layer.md. Tell me which to keep."
   * **Main uses the one set, and the plan's branch still holds per-plan Checks:** the Handler moves them on the Plan Branch in a commit `chore(plan-<id>): move plan <id>'s Checks into one set` before any Task (**One late plan**). No Move PR.
   * **Main has no Checks the stack wrote, and the plan's branch holds per-plan Checks:** tell the user "Plan <id>'s tests are filed the old way. I'll move them into one set as the first step of this run." The Handler moves them on the Plan Branch in a commit of their own (**A plan's branch only**). No Move PR: the Plan PR's first part after the template's first lines is `## The move of your tests`.
   * **Main uses the one set and the plan has no per-plan Checks:** nothing moves. **No Checks the stack wrote anywhere:** nothing moves, and step 2 builds the one set.
   If the move cannot be proven (`check-move` exits 1 after the Handler's fixes, or a point of the fresh agent cannot be settled), open no PR, start no Task, and ask the user as a dead end, with what failed. A project moves only when a plan is built or continued there: `/cross-verification` on its own keeps the old way. The Handler's sorting table is passed to the Verification Handlers of the plan on top, which read any old path their plan names as its new path. No plan file is edited.
1. **Create the Plan Branch first.** Spawn a fresh Execution Sub-agent (`cross-execute-sub-chef`) with `./playbooks/new-branch.md`, "Steps, For The Plan Branch", briefed as ["Handle An Unlabeled Entry"](#handle-an-unlabeled-entry) says. The layer is then built and committed on the Plan Branch, in its worktree, and the branch the user was on stays untouched. Keep the Plan Branch, its worktree and the branch it started from, from its report.
2. Spawn a fresh Verification Handler (`cross-verification-chef`) to run the `/cross-verification` skill, and keep only the summary it returns. **Input the list of path/s identifyed in step 0 of this section, and `Model: judges` (per Judge Job unless the user changed it) and the judge requirements from the Run Settings.** Also input the Plan Branch's worktree as the folder to build the layer in and commit it from. It commits the layer on the Plan Branch, so every worktree of the run holds it.
   Ask for `plan items only`: the plan's own `final verification` items that no Task covers, and the Builder Tests place. Each Task's Checks are written later, by its `checks` entry (step 3.1.5), so no Task's Checks exist on the Plan Branch before that entry.
   Also ask it to fold test code in PRs: the two `.gitattributes` lines for the verification home and the Builder Tests place, each only if missing, in their own commit on the Plan Branch (`../../agents/cross-verification-chef/AGENT.md`, "Fold test code in PRs").
3. Write `plan/plan-<id>/verification-layer-paths.txt` from the paths the Verification Handler returned: one path per line, relative to the project root, for the verification home, the Evidence folder, the Coverage Map, the verify skill and any Check outside the verification home. Add one line `command: <command>` for every command in the Coverage Map that runs Checks. In a one-set project (its verification home has `coverage/layer.md`), list `coverage/`, every Area folder and every Check file that the Layer File's `List all` reports outside them, with the verification home's other paths, and add a `command:` line for the Layer File's `Run all` and `List all`, for `check-coverage-maps`, and for every command that `check-coverage-maps <verification home> --task <task id>` prints for each Task. Add one line `builder-tests: <command>` from the `builder-tests:` line of the Verification Handler's summary. The hook `agents/hooks/guard-verification-layer.py` reads this file.
4. Save the red-first result as `plan/plan-<id>/verdicts/baseline.md`: a first line `Commit: <the Verification Handler's commit>`, then a table with one row per Check and the columns `Check`, `Kind` (`existing`, `guard` or `new`) and `Result` (`pass` or `fail`). It is the Baseline of the first verification of the run.
5. **Look at old problems.** When any `existing` Check is `fail` in `baseline.md`, start a fresh judge briefed `old problems at the start` before you make the queue, as `./playbooks/old-problems.md`, "At The Start", says. It changes no file but `verdicts/` and `old-problems.md`. A `guard` or `new` Check, and a Check of a plan not finished yet, starts no judge. (`principle-fix-root-causes`)

## 3. Execute The Plan

GOALS:
* Carry out every Task in the run as its Sub-plan describes.
* Have a fresh judge confirm that the Checks of every Task in the run pass and that nothing that passed before has stopped passing.
* Stay within the plan's `out of scope` and `Permissions`.
* Keep the Execution Queue and `road map evolution` true: what was done, what changed, and anything left unfinished with its reason.

STEPS: 

### 3.1. Create The Execution Queue

GOALS:
* The current state of the plan and every Task in scope is known: which are done, which are not, and whether the code has drifted from what the plan assumed.
* `plan/plan-<id>/execution-queue.md` lists every Queue Entry of this run: what will be carried out, what each entry waits for, and who runs it.
* Nothing has been executed and the Verification Layer is unchanged. This step only reads, plans, and writes the queue file and, on major drift, the plan.

STEPS:
1. **Read the state.** Open the plan, every Sub-plan in its Road Map, the Coverage Map (in the Plan Branch's worktree; in a one-set project, each Task's Checks are what `check-coverage-maps <verification home> --task <task id>` prints), and the red-first result returned by step 2. For each Task, note its `Status`, its `depends-on`, whether its Checks passed in step 2's run, and anything about it in `road map evolution`. When only Tasks were selected, still read the parent plan.
2. **Fix the scope.** Start from the plan or Tasks identified in step 1. Add every Task they depend on, directly or through other Tasks, that is not done. A Task counts as done only if its status is `done` and its Checks passed in step 2's run. Leave done Tasks out of the queue. A done Task left out of the queue gets no `checks` entry: its Checks are already in. Name every Task added this way in the summary of step 9 and in the final report.
3. **Check for drift.** Skim the commits since the plan's `Date` that touch the file scope of any Task in scope. Only if a remaining Task's `How` can no longer be followed as written, because files, modules or APIs it names were removed, moved or rewritten, update that plan's or Sub-plan's `Current Delta` and add a dated line to `road map evolution` saying what changed. Ignore any smaller drift.
4. **Check the Road Map.** Treat each Task's `depends-on` and parallel marking as given. If the Road Map contradicts itself or the state from step 1 (a dependency cycle, a Task with no Sub-plan, a status its Checks contradict), stop and report `needs-human`. Never redesign the plan in this step.
5. **List the entries.** Break the run down into everything it has to do, without labeling anything yet (`principle-decompose-tasks`, applied to the run, not to the Tasks).
   * Fixed: every Task in scope is exactly one entry. It is broken into Actionable Items later, in step 3.2.
   * Fixed: every Task ends with its own verification of the whole layer, run on its Task Branch after the branch takes in the latest Plan Branch (`playbooks/handle-task.md` step 5). It is the `verification` entry run `with` that Task.
   * Fixed: every Task in scope has one `checks` entry just before it. In it a fresh Verification Handler writes that Task's Checks on the Task's own branch (`playbooks/handle-verification.md`, "Steps, For A Checks Entry").
   * Fixed: the run ends with one verification of every Task in the run followed by one entry that ships the run. The Plan Branch already exists from step 2.
   * Fixed, in a one-set project: between that verification and the entry that ships the run, one unlabeled entry run by a fresh Verification Handler (`cross-verification-chef`) in the Plan Branch's worktree, briefed with the plan paths and `/cross-verification`'s `playbooks/one-set.md`, **When A Plan Finishes**. Each `run-only · plan <id>` Check is deleted with a `last result` row in the plan's PR, so it never reaches main.
   * One entry for each item of the plan's own `How` or `final verification` that no Task covers.
   * Any other action the run needs, such as a code change that belongs to no Task but is required by the plan.
   * The words entry: if the plan has a `## New Words And Decisions` section, or a How bullet starting `New words, waiting in this plan`, one unlabeled entry that writes its glossary entries into `GLOSSARY.md` and its decision records into `docs/adr/`, on the Plan Branch. Its file list is `GLOSSARY.md` and `docs/adr/`. The final verification waits for it, and its commit is `docs(<plan id>): new words and decisions`. It opens no PR of its own: the Plan PR shows its words and records. A plan with neither gets no words entry.
     It numbers each record after the highest number in `docs/adr/` of the branch the run started from, freshly fetched (`git fetch`), and of every other Plan Branch on the remote, whether or not its Plan PR is open yet. List them with `git ls-remote --heads origin 'cross/plan-*'`, keep only `cross/plan-<id>` with nothing after the id (no `-task`, `-fix`, `-p`, `-e` or `-pictures`), and read each one's `docs/adr/` with `git ls-tree`. Without a remote, the branch the run started from and the local Plan Branches count. A number that clashes later is moved by `./playbooks/merge.md`, "Record Numbers".
   * For every entry that edits code and is not a Task, work out which files it will edit. They are its file list. Like a Task, it is carried out on its own branch and ends with its own verification of the whole layer, run `with` it. An entry that edits no code, such as shipping, has neither.
   * Never an entry that changes the Verification Layer, other than a `checks` entry and the repair of a bad Check that is an old problem (`./playbooks/old-problems.md`). A change to the layer only happens inside a Task (`playbooks/handle-task.md`) or after the user decides a Check is wrong (step 3.2).
6. **Label the entries.** Go through the finished list and give each entry the one label that fits, or none:
   * `task`: one Task of the Road Map.
   * `checks`: writes the Checks of one Task, on that Task's branch, just before it. Its `covers` is `Checks of Task <task id>`, and its `files` is empty.
   * `verification`: runs Checks and edits nothing.
   * `plan`: work at the scale of the whole plan that no Task covers.
   * no label: anything else, such as shipping or a code change that belongs to no Task.
7. **Set the order.** Give every entry a `waits-for` list of the entries that must be done before it may start. Build it from the Road Map's `depends-on`, then add any other ordering the plan, the Run Settings or the Execution Playbooks require. Two entries that edit the same file never run at the same time: make one wait for the other, directly or through others. A Task's file list is its file scope in the Road Map. The final verification waits, directly or through others, for every entry except the ship entry and the guard entries (step 3.2, "A mistake made twice"), and the ship entry waits for the final verification, and the ship entry also waits for every entry and record `./playbooks/old-problems.md` names for a `needed: yes` old problem. Step 3.2 starts an entry as soon as everything it waits for is done and follows no other order, so every ordering rule must be written here.
   A `checks` entry waits for what its Task would wait for, and the Task waits for its `checks` entry instead.
8. **Write the queue file** to `plan/plan-<id>/execution-queue.md` as one table. An id is a letter for the label (`T` task, `C` checks, `V` verification, `P` plan, `E` no label) and a number. A `checks` entry takes the number of its Task, so `C2` writes the Checks of `T2`. `run by` is:
   * `with <id>` for a `verification` entry that directly follows one `task`, `plan` or unlabeled code entry and waits for nothing else. The Execution Sub-agent of that entry runs it at the end of its work.
   * `judge` for every other `verification` entry. The Execution Agent starts a fresh judge for it.
   * `handler` for a `checks` entry. The Execution Agent starts a fresh Verification Handler for it.
   * `sub-agent` for everything else. A fresh Execution Sub-agent runs it.

   `files` is `Road Map` for a `task` entry, the file list from step 5 for any other entry that edits code, and empty otherwise. Every `status` starts as `pending`. Under the table, write the plan branch and the branch it started from, as reported in step 2. For example:

   ```md
   | id | label        | covers              | files    | waits-for | run by    | status  |
   |----|--------------|-----------------------------------------|----------------|-----------|-----------|---------|
   | C1 | checks       | Checks of Task 7.1  |          |           | handler   | pending |
   | T1 | task         | Task 7.1            | Road Map | C1        | sub-agent | pending |
   | V1 | verification | Checks of Task 7.1  |          | T1        | with T1   | pending |
   | C3 | checks       | Checks of Task 7.3  |          |           | handler   | pending |
   | T3 | task         | Task 7.3            | Road Map | C3        | sub-agent | pending |
   | V3 | verification | Checks of Task 7.3  |          | T3        | with T3   | pending |
   | C2 | checks       | Checks of Task 7.2  |          | V1        | handler   | pending |
   | T2 | task         | Task 7.2            | Road Map | C2        | sub-agent | pending |
   | V2 | verification | Checks of Task 7.2  |          | T2        | with T2   | pending |
   | V4 | verification | every Task in run   |          | V2, V3    | judge     | pending |
   | E1 |              | ship the run        |          | V4        | sub-agent | pending |

   Plan branch: `cross/plan-7`, started from `main`.
   ```

9. **Report and continue.** Give the path to the queue file and a one-paragraph summary of it, then go on to step 3.2. Wait for the user first only if the Run Settings say to.

### 3.2. Run The Execution Queue

GOALS:
* Every Queue Entry is `done`, or is reported with the reason it is not.
* Every verification was run by a fresh judge. No agent that did the work read a Check or its output.
* The queue file and the plan files show the true state of the run at every moment.

RULES:
* **One branch per entry of work.** Every `task`, `plan` and unlabeled code entry is carried out on its own branch, in its own worktree at `<project root>/.cross-worktrees/<branch name with every "/" replaced by "-">`. How branches are created, merged and shipped is decided by the git playbooks (`new-branch`, `merge`, `opening-a-pr`, `shipping`), never by this step.
* **Verified before merged.** A Task Branch is merged into the Plan Branch only after the Task's own verification passed with the latest Plan Branch taken in, and only if the Plan Branch has not moved since. Otherwise it takes in the new work and is verified again (`playbooks/handle-task.md` step 5). The same holds for the branch of a `plan` or unlabeled code entry. With `Mode` set to `Hands-on`, the user merges the Task's PR instead (`playbooks/handle-task.md` step 5.3). Every Task that works opens one Task PR into the Plan Branch in both modes, before it is merged, once the PR Review said `ok`.
* **File lists.** When you start an entry that edits code, write its file list to `plan/plan-<id>/file-scopes/<worktree folder>.txt`, one path, folder or glob per line, relative to the worktree: the Task's file scope from the Road Map, or the entry's `files` from the queue. The hook refuses the sub-agent's edits outside it. Add the Builder Tests place, from the `**Builder tests:**` line of the Layer File or the plan's Coverage Map, to every Task's file list, so its builder can write its Builder Tests. A file list may grow during the entry, only as "Handle `needs-files`" says.
* **Decision log (Hands-off).** In `Hands-off`, follow `../show-me-your-work/SKILL.md`: log each choice, Major Change, repair, added file and Tried line from every report as one row of `plan/plan-<id>/decisions.tsv` with its `scripts/log.sh`, and log your own decisions. The file is committed with `verdicts/` at wrap-up. In `Hands-on` none is kept, because the user approves each Task PR. (`principle-never-block-on-the-human`)
* **One writer.** See the Non-negotiables. Copy each `Mistakes fixed` line of a report into `plan/plan-<id>/mistakes.md`, committed with `verdicts/` at wrap-up. Each judge saves its own verdict as `plan/plan-<id>/verdicts/<name>-<n>.md`, and no verdict file is ever replaced: for every verdict you receive, check that its file is there, and only when it is not, save it yourself as the next `<n>` and add a dated line to `road map evolution` (`playbooks/handle-verification.md`, "Verdict Files"). The verdict in an Execution Sub-agent's report has the name of its `with` verification entry. Save the PR description it reports as `plan/plan-<id>/prs/<task id>.md`, replacing an older one, and its `pr-review.md` as `plan/plan-<id>/verdicts/pr-<task id>.md`, copied with `cp -p` so it keeps its time. Without a remote, `prs/` still holds every description. Write every PR event you handle, every push to a branch with a PR and every main commit the Plan Branch takes in to `plan/plan-<id>/pr-events.md` (`playbooks/pr-events.md`, "Noticing").
* **Statuses.** An entry is `pending`, `running`, `needs-human`, `done`, `failed` or `skipped`. A `task` entry is `done` only once its branch is merged into the Plan Branch, so nothing that waits for it starts before its work is there. Tasks and the plan stay `in progress` throughout this step; `done` is set only in the Plan PR's last commit (`playbooks/shipping.md` step 1.0).
  An entry is `in review` when its Task PR waits for the user (`Hands-on`). It is not `needs-human`: the rest of the run goes on.
* **Independent verification** (ADR 0003, ADR 0005). An agent that writes code never runs Checks and never opens the Verification Layer, the Coverage Map or the Evidence. It only receives a judge's verdict. The Execution Agent never writes code, never runs Checks and never edits the Verification Layer.
* **Parallel entries.** Never have more entries of work running at once than `Parallel entries` in the Run Settings. Each running Execution Sub-agent is one entry of work. The agents it starts itself do not count: one judge or Verification Handler at a time, its helpers, or one `arena` or `interrogate` at a time. You do not count, and neither do the judges, Verification Handlers and fix sub-agents you start yourself.
* **Shared Jobs.** The Move of old Checks (`move-checks`), reading old-problem tickets and making one (`old-problems`), and fixing one old bug are done by one run at a time on one computer. A run claims each with `python3 <skill-dir>/../../tools/claim take <job> --plan <id>`: exit 0 means it won, exit 1 means another run owns it and prints `<job> owned by plan <x> (since <time>), waiting for it to be proven`, exit 3 means the job is proven. Write that line once as a progress line, wait as for a PR (the handover note and the next wake-up), and take again at each wake-up. Never ask the user who owns a job, and write no record for it. When `take` prints `plan <x>'s <job> claim was stale; plan <y> took it over`, write that line too. The owner runs `tools/claim renew <job> --plan <id>` when it finishes a Queue Entry, at each wake-up, and each time the Move's Verification Handler returns, and `tools/claim release <job> --plan <id>` when it is done with a job that has no result to share (`--proven --result <text>` keeps the Claim for the waiting runs). Runs on different computers are not covered.
* **Continuing a run.** When nothing else can start and every remaining entry waits for a PR, write the Handover note (`agents/cross-execute-chef/AGENT.md`), report "waiting for you" with the links and end. The main agent resumes you on an event, or starts a fresh you with `wake up` by the 55-minute rule (step 1.4). When your brief says `continue`, skip steps 2 and 3.1: go on from the existing queue file, Plan Branch and worktrees, and handle the events in your brief as `playbooks/pr-events.md` says.
* **A `checks` entry** counts toward `Parallel entries` together with its Task, as one entry of work. Two `checks` entries may run at the same time, because each works in its own Task's worktree.

STEPS, for the Execution Agent:
1. **Start what is ready.** An entry is ready when it is `pending` and every entry in its `waits-for` is `done`. Start ready entries in Road Map order, then queue order, as far as `Parallel entries` allows, and mark each `running`. Follow no order other than `waits-for`. A `with <id>` entry is marked `running` together with its entry.
   An entry may also start when exactly one entry of its `waits-for` is not `done`, and that one is a `task` entry `in review`: it is built on top of it (`playbooks/pr-events.md`, "Building On A Waiting PR"). The final verification starts only when every entry it waits for is `done` and every `Q<k>` it waits for has an answer.
2. **Run each entry by its label and `run by`.**
   * A `task` entry: run the Handler Playbook `./playbooks/handle-task.md`.
   * A `checks` entry: run `./playbooks/handle-verification.md`, *Steps, For A Checks Entry*.
   * A `plan` entry: run the Handler Playbook `./playbooks/handle-plan.md`.
   * A `verification` entry run by `judge`: run the Handler Playbook `./playbooks/handle-verification.md`.
   * An entry with no label: follow ["Handle An Unlabeled Entry"](#handle-an-unlabeled-entry) below.
   * The **When A Plan Finishes** entry of a one-set project: spawn the fresh Verification Handler it names, with its brief.
3. **Record every report.** When an agent reports, set the status of its entries in the queue file, check that its last verdict has its file (`playbooks/handle-verification.md`, "Verdict Files"), and add its notes and the choices it made to `road map evolution` as dated lines.
   Give every `**Old problems:**` line of a report to `./playbooks/old-problems.md`, "Later".
   A report of `old problem` is answered by `./playbooks/old-problems.md`, "Later", like `needs-files`: the entry stays `running`, and the same builder is resumed once what it waits for is dealt with.
   A report that says its Task was split (`playbooks/task-decompose.md`, "Changing The List"): write the split into `road map evolution` and the entry's `covers` text, as parts `a` and `b`. Never add a Task to the Road Map.
   On `handover`, keep the entry `running`, check its verdict's file the same way, and start a fresh Execution Sub-agent with the brief of `handle-task.md` step 1 plus the Handover block. A `failed fix` handover is handled the same way. Add `<date> · T<n> handed over after <item> at <commit>` to `road map evolution`. A handover is never a failure and never a `needs-human`. (`principle-use-helpers-on-purpose`)
4. **Handle a question for the user.** When a report is `needs-human`, mark the entry `needs-human` and write its record in a `## Needs human` section under the table (format below) as soon as the report arrives, numbered `Q1`, `Q2`, … in the order written. The main agent shows it to the user right away (`tools/run-questions`, step 1.4). Keep starting every entry that does not wait for it. Once nothing else can start and nothing is running, finish with one report to the main agent that lists every record. The main agent asks the user what they want to do, without offering fixed options. When it passes you the answers, with SendMessage, by resuming you or in a fresh you's `wake up` brief, add `- **Answer:** <the answer, word for word>` to each record, and act on each one:
   * Guidance for the work: start a fresh Execution Sub-agent with the brief of `handle-task.md` step 1, the record, the answer and the Tried List, and mark the entry `running`. (`principle-maker-never-has-the-last-word`)
   * An event on a PR of the run, from the PR Watcher: follow `playbooks/pr-events.md`, "A Change Is Asked For" for a comment, a review or a push by someone else, and "Main Moves While The Plan PR Waits" when the branch the run started from moved.
   * A Task's PR, with `Mode` set to `Hands-on`: its record says "review the PR at <link>". Look at each such PR (`gh pr view <link> --json state`). If the user merged it, follow "After The User Merges Task PRs" in `./playbooks/handle-verification.md`. If the user left comments on it, or asked the run to merge it, spawn a fresh Execution Sub-agent with `./playbooks/handle-task.md` step 7, the PR link and the Task's paths, and mark the entry `running`.
   * The user switched `Mode`: hold the new value from then on. Switching to `Hands-off` also merges, for the user, every Task PR that waits and has no change request still open: for each, spawn a fresh Execution Sub-agent with `./playbooks/handle-task.md` step 7.3, the PR link and the Task's paths, and mark the entry `running`. Switching to `Hands-on` leaves merged PRs as they are.
   * An `only you` record about an old problem: start a fresh judge for that Check only, on the Plan Branch's tip, as `./playbooks/old-problems.md`, "Can't run, needed", says.
   * The user fixed it themselves: start a fresh judge for the entry (`handle-verification.md`).
   * A Check is wrong: start a fresh Verification Handler (`cross-verification-chef`) with the user's answer, the Check named in the verdict and the plan paths. It changes only that Check. Have its change reviewed by a fresh `cross-judge-chef` before the judge runs, as `./playbooks/handle-verification.md` step 5 says (`principle-maker-never-has-the-last-word`). Then start a fresh judge for the entry.
   * An answer to an `overtaken Checks` record: for each Check, start a fresh Verification Handler (`cross-verification-chef`) with the record, the answer, the Check, the plan and the commit. The record stands in for a What Changes From Before line (`../cross-verification/SKILL.md` step 5.6, `../cross-verification/playbooks/one-set.md` rule 3). It deletes the Check on `remove`, changes it to demand today's approved state on `re-anchor`, and only records the answer on `keep red`, each with a Coverage Map history row that reads `by answer <record>`, with `<record>` as `plan <id> Q<k>`. A re-anchored Check then goes to a fresh `cross-judge-chef` for a Check Review that names the record as the answer (`AGENT.md`, "Reviewing a changed Check", step 6): undo it with a fresh Handler if it is rejected. (`principle-maker-never-has-the-last-word`) Never carry out an answer the record does not hold.
   * An old bug's fix PR closed without merging, or a fix the user said no to: its record is the `your choice` question of `./playbooks/old-problems.md`, "Old bug, needed". Act on the answer as "Guidance for the work" says.
   * A PR closed without merging: its record asks the question of `playbooks/pr-events.md`, "A PR Closed Without Merging". "Drop it" is "Drop the entry" below, "build it differently" is "Guidance for the work" on a new branch `cross/plan-<id>-task-<n>-v<m>`, and "drop the plan" is "Drop the plan" below, with plan 31's questions from `../cross-plan/plans-that-wait.md`.
   * Drop the entry: mark it `skipped`, and every entry that waits for it, directly or through others, `skipped` as well.
   * Stop the run: start nothing new, let running entries finish, mark everything still `pending` as `skipped`, set the plan to `paused`, and go on to step 4.
   * Drop the plan: do as for stopping the run, but set the plan to `discarded`. The main agent then asks the questions of "A needed plan was dropped" in `../cross-plan/plans-that-wait.md` about every unfinished plan that lists it.
5. **Handle a problem.** A problem is a verdict failure marked `problem`, or a report that says the work cannot go on.
   * A problem never adds a Queue Entry. The entry that met it stays `running` while it is fixed, always with the same steps (`playbooks/bug-fix.md`).
   * Inside a `task` or `plan` entry, the Execution Sub-agent handles it itself (see `handle-task.md`) and only reports the outcome.
   * Whoever fixes it, read each failed verdict for a Judge Miss first (`playbooks/handle-verification.md`, "A Judge Miss"), before the next judge starts.
   * In a `verification` entry run by `judge`, follow the fix loop in `handle-verification.md`.
   * When a builder reports a Dead End or proof that it cannot be done, or a verdict says a Check contradicts the plan, the entry becomes `needs-human` (step 4).
   * An agent that cannot run at all (it crashes, or its branch cannot be created) is retried once with a fresh agent. If that fails too, the entry is `failed`, and every entry that waits for it is `skipped`.
6. **Repeat** steps 1 to 5 until no entry is `pending` or `running`, then go on to step 4.

**A mistake made twice.** Each report line under `Mistakes fixed` is added to `plan/plan-<id>/mistakes.md` as `- <date> · <entry id> · <kind of mistake> · <file:line> · <fix commit>[ · guard: E<n>]`, only ever added to. When it is the same kind of mistake as an earlier line, in this file or in any other `plan/plan-*/mistakes.md`, add one unlabeled guard entry `E<n>` that waits for nothing, and write `guard: E<n>` at the end of both lines. "The same kind" is your judgment: the two lines describe the same wrong step, so that one automatic check could catch both; two failures with different wrong steps in the same file are not the same kind. There is at most one guard entry per kind of mistake per plan: a third time adds no entry, and the new line gets the first one's `guard: E<n>`. When you start a guard entry, write an empty file list for `cross-plan-<id>-guard-<n>` and run it as "Handle An Unlabeled Entry" says. Its builder asks for files with `needs-files`. Its PR goes into the branch the run started from and is never merged by the run, in either Mode. The final verification does not wait for a guard entry; wrap-up waits for it, so the report and the Plan PR can name its PR. (`principle-encode-lessons-in-structure`)

**Handle `needs-files`.** When a report is `needs-files`, answer it in this order. (`principle-shaping-or-settled-work`)
1. A plan file, or a path of the Verification Layer: refuse it. A change to the layer goes through a Verification Handler, as today.
2. A file that the plan's `Out of scope` or `Permissions` forbid: refuse it, because it is fixed. The builder looks for another way.
3. A file on the file scope of another plan being built: plan 31's rule. Write a `needs-human` record that says so; the entry goes on only once that plan is done.
4. A file on the file list of another entry of this plan that is `running`: this entry waits until that entry is `done` or `in review`. Then add the file, and the builder takes in the Plan Branch, or that Task's branch when it is `in review`, before it goes on.
5. A file on the file list of an entry of this plan that is `pending`: add the file now, and put this entry in that entry's `waits-for`.
6. Two `running` entries that each wait for a file of the other: a `needs-human` record of kind `your choice`, with your recommendation of which goes first.
7. Anything else: add it now.

To add a file, write it to `plan/plan-<id>/file-scopes/<worktree folder>.txt` under a line `# added for a repair: <why>`, add a dated line to `road map evolution` naming the entry, the file and why, and resume the same builder with SendMessage. A helper worktree (`handle-task.md` step 3.4) uses the same list. The Road Map does not change, and an entry that waits keeps the status `running`. Every added file appears in the Task PR's `## Choices made for you` as `Also changed <file>, which the plan didn't list, because <why>`.
When a builder repairs a design, add one line about the repair to the brief of every later Task that depends on it, and a dated line to `road map evolution`.
When a clash with older behavior has no way to keep both (`older behavior`), the plan is not finished until the user answers: the ship entry waits for that answer, and so does the final verification, as the next rule says.
**The final verification waits for the PR's questions.** Whenever a `needs-human` record goes into the ship entry's `waits-for`, put its `Q<k>` in the final verification's `waits-for` too, unless the final verification is already `running` or `done`. A `news` record goes into no `waits-for`.

**Overtaken Checks.** When a verdict names an `overtaken Check` (`./playbooks/old-problems.md`, "An overtaken Check"), write one non-blocking `needs-human` record of kind `overtaken Checks` for the whole run, the first time a verdict names one. It lists every Overtaken Check the run found, each with its plan, its commit and three answers: re-anchor, remove, keep red. A Check a later verdict finds is added to it. Never make one record per Check. The record goes into no `waits-for` and marks no entry `needs-human`, so the plan does not wait. Each Check stays Not checked until answered, and with no answer nothing is re-anchored or removed. It has this form, and its `Answer` line holds one answer for each Check:

```md
### Q<k> · overtaken Checks
- **The Checks:** <one line each: the Check · plan <id> · commit <short id> · what it demanded and what the commit made true instead>
- **Your answer for each:** re-anchor it to today's approved state · remove it · keep it red
- **What it needs from the user:** one answer for each Check. Nothing waits for it.
- **Recommendation:** <for each Check, the pick a top professional would make, and why>
- **Answer:** <added once the user answers: their answer for each Check, word for word>
```

A `## Needs human` record has this form:

```md
### Q<k> · T2 · Task 7.2 · <dead end | can't be done | major change | can't be undone | older behavior | your choice | only you>
- **Actionable Item:** <the item that is stuck, or "none" for a verification entry>
- **Failed requirement:** <the `final verification` item, or "none">
- **What the judge observed:** <from the last verdict, or "none">
- **What was tried:** <the Tried List, every line>
- **Why it is stuck:** <the other way it was planned and why that failed too; the proof that it cannot be done; what is fixed and in the way; or why the choice is yours>
- **What the sub-agent thinks is wrong:** <its diagnosis>
- **What it needs from the user:** <the decision or information>
- **Recommendation:** <the pick a top professional would make, and why, or "none">
- **Picture:** <a small diagram of where it is stuck: the part, what was expected, what happens>
- **Answer:** <added once the user answers: their answer, word for word>
```

A `news` record, which tells the user something and needs no answer, shares the `Q<k>` numbering and has the form of `./playbooks/old-problems.md`, "Telling The User". It never gets an `Answer` line, and nothing waits for it.

`k` counts from 1 in the order written. A record is never removed, and a record already shown is never shown again, even after a fresh Execution Agent takes over: the main agent keeps the highest `Q` number shown.

When a record is about a file outside the entry's file scope, look for that file in the Road Map file scopes and `file-scopes/` of every other plan being built, as `../cross-plan/plans-that-wait.md` defines it. If one holds the file, **What it needs from the user** names that plan and says the entry can go on only once that plan is done. Every entry that does not wait for it keeps building.

For the main agent, while the run has a PR that is open or waits for the user:
* **The PR Watcher.** From the project root, run `python3 <skill-dir>/../../tools/pr-watch wait <id>` with `run_in_background`. When it ends with events, pass them to the Execution Agent by the 55-minute rule of step 1.4, or, in a new chat, write this chat down (step 1.3) and start a `cross-execute-chef` with `continue` in its brief, which continues the run. Then start the watcher again, unless it exited 3. The details, and what to say when it cannot read GitHub, are in `playbooks/pr-events.md`, "Noticing".

## 4. Wrap Up

GOALS:
* The user knows exactly what the run did and did not do, and that merging the Plan PR is their yes.
* The status of the plan and every Task in the run is true.

STEPS, for the Execution Agent:
1. **Check the queue.** No entry is `pending` or `running`, guard entries included. Every entry that is not `done` has a reason in the queue file: a `needs-human` record, or a note in `road map evolution`.
2. **Check that the run shipped.** If the ship entry is not `done`, nothing was shipped. Do not ship from here. Say so in the report, and leave the worktrees under `.cross-worktrees/` in place so the user can inspect them.
3. **Write the closing line** in `road map evolution`: the date, the entries done, and the entries not done with their reason.
   If you already wrote it before the ship entry, do not write it again.
4. **Report to the main agent** and end. In `Hands-off`, first start a fresh agent on a different model family from yours to review `decisions.tsv` and the run's transcripts, as `show-me-your-work`'s "Cross-model review of the trail" says, and keep its flags (`principle-maker-never-has-the-last-word`). The report opens with the goal, then lists:
   * first, the `Not checked:` lines and every line of `old-problems.md` (`./playbooks/old-problems.md`, "Finishing");
   * in `Hands-off`, under "Worth your eye", every flag of that review;
   * the Tasks completed, and the Tasks added to the run because others depended on them;
   * every entry not `done`, with its reason, and every open `needs-human` record;
   * the choices made, and every Major Change made without the user (Hands-off), first;
   * the last verdict of the final verification, and the path to its Evidence;
   * every skill under `Needs your eye` in that verdict, with the path of its Results Page, made fresh with `../cross-verification/tools/skill-runs page <skill folder> --yes plan/plan-<id>/verdicts/needs-human.md`;
   * the demos to compare the result against;
   * the PR link, and the link of every Task's PR, or "ready locally" for each when no PR could be opened.
   * the number of suspicions the run left, and that they are in the PRs' `## Bad news`;
   * each guard PR, as `Guard for <kind of mistake>: <PR link>, yours to merge or close`;
   * the picture of all the tests, as its last line. Before the Plan Branch's worktree is removed, run `../cross-verification/tools/show-layer --no-open --record <the final verification's Run Record> --out <evidence folder of the project root>/layer-view/plan-<id>.html` in that worktree. The line before the link gives its headline counts and says whether every problem was there before the plan, and asks the user to open the page and say yes, or what to change, for each `needs-human` item. The report's last line is `See all your tests: <that path>`. When the layer has no runner, there is no link, and one line says the picture will be there after the next `/cross-verification` run.

   It asks no approval question, and ends with: "Merge the Plan PR when you are happy with it. Merging it is your yes, and marks plan `<id>` done." Without a remote, it ends instead with: "The Plan Branch `cross/plan-<id>` is ready locally. Merge it yourself when you are happy with it; merging it is your yes, and marks plan `<id>` done."

   **Last, the cost of the run.** Once the report above is written, and after the Plan PR's review, measure the run. The numbers come only from the meter, never from an agent:
   1. In the Plan Branch's worktree, add to `plan/plan-<id>/sessions.txt` every line of the project root's copy that it lacks, if there is a copy. Run `python3 <skill-dir>/../../tools/meter measure <id>` there, with a 60-second limit (the Bash tool's `timeout`). It writes `plan/plan-<id>/cost.md` and prints the `## Cost of this run` section, whose last line is `Full table: <path>`. If it fails, runs over 60 seconds or prints nothing, the section is `## Cost of this run` with the one line `Cost: not measured, because <reason>.`, and the run ends exactly as it would without it.
   2. Commit `cost.md` and `sessions.txt` on the Plan Branch as `chore(<plan id>): record what the run cost`, and push it when the project has a remote, logging the push as step 3.2 says. Then delete the project root's `sessions.txt`, so the user can pull the merged PR.
   3. With a Plan PR, read its description (`gh pr view <n> --json body`), replace its `## Cost of this run` section if it has one, or else add the section at its end, and save it with `gh pr edit <n> --body-file <file>`. This starts no new PR review.
   4. Add the section at the very end of the report, after its closing sentence.

STEPS, for the main agent:

5. **Show the report.** Show the user the report, and point them to the demos and the PR. Ask no approval question: merging the Plan PR is their yes.
   With Results Pages in the report, show the user every path, and ask them to read all 3 results of each skill beside the judges' answers (`principle-maker-never-has-the-last-word`). They answer `agree`, or the request and line they disagree with, and `pass` or `fail` for each `needs your eye` line. `agree` settles the lines the judges settled, but not a `needs your eye` line: ask once more for that line only. Pass the answers to the Execution Agent by the 55-minute rule of step 1.4, and go on to step 6 once it reports.
   **"merge it" for the Plan PR.** Only you merge a Plan PR, and only when the user says "merge it", or the same in other words, about it while it is open. Record its last commit at that moment (`gh pr view <n> --json state,headRefOid`). Just before merging, read both again. If the PR is still open and its `headRefOid` is the one you recorded, merge it with a merge commit: `gh pr merge <n> --merge`. Otherwise merge nothing, say what changed since, such as "#44 changed after you said merge it: it took in 2 new commits from main, and every Check passed again. Merge it now?", and ask again. A yes given before the Plan PR was open never counts, such as "merge it when it's ready" said while Tasks are still building. When the Plan PR opens, say "The Plan PR is open: #<n>. Merge it when you are happy with it." A "merge it" about a Task PR is passed to the Execution Agent (step 3.2.4).
6. **After the merge.** The plan's status is already in the Plan PR; after the merge, see `playbooks/pr-events.md`, "The Plan PR Is Merged".
   With new skill results, the Plan PR's last commit sets `done` only once the user's yes for every new result is recorded in `plan/plan-<id>/verdicts/needs-human.md`.
   * Discarded, in a one-set project, with Tasks of the plan in main: read `/cross-verification`'s `playbooks/one-set.md`, **When A Plan Is Dropped**, ask the user whether to keep the plan's work in main or take it out, recommending keep unless they said the work is unwanted, and pass the answer, the plan paths and the folder to work in to a fresh Verification Handler (`cross-verification-chef`). A paused plan changes nothing and asks nothing.

STEPS, for the Execution Agent, resumed with the user's answers about Results Pages:

7. **Record each answer** in `plan/plan-<id>/verdicts/needs-human.md`, with the commit and the 3 fingerprints of the skill's Saved Results (each in its `run.json`). A result already said yes to needs no new yes. A result whose fingerprint changed after a yes needs a new one.
8. **When the user disagrees with a line**, start a fresh Verification Handler (`cross-verification-chef`) with the user's words, the skill's Quality List and the plan paths. It corrects only that Quality List line. Have its change reviewed as `./playbooks/handle-verification.md` step 5 says (`principle-maker-never-has-the-last-word`), then start a fresh judge for the final verification, so the same Saved Results are judged again with no new run. Only a request that now fails goes back to the builder as a `problem`, through the fix loop. Then report again, from step 4.


## Handle An Unlabeled Entry

Every unlabeled entry is carried out by a fresh Execution Sub-agent (`cross-execute-sub-chef`), on the model in the Run Settings. The git-only entries (creating the plan branch and any other git action) run on the `Model: scripted jobs` row instead, passed as the spawn's `model` and effort. Its brief opens with the goal, then holds the absolute path to the playbook it must follow, the project root, the paths to the plan, the entry's id and `covers` text, and the facts that playbook asks for. An entry that edits no code gets no branch, no worktree and no verification.

* **Creating the plan branch** (step 2, before the queue exists): the sub-agent runs `./playbooks/new-branch.md` for the plan branch.
* **Shipping the run:** the sub-agent runs `./playbooks/shipping.md`. The brief also holds the plan branch, the branch it started from, the `Mode` from the Run Settings, and the path to the last verdict of the final verification.
  Before you start it, set the plan and every Task of the run whose entry is `done` to `done` in the plan and Sub-plan files, and write the closing line of step 4.3: the sub-agent puts them in the Plan PR's last commit (`./playbooks/shipping.md` step 1.0).
  It also holds the path to `plan/plan-<id>/prs/`, where every Task's description is saved, so it can write the tour. Save the Plan PR's description it reports as `plan/plan-<id>/prs/<plan id>.md`, and its `pr-review.md` as `plan/plan-<id>/verdicts/pr-<plan id>.md`, copied with `cp -p`.
* **A guard:** the sub-agent runs `./playbooks/guard.md`, on a branch `cross/plan-<id>-guard-<n>`. Its brief also holds the two mistake lines, their fix commits and the branch the run started from.
* **Any other git action:** the sub-agent runs the git playbook that fits it.
* **A Check repair:** run `./playbooks/handle-task.md` exactly as for a `task` entry, with one Actionable Item that changes the Verification Layer: the verdict's old-problem block. Its builder never sees the Check. What happens after is in `./playbooks/old-problems.md`, "Bad Check, needed" and "Bad Check, not needed".
* **An old bug:** run `./playbooks/handle-task.md` exactly as for a `task` entry, with the verdict's old-problem block as the sub-agent's instructions and `./playbooks/bug-fix.md` as its playbook. It opens its own PR as `./playbooks/old-problems.md` says.
* **Anything else**, such as a code change that belongs to no Task: run `./playbooks/handle-task.md` exactly as for a `task` entry, with the entry's `covers` text as the sub-agent's instructions in place of a Sub-plan, and its branch named `cross/plan-<id>-e<n>`.

## Principles

Read the leaf skill in full whenever you apply one. Each entry says when it applies.

* **`principle-work-like-a-professional`**: every step, read once at the start. Keep asking what a top professional, doing this exact thing, would do and ask here.
* **`principle-decompose-tasks`**: step 3.1, to break the run into Queue Entries with their `waits-for`. Step 3.2, when an Execution Sub-agent breaks its entry into Actionable Items (`playbooks/task-decompose.md`).
* **`principle-incremental-verification`**: step 3.1, to place the `verification` entries. Step 3.2, at every verification point: Baseline, Target Checks, run, compare.
* **`principle-sequence-verifiable-units`**: steps 3.1 and 3.2. Each entry of work ends in a state its verification can check before anything that waits for it starts.
* **`principle-guard-the-context-window`**: step 3.2. The Execution Agent hands every long piece of work to a fresh agent and keeps only its report.
* **`principle-separate-before-serializing-shared-state`**: step 3.2. One branch and one worktree per entry of work, and one writer for the shared files.
* **`principle-never-weaken-a-check`**: steps 2 and 3.2. A failing Check is fixed in the code, never in the Check. Only a Verification Handler changes a Check: when the user decided it is wrong, or, without asking, to point it at code that moved (`moved code` in a verdict) or to make an unreliable Check reliable (`flaky Check`), changing nothing it asserts. A bad Check that is an old problem is repaired the same way, in its own entry, and never switched off (`./playbooks/old-problems.md`).
* **`principle-never-block-on-the-human`**: step 3.2. An entry that needs the user never stops the entries that do not depend on it.
