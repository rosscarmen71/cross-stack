# Sub-plan: Verification skills follow the standard

**plan-id:** 15  ·  **task-id:** 15.7  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.2, 15.3


## Goal
`/cross-verification`, `create-verification-skill` and `maintain-verification-skill` give independent pieces of their work to Helpers when the Sub-agent Standard says to split, and every new Check is still proven red for the right reason.

## Why
- **Why the user wants this:** Inherited from plan 15: big jobs are done by one agent alone, so quality drops near the end.
- **Why this result:** Inherited from plan 15: splitting helps parallel independent work and hurts step-by-step work.
- **Why this approach:** Inherited from plan 15: Claude Code does not apply an agent's hook to the agents it starts, so a Verification Handler's Helpers are their own type (ADR 0018).

## Out of scope
- Plan 9's Layer View, Run Record, Seam Map and Coverage Map shape.
- The agent definitions and the guard hook (15.2).
- How a Helper's branch is made and merged in a `/cross-execute` run (15.3). This Task links to it.
- Any other text of the two pstack skills.

## Permissions
- Inherited from the plan.


## Final State
`/cross-verification` gives parallel-safe batches of Checks to Helpers, and the agent that runs it stays the only writer of the Coverage Map. `create-verification-skill` uses one Helper per feature file and writes the README itself. `maintain-verification-skill` keeps its readers within the ceilings. With too few pieces, each works alone. A Verification Handler inside a Task has its change reviewed by a Judge.

### Final Verification
- `plan/plan-15/task-7-demos/01-a-layer-in-batches.slides.html` (+ `01-a-layer-in-batches.spec.md`): plan 5's real Verification Layer, built by one agent and then in four batches, with real test output and the proposed text. Playbook: `slides`.
- **Batches are split only when the standard says so** (rule 2). **Verify by:** run the skill on a fixture plan with four independent Tasks, and on one with a single Task. The first starts Helpers with disjoint file lists. The second starts none.
- **One writer for the Coverage Map** (rule 6, NN c). **Verify by:** in the first run, no Helper branch changes the Coverage Map, and the finished map has a row for every Check.
- **Red for the right reason, after folding in** (rule 9). **Verify by:** the red-first result comes from a whole-layer run after the last Helper's worktree is gone. No new Check fails on an import, a missing file or a busy port.
- **Checks that share state are not written at once.** **Verify by:** in a fixture where two Tasks' Checks use the same port, their batches are marked sequential and never run in two Helpers.
- **The user's branch and files are left alone.** **Verify by:** run the skill from the main session in a project with staged, unstaged and untracked changes. `HEAD`, the index and those changes are the same afterwards, and only layer files are new or changed.
- **The right types are started** (rule 5, ADR 0018). **Verify by:** in a Verification Handler's transcript, every Helper is a `cross-verification-helper-chef` and the Judge is a `cross-judge-chef`. From the main session, the Helpers are `general-purpose`.
- **A change inside a Task is judged** (plan `how`, rule 3). **Verify by:** a Verification Handler started by an Execution Sub-agent starts a `cross-judge-chef` at the deepest level, which starts no one. The Execution Sub-agent gets no Check, Check output or coverage answer.
- **Status files leak no Check** (NN a, plan `how`, "No leaks"). **Verify by:** read the status files of a Verification Handler, its Helpers and its Judge during a run. Each `doing` line is neutral, `files` is `[]` or "the Verification Layer", and nothing says what a Check tests.
- **A moved or flaky Check is not disputed for being green.** **Verify by:** for a Check changed as `moved code`, the Judge is asked whether its assertion is unchanged.
- **One Helper per feature file** (plan `how`, "New split points"). **Verify by:** run `create-verification-skill` on a fixture app with four features. Each feature file comes from its own Helper, the starter writes the README, and only the starter launches the app.
- **Readers are capped** (rule 4, NN d). **Verify by:** run `maintain-verification-skill` on a map with 12 feature files and on one with 2. The first stays within the ceilings and covers all 12. The second starts no reader.
- **Briefs, Returns and undone work** (rules 10, 11, 12, NN g). **Verify by:** in these runs every Brief has five parts and every Return four. A Check that a Helper was made to leave unfinished is finished by its starter or listed in the final Return.
- **The estimate comes first** (NN f). **Verify by:** in each run from the main session that starts an agent, the estimate line comes before the first start.
- **Core rules kept.** **Verify by:** the Non-Negotiables of `/cross-verification` have no diff from this Task.
- **No number is repeated** (NN i). **Verify by:** the added lines state no split, depth, alive, children, warning or estimate number.

