# Handle Task

## When To Use
This Handler Playbook is run every time a `task` entry is started from the Execution Queue. It is also run for every `plan` entry (`./handle-plan.md`) and every unlabeled entry that edits code (`SKILL.md`, "Handle An Unlabeled Entry"), with the plan's item or the entry's `covers` text in place of the Sub-plan.

## Description
This playbook contains the universal steps that are always run for every Task that is executed. Step 1 is run by the Execution Agent. Every other step is run by the Execution Sub-agent it spawns.

## Rules For The Execution Sub-agent

* **Never open the Verification Layer**, the Coverage Map (in a one-set project, `coverage/` and every Area folder) or the Evidence, and never run Checks (ADR 0003, ADR 0005). A hook refuses these calls. If one is refused, do not look for another way in. You learn whether your work is correct only from a judge's verdict.
  This is enforced by the hook in `cross-execute-sub-chef`, which refuses your reads, searches and edits of the layer and every command listed as running Checks. Shell commands are checked on a best-effort basis only, and the hook works only in Claude Code with a trusted project folder.
* **Write Builder Tests, never Checks.** Write them as `tdd` does (`../../tdd/SKILL.md`, ADR 0036): one small test, see it fail, then the code. Do this for every Actionable Item that adds or changes behavior a small fast test can reach. Changes only to wording get none. A test that is meant to pass from the start is a guard: its name contains `guard`. Keep them in the Builder Tests place from your brief, and run them with its command. Never write, open or run a Check. You may also run the app and write throwaway scripts to see what your code does. Keep them in `<project root>/.cross-worktrees/scratch-<your branch with every "/" replaced by "-">/`, never commit them, and delete them before step 5.
* **Stay inside your worktree and your Task.** Never edit files outside the Task's file scope (in the plan's Road Map), `out of scope` or `Permissions`. Never write the plan, Sub-plan or queue files: put what they need in your report.
  The hook enforces part of this: you may edit files only under `.cross-worktrees/`, only on your entry's file list, and never the plan files. Writes made through shell commands are not enforced.
  When a repair needs a file outside your file list, stop that item and report `needs-files` (step 5.4) with each file and one line why; you are resumed once the Execution Agent answers. Never edit around the hook. Work that would break a line of `Permissions` or `out of scope` is never done: find another way, and report `needs-human` only at a Dead End. (`principle-shaping-or-settled-work`)
* **The agents you start.** Every agent you start is one of three (`principle-use-helpers-on-purpose`). (1) One judge (`cross-judge-chef`), one reviewer of a changed Check (also `cross-judge-chef`) or one Verification Handler (`cross-verification-chef`) at a time, and you wait for it. (2) Helpers and lookups as `cross-runner-chef`, as step 3 says, side by side with each other and with that one judge, each in its own worktree, except a lookup helper, which works read-only in yours. 3 to 5 at once is advice, not a limit. When Claude Code refuses to start one, do that part yourself. A check is never skipped for lack of a place: it waits. (3) The agents of `arena` or `interrogate` as `cross-runner-chef`, one skill at a time: those of one `arena` or `interrogate` at a time, or of one other skill a step names, when an Execution Playbook calls for one, each started in place of the agent type the skill names, and never while a judge or Verification Handler of yours is running.
  This keeps two judges from running Checks over each other in the same worktree. The agents you start do not count toward `Parallel entries`.
* **Repairs.** When the design as written does not work, repair it and keep everything fixed: what the plan specifies, and what works today that the plan does not say to change. Look for another way that keeps it, and ask only at a Dead End, naming what is fixed; treat a change that would give the user something different from what they approved, including a `/cross-design` answer flagged "different from what you approved", the same way. Files outside your list go through `needs-files`: see `SKILL.md` step 3.2, "Handle `needs-files`". (`principle-shaping-or-settled-work`)
* **Indicate when a user is needed.** When you need the user, stop and report `needs-human`.
* **Choices** the plan leaves open, and anything the work needs that `Permissions` do not mention, such as adding a library, deleting a file your own work created or a design choice, are yours to decide as a top professional would, as long as it fits the plan (`principle-work-like-a-professional`). List each under "Choices made" with one line why. Ask first, by reporting `needs-human`, only for: a `Major Change` when `Mode` is `Hands-on`; anything that cannot be undone, in either Mode; and anything that would change what the user approved and has no other way. In `Hands-off` a `Major Change` is made, and listed under "Major changes made". A design choice other parts depend on goes to `/cross-design` first.

