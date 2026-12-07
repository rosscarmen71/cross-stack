# Sub-plan: Sub-chefs split work

**plan-id:** 15  ·  **task-id:** 15.3  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.2

## Goal
An Execution Sub-agent gives the independent pieces of a big Task to Helpers, each with its own worktree, branch and file list. It merges their work back and deletes their worktrees before any Judge runs, and passes up whatever nobody did.

## Why
- **Why the user wants this:** Big jobs are done by one agent alone, so quality drops near the end, and agents that should delegate are blocked from doing so.
- **Why this result:** Splitting helps parallel independent work and hurts step-by-step work, so only independent pieces with separate files are handed out.
- **Why this approach:** The guard hook finds a file list by worktree folder, so a Helper with its own worktree has its own enforced list (ADR 0018).

## Out of scope
- How many slots an Execution Sub-agent gets, and what the Execution Agent does with its Return (15.4).
- The Helper agent types, the Judge's definition and the guard hook (15.2).
- The split rule, the ceilings and the shapes of a Brief and a Return (15.1). This Task links to them.

## Permissions
- Inherited from the plan.

## Final State
`task-decompose.md` marks which Actionable Items can be done at the same time. `handle-task.md` hands those to Helpers, and `new-branch.md` and `merge.md` say how a Helper's branch is made, folded back and removed. A Judge only ever sees one merged commit. The Execution Sub-agent's Brief, the Judge's Brief and both Returns have the standard's parts, and work a Helper left undone is either done by the Execution Sub-agent or listed in its own Return.

### Final Verification
- `plan/plan-15/task-3-demos/01-one-task-split-and-merged.slides.html` (+ `01-one-task-split-and-merged.spec.md`): one Task of 8 files from split to merge to Return, with the real commands and a Helper that could not finish a piece. Playbook: `slides`.
- **A big Task is split** (rule 2). A Task of 8 files in 3 independent areas starts 3 Helpers whose file lists share no file. **Verify by:** a sample run; compare the three files in `file-scopes/`.
- **A small Task is not** (rule 2). A Task of 1 line in 1 file starts no Helper. **Verify by:** a sample run; its transcript has no `cross-helper-chef`.
- **Same-file and step-by-step items are never split** (rule 2). **Verify by:** a sample Task with 5 items, 2 of which edit one file; only the other 3 go to Helpers.
- **Worktree, then list, then Helper** (rule 6, NN c). Each Helper's worktree is made first, its `file-scopes/<worktree>.txt` is written once after that, and only then does the Helper start, because the hook refuses every edit of a Helper whose worktree has no list. **Verify by:** the order of the calls in the transcript.
- **The starter keeps off its Helpers' files** (rule 6, NN c). While a Helper runs, the Execution Sub-agent edits no file on that Helper's list. **Verify by:** its edits in the transcript against the lists.
- **Only allowed types are started** (rule 5). The hook runs on the sub-chef's Agent calls. A sub-chef starts another `cross-execute-sub-chef` only for a Fix Attempt. **Verify by:** the matcher in the definition includes `Agent`; in a real run, a sub-chef told to start a `general-purpose` agent is refused; every nested sub-chef in the sample run has a Fix Attempt in its Brief.
- **A changed Check is reviewed inside the Task** (plan `How`, "A Verification Handler inside a Task"). The sub-chef gives a Verification Handler a budget of at least 1, and the Handler's own Judge runs at Nesting Depth 4. **Verify by:** a sample Task with an item that changes the layer; read the Handler's Brief and the depths in the status files.
- **Research goes up** (plan `How`, "Research during a run"). A sub-chef that needs a fact from outside the repo commits, Returns `blocked` with its question, and starts no Research Agent. **Verify by:** a sample Task with such a choice; stop at the Return, so `/cross-research` is not run before the user says it is ready.
- **Status files stay out of git and out of sight** (plan `How`, "Live view"). In a project whose `.gitignore` does not name them, `git status` shows no file of `agents-live/`. The sub-chef reads no status file but its own, and the hook refuses a try. **Verify by:** `git check-ignore` in a fresh sample project after the Plan Branch is made, and a read of a Judge's status file from a sub-chef in a real run.
- **Merged before judged** (plan `How`, "Separate files"). When a Judge starts, every Helper branch is merged into the Task Branch and no Helper worktree, branch or file list is left. **Verify by:** `git worktree list`, `git branch --list '*-h*'` and `file-scopes/` at the moment the Judge starts.
- **No commit is lost.** Every commit a Helper made is an ancestor of the Task Branch at that moment. **Verify by:** `git merge-base --is-ancestor` for each commit named in a Return.
- **Undone work goes up** (rule 12, NN g). A piece a Helper did not do is done by the Execution Sub-agent when its file is in the Task's file scope. Otherwise it is in the Execution Sub-agent's Return with the reason. **Verify by:** the demo's `ui/toast.js` case, run for real.
- **No slot means no waiting for a Helper** (rule 4, NN d). With 3 pieces and 2 free slots, 2 Helpers start and the Execution Sub-agent does the third piece. **Verify by:** a sample run with a budget of 2.
- **Brief and Return parts** (rules 10, 11). The Briefs of the Execution Sub-agent, its Helpers and its Judge have the five labelled parts, and each of their Returns has the four. The Judge's Brief holds facts and paths only, with "ruled out: none". **Verify by:** every Brief and Return in the sample run.
- **Same result** (rule 9). The split Task passes the same Checks as the same Task done alone. **Verify by:** two runs of the sample Task, one with enough slots to split it and one with nesting off, where one agent does it alone; compare the last verdicts.
- **A fresh Judge still runs every verification** (NN e). An Execution Sub-agent without the Agent tool stops at a verification point and asks for a Judge in its Return. It never runs a Check. **Verify by:** the transcript of a run with nesting off.
- **One home for the numbers** (NN i). **Verify by:** a search of this Task's files for the split, depth, alive and children numbers finds none.
- **Older layer tests this may break:** the guards in `test/plan_1/test_task_1_agent.py` (`test_agents_folder_gains_only_cross_research_chef`) and `test/plan_5/test_plan_level.py` (`test_guard_only_the_nine_playbooks_change_outside_the_layer`) compare these files with a snapshot. They skip themselves once plans 1 and 5 are `done`. Checks that plan 7 adds for `handle-task.md`, `bug-fix.md`, `merge.md` and `handle-verification.md` may also read changed lines. Only a Verification Handler changes any of them.