**Older tests this may break**
- None of today's tests reads these five files, except plan 5's run-scoped guard `test_guard_only_the_nine_playbooks_change_outside_the_layer`, which is skipped because plan 5 is `done`.
- Checks that plans 8 and 9 add may compare `/cross-verification`'s text with a snapshot.
- A Check from plan 17 that compares the two pstack skills with version 0.15.36 will fail on the edited lines, and must allow them.



## Current Delta
- `/cross-verification` step 4.3 leaves fan-out to "the executing agent", and step 5 has one agent write every Check.
- Step 4.2 calls two batches parallel-safe when they share no file. It does not look at ports, databases or other state their Checks share.
- Step 6.3 starts "a fresh sub-agent" with no type. The hook refuses any type but `cross-judge-chef` and `cross-verification-helper-chef` below a Verification Handler.
- Step 6.3 asks whether every altered Check is red. A Check changed only because code moved may rightly pass.
- Step 7's summary has no result and no list of what was not done.
- `create-verification-skill` step 3 has one agent write every feature file.
- `maintain-verification-skill` step 2 starts "One read-only subagent per feature file, launched concurrently", with no ceiling.



## How
- **Make exactly these edits.** Each quoted text occurs once in its file today. The text quoted from the two pstack skills also occurs once in pstack 0.15.36.
- **If plan 8, 9, 14 or 17 reworded a quoted line,** make the same change to the new wording and keep what that plan added. Plan 17 may, for example, replace "Children" and "subagent".
- **Plan 14's maps.** Plan 14 keeps one Coverage Map per area (ADR 0023). "The Coverage Map" below then means every area's map, all with the same one writer.
- **Plan 9's shared files.** The agent that runs the skill is also the only writer of the Seam Map and of the Coverage Map's `Decisions` section. A Helper returns its `Decisions` line with its row.
- **`from-existing.md` needs no edit.** It sends the reader to `from-scratch.md` for the verify skill.

**`skills/cross-verification/SKILL.md`**
- Change:
  ```md
  or one needs a fixture or helper the other creates.
  ```
  to:
  ```md
  or one needs a fixture or helper the other creates, or their Checks share state when they run, such as a port, a database or an output file outside the project folder.
  ```
- Change:
  ```md
  The Coverage Map already exists from the playbook.
  ```
  to:
  ```md
  The Coverage Map already exists from the playbook. You are its only writer, so no batch lists it.
  ```
- Change:
  ```md
  Whether parallel-safe batches are fanned out to sub-agents is decided by the executing agent, not by this skill.
  ```
  to:
  ```md
  When the parallel-safe batches meet the split rule of the [Sub-agent Standard](../standard-sub-agents/SKILL.md), give them to Helpers ("With Helpers" in step 5). Otherwise write every batch yourself. In the main session, say the standard's estimate line now, counting the Helpers and the judge, and go on.
  ```
- Change:
  ```md
  STEPS:
  For each Check, in to-do order:
  ```
  to:
  ````md
  STEPS:
  **With Helpers**, when step 4.3 says so:
  * **Write the shared batches first**, yourself, and commit them with the rest of the layer so far. A worktree holds only what is committed, so a Check in it would otherwise fail for the wrong reason. A Verification Handler commits on its own branch. The main session makes a snapshot commit instead, which leaves the user's branch, index and files as they are:
    ```sh
    index=$(mktemp) && cp "$(git rev-parse --git-path index)" "$index"
    GIT_INDEX_FILE="$index" git add -A
    snapshot=$(git commit-tree "$(GIT_INDEX_FILE="$index" git write-tree)" -p HEAD -m "snapshot for Helpers"); rm "$index"; echo "$snapshot"
    ```
  * **Give each Helper its own worktree, branch and file list**, as "Steps, For A Helper's Branch" in `../cross-execute/playbooks/new-branch.md` says. A Verification Handler starts each one as `cross-verification-helper-chef`. The main session starts `general-purpose` agents, makes their branches (`cross/verify-<plan id>-h<k>`) from the snapshot, and puts each file list only in the Brief.
  * **Brief each one** with the standard's five parts. Its goal is its batch of Checks. Its rules are the Non-Negotiables above and these three: run only your own Checks, never edit the Coverage Map or any other shared file, and never describe a Check in your status file.
  * **Each Helper does steps 1 to 4 and 6 below** for its own Checks, in its own worktree, and commits. Its findings are, for each Check, its Coverage Map row and the message it failed with. It edits no map.
  * **Fold their work in** once all have returned. A Verification Handler follows "When Your Helpers Are Done" in `../cross-execute/playbooks/merge.md`. The main session checks `git diff --name-only <snapshot> <branch>` against the file list, copies those files with `git restore --source=<branch> --worktree -- <files>`, and removes the worktree and the branch. Then write every row in the Coverage Map, and finish what a Helper left undone.

  For each Check, in to-do order:
  ````
