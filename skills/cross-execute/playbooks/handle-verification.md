# Handle Verification

## When To Use
This Handler Playbook is run for every `verification` entry whose `run by` is `judge`, by the Execution Agent.
Its section "Steps, For A Checks Entry" is run for every `checks` entry, by the Execution Agent.

## Description
Every verification is run by a fresh judge (ADR 0003). The agent that reaches the verification, called the caller here, only briefs the judge and reads its verdict. It never runs Checks and never reads them or their output.

## Run A Verification

Apply `principle-incremental-verification`.

1. **Name what to verify.**
   * Inside a Task: the current commit of the Task's branch, in its worktree.
   * A `verification` entry run by `judge`: the current tip of the plan branch, in its worktree `<project root>/.cross-worktrees/cross-plan-<id>`.
2. **Spawn a fresh judge** (`cross-judge-chef`) for the Judge Job that step 3's kind of verification names (`check-in`, `task` or `final`). Run `python3 <skill-dir>/../../tools/judge-model <job>` and pass the model and effort it prints to the spawn, unless the user changed `Model: judges` in the Run Settings, which wins for the run. Give the spawn the description `judge · <job>: <task id or entry id>`. Use a new judge for every run.
3. **Brief it with facts and paths only**, never an explanation, reasoning or opinion of your own:
   * the goal of the plan;
   * the project root, the folder to run in, and the branch and commit to verify;
   * the paths to the plan, the Sub-plans involved, the Coverage Map (in a one-set project, `coverage/`, which holds the Layer File and every Area's Coverage Map) and `plan/plan-<id>/verdicts/`;
   * the `final verification` items expected to be met by now, or the Tasks named in the entry;
   * inside a Task, the list of Actionable Items, each marked executed or not yet executed;
   * whether this is a Task's own verification or the final verification, where nothing is excused but old problems the plan doesn't need;
   * the kind of verification, named in one word: `check-in` for a verification point inside a Task before its own verification and each fix round there, `task` for a Task's own verification in every round, `final` for the final verification in every round. The judge sets `CROSS_VERIFICATION_RUN` to it in every layer run it starts;
   * the judge requirements from the Run Settings;
   * the verdict name, under which the judge saves its verdict ("Verdict Files" below): inside a Task, the id of the Task's `with` verification entry, for every verification point and for its own verification, or the id of the builder's entry when it has no `with` entry; for a `verification` entry run by a judge, that entry's id, in every fix round too; after merged Task PRs, `merged-<short commit>`, with the short commit of the Plan Branch tip it verifies;
   * the compare tool's lines: the command `<path to cross-verification>/tools/compare-layer <the folder to run in> --plan <id>`, which the judge runs after its layer run and starts from. You never run it or read its lines.
   **At a check-in or fix round**, a verification point inside a Task before the Task's own verification, and each round after a fix there, give the path of the entry's last verdict ("Verdict Files" below) and `git diff <that verdict's commit>..HEAD`, with the commit of its `**Verified:**` line, in place of the paths to the plan, the Sub-plans and the Coverage Map. When the entry has no verdict yet, give the whole brief. A Task's own verification and the final verification, in every round, get the whole brief above. Every verification runs the whole layer, whatever its brief holds.
4. **The judge** works as its definition says: it runs the whole layer, starts from `compare-layer`'s lines (picking the Baseline and comparing by hand only when it prints `ALL FAIL`), investigates every failure and returns a verdict. It never changes code or Checks. It saves its verdict as its own file before it replies.
5. **Read only the verdict.** Then act on it, as `./handle-task.md` step 4.5 says inside a Task, or as below for a `verification` entry.

## Verdict Format

The judge replies with exactly this:

```md
- **Verified:** <branch> at <commit>, in <folder>
- **Baseline:** <the verdict file used, or baseline.md>
- **Checks:** <one line each: name · Baseline or Target · pass, fail or excused (`excused` only for a run-scoped guard of a finished plan, judge step 5)>
- **Builder Tests:** <command> · <n> passed, <n> failed · <n> new, <n> fail without the work
- **Failures:** <one block each: Check, or `beyond the Checks` · requirement · owning Task · `expected: unfinished work`, `problem`, `moved code` (with the old and new location), `flaky Check` (with what makes it unreliable), `fooled Check` (with the break it still passed), `cheat` or `fails at its job` (each with the command that shows it) · what the Check observed · the cause the judge found, with file and line · `old: no`, or `old: yes · proof: <command> → <output, at most 5 lines> · kind: <old bug | bad Check | can't run | overtaken Check> · needed: <yes | no> · <why>`, with `proof: <proof file> (cited)` for a proof cited from `plan/plan-<id>/layer/proofs/`>
- **Old problems:** <one per cause: kind · needed: yes|no · the Checks · the cause or the outside reason, or "none">
- **Breaks:** <one line each: Non-negotiable · the break tried · its folder under `<evidence folder>/breaks/` · the Checks that failed on it, or `skipped: a Check failed` when the round is not green, or "none">
- **Checks that contradict the plan:** <each, with the plan text it contradicts, or "none">
- **Beyond the Checks:** <one line each: what was tried · the command · what happened · "new" when no earlier verdict tried it, or "skipped: <reason>", such as `skipped: a Check failed`>
- **Suspicions:** <one plain-words line each, with its file, or "none">
- **Needs your eye:** <one line each: Check · item · picture path · demo path, or "none">
  <and one line per skill with new results since the user's last yes: /<skill> · <n> new · <n> pass · <n> fail · <n> needs your eye · <evidence folder>/skill-runs/<skill>/results.html, leaving out a count of 0>
- **Tests in plain words:**
  - **Tested:** <one line per Target Check, in plain words: what a person would see>
  - **Older tests changed:** <each, and why, or "none">
  - **Not tested:** <each `final verification` item no Check covers, and why, or "nothing">
  - **Broken on purpose:** <each Non-negotiable that was broken on purpose, and whether its Check caught it, or "none">
  - **Builder Tests:** <from the verdict's Builder Tests line, in plain words>
- **Layer Snapshot:**
  <what `show-layer --snapshot --since <Baseline>` printed, word for word, or `none, the layer has no runner yet`>
- **Result:** pass | pass with expected failures | pass with old problems | problem
```

`pass with old problems` means every failure left is an old problem the plan doesn't need (`agents/cross-judge-chef/AGENT.md`, `## Old problems`).

A Builder Test that fails, is hollow or is weakened gets its own block in **Failures**: its file and test · `problem` · `builder test`, `hollow builder test` or `weakened builder test` · what the judge observed · the cause. In the middle of a Task, a failing Builder Test is `expected: unfinished work` only if an Actionable Item not yet executed is its cause. The result is `pass` only when every Target Check passes, every Baseline Check that passed still passes, and every Builder Test passes and is honest. Passing Builder Tests never make up for a failing Check.

The judge fills **Tests in plain words** only at a Task's own verification and at the final verification, and writes `none` in its place everywhere else. It is written for the user, who reads it in a PR's `## Tests` part: plain words, no Check, file or function names. The **Breaks** line feeds `Broken on purpose`, and the **Builder Tests** line feeds `Builder Tests`. The builder never sees a Check, so it copies this block into its PR word for word (`../templates/pr.md`).

The judge fills **Layer Snapshot** at the same two verifications only, and writes `none` in its place everywhere else. It shows how all the tests stand after the PR, part by part, and the problems the PR did not cause. It never names a thing the `Tests in plain words` block names, and nothing in it is folded. The builder copies it into the PR word for word, under the `Tests in plain words` block.

## Verdict Files

Every verdict a judge gives is its own file, `plan/plan-<id>/verdicts/<name>-<n>.md` in the project root, written by that judge before it replies (`agents/cross-judge-chef/AGENT.md` step 13). `<name>` is the verdict name in its brief, and `<n>` counts the verdicts of that name from 1, so three rounds of `V1` leave `V1-1.md`, `V1-2.md` and `V1-3.md`. No agent replaces, overwrites or deletes a verdict file during a run.

* **The last verdict** of an entry is its `<name>-<n>.md` with the highest `<n>`. Wherever the run reads "the last verdict", it means that file.
* **A missing file.** For the Execution Agent. For every verdict you receive, in a judge's reply or in an agent's report, check that a file of its name holds it. Only when none does, save it yourself as the next `<n>` of its name, and add `<date> · a judge left no file for <name>: saved as <name>-<n>.md` to `road map evolution`. The verdict in an Execution Sub-agent's report has the name of its `with` verification entry.

## A Judge Miss

For the Execution Agent, for every verdict it receives, in a judge's reply or in an agent's report, that fails a Check in a Task's part of the layer, before it starts the next judge.

1. **Find the earlier pass.** Look in `plan/plan-<id>/verdicts/` for an earlier verdict of that Task that passed the Check: the Task's own verification, or a check-review or coverage verdict that approved the Check. It counts only if its judge ran on Sonnet, which you know from the spawn. Its commit is X, the commit of its `**Verified:**` line.
2. **Re-run that Check at X**, alone, in a throwaway worktree at X. A Check that does not exist at X, because it was added after X, is never a miss. A Check that passes at X is not a miss: the code changed later. A Check that fails at X is a Judge Miss.
3. **Record it** before any other judge starts: `python3 <skill-dir>/../../tools/judge-model miss <job> --check <Check id> --at <X>`, with the Judge Job of that earlier verdict (`task`, `check-review` or `coverage`). From then on `judge-model <job>` prints `opus medium · missed <Check> at <X>` for every run on this computer, so the next judge of that job runs on Opus.
4. **Open one `judge miss` ticket** per job and Check, with `gh issue create --label "judge miss"` (create the label first when it is missing), or the file `plan/plan-<id>/tickets/J<n>.md` without a remote or `gh`. The title is `Judge miss: <job> passed <Check> at <X>`. Its body names the earlier verdict file, the later verdict file and the output of the re-run. When an open `judge miss` ticket already names that job and Check, make none.
5. **Add the missed state to the Break Collection.** The run's PR adds a break for it to `test/break-collection/judges/<job>/`, as a fresh Verification Handler (`cross-verification-chef`) writes it on the Plan Branch: base commit X and the Check as `expect`.

A miss the user reports (`docs/when-it-asks-you.md`) is recorded the same way, from step 3, with no re-run: `<job>` is the job they name, `<Check id>` the Check or `final verification` item they say it missed, and X the commit of that job's last verdict.

## Steps, For A Verification Entry Run By A Judge

For the Execution Agent.

The only such entry in the queue is the final verification: every other verification is run `with` its entry of work (`./handle-task.md`). The Execution Agent also follows these steps when `SKILL.md` step 3.2.4 asks for a fresh judge for an entry.

1. **Run A Verification**, as above.
2. **Check the verdict's file**, as "Verdict Files" says. Its verdict name is the entry's id.
3. **Pass**, or **pass with old problems**: mark the entry `done`, and give the old problems to `./old-problems.md`. (`principle-never-block-on-the-human`) With Checks under `Needs your eye`, the final verification is `done` only when each has a yes in `plan/plan-<id>/verdicts/needs-human.md`, for a commit with no later change to the Task's files. Otherwise mark the entry `needs-human`, with the pictures and the demos in its record, and everything else carries on. Write each answer the user gives into that file, with the commit they looked at.
   A skill under `Needs your eye` is settled the same way, through its Results Page (`SKILL.md` step 4). Its yes is written with the commit and the fingerprints of its 3 Saved Results, and a result whose fingerprint changes after a yes needs a new one.
3a. **A test team.** For the final verification only, after it passed: a test team (`swarm`) is good when the plan has several Tasks and a team would test it better than one checker. Judge it. If you start one, start one fresh `cross-judge-chef` per thing the user approved that is worth trying as a person would (a demo, or a group of `final verification` items), and one more that checks that what worked before still works, each briefed "as a tester", with the Plan Branch tip and the paths. Save their report as `plan/plan-<id>/verdicts/<entry id>-team.md`. A tester that proves a problem makes it a `problem`: run step 6. Otherwise mark the entry `done`. Either way, keep one line for the Plan PR: `A team of <n> testers tried <what>, because <why>.` or `No test team: <why>.` (`principle-maker-never-has-the-last-word`, `principle-use-helpers-on-purpose`)
4. **A Check contradicts the plan:** when the verdict says it is an `existing` or `guard` Check that the plan's What Changes From Before does not list, treat it as a `problem` (step 6): the fix sub-agent first looks for a way that keeps both. Only with proof that there is none, mark the entry `needs-human` of kind `older behavior` and write its record (`SKILL.md` step 3.2). Otherwise mark the entry `needs-human` and write its record. (`principle-shaping-or-settled-work`)
5. **A Check is flaky (`flaky Check`), fooled (`fooled Check`), or cannot find code that moved:** when the verdict says `old: yes`, follow `./old-problems.md`, "Later", instead, so an old bad Check becomes a repair entry. Otherwise start a fresh Verification Handler (`cross-verification-chef`) to make only that Check reliable, to make only that Check stricter, or to update only that Check's path to the code. Nothing relies on its commit until a fresh reviewer approves it (`principle-maker-never-has-the-last-word`). On `done`, start a fresh `cross-judge-chef` with the commit, the folder, the paths to the plan and the Sub-plan, and "review a changed Check", and wait for its reply. Never open the reasons. A reply of `done, wording only` or `already covered` starts no reviewer. On `rejected`, undo the commit with `git revert` and start a fresh Verification Handler with the same brief plus the path to the reasons, `check-reviews/<commit>.md` in the Evidence folder, and review its change the same way. A reviewer that replies with anything other than `approved` or `rejected` counts as `rejected`, and each rejected redo adds a line to the Tried List. A reviewer that cannot run is started again once, fresh; if it still cannot run, mark the entry `needs-human`. Once a fresh reviewer approves the change, then run a new verification for the same entry. Add a line to the Tried List.
6. **Problem:** a failure the verdict marks `old: yes` goes to `./old-problems.md`, "Later", never to the fix loop. For every other failure, run the fix loop. It adds no Queue Entry: this entry stays `running`.
   1. Spawn a fresh Execution Sub-agent with `./handle-task.md`, the verdict, verbatim, as its instructions in place of a Sub-plan, the plan paths, the whole Tried List of the entry and the latest verdict, the entry's id as the verdict name of its own verifications, and a fix branch named `cross/plan-<id>-fix-<attempt>`. Write its file list from the files the verdict names. It fixes the problem with `./bug-fix.md`, and merges only after its own verification passed. It has no `with` entry: its own verification is `./handle-task.md` step 5.2. After the PR Review said `ok`, it opens a fix PR into the Plan Branch, titled with the plan id (`../templates/pr.md`, `## Fix PR`), as `./handle-task.md` step 5.3 says, and then merges as `Hands-off`, whatever `Mode` says.
   2. When it reports that its fix is merged, run a new verification for the same entry.
   3. Repeat until a verification passes, or a fix sub-agent reports a Dead End or proof that it cannot be done. Then mark the entry `needs-human` and write its record, with the Tried List. A fix that did not help is undone, and the next fix sub-agent is a fresh one that gets the Tried List. (`principle-maker-never-has-the-last-word`)

## Steps, For A Checks Entry

For the Execution Agent, for every `checks` entry (`SKILL.md` step 3.1.5). It writes one Task's Checks on that Task's own branch, just before the Task starts.

1. **Start a fresh Verification Handler** (`cross-verification-chef`), on the model for Verification Handlers in the Run Settings. Its brief opens with the goal of the plan and the Task, then holds: that it is **A Task's Checks**; the project root; the paths to the plan and the Sub-plan; the Plan Branch and its worktree; the Task's branch `cross/plan-<id>-task-<n>` and its worktree `<project root>/.cross-worktrees/cross-plan-<id>-task-<n>`; the absolute path to `./new-branch.md`; and the judge model and judge requirements from the Run Settings.
2. **The Handler** creates the Task's branch from the tip of the Plan Branch in its worktree, following `new-branch.md` (`./new-branch.md`). It runs `/cross-verification` for that one Sub-plan in that worktree, judge included, and commits the Checks there as `test(<task id>): write the Task's Checks`. It returns the red-first result, its commit and the paths the layer now occupies.
3. **Save the red-first result** as `plan/plan-<id>/verdicts/checks-<task id>.md`, with the first line `Commit: <commit>`, the Handler's commit, then the table of `SKILL.md` step 2.4.
4. **Rewrite `verification-layer-paths.txt`** from every path returned so far, by step 2 and by every `checks` entry that has finished, as `SKILL.md` step 2.3 says, before you start the Task.
5. **Mark the entry `done`.** Its Task may now start. The builder works in the branch and worktree that already exist (`./handle-task.md` step 2.2).
6. **The Handler stops**, such as when its judge dispute stays open: mark the entry `needs-human` and write its record (`SKILL.md` step 3.2.4), with the open dispute as what the judge observed. Its Task and everything that waits for it do not start, and stay `pending`. The rest of the run goes on.

## After The User Merges Task PRs

For the Execution Agent, in both modes, when it finds Task PRs the user merged on GitHub with any button, merge, squash or rebase (`./pr-events.md`, "A Task PR Is Merged").

1. **Bring the Plan Branch up to date** in its worktree: `git -C <project root>/.cross-worktrees/cross-plan-<id> pull --ff-only`.
2. **Close the merged entries.** For each merged PR, mark its `task` entry and its `with` verification `done`, and remove its worktree and branch (`./merge.md`, "After A Merge").
3. **See whether the result was verified.** It was if the tip of the Plan Branch has the same tree as a commit that a verdict in `plan/plan-<id>/verdicts/` passed (compare `git rev-parse <commit>^{tree}`). This is so when one PR was merged into a Plan Branch that had not moved since that Task's verification. Then go on.
4. **Otherwise, Run A Verification** on the tip of the Plan Branch, as above, naming every Task merged so far, before starting any entry that waits for those Tasks. Its verdict name is `merged-<short commit>`, with the short commit of that tip. Check its file as "Verdict Files" says. On a `problem`, run the fix loop of step 6 above.