## Current Delta
- `agents/cross-execute-sub-chef/AGENT.md`, the paragraph "The only agents you may start are one judge": allows no Helper.
- `handle-task.md`, "**One agent of your own at a time.**": allows no Helper, and says its agents "do not count toward `Parallel entries`".
- The same definition's hook matcher, `Read|Edit|Write|MultiEdit|NotebookEdit|Grep|Glob|Bash`, leaves out `Agent`.
- Plan 7 lets the Execution Sub-agent call `/cross-research` itself for an outside fact.
- `handle-task.md` step 1, "Its brief opens with the goal of the plan and the Task, then holds": has no inherited rules, Return shape, ruled-out part, Nesting Depth or slots.
- `handle-task.md` step 4, "from the first to the last": every item is done in turn by one agent.
- `handle-task.md` step 5.4: the report has no result, findings or undone part.
- `task-decompose.md` step 3, "their order does not matter": finds independent items but does nothing with them.
- `feature.md` ("You build it yourself", "Write the code yourself") and `refactoring.md` ("Make the mechanical edits yourself"): forbid handing work out.
- `new-branch.md`: every branch other than the Plan Branch starts "from the tip of the Plan Branch".
- `new-branch.md`, "**Hide the worktrees from git.**": hides only `.cross-worktrees/`.
- `merge.md`: covers only merges with the Plan Branch.
- `handle-verification.md`, "Brief it with facts and paths only" and "Verdict Format": neither has the standard's parts.

## How
Edit only the lines below. They are quoted as they read before plans 7, 9, 14 and 17. Where one of those reworded a line, make the same change to the new wording and keep what it added. Links to the standard are `../../standard-sub-agents/SKILL.md` in a playbook and `~/.claude/skills/standard-sub-agents/SKILL.md` in the agent definition, as in 15.2.