- Change:
  ```md
  1. **Run the whole layer.** Every Check that was not added
  ```
  to:
  ```md
  1. **Run the whole layer**, in your own folder, with every Helper's work folded in. Only this run counts as the red-first result: a failure in a Helper's worktree proves one Check on its own, not the layer. Every Check that was not added
  ```
- Change:
  ```md
  3. **Spawn the judge** as a fresh sub-agent on the `judge model` from step 0. Give it only paths:
  ```
  to:
  ```md
  3. **Spawn the judge** as a fresh `cross-judge-chef` on the `judge model` from step 0, with the Sub-agent Standard's Brief for a Judge. Its status file, like yours, never describes a Check. With no free slot, wait for one. If you have no Agent tool, or a slot budget of none, never judge the layer yourself: end with a Return that asks for what you need, and go on when you are resumed. For one change inside a Task, ask only about the changed Checks and their items, and for a Check changed as `moved code` or `flaky Check` ask whether it still asserts exactly what it did, in place of whether it is red. Give it only paths:
  ```
- Change:
  ```md
  Return a summary with exactly these parts and nothing else:
  ```
  to:
  ```md
  Return the four parts of the Sub-agent Standard. **Not done** lists every `uncovered` item, open dispute and unfinished Check, with its reason. The findings are a summary with exactly these parts and nothing else:
  ```
- Change:
  ```md
  Fix every result that is not `covered` or `red for the right reason` under step 5's rules,
  ```
  to:
  ```md
  Fix every result that is not `covered`, `red for the right reason` or, for a Check changed as `moved code` or `flaky Check`, unchanged in what it asserts, under step 5's rules,
  ```

**`skills/cross-verification/playbooks/from-scratch.md`**
- Change:
  ```md
  report the problem instead, since product code is outside this skill's scope.
  ```
  to:
  ```md
  report the problem instead, since product code is outside this skill's scope. Its Helpers are started as "With Helpers" in step 5 of the skill says, under the same rule.
  ```

**`skills/create-verification-skill/SKILL.md`**
- Change:
  ```md
  with a README index and one file per feature. Each file answers,
  ```
  to:
  ```md
  with a README index and one file per feature. When the feature files meet the split rule of the [Sub-agent Standard](../standard-sub-agents/SKILL.md), start one Helper agent per feature file, each in its own worktree as "With Helpers" in [`/cross-verification`](../cross-verification/SKILL.md) says, and write the README yourself. These agents never launch or drive the app. Each file answers,
  ```

**`skills/maintain-verification-skill/SKILL.md`**
- Change:
  ```md
  2. **Source wave.** One read-only subagent per feature file, launched concurrently.
  ```
  to:
  ```md
  2. **Source wave.** One read-only subagent per feature file, launched concurrently, within the [Sub-agent Standard](../standard-sub-agents/SKILL.md): with more files than free slots, group them, and with too few files to split, read them yourself.
  ```
- Change:
  ```md
  Children never drive the app and never edit files. Return shape:
  ```
  to:
  ```md
  Children never drive the app and never edit files, and neither does anything they start. Return shape, as the findings of the standard's Return:
  ```

### How out of scope
- Splitting the list of Checks (step 3) or the live pass of `maintain-verification-skill`.
- Helpers that write the Coverage Map, or that run the whole layer.



## Context
None.



## Other Specs
- ADRs 0003, 0005, 0018, 0019 and 0021.
- The edits link to two sections that Task 15.3 writes: "Steps, For A Helper's Branch" in `new-branch.md` and "When Your Helpers Are Done" in `merge.md`.
