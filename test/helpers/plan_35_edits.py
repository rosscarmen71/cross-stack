"""Plan 35's lines (Tests one Task at a time), for the older guards that freeze the text of the files it changes.

plan/plan-35.md, What Changes From Before: "Older guards that freeze the text of `/cross-execute`,
`/cross-verification`, the three agents, the hook and the guides allow this plan's lines." The user's decision of
2026-12-09 ("Update them.") names the guards of plans 26, 28 and 31 that use this.

PLAN_35_EDITS maps each such file to plan 35's edits, as (lines before, lines after) blocks, each with one unchanged
line around it so it is found in one place only. These are the only lines allowed: `undo_plan_35` turns each block
found exactly once back into its lines before, so a guard then sees the file as if plan 35 had not touched it. A
block that is changed or moved later is not found, and the guard sees all of its lines as it did before.
"""

PLAN_35_EDITS = {
    # generated from test/fixtures/plan-35/baseline/ (58943c3) and the files as plan 35 left them (b35d4d2)
    'skills/cross-execute/SKILL.md': [
        ((
            "2. **A fresh judge runs every verification** (ADR 0003). The agent that did the work never runs Checks and never reads them or their output. It only receives a judge's verdict.",
            '3. **Only a Verification Handler changes the Verification Layer** (ADR 0005), and never by weakening a Check (`principle-never-weaken-a-check`). Agents that write product code never open the layer and never write tests.',
            "4. **Stay within the plan's `out of scope` and `Permissions`.** Work that needs a file outside its file scope, or that would break a line of `Permissions`, is `needs-human`, never a reason to widen the scope. Anything `Permissions` do not mention is an undecided choice, handled by the `Undecided choices` Run Setting.",
        ), (
            "2. **A fresh judge runs every verification** (ADR 0003). The agent that did the work never runs Checks and never reads them or their output. It only receives a judge's verdict.",
            '3. **Only a Verification Handler changes the Verification Layer** (ADR 0005), and never by weakening a Check (`principle-never-weaken-a-check`). Agents that write product code never open the layer and never write Checks. They write Builder Tests in the Builder Tests place (ADR 0036).',
            "4. **Stay within the plan's `out of scope` and `Permissions`.** Work that needs a file outside its file scope, or that would break a line of `Permissions`, is `needs-human`, never a reason to widen the scope. Anything `Permissions` do not mention is an undecided choice, handled by the `Undecided choices` Run Setting.",
        )),
        ((
            "2. Spawn a fresh Verification Handler (`cross-verification-chef`) to run the `/cross-verification` skill, and keep only the summary it returns. **Input the list of path/s identifyed in step 0 of this section, and the judge model, judge requirements and fix attempts from the Run Settings.** Also input the Plan Branch's worktree as the folder to build the layer in and commit it from. It commits the layer on the Plan Branch, so every worktree of the run holds it.",
            "3. Write `plan/plan-<id>/verification-layer-paths.txt` from the paths the Verification Handler returned: one path per line, relative to the project root, for the verification home, the Evidence folder, the Coverage Map, the verify skill and any Check outside the verification home. Add one line `command: <command>` for every command in the Coverage Map that runs Checks. In a one-set project (its verification home has `coverage/layer.md`), list `coverage/`, every Area folder and every Check file that the Layer File's `List all` reports outside them, with the verification home's other paths, and add a `command:` line for the Layer File's `Run all` and `List all`, for `check-coverage-maps`, and for every command that `check-coverage-maps <verification home> --task <task id>` prints for each Task. The hook `agents/hooks/guard-verification-layer.py` reads this file.",
            "4. Save the red-first result as `plan/plan-<id>/verdicts/baseline.md`: a first line `Commit: <the Verification Handler's commit>`, then a table with one row per Check and the columns `Check`, `Kind` (`existing`, `guard` or `new`) and `Result` (`pass` or `fail`). It is the Baseline of the first verification of the run.",
        ), (
            "2. Spawn a fresh Verification Handler (`cross-verification-chef`) to run the `/cross-verification` skill, and keep only the summary it returns. **Input the list of path/s identifyed in step 0 of this section, and the judge model, judge requirements and fix attempts from the Run Settings.** Also input the Plan Branch's worktree as the folder to build the layer in and commit it from. It commits the layer on the Plan Branch, so every worktree of the run holds it.",
            "   Ask for `plan items only`: the plan's own `final verification` items that no Task covers, and the Builder Tests place. Each Task's Checks are written later, by its `checks` entry (step 3.1.5), so no Task's Checks exist on the Plan Branch before that entry.",
            "3. Write `plan/plan-<id>/verification-layer-paths.txt` from the paths the Verification Handler returned: one path per line, relative to the project root, for the verification home, the Evidence folder, the Coverage Map, the verify skill and any Check outside the verification home. Add one line `command: <command>` for every command in the Coverage Map that runs Checks. In a one-set project (its verification home has `coverage/layer.md`), list `coverage/`, every Area folder and every Check file that the Layer File's `List all` reports outside them, with the verification home's other paths, and add a `command:` line for the Layer File's `Run all` and `List all`, for `check-coverage-maps`, and for every command that `check-coverage-maps <verification home> --task <task id>` prints for each Task. Add one line `builder-tests: <command>` from the `builder-tests:` line of the Verification Handler's summary. The hook `agents/hooks/guard-verification-layer.py` reads this file.",
            "4. Save the red-first result as `plan/plan-<id>/verdicts/baseline.md`: a first line `Commit: <the Verification Handler's commit>`, then a table with one row per Check and the columns `Check`, `Kind` (`existing`, `guard` or `new`) and `Result` (`pass` or `fail`). It is the Baseline of the first verification of the run.",
        )),
        ((
            "1. **Read the state.** Open the plan, every Sub-plan in its Road Map, the Coverage Map (in the Plan Branch's worktree; in a one-set project, each Task's Checks are what `check-coverage-maps <verification home> --task <task id>` prints), and the red-first result returned by step 2. For each Task, note its `Status`, its `depends-on`, whether its Checks passed in step 2's run, and anything about it in `road map evolution`. When only Tasks were selected, still read the parent plan.",
            "2. **Fix the scope.** Start from the plan or Tasks identified in step 1. Add every Task they depend on, directly or through other Tasks, that is not done. A Task counts as done only if its status is `done` and its Checks passed in step 2's run. Leave done Tasks out of the queue. Name every Task added this way in the summary of step 9 and in the final report.",
            "3. **Check for drift.** Skim the commits since the plan's `Date` that touch the file scope of any Task in scope. Only if a remaining Task's `How` can no longer be followed as written, because files, modules or APIs it names were removed, moved or rewritten, update that plan's or Sub-plan's `Current Delta` and add a dated line to `road map evolution` saying what changed. Ignore any smaller drift.",
        ), (
            "1. **Read the state.** Open the plan, every Sub-plan in its Road Map, the Coverage Map (in the Plan Branch's worktree; in a one-set project, each Task's Checks are what `check-coverage-maps <verification home> --task <task id>` prints), and the red-first result returned by step 2. For each Task, note its `Status`, its `depends-on`, whether its Checks passed in step 2's run, and anything about it in `road map evolution`. When only Tasks were selected, still read the parent plan.",
            "2. **Fix the scope.** Start from the plan or Tasks identified in step 1. Add every Task they depend on, directly or through other Tasks, that is not done. A Task counts as done only if its status is `done` and its Checks passed in step 2's run. Leave done Tasks out of the queue. A done Task left out of the queue gets no `checks` entry: its Checks are already in. Name every Task added this way in the summary of step 9 and in the final report.",
            "3. **Check for drift.** Skim the commits since the plan's `Date` that touch the file scope of any Task in scope. Only if a remaining Task's `How` can no longer be followed as written, because files, modules or APIs it names were removed, moved or rewritten, update that plan's or Sub-plan's `Current Delta` and add a dated line to `road map evolution` saying what changed. Ignore any smaller drift.",
        )),
        ((
            '   * Fixed: every Task ends with its own verification of the whole layer, run on its Task Branch after the branch takes in the latest Plan Branch (`playbooks/handle-task.md` step 5). It is the `verification` entry run `with` that Task.',
            '   * Fixed: the run ends with one verification of every Task in the run followed by one entry that ships the run. The Plan Branch already exists from step 2.',
        ), (
            '   * Fixed: every Task ends with its own verification of the whole layer, run on its Task Branch after the branch takes in the latest Plan Branch (`playbooks/handle-task.md` step 5). It is the `verification` entry run `with` that Task.',
            '   * Fixed: every Task in scope has one `checks` entry just before it. In it a fresh Verification Handler writes that Task\'s Checks on the Task\'s own branch (`playbooks/handle-verification.md`, "Steps, For A Checks Entry").',
            '   * Fixed: the run ends with one verification of every Task in the run followed by one entry that ships the run. The Plan Branch already exists from step 2.',
        )),
        ((
            '   * For every entry that edits code and is not a Task, work out which files it will edit. They are its file list. Like a Task, it is carried out on its own branch and ends with its own verification of the whole layer, run `with` it. An entry that edits no code, such as shipping, has neither.',
            '   * Never an entry that changes the Verification Layer. A change to the layer only happens inside a Task (`playbooks/handle-task.md`) or after the user decides a Check is wrong (step 3.2).',
            '6. **Label the entries.** Go through the finished list and give each entry the one label that fits, or none:',
            '   * `task`: one Task of the Road Map.',
            '   * `verification`: runs Checks and edits nothing.',
        ), (
            '   * For every entry that edits code and is not a Task, work out which files it will edit. They are its file list. Like a Task, it is carried out on its own branch and ends with its own verification of the whole layer, run `with` it. An entry that edits no code, such as shipping, has neither.',
            '   * Never an entry that changes the Verification Layer, other than a `checks` entry. A change to the layer only happens inside a Task (`playbooks/handle-task.md`) or after the user decides a Check is wrong (step 3.2).',
            '6. **Label the entries.** Go through the finished list and give each entry the one label that fits, or none:',
            '   * `task`: one Task of the Road Map.',
            "   * `checks`: writes the Checks of one Task, on that Task's branch, just before it. Its `covers` is `Checks of Task <task id>`, and its `files` is empty.",
            '   * `verification`: runs Checks and edits nothing.',
        )),
        ((
            "7. **Set the order.** Give every entry a `waits-for` list of the entries that must be done before it may start. Build it from the Road Map's `depends-on`, then add any other ordering the plan, the Run Settings or the Execution Playbooks require. Two entries that edit the same file never run at the same time: make one wait for the other, directly or through others. A Task's file list is its file scope in the Road Map. The final verification waits, directly or through others, for every entry except the ship entry, and the ship entry waits for the final verification. Step 3.2 starts an entry as soon as everything it waits for is done and follows no other order, so every ordering rule must be written here.",
            '8. **Write the queue file** to `plan/plan-<id>/execution-queue.md` as one table. An id is a letter for the label (`T` task, `V` verification, `P` plan, `E` no label) and a number. `run by` is:',
            '   * `with <id>` for a `verification` entry that directly follows one `task`, `plan` or unlabeled code entry and waits for nothing else. The Execution Sub-agent of that entry runs it at the end of its work.',
            '   * `judge` for every other `verification` entry. The Execution Agent starts a fresh judge for it.',
            '   * `sub-agent` for everything else. A fresh Execution Sub-agent runs it.',
        ), (
            "7. **Set the order.** Give every entry a `waits-for` list of the entries that must be done before it may start. Build it from the Road Map's `depends-on`, then add any other ordering the plan, the Run Settings or the Execution Playbooks require. Two entries that edit the same file never run at the same time: make one wait for the other, directly or through others. A Task's file list is its file scope in the Road Map. The final verification waits, directly or through others, for every entry except the ship entry, and the ship entry waits for the final verification. Step 3.2 starts an entry as soon as everything it waits for is done and follows no other order, so every ordering rule must be written here.",
            '   A `checks` entry waits for what its Task would wait for, and the Task waits for its `checks` entry instead.',
            '8. **Write the queue file** to `plan/plan-<id>/execution-queue.md` as one table. An id is a letter for the label (`T` task, `C` checks, `V` verification, `P` plan, `E` no label) and a number. A `checks` entry takes the number of its Task, so `C2` writes the Checks of `T2`. `run by` is:',
            '   * `with <id>` for a `verification` entry that directly follows one `task`, `plan` or unlabeled code entry and waits for nothing else. The Execution Sub-agent of that entry runs it at the end of its work.',
            '   * `judge` for every other `verification` entry. The Execution Agent starts a fresh judge for it.',
            '   * `handler` for a `checks` entry. The Execution Agent starts a fresh Verification Handler for it.',
            '   * `sub-agent` for everything else. A fresh Execution Sub-agent runs it.',
        )),
        ((
            '   ```md',
            '   | id | label        | covers                                  | files          | waits-for | run by    | status  |',
            '   |----|--------------|-----------------------------------------|----------------|-----------|-----------|---------|',
            '   | T1 | task         | Task 7.1                                | Road Map       |           | sub-agent | pending |',
            '   | V1 | verification | Checks of Task 7.1                      |                | T1        | with T1   | pending |',
            '   | T2 | task         | Task 7.2                                | Road Map       |           | sub-agent | pending |',
            '   | V2 | verification | Checks of Task 7.2                      |                | T2        | with T2   | pending |',
            '   | T3 | task         | Task 7.3                                | Road Map       | V1, V2    | sub-agent | pending |',
            '   | V3 | verification | Checks of Task 7.3                      |                | T3        | with T3   | pending |',
            '   | P1 | plan         | plan `How`: "bump the package version"  | `package.json` | V3        | sub-agent | pending |',
            '   | V4 | verification | the whole layer after P1                |                | P1        | with P1   | pending |',
            '   | V5 | verification | every Task in the run                   |                | V4        | judge     | pending |',
            '   | E1 |              | ship the run                            |                | V5        | sub-agent | pending |',
            '',
        ), (
            '   ```md',
            '   | id | label        | covers              | files    | waits-for | run by    | status  |',
            '   |----|--------------|-----------------------------------------|----------------|-----------|-----------|---------|',
            '   | C1 | checks       | Checks of Task 7.1  |          |           | handler   | pending |',
            '   | T1 | task         | Task 7.1            | Road Map | C1        | sub-agent | pending |',
            '   | V1 | verification | Checks of Task 7.1  |          | T1        | with T1   | pending |',
            '   | C3 | checks       | Checks of Task 7.3  |          |           | handler   | pending |',
            '   | T3 | task         | Task 7.3            | Road Map | C3        | sub-agent | pending |',
            '   | V3 | verification | Checks of Task 7.3  |          | T3        | with T3   | pending |',
            '   | C2 | checks       | Checks of Task 7.2  |          | V1        | handler   | pending |',
            '   | T2 | task         | Task 7.2            | Road Map | C2        | sub-agent | pending |',
            '   | V2 | verification | Checks of Task 7.2  |          | T2        | with T2   | pending |',
            '   | V4 | verification | every Task in run   |          | V2, V3    | judge     | pending |',
            '   | E1 |              | ship the run        |          | V4        | sub-agent | pending |',
            '',
        )),
        ((
            "* **Verified before merged.** A Task Branch is merged into the Plan Branch only after the Task's own verification passed with the latest Plan Branch taken in, and only if the Plan Branch has not moved since. Otherwise it takes in the new work and is verified again (`playbooks/handle-task.md` step 5). The same holds for the branch of a `plan` or unlabeled code entry. With `Task merge approval` set to `hands-on`, the user merges the Task's PR instead (`playbooks/handle-task.md` step 5.3).",
            "* **File lists.** When you start an entry that edits code, write its file list to `plan/plan-<id>/file-scopes/<worktree folder>.txt`, one path, folder or glob per line, relative to the worktree: the Task's file scope from the Road Map, or the entry's `files` from the queue. The hook refuses the sub-agent's edits outside it.",
            "* **One writer.** See the Non-negotiables. Save every verdict you receive as `plan/plan-<id>/verdicts/<entry id>.md`, replacing an older one for the same entry. The verdict in an Execution Sub-agent's report is saved under the id of its `with` verification entry.",
        ), (
            "* **Verified before merged.** A Task Branch is merged into the Plan Branch only after the Task's own verification passed with the latest Plan Branch taken in, and only if the Plan Branch has not moved since. Otherwise it takes in the new work and is verified again (`playbooks/handle-task.md` step 5). The same holds for the branch of a `plan` or unlabeled code entry. With `Task merge approval` set to `hands-on`, the user merges the Task's PR instead (`playbooks/handle-task.md` step 5.3).",
            "* **File lists.** When you start an entry that edits code, write its file list to `plan/plan-<id>/file-scopes/<worktree folder>.txt`, one path, folder or glob per line, relative to the worktree: the Task's file scope from the Road Map, or the entry's `files` from the queue. The hook refuses the sub-agent's edits outside it. Add the Builder Tests place, from the `**Builder tests:**` line of the Layer File or the plan's Coverage Map, to every Task's file list, so its builder can write its Builder Tests.",
            '* **One writer.** See the Non-negotiables. Copy each `Mistakes fixed` line of a report into `plan/plan-<id>/mistakes.md`, committed with `verdicts/` at wrap-up. Each judge saves its own verdict as `plan/plan-<id>/verdicts/<name>-<n>.md`, and no verdict file is ever replaced: for every verdict you receive, check that its file is there, and only when it is not, save it yourself as the next `<n>` and add a dated line to `road map evolution` (`playbooks/handle-verification.md`, "Verdict Files"). The verdict in an Execution Sub-agent\'s report has the name of its `with` verification entry. Save the PR description it reports as `plan/plan-<id>/prs/<task id>.md`, replacing an older one, and its `pr-review.md` as `plan/plan-<id>/verdicts/pr-<task id>.md`, copied with `cp -p` so it keeps its time. Without a remote, `prs/` still holds every description. Write every PR event you handle, every push to a branch with a PR and every main commit the Plan Branch takes in to `plan/plan-<id>/pr-events.md` (`playbooks/pr-events.md`, "Noticing").',
        )),
        ((
            '* **Parallel entries.** Never have more entries of work running at once than `Parallel entries` in the Run Settings. Each running Execution Sub-agent is one entry of work. The agents it starts itself do not count: one judge or Verification Handler at a time, or one `arena` or `interrogate` at a time. You do not count, and neither do the judges, Verification Handlers and fix sub-agents you start yourself.',
            '',
        ), (
            '* **Parallel entries.** Never have more entries of work running at once than `Parallel entries` in the Run Settings. Each running Execution Sub-agent is one entry of work. The agents it starts itself do not count: one judge or Verification Handler at a time, or one `arena` or `interrogate` at a time. You do not count, and neither do the judges, Verification Handlers and fix sub-agents you start yourself.',
            "* **A `checks` entry** counts toward `Parallel entries` together with its Task, as one entry of work. Two `checks` entries may run at the same time, because each works in its own Task's worktree.",
            '',
        )),
        ((
            '   * A `task` entry: run the Handler Playbook `./playbooks/handle-task.md`.',
            '   * A `plan` entry: run the Handler Playbook `./playbooks/handle-plan.md`.',
        ), (
            '   * A `task` entry: run the Handler Playbook `./playbooks/handle-task.md`.',
            '   * A `checks` entry: run `./playbooks/handle-verification.md`, *Steps, For A Checks Entry*.',
            '   * A `plan` entry: run the Handler Playbook `./playbooks/handle-plan.md`.',
        )),
    ],
    'docs/plan-files.md': [
        ((
            '│       ├── verdicts/                     what each Judge found  ☆ read when stuck',
            '│       │   ├── baseline.md               which Checks passed before any work',
            '│       │   └── V1.md',
        ), (
            '│       ├── verdicts/                     what each Judge found  ☆ read when stuck',
            "│       │   ├── baseline.md               the plan's own Checks, and which passed before any work",
            "│       │   ├── checks-<task id>.md       each Task's Checks, written just before it, and their first result",
            '│       │   └── V1.md',
        )),
        ((
            '│   └── evidence/                         the output of the latest run of each Check  ☆ read when stuck',
            '└── .cross-worktrees/                     one private copy of the project per running Task',
        ), (
            '│   └── evidence/                         the output of the latest run of each Check  ☆ read when stuck',
            '├── builder-tests/  (or next to your code)  the Builder Tests the builders write for their own work, outside the Checks',
            '└── .cross-worktrees/                     one private copy of the project per running Task',
        )),
        ((
            '| `/cross-plan`, with you | The plan, the Sub-plans, the demos and their spec files | Your answers |',
            '| A Verification Handler, at the start of a run | The Checks, the Coverage Maps, the evidence | The plan, the Sub-plans and the demos. Never the code |',
            '| The Execution Agent, during a run | The queue, the verdicts, the two files for the hook, and the statuses and log inside the plan | The plan and what the other agents report |',
            "| Execution Sub-agents, one per Task | Your product code, on a Task Branch | The Sub-plan and the Judges' verdicts. Never the Checks |",
            '',
            'The Checks exist, and fail, before any product code is written. The agent writing the code never opens the Checks, the Coverage Maps or the evidence.',
            '',
        ), (
            '| `/cross-plan`, with you | The plan, the Sub-plans, the demos and their spec files | Your answers |',
            "| A Verification Handler, at the start of a run for the plan's own Checks, and just before each Task for that Task's | The Checks, the Coverage Maps, the evidence | The plan, the Sub-plans and the demos. Never the code |",
            '| The Execution Agent, during a run | The queue, the verdicts, the two files for the hook, and the statuses and log inside the plan | The plan and what the other agents report |',
            "| Execution Sub-agents, one per Task | Your product code and its Builder Tests, on a Task Branch | The Sub-plan and the Judges' verdicts. Never the Checks |",
            '',
            "Checks are written Task by Task: each Task's Checks exist, and fail, before its product code is written. The builder writes small Builder Tests of its own as it works, and the Judge runs both kinds. The agent writing the code never opens the Checks, the Coverage Maps or the evidence.",
            '',
        )),
        ((
            '- `T` is a Task, `V` a verification, `P` work the plan asks for outside any Task, `E` anything else, such as shipping.',
            '- An entry starts as soon as everything in its `waits-for` is `done`.',
        ), (
            '- `T` is a Task, `V` a verification, `P` work the plan asks for outside any Task, `E` anything else, such as shipping.',
            "- `C` writes one Task's Checks on its branch, just before it. Each Task waits for its own `C` entry, left out above to keep the example short.",
            '- An entry starts as soon as everything in its `waits-for` is `done`.',
        )),
        ((
            '- **Checks:** one line each: name · Baseline or Target · pass or fail',
            '- **Failures:** one block each: the Check, the requirement, the Task that owns it, the kind of failure, what was observed, and the cause in the code with file and line',
        ), (
            '- **Checks:** one line each: name · Baseline or Target · pass or fail',
            '- **Builder Tests:** python3 -m pytest builder-tests -q · 14 passed, 0 failed · 3 new, all fail without the work',
            '- **Failures:** one block each: the Check, the requirement, the Task that owns it, the kind of failure, what was observed, and the cause in the code with file and line',
        )),
    ],
    'agents/cross-execute-chef/AGENT.md': [
        ((
            '* **You are the only writer** of the queue file, the plan and Sub-plan files, `road map evolution`, `plan/plan-<id>/verdicts/`, `plan/plan-<id>/verification-layer-paths.txt` and the file lists in `plan/plan-<id>/file-scopes/`.',
            "* **The agents you start:** `cross-execute-sub-chef` (Execution Sub-agents), `cross-judge-chef` (judges) and `cross-verification-chef` (Verification Handlers). Pass the model from the Run Settings when it differs from the definition's. Start every brief with the goal, then give facts and paths only.",
        ), (
            '* **You are the only writer** of the queue file, the plan and Sub-plan files, `road map evolution`, `plan/plan-<id>/verdicts/`, `plan/plan-<id>/verification-layer-paths.txt` and the file lists in `plan/plan-<id>/file-scopes/`.',
            '* **The verdicts folder** holds `baseline.md`, one `checks-<task id>.md` for every `checks` entry that finished, and the verdicts.',
            "* **The agents you start:** `cross-execute-sub-chef` (Execution Sub-agents), `cross-judge-chef` (judges) and `cross-verification-chef` (Verification Handlers). Pass the model from the Run Settings when it differs from the definition's. Start every brief with the goal, then give facts and paths only.",
        )),
    ],
    'agents/cross-execute-sub-chef/AGENT.md': [
        ((
            '',
            "A hook enforces part of those rules. It refuses any call that reads, searches or edits the Verification Layer, the Coverage Map or the Evidence, any command that runs Checks, and any edit to the plan files, outside `.cross-worktrees/`, or outside your entry's file list. When it refuses a call, do not look for another way in: carry on without it, or report `needs-human` if the work cannot go on.",
            '',
        ), (
            '',
            "A hook enforces part of those rules. It refuses any call that reads, searches or edits the Verification Layer, the Coverage Map or the Evidence, any command that runs Checks, and any edit to the plan files, outside `.cross-worktrees/`, or outside your entry's file list. The builder-tests command is allowed, so you can run your Builder Tests: the hook lets through a command that starts with the `builder-tests:` command of `verification-layer-paths.txt` when every path it names is outside the layer. When it refuses a call, do not look for another way in: carry on without it, or report `needs-human` if the work cannot go on.",
            '',
        )),
    ],
    'agents/cross-judge-chef/AGENT.md': [
        ((
            "1. **Find the place to run.** Run in the folder the brief names. If it names a commit on the plan branch while other work may still be merged into it, create a detached worktree of that commit at `<project root>/.cross-worktrees/verify-<entry id>` and run there instead. Prepare it the way the project's README or verify skill says, such as installing dependencies, without changing tracked files.",
            '2. **Pick the Baseline.** Use the most recent verdict in `plan/plan-<id>/verdicts/` whose commit is an ancestor of the commit you verify (`git merge-base --is-ancestor`), or `baseline.md` if none is.',
            "3. **Find the Target Checks** of the `final verification` items or Tasks the brief lists, in the Coverage Map. In a one-set project (its verification home has `coverage/layer.md`), a Task's Target Checks are what `check-coverage-maps <verification home> --task <task id>` prints, and a plan-level item's are the rows labelled `plan <id>` in the Area maps.",
            "4. **Run the whole layer**, with the command in the Coverage Map, or the Layer File's `Run all` in a one-set project. It ends with `check-coverage-maps`, and a failing checker is a failing Check.",
            '5. **Compare.** Every Baseline Check that passed must still pass. Every Target Check must now pass.',
            '6. **Run every failing Check once more**, on its own. A Check that fails one time and passes the other is flaky, and is investigated like any other failure.',
            "7. **Classify every failure.** It is `expected: unfinished work` only if an Actionable Item the brief marks as not yet executed is the cause. At a Task's own verification, and at the final verification, nothing is excused: every failure is a `problem`. A failure is `moved code` instead when the Check cannot even reach the code it tests, because the work moved or renamed the file it points at, while the behavior it checks is unchanged. Name the old and the new location. A flaky failure is a `problem` when the code behaves differently from run to run, and a `flaky Check` when the Check itself is unreliable, such as one that depends on timing or on what another Check left behind. Name what makes it unreliable.",
            '8. **Investigate every failure** in the code until you can name its cause, with file and line, in terms the agent that did the work can act on without seeing the Check.',
        ), (
            "1. **Find the place to run.** Run in the folder the brief names. If it names a commit on the plan branch while other work may still be merged into it, create a detached worktree of that commit at `<project root>/.cross-worktrees/verify-<entry id>` and run there instead. Prepare it the way the project's README or verify skill says, such as installing dependencies, without changing tracked files.",
            '2. **Pick the Baseline.** For each Check, use the latest result it had on a commit that is an ancestor of the commit you verify (`git merge-base --is-ancestor`). That result can come from `baseline.md`, a `checks-<task id>.md` or a verdict in `plan/plan-<id>/verdicts/`, each of which names its commit (its `Commit:` line, or the commit in `**Verified:**`). The latest result is the one on the commit nearest to yours: of two such commits, use the one the other is an ancestor of. A result on a commit that is not an ancestor, such as a `checks-<task id>.md` of a branch not merged yet, is never used.',
            "3. **Find the Target Checks** of the `final verification` items or Tasks the brief lists, in the Coverage Map. In a one-set project (its verification home has `coverage/layer.md`), a Task's Target Checks are what `check-coverage-maps <verification home> --task <task id>` prints, and a plan-level item's are the rows labelled `plan <id>` in the Area maps.",
            "4. **Run the whole layer**, with the command in the Coverage Map, or the Layer File's `Run all` in a one-set project. It ends with `check-coverage-maps`, and a failing checker is a failing Check.",
            "   * **Run the Builder Tests too**, at every verification, with the `**Run builder tests:**` command of the Layer File or the plan's Coverage Map. Report them in the verdict as `**Builder Tests:** <command> · <n> passed, <n> failed · <n> new, <n> fail without the work`. New ones are those added since the start point: the commit where the Task's branch left the Plan Branch (`git merge-base`), or, at the final verification, where the Plan Branch left the branch it started from. Both branches are named under the table in `plan/plan-<id>/execution-queue.md`.",
            "   * **Check that the Builder Tests are honest**, at a Task's own verification and at the final one only. In the middle of a Task, run the Builder Tests but do not do this honesty check. Look at every Builder Test added or changed since the start point (`git diff <start point> <commit>` on the Builder Tests place):",
            "     * **Hollow:** create a detached throwaway worktree of the start point at `<project root>/.cross-worktrees/before-<short commit>`, copy in the Builder Tests added since whose name does not contain `guard`, run only those, and remove the worktree. Each one that passes there is hollow. The ones that fail there are the verdict's `fail without the work`.",
            '     * **Weakened:** a Builder Test that was deleted, skipped or loosened, such as an assertion removed or made to accept more, when the Sub-plan does not ask for that.',
            "   In the middle of a Task, write `not checked` in place of the `fail without the work` count. When neither file names a Builder Tests place, write `none` on the verdict's `Builder Tests` line.",
            '5. **Compare.** Every Baseline Check that passed must still pass. Every Target Check must now pass.',
            '   The result is `pass` only when every Target Check passes, every Baseline Check that passed still passes, and every Builder Test passes and is honest. Passing Builder Tests never make up for a failing Check.',
            '6. **Run every failing Check once more**, on its own. A Check that fails one time and passes the other is flaky, and is investigated like any other failure.',
            "7. **Classify every failure.** It is `expected: unfinished work` only if an Actionable Item the brief marks as not yet executed is the cause. At a Task's own verification, and at the final verification, nothing is excused: every failure is a `problem`. A failure is `moved code` instead when the Check cannot even reach the code it tests, because the work moved or renamed the file it points at, while the behavior it checks is unchanged. Name the old and the new location. A flaky failure is a `problem` when the code behaves differently from run to run, and a `flaky Check` when the Check itself is unreliable, such as one that depends on timing or on what another Check left behind. Name what makes it unreliable.",
            '   A Builder Test that fails is a `problem` · `builder test`, a hollow one a `problem` · `hollow builder test`, and a weakened one a `problem` · `weakened builder test`, each named by its file and test. In the middle of a Task, a failing Builder Test is `expected: unfinished work` only if an Actionable Item not yet executed is its cause.',
            '8. **Investigate every failure** in the code until you can name its cause, with file and line, in terms the agent that did the work can act on without seeing the Check.',
        )),
    ],
    'agents/cross-runner-chef/AGENT.md': [
        ((
            '',
            'You never write tests, and you start no agents.',
            '',
        ), (
            '',
            'You never open the layer and never write Checks: you never write, open or run a Check, and you start no agents. You write Builder Tests in the Builder Tests place (ADR 0036).',
            '',
        )),
    ],
    'agents/cross-verification-chef/AGENT.md': [
        ((
            "* **One change during a run** (one Actionable Item, one Check the user decided is wrong, or one Check a verdict marked `moved code` or `flaky Check`): make only that change. For `moved code`, change only where the Check finds the code (such as its import path), never what it asserts. For `flaky Check`, change only what makes the Check unreliable, such as how it waits or what it shares with other Checks, never what it asserts. Work by `/cross-verification`'s Non-Negotiables and steps 5 and 6.1 to 6.2. Work in the folder your brief names, commit the change there as `test(<task id>): <what changed>`. When an Execution Sub-agent started you, reply with only your commit and one of `done`, `already covered` or `stopped`, and never describe the Check: it never sees Checks (ADR 0003). Otherwise return a short summary of what changed and why.",
            "* **A plan finishes or is dropped** (a one-set project, step 4 of `/cross-execute`): follow the section of `/cross-verification`'s `playbooks/one-set.md` your brief names, **When A Plan Finishes** or **When A Plan Is Dropped** with the user's keep or take out, in the folder your brief names. Commit there as `test(plan-<id>): <what changed>` and return the commit and the history rows you added.",
        ), (
            "* **One change during a run** (one Actionable Item, one Check the user decided is wrong, or one Check a verdict marked `moved code` or `flaky Check`): make only that change. For `moved code`, change only where the Check finds the code (such as its import path), never what it asserts. For `flaky Check`, change only what makes the Check unreliable, such as how it waits or what it shares with other Checks, never what it asserts. Work by `/cross-verification`'s Non-Negotiables and steps 5 and 6.1 to 6.2. Work in the folder your brief names, commit the change there as `test(<task id>): <what changed>`. When an Execution Sub-agent started you, reply with only your commit and one of `done`, `already covered` or `stopped`, and never describe the Check: it never sees Checks (ADR 0003). Otherwise return a short summary of what changed and why.",
            "* **A Task's Checks** (a `checks` entry of `/cross-execute`): create the Task's branch from the tip of the Plan Branch, in the worktree your brief names, following `new-branch.md`. Run `/cross-verification` for that one Sub-plan in that worktree, judge included. Commit everything the layer occupies, except the Evidence, on that branch as `test(<task id>): write the Task's Checks`. Return that commit, the red-first result and the paths the layer now occupies, listed as for building the layer. If a judge dispute stays open, return it and say you stopped.",
            '* **A conflict in Verification Layer files** (started by an Execution Sub-agent whose branch takes in the Plan Branch, `merge.md`): in the worktree your brief names, where the merge is in progress, resolve only the conflicted Verification Layer files. Keep every row from both sides, history rows in date order. Conclude the merge with `git commit` when no other file is conflicted, and otherwise stage only your files. Reply with only your commit, or `none`, and `done` or `stopped`.',
            "* **A plan finishes or is dropped** (a one-set project, step 4 of `/cross-execute`): follow the section of `/cross-verification`'s `playbooks/one-set.md` your brief names, **When A Plan Finishes** or **When A Plan Is Dropped** with the user's keep or take out, in the folder your brief names. Commit there as `test(plan-<id>): <what changed>` and return the commit and the history rows you added.",
        )),
    ],
    'agents/hooks/guard-verification-layer.py': [
        ((
            'project the paths include coverage/, every Area folder and every Check file outside them.',
            '',
        ), (
            'project the paths include coverage/, every Area folder and every Check file outside them.',
            'A `builder-tests: <command>` line names the command that runs only the Builder Tests. A builder or a',
            'runner may run a command that starts with it, on its own, when every path it names is outside the',
            'layer. For the Execution Agent it counts as a `command:` line.',
            '',
        )),
        ((
            'NAME_ONLY_GREP_MODES = {None, "files_with_matches", "count"}',
            '',
        ), (
            'NAME_ONLY_GREP_MODES = {None, "files_with_matches", "count"}',
            'SHELL_JOINS = re.compile(r"[;&|`\\n]|\\$\\(|[<>]\\(")',
            '',
        )),
        ((
            '                    continue',
            '                if line.startswith("./"):',
        ), (
            '                    continue',
            '                if line.startswith("builder-tests:"):',
            '                    continue',
            '                if line.startswith("./"):',
        )),
        ((
            '    return paths, commands',
            '',
        ), (
            '    return paths, commands',
            '',
            '',
            'def load_builder_tests(root):',
            '    """The `builder-tests:` commands of every paths file."""',
            '    commands = []',
            '    for name in glob.glob(os.path.join(root, "plan", "*", "verification-layer-paths.txt")):',
            '        with open(name) as handle:',
            '            for line in handle:',
            '                line = line.strip()',
            '                if line.startswith("builder-tests:"):',
            '                    command = line[len("builder-tests:"):].strip()',
            '                    if command:',
            '                        commands.append(command)',
            '    return commands',
            '',
            '',
            'def own_tests_run(command, builder_tests, cwd):',
            '    """The folder a builder-tests command runs in and the part after it, or None.',
            '',
            '    The command is one of the `builder-tests:` commands, then only its arguments, optionally after',
            '    one `cd <folder> &&`. Anything joined to it (; & | ` $( and the like) makes it an ordinary command.',
            '    """',
            '    command = command.strip()',
            '    match = re.match(r"cd\\s+(\\S+)\\s*&&\\s*", command)',
            '    if match:',
            '        cwd = absolute(match.group(1).strip("\\"\'"), cwd)',
            '        command = command[match.end():]',
            '    for prefix in builder_tests:',
            '        rest = command[len(prefix):]',
            '        if command.startswith(prefix) and (not rest or rest[0].isspace()) and not SHELL_JOINS.search(rest):',
            '            return cwd, rest',
            '    return None',
            '',
        )),
        ((
            '        command = tool_input.get("command", "")',
            '        for check_command in commands:',
            '            if check_command in command:',
            '                deny(refused + "only a judge runs Checks. Ask for a verification instead.")',
        ), (
            '        command = tool_input.get("command", "")',
            '        builder_tests = load_builder_tests(root)',
            '        own_tests = own_tests_run(command, builder_tests, cwd) if sub_agent else None',
            '        if not sub_agent:',
            '            commands = commands + builder_tests',
            '        # With a builder-tests command known, a builder is told first which path of its command is',
            '        # in the layer. Without one, every answer is as before.',
            '        paths_first = sub_agent and bool(builder_tests)',
            '        for check_command in commands:',
            '            if check_command in command and not own_tests and not paths_first:',
            '                deny(refused + "only a judge runs Checks. Ask for a verification instead.")',
        )),
        ((
            '                if in_layer(absolute(token, cwd), layer):',
            '                    deny(refused + token + " is part of the Verification Layer, which you never open.")',
        ), (
            '                if in_layer(absolute(token, cwd), layer):',
            '                    deny(refused + token + " is part of the Verification Layer, which you never open.")',
            '        for check_command in commands:',
            '            if check_command in command and not own_tests:',
            '                deny(refused + "only a judge runs Checks. Ask for a verification instead.")',
            '        if own_tests:',
            '            # The runner collects tests from every folder it is given, so a folder that holds part of',
            '            # the layer is refused too, and a bare name such as `test` is a path to it.',
            '            run_in, rest = own_tests',
            '            if in_layer(run_in, layer) or (relative(run_in) not in (None, ".") and contains_layer(run_in, layer)):',
            '                deny(refused + run_in + " holds part of the Verification Layer, which you never open.")',
            '            for token in re.split(r"[\\s=<>|;&()`\\"\']+", rest):',
            '                token = before_wildcard(token)',
            '                path = absolute(token, run_in)',
            '                if token and not token.startswith("-") and (in_layer(path, layer) or contains_layer(path, layer)):',
            '                    deny(refused + token + " is part of the Verification Layer, which you never open.")',
        )),
    ],
}


def undo_plan_35(rel, text):
    """text with every plan 35 block of rel that occurs exactly once turned back into its lines before."""
    for old, new in PLAN_35_EDITS.get(rel, ()):
        after = "".join(l + "\n" for l in new)
        if text.count(after) == 1:
            text = text.replace(after, "".join(l + "\n" for l in old))
    return text