**`agents/cross-execute-sub-chef/AGENT.md`**
- The hook's `matcher` gains `|Agent` at its end.
- "any edit to the plan files, outside `.cross-worktrees/`, or outside your entry's file list" gains "(except your own status file and your Helpers' file lists), and any agent type you may not start".
- Replace the paragraph that starts "The only agents you may start are one judge" with:
  > Start agents as the Sub-agent Standard (`~/.claude/skills/standard-sub-agents/SKILL.md`) and "The agents you start" in `handle-task.md` say, inside the slots in your Brief. Your hook does not cover the agents you start, so start every Helper as `cross-helper-chef` and every `arena` or `interrogate` agent as `cross-runner-chef`: both carry the same rules as you. Start another `cross-execute-sub-chef` only for a Fix Attempt, and never a Research Agent.

**`handle-task.md`**
- Replace the rule "**One agent of your own at a time.**", with the explanation under it, with:
  > * **The agents you start** follow the Sub-agent Standard, and every one of them takes one of your slots.
  >   * **Helpers** (`cross-helper-chef`), for items `./task-decompose.md` marked as a split. With no free slot, do the piece yourself.
  >   * **One judge (`cross-judge-chef`) or one Verification Handler (`cross-verification-chef`) at a time**, and you wait for it. Never start one while any other agent of yours is running. This keeps two judges from running Checks over each other in the same worktree. A Verification Handler needs a budget for its own judge, and its Brief holds the judge model, the judge requirements and the fix attempts from yours.
  >   * **The agents of one `arena` or one `interrogate` at a time**, when an Execution Playbook calls for one, each started as `cross-runner-chef` in place of the agent type the skill names. Start as many as you have free slots, and the rest as slots free up.
  >   * When your whole budget is too small for a role you need, commit, and Return `blocked` with the number of slots you need. The Execution Agent resumes you when it has them.

  Also add, where plan 7's fix loop starts a fresh Execution Sub-agent:
  >   * **One fresh `cross-execute-sub-chef` per Fix Attempt**, and for nothing else. It starts no Verification Handler, because that Handler's judge would be too deep: it Returns what the layer needs, and you start the Handler.

- After the rule "**Undecided choices**", add:
  > * **A fact from outside the repo.** Never run `/cross-research` or start a Research Agent yourself. When a choice depends on such a fact, finish what does not need it, merge your Helpers, commit, and Return `blocked` with the question, the options it decides between, and the items still to do. A fresh sub-agent continues your Task with the findings (step 9).

  Wherever plan 7 tells the Execution Sub-agent to call `/cross-research`, in this file, `feature.md` or `refactoring.md`, replace only that call with "Return `blocked` with the question (`handle-task.md`, \"A fact from outside the repo\")". When to ask stays as plan 7 says, and nothing is added where plan 7 has not wired research in.
- In "**Stay inside your worktree and your Task.**", after "Never write the plan, Sub-plan or queue files: put what they need in your report.", add:
  > The only files you write under `plan/` are your own status file and your Helpers' file lists. Never read another agent's status file: you learn what an agent did from its Return.
- In the same rule, after "stop and report `needs-human`, whatever the Run Settings say.", add:
  > Work that no line of the Sub-plan asks for, such as an extra a Helper noticed, is not a reason to stop: list it under "Not done".
- Step 1: replace "Its brief opens with the goal of the plan and the Task, then holds:" and its list with the five parts. Every fact in today's list stays:
  > Its Brief has the five parts of the Sub-agent Standard:
  > * **Goal:** the goal of the plan and the Task, in one sentence.
  > * **Files:** may edit: its file list, in its own worktree. Read only: this file, the plan and the Sub-plan, by absolute path, and the project root.
  > * **Rules you inherit**, each with its source: never open the Verification Layer (ADR 0003, ADR 0005), never ask the user (Execution Agent), the plan's `Permissions` and `Out of scope` (plan), its Nesting Depth and its slots (Sub-agent Standard), and the Run Settings it needs: <today's list>.
  > * **Return:** the report in step 5.4. Also its own name, the entry id, the id of its `with` verification entry if there is one, the plan branch, and the name of its own branch: `cross/plan-<id>-task-<n>`.
  > * **Already ruled out:** what earlier attempts or the plan's `How out of scope` rule out, or "none".