## Steps

### 1. Create An Execution Sub-agent

For the Execution Agent. Spawn one fresh Execution Sub-agent (`cross-execute-sub-chef`), on the model in the Run Settings. Its brief opens with the goal of the plan and the Task, then holds:
* the absolute path to this file;
* the project root, and the paths to the plan and the Sub-plan;
* the entry id, and the id of its `with` verification entry, if there is one;
* the plan branch, and the name of its own branch: `cross/plan-<id>-task-<n>`;
* the Builder Tests place and its command, from the `**Builder tests:**` and `**Run builder tests:**` lines of the Layer File or the plan's Coverage Map;
* one line `Known mistake, guard pending: <kind of mistake>` for each open guard PR of the run;
* the Run Settings it needs: `Model: judges` (per Judge Job unless the user changed it), judge requirements, `Mode`, `fix attempts`, and the model for Verification Handlers.

Before you spawn it, write its file list (`SKILL.md` step 3.2, "File lists").

Keep the sub-agent's id. An answer to a `needs-human` report goes to a fresh sub-agent, never to this one (step 6).

### 2. Set Up

1. Read the Sub-plan and its parent plan in full: `Goal`, `Why`, `Out of scope`, `Permissions`, `Final Verification`, `Current Delta`, `How` and `Other Specs`. Open the demos they list. Never open the Verification Layer.
2. Run `./new-branch.md` to create your branch from the tip of the plan branch, in its own worktree, only when your branch does not exist yet. When it exists, the Task's `checks` entry made it, with the Task's Checks as its first commit: work in its worktree and make no new branch. Do all of your work in that worktree.

### 3. Create Actionable Items