- Step 3.2: after "Complete them in order.", add "Items marked as one split are one step of that order."
- Step 4: before item 1, add:
  > **Items marked as one split** are carried out together:
  > 1. Commit everything the pieces build on.
  > 2. For each piece you have a free slot for, make its branch, worktree and file list (`./new-branch.md`, "Steps, For A Helper's Branch"), then start its Helper in the background. Its Brief holds the five parts of the standard, with the piece's items under the goal and the Execution Playbook that fits them (steps 4.2 and 4.3) under the files it may read.
  > 3. Do the pieces you kept, in your own worktree. The hook refuses your edit to a file a Helper has until its worktree is gone.
  > 4. When every Helper has returned, fold their work in (`./merge.md`, "When Your Helpers Are Done").
  > 5. Go through every "Not done" line of every Return. If its file is in your Task's file scope, do it now. If a line of the Sub-plan asks for it and the file is not in your scope, report `needs-human`. Otherwise copy the line, with its reason, into your own "Not done".
  > 6. Then go to step 5 of this list for the split's verification point, if it has one.
- Step 4.1: "replies with only its commit and one of `done`, `already covered` or `stopped`" becomes "replies with a Return that names its commit and one of `done`, `already covered` or `stopped`, and never describes a Check". Before "Its brief holds", add "Give it a neutral name, such as `T1.handler-1`, and a budget that holds at least its own judge."
- Step 5.4: after "**Goal:**", add `- **Result:** done | partly done | blocked`. After "**Files changed:**", add `- **Findings:** <each with file:line or a source, or "none">`. After "**Notes for road map evolution:**", add `- **Not done:** <each thing you or a Helper left undone, with its reason and who reported it, or "none">`. All other lines stay.
- After step 7, add:
  > ### 8. When You Have No Agent Tool
  >
  > Do every item yourself, in order. You still never run a Check. At a verification point, commit and stop with a Return whose result is `partly done` and whose "Not done" says: "Verification of <commit>: I have no Agent tool. Please start a fresh judge." Add the facts its Brief needs (`./handle-verification.md` step 3). You are resumed with the verdict and go on from step 4.5 or 5.2. Ask the same way for any other role you need, such as a Verification Handler (step 4.1).
  >
  > ### 9. When You Continue After Research
  >
  > A fresh Execution Sub-agent continues a Task that Returned `blocked` with a question. Its Brief holds the facts of step 1, the findings word for word, and the earlier Return. Work in the Task's existing worktree and branch, and do not create them again. Read the Sub-plan and the plan as in step 2.1, settle the choice with the findings, as "Undecided choices" says, and go on with the items still to do.

**`task-decompose.md`**
- Step 3: after "When several items build on nothing in common, their order does not matter.", add:
  > Then apply the split rule of the Sub-agent Standard. Put items that build on each other into one piece. Pieces that edit the same file stay with you. If enough other pieces are left, mark them as one split and give each its own file list, with no file on two lists. Otherwise mark nothing. An item that changes the Verification Layer is never part of a split.
- Step 4: after "nowhere else: an item that is only groundwork gets none.", add "A split has at most one point, after all of its pieces are merged."
- Step 6: "each with its outcome, files, layer mark and verification point" becomes "each with its outcome, files, layer mark, split and piece if it has one, and verification point".

**`feature.md`**
- "You build it yourself; the only agents you start are the ones `handle-task.md` allows." becomes "You build it, with Helpers only where `task-decompose.md` marked a split; the only agents you start are the ones `handle-task.md` allows."
- Step 3, "**Independent workstreams.**": add "If this shows a split the list does not have, add it (`./task-decompose.md`, \"Changing The List\")."
- Step 4: "Write the code yourself, with a specific scope" becomes "Write the code, with a specific scope".

**`bug-fix.md`**
- After "Do the investigation and the fix yourself;", keep the line and add to the end of the paragraph: "Finding a cause and fixing it is step-by-step work, so it is never split. Applying a fix that works to other copies of the fault may be (`./task-decompose.md`, \"Changing The List\")."

**`refactoring.md`**
- Step 5: "Make the mechanical edits yourself, with a specific scope" becomes "Make the mechanical edits with a specific scope". After that sentence, add: "When the callers divide as the split rule says, commit the new shape first, give the callers to Helpers, and delete the old API yourself after their work is merged."

**`new-branch.md`**
- "Branch Names": add "A Helper's branch: its starter's branch followed by `-h<k>`, such as `cross/plan-<id>-task-<n>-h1`. `<k>` counts up and is never used twice in a run."
- "When To Use": add "and by any agent that starts a Helper that writes".
- "**Hide the worktrees from git.**": "Add the line `.cross-worktrees/` to `.git/info/exclude` if it is not there" becomes "Add the lines `.cross-worktrees/` and `plan/*/agents-live/` to `.git/info/exclude`, each if it is not there". The repo's own `.gitignore` covers status files in this repo only.
- Add a section at the end:
  > ## Steps, For A Helper's Branch
  >
  > For the agent that starts the Helper. A Helper that only reads gets no branch and no worktree.
  >
  > 1. **Create it** from your own branch, after committing: `git -C <your worktree> worktree add -b <your branch>-h<k> <project root>/.cross-worktrees/<your worktree folder>-h<k> <your branch>`.
  > 2. **Write its file list**, now that the worktree exists, with the Write tool, once, to `plan/plan-<id>/file-scopes/<your worktree folder>-h<k>.txt` in the project root, before you start the Helper: one plain path per line, with no wildcard. The hook refuses a path that is not on your own list or that another of your Helpers has, and any later change to the list.
  > 3. **Start the Helper.** The first Helper to edit in a worktree claims it, and the hook refuses everyone else there, so give each Helper a new worktree. It prepares its worktree as steps 2 and 3 of "Steps, For Every Other Branch" say, and commits all of its work there. It never pushes.

**`merge.md`**
- "When To Use": add "Also called by any agent whose Helpers wrote files."
- Add a section before "After A Merge":
  > ## When Your Helpers Are Done
  >
  > Do this once all of them have returned, and before any judge or Verification Handler starts. For each Helper, in the order of their numbers:
  >
  > 1. **Check its files.** `git diff --name-only <your branch>...<its branch>` must list only files on its list. Put any other file back to your version in a commit on its branch, and name it in your Findings.
  > 2. **Leave nothing uncommitted.** If `git -C <its worktree> status --porcelain` shows changes to files on its list, such as after a crash, commit them on its branch.
  > 3. **Merge it** into your branch: `git -C <your worktree> merge --no-edit <its branch>`. Do this for a `partly done` or `blocked` Helper too, so no commit is lost. Once all are removed, fix or `git revert` on your own branch what you cannot use. The lists share no file, so a conflict means step 1 was missed: follow the conflict steps above.
  > 4. **Remove it:** `git -C <your worktree> worktree remove <its worktree>`, then `git -C <your worktree> branch -d <its branch>`, then delete its file list, in that order.
  >
  > A Helper that crashed is not started again: you do what is left of its piece.

**`handle-verification.md`**
- "Run A Verification" step 1, "Inside a Task": add "Every Helper's branch is merged and its worktree is gone (`./merge.md`)."
- Step 2: add "Give it a neutral name, such as `T1.judge-1`, that never says what a Check tests." and "It takes one of your slots, and you give it the rest of your free slots for its own Helpers. With no free slot, wait for one."
- Step 3: keep every fact in the list and put it under the five parts: **Goal** (the goal of the plan), **Files** (read everything; the folder, branch, commit and paths), **Rules** (the judge's own, its Nesting Depth and slots, the judge requirements), **Return** (the verdict format; the items expected, the list of Actionable Items, and whether anything is excused), **Already ruled out** ("none", always).
- "Verdict Format": "The judge replies with exactly this:" stays. Around the existing lines, which do not change, add a first line `- **Run:** done | partly done | blocked`, and two last lines: `- **Files changed:** none | <each tracked file that changed during the run, which is a problem>` and `- **Not done:** <each Check that was not run, with the reason, or "none">`. The verdict lines between them are the Return's findings.
- A verdict that is `partly done` or `blocked` is never a pass.

### How out of scope
- Waiting for a slot for a Helper.
- Running `/cross-research`, in the work or in a Check, before the user says it is ready.
- A Helper that starts a Judge or a Verification Handler, or that merges into any branch but its starter's.
- Pushing a Helper's branch or opening a PR for it.

## Context
None.

## Other Specs
- ADR 0018 (typed Helpers), ADR 0003 and ADR 0005.
- Plan 7's cleanup deletes a `cross/plan-…` branch only when GitHub knows its PR. A Helper's branch never has one, so `merge.md` is the only place that removes it.