1. Run the steps in `./task-decompose.md`. It returns an ordered list of Actionable Items with their verification points.
2. Add each Actionable Item to the to-do list tool, with its verification point if it has one. Complete them in order.
3. When the work shows the list is wrong, update it as `./task-decompose.md`, "Changing The List" says.
4. **Hand out parts.** Once `task-decompose` has returned the Actionable Items, you may hand parts of the Task to helpers (`principle-use-helpers-on-purpose`): only parts that share no files, only once every choice the parts share is made and committed on the Task Branch, and only for 3 or more parts of real work or 2 big ones. Otherwise, start no helper: do the work yourself, and your report says `Helpers: none`.
   1. **Make each helper's place.** For helper `<k>`, counting from 1 within the Task, make its worktree and branch from your latest commit: `git worktree add -b <task branch>-h<k> <project root>/.cross-worktrees/<task worktree>-h<k> HEAD`. The hook holds it to your Task's file list.
   2. **Start it** as `cross-runner-chef`, with a Brief of five parts: the goal of the Task and of its part, and why; the files it may change; the rules (the Sub-plan's `Out of scope` and `Permissions`, "never open the Verification Layer", "commit only on your branch", "start no agents"); what has been tried; and what to send back. Its Return says what is done, what is not, any surprises, its commits, and each Builder Test it added or changed. It writes its part's Builder Tests in the Builder Tests place and may run the `builder-tests:` command, because the hook treats `cross-runner-chef` as a builder. When Claude Code refuses to start a helper, do not retry it: do that part yourself, and say so in your report's `Helpers` line.
   3. **Look at the real result.** For each helper, once it returns, read its diff against the commit it started from (`git diff <start>..<task branch>-h<k>`), merge it into the Task Branch with `git merge --no-ff <task branch>-h<k>`, then remove its worktree and branch with `git worktree remove <project root>/.cross-worktrees/<task worktree>-h<k>` and `git branch -d <task branch>-h<k>`. A merge that conflicts means two parts shared a file: follow `./merge.md`, and note it under `Notes for road map evolution`. A helper that returns with its part undone, or says its part is too big, leaves its branch unmerged: take what you can use from it, remove its worktree and delete its branch (`git branch -D`), and split it again or do it yourself, or hand it to a fresh helper. Your `Helpers` line says what was left.
   4. **One Task, one check, one PR.** Reach a verification point only once every helper whose part it covers is merged. You still run one judge or Verification Handler at a time. The Task still ends with one Task's own verification of the whole Task and one Task PR.
   5. **Running side by side.** Your helpers may run side by side with each other and with your one judge or Verification Handler, each in its own worktree. They do not count toward `Parallel entries`. 3 to 5 at once is advice, not a limit. When Claude Code refuses to start one, do that part yourself. A check is never skipped for lack of a place: it waits.
5. **A big search**: a quick lookup you do yourself. A big search may go to one lookup helper (`principle-use-helpers-on-purpose`), started as `cross-runner-chef`, working read-only in your worktree, whose Return gives you what it found.

### 4. Execute Each Actionable Item

For each Actionable Item in the to-do list, from the first to the last, run the following steps:

1. **An item that changes the Verification Layer.** If `task-decompose` marked the item as changing the Verification Layer, do not do it yourself. Spawn a fresh Verification Handler (`cross-verification-chef`). Its brief holds the goal, the paths to the plan and the Sub-plan, the item, the worktree path, and that it was started inside a Task. Wait for its reply. It commits its own change and replies with only its commit and one of `done`, `done, wording only`, `already covered` or `stopped`. On `stopped`, stop and report `needs-human`. On `done`, run "Review a changed Check" below, then go to step 4.5. Otherwise go to step 4.5. For a Check repair of a part the plan doesn't need, start at most one redo after a rejected Check Review; if that is rejected too, undo both and report `done` with `repair not approved`. (`principle-never-weaken-a-check`)
2. **Read** the `When To Use` section of each Execution Playbook in this folder: `./feature.md`, `./bug-fix.md`, `./refactoring.md` and `./prototype.md`.
3. **Match the item with a playbook.**
   * If exactly one fits, run its steps for this item.
   * If several fit, pick the most specific: `bug-fix`, then `refactoring`, then `feature`. Use `prototype` only when the item is a decision, not a change.
   * If none fits, carry out the item directly, following the Sub-plan.
4. **Commit** the item as small, ordered commits in your worktree. You may commit freely while building and tidy the commits afterwards, but never rewrite a commit a judge has verified. Each is `<type>(<task id>): <what it did>`, with `type` one of `feat`, `fix`, `refactor` or `chore`. Never commit scratch files.
5. **At a verification point.** If `task-decompose` gave this item a verification point, run a verification (`./handle-verification.md`, "Run A Verification") on your branch's current commit, then act on the verdict. Its verdict name is the one your brief names, or else the id of your `with` verification entry, or else your entry's id; the judge saves the verdict under it (`./handle-verification.md`, "Verdict Files"). It is a check-in, and so is each round after a fix: brief the judge as "Run A Verification" says for one. Ask for no verification where none was planned, except the one that follows a fix and the ones `./refactoring.md` asks for.
   * **Pass**, **pass with expected failures**, or **pass with old problems**: go on to the next item. With old problems, copy each from the verdict's `Old problems` line to your report's `Old problems` (step 5.4). (`principle-never-block-on-the-human`)
     * **Running out of room.** If Claude Code has compacted your conversation, or you can no longer hold the Task in mind, and every helper is merged or stopped, stop here and report `handover` (step 5.4). Never do this inside the fix loop. (`principle-use-helpers-on-purpose`)
   * **Only `needs-human` Checks are open:** this is a pass. Copy their lines to `Needs your eye` in your report, and go on.
   * **A Check cannot find code that moved** (it points at a file your work moved or renamed): spawn a fresh Verification Handler to update only that Check's path to the code, run "Review a changed Check" below, then run a new verification. Add a line to the Tried List. When the verdict says `old: yes`, follow the `old problem` case instead.
   * **A Check is flaky** (it failed one time and passed the other, and the verdict says the Check itself is unreliable): spawn a fresh Verification Handler to make only that Check reliable, run "Review a changed Check" below, then run a new verification. Add a line to the Tried List. When the verdict says `old: yes`, follow the `old problem` case instead.
   * **A Check is fooled** (`fooled Check`: it still passed when the judge broke a Non-negotiable): act as for a flaky Check, but the Verification Handler makes only that Check stricter.
   * **A Check contradicts the plan:** if the verdict says it is an `existing` or `guard` Check, treat it as a problem and look for a way that keeps both, as a Tried line; report `needs-human` of kind `older behavior` only with proof there is none. Otherwise stop and report `needs-human`. (`principle-shaping-or-settled-work`)
   * **An old problem the plan needs** (`old: yes · needed: yes` in the verdict), whether an `old bug`, a `bad Check` or a Check that `can't run`: never fix or repair it here. Stop this item, report `old problem` with the verdict's block, and wait. You are resumed once it is dealt with; take in the Plan Branch (step 5.1) and run a new verification of the item. (`principle-maker-never-has-the-last-word`)
   * **Problem:** run the fix loop below.

   **The fix loop.** It has no count: a verification point is fixed until it passes or reaches a Dead End, whatever problems its verdicts report.
   1. **Prove the cause, then fix** with `./bug-fix.md`, working only from the verdict. Commit the fix. (`principle-fix-root-causes`)
   2. **Run a new verification** and compare its verdict with the one before it.
      * Pass: go on to the next item.
      * Fewer failures, or a different problem: the fix helped. Keep it, end its Tried line with `kept`, and go on fixing.
      * The same failures: the fix did not help. Undo it with `git revert`, end its Tried line with `undone`, and report `handover` (step 5.4) with reason `failed fix`. A fresh builder makes the next fix. This is the only handover inside the fix loop. (`principle-maker-never-has-the-last-word`)
   3. **The Tried List.** One line per fix, test of an assumption, or replanning: `<n>. <what changed> · cause: <the cause it addressed> · assumption: <what it takes for granted> · judge saw: <what the next verdict showed> · kept | undone`. Every new fix must differ from every line in the cause it addresses or in its approach.
   4. **Test a shared assumption.** When two lines marked `undone` rest on the same assumption, test that assumption with runtime evidence before any third fix, and add the result as a line: `assumption tested: <assumption> · <held or wrong> · <evidence>`. (`principle-attack-the-premise`)
   5. **Help only when the fix needs it:** `/cross-design` for a design choice other parts depend on, `arena` for more than one good way, `interrogate` for a fix hard to change later. (`principle-use-helpers-on-purpose`)
   6. **Replan before giving up.** When nothing new is left, plan the failing part a different way that keeps everything fixed, add `replanned: <the new way>`, and build it (`./task-decompose.md`, "Changing The List").
   7. **Dead End.** When the replanned way also fails and nothing new is left, report `needs-human` of kind `dead end`, with the whole Tried List as "What was tried". With proof that it cannot be done, report kind `can't be done` at once, with the command and its output. Start no later item that needs this one. Never change the plan, a Sub-plan or a Check, and never call the work finished.
      Your report also gives a `**Picture:**`: a small diagram of where it is stuck, with the part, what was expected and what happens. (`principle-never-block-on-the-human`)

   **Review a changed Check** (`principle-maker-never-has-the-last-word`). Nothing relies on a Verification Handler's commit until a fresh reviewer approves it. A reply of `done, wording only` or `already covered` starts no reviewer.
   1. Start a fresh `cross-judge-chef` with the commit, your worktree, the paths to the plan and the Sub-plan, and "review a changed Check", on the model and effort `python3 <skill-dir>/../../tools/judge-model check-review` prints (a `Model: judges` the user changed wins), described `judge · check-review: <commit>`. Wait for its reply. Never open the reasons.
   2. **`approved`:** go on.
   3. **`rejected`:** undo the commit with `git revert`. A reviewer that replies with anything other than `approved` or `rejected` counts as `rejected`. Start a fresh Verification Handler with the same brief plus the path to the reasons, `check-reviews/<commit>.md` in the Evidence folder, and review its change the same way. Each rejected redo adds a line to the Tried List of the verification point it belongs to.
   4. **A reviewer that cannot run** is started again once, fresh. If it still cannot run, stop and report `needs-human`. The change is never relied on unreviewed.

### 5. Wrap Up

0. **Before the Task's own verification.** (`principle-use-helpers-on-purpose`, `principle-maker-never-has-the-last-word`)
   * **Attackers** (`interrogate`) are good when there were serious alternatives and the choice is hard to change later. The Sub-plan's `Worth attacking` line is a hint. Start its agents as `cross-runner-chef`. Fix what it proves, as any other item.
   * **`blast-radius`** is good when the Task changes something other parts already use. Fix what it proves breaks; keep what it found for the PR's `## Risk`, in plain words.
   Judge each yourself, and say in your report whether you used it and why.
1. **Take in the Plan Branch.** Merge the latest Plan Branch into your branch, in your worktree (`git merge <plan branch>`). No Task running beside yours edits your files, so this should go through cleanly. If git reports a conflict, follow `./merge.md`.
2. **Run the Task's own verification**, its `with` verification entry. It is a verification point like the others, but on the whole layer: it covers every `final verification` item of the Sub-plan, every Actionable Item is executed, and nothing is excused except old problems the plan doesn't need, which the verdict lists, so every other failure is a `problem`. A verdict whose only open Checks are `needs-human` is still a pass. Its judge gets the whole brief of "Run A Verification", in every round. Act on the verdict as in step 4.5. After every fix, start again at step 5.1.
3. **Open the Task's PR, then merge or wait**, as `Mode` in your brief says. In both modes, a Task that works opens one Task PR into the Plan Branch first (`../templates/pr.md`, `## Task PR`). A stuck Task opens no PR. A `plan` entry and an unlabeled code entry open no PR either: they go straight to the merge below. An old bug's entry is the exception: it opens its own PR as `./old-problems.md`, "Old bug, needed", says, whatever the entry's label, and `Mode` decides who merges it, as for a Task PR. A fix branch of the final verification opens a fix PR (`## Fix PR`), titled with the plan id.
   1. **Write the description** from the template, in your scratch folder, as `pr.md`. It, `pr-review.md` and `broken-lines.md` below are the only scratch files kept after step 5: never commit them. Copy the `Tests in plain words` block of the last verdict into `## Tests` word for word, and each choice you made into `## Choices made for you`. When the last verdict was `pass with old problems`, `## Bad news` has one `Not checked:` line per old problem, as `./old-problems.md`, "Finishing", says. Take the before and after pictures the template asks for: with a screen, two screenshots of the same view from the running app; without one, two quoted blocks of a real run's output. Take the before on the Plan Branch tip in a detached throwaway worktree, and the after on your branch. Commit each screenshot or other image to `cross/plan-<id>-pictures`, a branch that holds nothing else and is never merged, and link it by its commit. The first time, create that branch in its own worktree with `git worktree add --orphan -b cross/plan-<id>-pictures <project root>/.cross-worktrees/cross-plan-<id>-pictures`.
   2. **Run the PR Review** (`./opening-a-pr.md`): a fresh `cross-judge-chef`, the one judge you run at that moment. Save each reply in your scratch folder as `pr-review.md`, replacing the one before: a first line `Reviewed: <UTC time> · <your commit>`, then the reply verbatim. On `send back`, add its `Broken:` lines to `broken-lines.md` beside it, delete each disputed line rather than rewording it, fix the rest it names and ask a fresh judge again, at most `fix attempts` more times before you report `needs-human` (`./opening-a-pr.md`). Each send-back adds a line to the Tried List of step 5.2's verification point. A fix to the code starts again at step 5.1; a fix to the description alone asks the review again.
   3. **Push your branch and open the PR** into the Plan Branch, only after `ok`, following `./opening-a-pr.md` with your branch in place of the Plan Branch. When you come back here after step 5.1 and the PR is already open, push your branch and update its description instead. Without a remote or a PR tool, open nothing: your report says the branch is ready locally, and the merge below goes on as before.
   * `Hands-off`: move the Plan Branch to your verified commit with `git -C <project root>/.cross-worktrees/cross-plan-<id> merge --ff-only <your branch>`, since the Plan Branch is checked out in its own worktree, then, with a remote, push the Plan Branch right after the merge (`git -C <project root>/.cross-worktrees/cross-plan-<id> push origin cross/plan-<id>`), so GitHub shows the Task's PR as merged. The merge only succeeds if the Plan Branch has not moved since step 5.1, so the Plan Branch then holds exactly the commit the judge passed, with every commit kept. If it fails because the Plan Branch moved, go back to step 5.1. If git is busy with another merge, wait a moment and try again. Once it is merged, remove your worktree and branch (`./merge.md`, "After A Merge").
   * `Hands-on`: the PR is open. Do not merge it. Report `in review`, with the link, not `needs-human`: Tasks that need this one may be built on top of it meanwhile (`./pr-events.md`, "Building On A Waiting PR"). The user merges it on GitHub with any button. They may also leave comments, or ask the run to merge it (step 7).

   **A split Task** (`./task-decompose.md`, "Changing The List"): run step 5 (the Wrap Up) for part `a`, then for part `b`. Part `a` runs steps 5.1 to 5.3 once its own items are executed. Its verification point treats the `final verification` items of part `b` as not yet done, so their Checks count as `expected: unfinished work`. Its PR is titled `<task id>a`, and its `## Not included` names part `b`. Then create part `b`'s branch `cross/plan-<id>-task-<n>b` from part `a`'s branch, in the same worktree (`git switch -c <part b branch>`), so your file list still holds, and keep that worktree after part `a`'s merge. Execute part `b`'s items, then run step 5 again: its verification is the Task's own verification, where nothing is excused but old problems the plan doesn't need, and its PR is titled `<task id>b`. With `Hands-on`, do not report after part `a`: go on to part `b`, and report once, with both PRs.
4. **Report** to the Execution Agent, then stop:

   ```md
   - **Goal:** <the goal of the Task>
   - **Entries:** T<n>: done | needs-human | needs-files | old problem | failed | handover. V<n>: done | needs-human | failed
   - **Branch:** <branch>, merged into <plan branch> at <commit>, or waiting in PR <link>, or not merged
   - **PR:** <link, or "ready locally", or "none" and why; one line per part of a split Task>
   - **PR description:** <path to `pr.md` in your scratch folder, and to `pr-review.md`, or "none">
   - **Files changed:** <list>
   - **Builder Tests:** <each file added or changed, with what it tests, or "none" and why>
   - **Actionable Items:** <one line each: done or needs-human, then every change made to the list and why>
   - **Helpers:** <one line each: part · worktree · merged at <commit> or what was left undone, or "none">
   - **Coverage:** <the table from `task-decompose.md` step 5>
   - **Last verdict:** <verbatim>
   - **Needs your eye:** <the `Needs your eye` lines of the last verdict, or "none">
   - **Choices made:** <each undecided choice you settled, and why, and each file added for a repair as `Also changed <file>, which the plan didn't list, because <why>`>
   - **Old problems:** <one line each from the verdict's Old problems line, or "none">
   - **Major changes made:** <each: what · why · how to undo it, or "none">
   - **Named steps:** <for each of `how`, `arena`, `interrogate` and `blast-radius` you met: whether you used it, and why or why not>
   - **Mistakes fixed:** <one line per proven cause: kind of mistake · file:line · fix commit, or "none">. The kind of mistake is a short plain sentence about what went wrong, not where, such as "a renamed function still had an old caller".
   - **Notes for road map evolution:** <what was done, what changed, what was left unfinished and why>
   - **Needs human:** <the record fields from SKILL.md step 3.2, or "none">
   - **Needs files:** <each file and why, only with needs-files>
   - **Old problem:** <the verdict's old-problem block, word for word, only with old problem>
   ```

   With `T<n>: handover`, and only then, the report also holds:

   ```md
   - **Handover:** after <item>, at <commit>, verdict <pass or pass with expected failures>
     - **Done:** <items>
     - **Left:** <items, in order>
     - **Tried:** <the Tried List so far, or "none">
     - **Choices made:** <each, and why, or "none">
     - **Builder Tests:** <each file added or changed, or "none">
     - **Worth knowing:** <what is not in a commit, or "nothing">
   ```

   After a failed fix, the block reads:

   ```md
   - **Handover:** after a failed fix, at <the revert commit>, verdict problem
     - **Last verdict:** <word for word>
     - **Done:** <items>
     - **Left:** <the item being fixed, then the rest, in order>
     - **Tried:** <the whole Tried List>
     - **Choices made:** <each, and why, or "none">
     - **Builder Tests:** <each file added or changed, or "none">
     - **Worth knowing:** <what is not in a commit, or "nothing">
   ```

### 6. When You Are Resumed

The Execution Agent may resume you after you report.
* **After an `old problem`**: once its entry is `done` or its record answered, take in the Plan Branch (step 5.1) and run a new verification of the item you stopped.
* **With the files you asked for** (`needs-files`): continue from where you stopped. When your entry waited for another, first take in the Plan Branch, or that Task's branch when it is `in review`.
* **With the user's answer** to a `needs-human` report: you are never resumed with it. The Execution Agent starts a fresh Execution Sub-agent with the brief of step 1, the record, the answer and the Tried List, which takes over as step 8 says. (`principle-maker-never-has-the-last-word`)

### 7. When You Are Started For A Task's PR

With `Mode` set to `Hands-on`, a fresh Execution Sub-agent continues the Task when the user left comments on its PR or asked the run to merge it. Its brief holds the PR link and the same facts as step 1.
A comment on a Task PR that is already merged (always so in `Hands-off`) is not handled here: it gets a fix PR (`./pr-events.md`, "A Change Is Asked For").

1. Read the Sub-plan and the plan as in step 2.1, and the PR's review and comments. Work in the Task's existing worktree and branch.
2. **Comments that ask for changes:** treat each as an Actionable Item and run steps 4.2 to 4.5 for it. Then run steps 5.1 and 5.2, update the description and run the PR Review again (steps 5.3.1 and 5.3.2), push your branch so the PR updates, update its description (`./opening-a-pr.md`), and report `in review` again, with the link.
   * **One fix round** for every comment of one submitted review, and for every comment your brief names.
   * **Drafts on top first.** Before you push, make every open PR that goes into your branch a draft (`gh pr ready <n> --undo`), with the first line `> **Waiting:** <task id> is being changed.` in its description (`../templates/pr.md`).
   * **A comment that is unclear,** or whose change would break something, changes nothing. Reply to it as `./pr-events.md`, "A Change Is Asked For", says, and leave it for the user's answer.
   * **Reply below each comment** you acted on, with before and after, ending with `<!-- cross-execute -->`, and post the comment `Updated: <one line per change>. <!-- cross-execute -->` after the push.
   * **Commits someone else pushed** to your branch are kept, never overwritten, verified with the rest and listed in the description.
   * Your report lists every commit you pushed as `pushed:<sha>`, and every reply you posted, for the log.
3. **The user asked the run to merge it:** if the Plan Branch moved since the last verification, run steps 5.1 and 5.2 first. The user is not asked again unless that verification fails and the code has to change. Then merge as in step 5.3 `Hands-off`, and push the Plan Branch, which marks the PR as merged.
4. Report as in step 5.4.

### 8. When You Take Over

A fresh Execution Sub-agent whose brief holds a Handover block takes over the Task from a builder that ran out of room or whose fix did not help (`principle-use-helpers-on-purpose`). One started with a `needs-human` record and the user's answer takes over the same way: the record's Tried List is its `Tried`, and it goes on at the stuck item with the answer.

1. Read the Sub-plan and the plan as in step 2.1. Work in the Task's existing worktree and branch.
2. Check that the branch tip is the Handover's commit (`git rev-parse HEAD`). If it is not, change nothing and report `needs-human` with both commits.
3. Rebuild your to-do list from `Left`, in order. Redo nothing under `Done`: it is committed. Keep the `Tried` lines as the Tried List, and the `Choices made` for your report.
4. Go on at step 4 with the first item left. After a failed fix, go on in step 4.5's fix loop at the same verification point, with the last verdict and the Tried List.
5. Report as in step 5.4. Your report covers the whole Task, with the Handover's items, Builder Tests and choices as well as yours.
