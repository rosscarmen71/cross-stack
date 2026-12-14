---
name: cross-verification
description: Create or extend a project's Verification Layer so that it passes only when the final state of a `/cross-plan` plan or Task is reached. Turns every `final verification` item, spec and demo into Checks, proves each new Check fails now for the right reason, and has an impartial judge confirm coverage. Without a plan, it writes a project's first tests or brings its tests up to par, each as one PR.
disable-model-invocation: true
---

# Cross Verification

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

Bundled skills live at `../<name>/SKILL.md` from this file, so put this file's absolute path in every prompt to an agent that you want to use this stack.

## Goal

Update the project's Verification Layer so that it passes if and only if the project reaches the final state described by the given plan and/or Tasks. Every `final verification` item has at least one Check. Every Check, visual ones included, leaves Evidence a human or an agent can review without re-running it. Every new Check fails now, before execution, because the behavior is missing. Checks are modular, so each Task can be verified as soon as it is built.

## Non-Negotiables

* **Only the Verification Layer.** Never edit product code, plans, Sub-plans or demos. The scope is Checks, their fixtures and helpers, the Coverage Map, and the verify skill.
* **Never weaken a Check.** Follow `principle-never-weaken-a-check` on every edit to an existing Check.
* **Every item is covered.** Every `final verification` item of the plan and of every given Task is in the Coverage Map with at least one Check, or is reported as uncovered with a reason.
* **Red first.** Every new or altered Check fails now for the right reason. Every untouched existing Check still passes. The one exception is a **guard Check**: a Check for an item that is already true and must stay true (for example "no other file is changed" or "the license file stays unchanged"). A guard Check passes now and must fail if the item is broken. A guard that holds only while its plan runs (it compares files with a snapshot taken before that plan) is labelled `run-only · plan <id>` in a one-set project and deleted when its plan finishes (`./playbooks/one-set.md`, When A Plan Finishes). In a project filed by plan it is marked run-scoped, so it goes quiet once its plan is `done`. Never make a Check fail artificially.
* **Strict when in doubt.** A false pass is worse than a false alarm. In the red-first run, a Check that crashed, was skipped, errored or could not run is `red for the wrong reason`, and is fixed before the judge starts. A Check never skips itself, and a missing tool makes it fail with what is missing. The one exception is a run-scoped guard of a finished plan. It skips with a reason that starts `run-scoped guard: plan <id>`, and when `plan/plan-<id>.md` is `done` or deleted that skip is `excused`. An `excused` skip is not `red for the wrong reason`. Every other skip still is `red for the wrong reason`.
* **Reviewable.** Every Check writes Evidence to a named location.
* **Impartial judge.** Coverage is confirmed by a fresh judge that sees only files, never this agent's reasoning or history.

## Input

* **Optional:** the path from the project root to each plan and/or Sub-plan to cover. A plan path alone means the plan **and every Task in its Road Map**. Sub-plan paths alone mean only those Tasks, plus any plan-level item they inherit.
  * **`plan items only`**, with a plan path: only the plan's own `final verification` items that no Task covers, plus the Builder Tests place (step 1.6). `/cross-execute` step 2 asks for this.
  * **One Sub-plan in a named worktree**: only that Task, plus any plan-level item it inherits. Build the layer in that worktree, and commit the Checks there, on the branch checked out in it. A `checks` entry of `/cross-execute` asks for this.
* With no plan or Sub-plan path, follow `./playbooks/without-a-plan.md` instead of steps 2 to 7. First, run `tools/pr-watch check --jobs` and handle what it prints, as `job-pr` "After It Opens" says.
* **Optional:** Run Settings from the caller (normally `/cross-execute`) with any of:
  * `judge model`: the model the judge runs on. `per Judge Job`, or none given, means the model and effort `python3 <skill-dir>/../../tools/judge-model coverage` prints.
  * `judge requirements`: extra instructions for the judge.
  * `fix attempts`: how many times a judge's dispute is fixed and judged again.

If none are given, the judge runs on the model `judge-model coverage` prints with no extra requirements, and a dispute is fixed and judged again up to 3 times.

## Output

In a project that uses the one set (step 1.5):

```
<verification home>/                      ← where the project keeps tests, else project_root/test/
├── coverage/
│   ├── layer.md                          ← the Layer File, in the shape of ./templates/layer.md
│   └── <area>.md                         ← one Coverage Map per Area, in the shape of ./templates/coverage-map.md
├── <area>/                               ← the Checks this skill writes, in the project's own framework and naming
├── <runner>                              ← runs the whole layer and writes the Run Record (step 1.7)
└── <evidence folder>/                    ← the project's results folder, else test/evidence/ (never committed)
    ├── run-record.json                   ← how each Check did in the latest run, in the shape of ./templates/run-record.md
    └── <area>/<check>/                   ← Evidence of the latest run of each Check
```

In a project filed by plan:

```
<verification home>/                      ← where the project keeps tests, else project_root/test/
├── plan-<id>-coverage.md                 ← the Coverage Map for the plan
├── <checks, grouped by Task>             ← in the project's own framework and naming
└── <evidence folder>/                    ← the project's results folder, else test/evidence/ (never committed)
    └── plan-<id>/<task-n or plan>/<check>/  ← Evidence of the latest run of each Check
```

Plus the return summary from step 7.

## 0. Setup

GOALS:
* The steps of this skill are in the to-do list.
* The settings that govern the judge and disputes are known.

STEPS:
1. **Copy steps 0–7 of this skill into the to-do list tool** before doing anything else, and keep it updated as you go.
2. Read the Run Settings from the input. Write down the judge model, judge requirements and fix attempts, using the defaults from the Input section for anything missing.

## 1. Identify The Verification Layer

GOALS:
* Know where Checks, Evidence and the verify skill live, and whether a layer already existed.

STEPS:
1. Skim the project for existing verification: test folders, test runner config, package scripts, CI config, a results or report folder, and any project-local verify skill (a skill whose body has Launch, Doctor and Drive sections and a feature map, for example `.claude/skills/verify-*/` or `.cursor/skills/verify-*/`).
2. Record whether a pre-existing location for verification was found. Step 3 depends on this answer as it was **at the start of this step**.
3. If no location exists, create `project_root/test/` as the verification home.
4. Pick the Evidence folder: the project's existing results folder if it has one, else `<verification home>/evidence/`. If it is not already ignored by git, put a `.gitignore` containing `*` inside the Evidence folder itself. Never edit the project's own `.gitignore`, since it is outside the Verification Layer and may be part of what the plan changes.
5. **Tell the layout**, in the verification home: `coverage/layer.md` means the project uses the **one set**. `plan-<id>-coverage.md` files and no Layer File mean it is **filed by plan**. A Layer File plus a `plan-<id>-coverage.md` whose Checks are only on the current branch, not in the project's main branch, mean **one late plan**, not a half move: a plan whose branch still files its Checks by plan in a project that has moved. Both mean it is **half moved**: stop before writing anything, name the Layer File and every `plan-<id>-coverage.md`, and tell the user the project is half moved. A per-plan map that is also in main (`git cat-file -e <main>:<path>` succeeds) always means half moved. Neither means it gets the one set from scratch.
6. **Pick the Builder Tests place**, where the builder keeps its own tests, unless the Layer File or the newest `plan-<id>-coverage.md` already names one. The Verification Handler decides this the first time it builds a layer that has none, and never moves it later: a later run changes neither line. If the project already keeps fast tests next to its code (such as `foo.test.ts` beside `foo.ts`, or Go's `_test.go`), and that place is outside the Verification Layer, the place is there, as a glob such as `src/**/*.test.ts`. Otherwise it is `<project root>/builder-tests/`, in the project's own test framework. Pick the command that runs only the Builder Tests.
   * **Record it** in two lines, `**Builder tests:** <folder or glob>` and `**Run builder tests:** <command>`: in the Layer File after `**Evidence:**` in a one-set project, or in the header of the plan's Coverage Map in a project filed by plan, copied from the newest map that has them.
   * **Confirm it runs no Check.** Run the command once and compare what ran with `List all` (one set) or with the Checks in the Coverage Maps (filed by plan). A place with no Builder Tests yet runs nothing. If one did, narrow the command, never the Checks.
7. **Add the runner** to a one-set project (or one that gets the one set now) that has none, so every run leaves a Run Record. For `unittest`, copy `./templates/runners/unittest-record-run.py` unchanged to `<verification home>/record_run.py`. For `pytest`, copy `./templates/runners/pytest-record-run.py` unchanged to `<verification home>/record_run.py` and load it with `-p record_run` (`<verification home>` on `PYTHONPATH`). For `node:test`, copy `./templates/runners/node-test-record-run.mjs` unchanged to `<verification home>/record_run.mjs` and load it with `--test-reporter=<verification home>/record_run.mjs`. For any other framework, write a small runner in that framework that meets `./templates/run-record.md`. Point the Layer File's `Run all` at it, such as `python3 <verification home>/record_run.py && <path to cross-verification>/tools/check-coverage-maps <verification home>`, and commit both with the rest of the work. A project filed by plan gets no runner.
   * **The kind of run.** The judge sets `CROSS_VERIFICATION_RUN` in the environment of every layer run it starts: `check-in` at a check-in or fix round, `task` at a Task's own verification, `final` at the final verification. A Check may read it to tell the last check before a PR from the others. A project may ignore it: a Check that does not read it runs as before. A layer run started by hand has no variable set and behaves as before.

## 2. Read The Plan And Tasks

GOALS:
* Every requirement the layer must prove has been read.

STEPS:
1. Open every plan and Sub-plan in scope, as defined in the Input section. If only Tasks were given, also open their parent plan.
2. Read each file's `goal`, `final state`, `final verification`, `how`, `out of scope` and `permissions`.
3. Open every demo and every `.spec.md` listed in those `final verification` lists, global and per Task.
4. Note whether the plan or any Task says to start the Verification Layer from scratch.

## 3. Run A Playbook

GOALS:
* A complete list of Checks to add, alter and remove, each tied to a `final verification` item.

STEPS:
1. Choose the playbook by the layout from step 1.5:
   * One set → `./playbooks/one-set.md`.
   * One late plan, a Layer File plus a per-plan map whose Checks are only on the current branch, not in main → `./playbooks/move.md`, One late plan, first: it moves that plan's Checks into the one set in a commit of its own and tells the user in one line. Then `./playbooks/one-set.md`.
   * Filed by plan, for a plan that asks to move the whole project into the one set → `./playbooks/move.md`, The whole project, in place of `./playbooks/from-existing.md`.
   * Filed by plan → `./playbooks/from-existing.md`, exactly as before, even when the plan or Tasks say to start from scratch, so the project is never half moved.
   * Neither → `./playbooks/from-scratch.md`, which builds the one set and sorts in any tests the project already has.
2. Copy the playbook's steps into the to-do list and run them.
3. Keep the returned **Check list**: every Check to add, alter or remove, with its `final verification` item, Task, kind (automated or visual) and Evidence location.
   **When it is tricky** (`principle-exhaust-the-design-space`). Only for a project's first Checks, an item the rule gives no clear way to test, or a Check that was fooled or rejected, compare at least 3 ways to test it. Pick the one most likely to catch a real break, then the simplest. Ask nobody. Leave one line, "chose X over Y and Z because …", in the Check's history `Why` (one-set project) or in a comment at the top of the Check itself (project filed by plan, whose Coverage Map has no place for it). Otherwise, there is no comparison and no line.

## 4. Create The Execution Plan

GOALS:
* The Check list is broken into modular batches with known dependencies. A batch is a group of Checks written together. It is not a `Task`.
* Every batch is in the to-do list.

STEPS:
1. Apply `principle-decompose-tasks`: group the Check list into batches. In a one-set project, normally one per Area, with every Check labelled with its Task so that `check-coverage-maps --task` still runs each Task's Checks on their own. In a project filed by plan, normally one per Task of the plan plus one for plan-level items. Split further where a batch has many Checks.
2. For each batch, list the files it creates or changes. Mark two batches **sequential** if they touch the same file or one needs a fixture or helper the other creates. Mark every other pair **parallel-safe**. Shared helpers are their own batch, done first. The Coverage Map already exists from the playbook.
3. Add every batch to the to-do list in an order that respects the sequential marks. Whether parallel-safe batches are fanned out to sub-agents is decided by the executing agent, following `principle-use-helpers-on-purpose`, not by this skill.

## 5. Update The Verification Layer

GOALS:
* Every Check on the list exists, runs on its own and is recorded in the Coverage Map.

STEPS:
For each Check, in to-do order:
1. Take its `final verification` item and re-read the spec row or demo it comes from.
2. Write or change the Check in the project's existing framework, folder layout and naming. Assert what a user can observe (`principle-test-behavior-not-implementation`), and reach the code through stable entry points, such as running the app, calling its CLI or HTTP endpoints, or importing from the package's public entry, never through an internal file path unless the request is about that file, so that moving or renaming files rarely breaks a Check. For a visual Check, drive the real app through the demo's flow with the project's verify skill and capture at the demo's points (`principle-prefer-visual-verification`).
   Use the pieces the plan names, and report code that is hard to reach instead of asking for it to be reshaped (`principle-shaping-or-settled-work`).
   There is one Check per item that uses the real app or skill as a person would. The item's detailed cases go through a piece the plan names, or the whole thing if it names none. No Check reads or imports a file inside a piece unless the request is about that file. A failing Check says in plain words what it expected and what it found: "expected …, found …".
3. Make the Check write its Evidence to `<evidence folder>/<area>/<check>/` in a one-set project, or `<evidence folder>/plan-<id>/<task-n or plan>/<check>/` in a project filed by plan.
4. Run that Check on its own (`principle-incremental-verification`). Confirm it fails, and that the failure message names the missing behavior. For a guard Check, confirm it passes now, then confirm it would fail by breaking the item in a scratch copy, never in the project. If it errors or fails for another reason, fix the Check, never by weakening it.
   Then make the first two lines of its description (the docstring in Python) `Catches: …` and `Misses: …`, one plain sentence each: the break this step saw it fail on, and what it cannot see. Do this for every Check you add or change.
5. Record it. In a one-set project, its row in its Area's Coverage Map (Check, what it requires today, run command, Evidence location, labels) and one history row at the bottom of that map for each change, as `./playbooks/one-set.md` says: `added`, `reused`, `changed` or `repaired`. Never edit an old history row. In a project filed by plan, record it in the Coverage Map: item, Check, run command, Evidence location, status (`new`, `guard`, `existing-cited`, `altered` or `removed`).
   In a one-set project, a `final verification` item you give no Check goes in its Area's `## Not tested` table: what was approved, why no Check covers it in plain words, and its labels. Whenever you name or change Areas, or what one uses, update the Layer File's `## Areas` table: each Area, what it is in one plain line, and the Areas it uses.
6. For a removal, delete the Check. In a one-set project, also delete its row and add a `removed` history row with the plan and its What Changes From Before line, keeping every old history row. In a project filed by plan, mark it `removed` in the map with the `final verification` item that made it obsolete.
   The user's answer to an Overtaken Check question (`remove`) stands in for the What Changes From Before line: the `removed` row's `Why` begins `by answer <record>`, then names the plan and the commit that overtook the Check. A `re-anchor` answer is a change (`./playbooks/one-set.md` rule 3). A `keep red` answer changes no Check: add a `reused` row, with `Why` as `by answer <record>: kept red`, the plan and the commit. No other change stands on an answer.

## 6. Prove Red And Judge

GOALS:
* The whole layer distinguishes the current state from the final state.
* An impartial judge confirms every item is covered.

STEPS:
1. **Run the whole layer.** Every Check that was not added or altered still passes. Every guard Check passes. Every other new or altered Check fails for the right reason. Fix anything else under step 5's rules and re-run.
   Then run the whole layer a second time in reverse order, where the runner has an option for it, otherwise each Check on its own. A Check whose result changed is a flaky Check: repair it so it demands the same thing reliably, never re-run it until it happens to pass (`principle-never-weaken-a-check`).
2. **Run each Task's Checks on their own**, using the per-Task commands in the Coverage Map, and confirm each group runs without the others. In a one-set project, step 6.1 runs the Layer File's `Run all`, which ends with `check-coverage-maps`, so a failing checker is a failing layer; a Task's commands are what `check-coverage-maps <verification home> --task <task id>` prints.
3. **Spawn the judge** as a fresh sub-agent on the `judge model` from step 0 (when it is `per Judge Job`, the model and effort `judge-model coverage` prints), described `judge · coverage`. Give it only paths: the plan and Sub-plans, every demo and spec, the Coverage Map, the Verification Layer's files, and the Evidence of the run from step 6.1. Add the `judge requirements`. Give it no summary, reasoning or history of your own. Ask it to return:
   * for each `final verification` item: `covered`, `partial` or `uncovered`, with a reason;
   * for each new or altered Check: `red for the right reason`, `red for the wrong reason` or `green`, with a reason, and for each guard Check whether it really is already true and would catch a break;
   * any Check that looks weakened compared with the spec.
   * for every changed existing Check, `approved` or `rejected` on three questions (`principle-maker-never-has-the-last-word`): did the plan ask for it, or is it a repair that still demands the same thing? Does it check less? Does it still fail on every break the old version failed on? For the third question, the judge runs the old and the new version against the same broken throwaway copies, never the project.
   **Saved tricks.** Tell the judge to save every Fooling Trick it proves (a change, run in a throwaway worktree, that breaks what a Check is meant to catch while the Check still passes) before it removes that worktree: `<path to cross-verification>/tools/layer-tricks save <task id> --from <the throwaway worktree> --slug <a few words> --check <check id> --says "<what passes anyway>"`, with `<task id>` the Task of the Check, or `plan --plan <id>` for a plan-level item. It names the file it prints, `plan/plan-<id>/layer/breaks/<task id>/<nn>-<slug>.py`, in the item's reason. From the second judge of a loop on, tell it to run `layer-tricks run <task id> --at <the commit it judges>` first, for every Task in scope, and give its line for every saved trick before it hunts for new ones. A `FOOLED` trick leaves its item `partial`. A trick whose Checks were all deleted prints `NO LONGER APPLIES` and is only reported. On `PATCH NO LONGER APPLIES` the judge plants the same trick on the new code and saves it with `--replace <nn>`.
4. **Handle disputes.** Fix every result that is not `covered` or `red for the right reason` under step 5's rules, re-run step 6.1, and spawn a **new** judge, as step 6.3 says. Repeat up to the `fix attempts` from step 0, then return the dispute as still open (step 7.5).
   From the third judge on, a point argued for the second time with no new run behind it (a command the judge ran this round, with its output) is dismissed with the reason, and not fixed. The loop ends on a round that proves no new Fooling Trick and in which every saved trick is `CAUGHT` or `NO LONGER APPLIES`. At the `fix attempts` limit, each saved trick still `FOOLED` is returned as the open dispute, with its file and `python3 <its file> --at <commit>`, so the user can run it.
   A `rejected` change to an existing Check is undone, then a fresh Verification Handler (`cross-verification-chef`) redoes it and a new judge looks again (`principle-maker-never-has-the-last-word`). Each redo uses one fix attempt.

## 7. Return

GOALS:
* The caller can run, review and trust the layer without reading this agent's history.

STEPS:
Return a summary with exactly these parts and nothing else:
1. The command that runs the whole layer, and the command for each Task's Checks. Beside them, the Builder Tests place and its command, as the line `builder-tests: <command>`.
2. The path to the Coverage Map. In a one-set project, the path to every Coverage Map it changed, and to the Layer File.
3. The Checks added, altered and removed, each with its `final verification` item.
4. The red-first result, one line per Check: name · `existing`, `guard` or `new` · `pass` or `fail`.
5. Any judge dispute still open, with the judge's reason. A Fooling Trick still `FOOLED` gets its file and `python3 <its file> --at <commit>`. Every point dismissed in step 6.4, with its reason.
6. In a one-set project, every Missed Impact: an old Check the plan would change or make wrong with no line of What Changes From Before, left as it is, for the user to decide. The plan is not finished until the user answers. An Overtaken Check of a finished plan is not a Missed Impact: it has its own question and the plan does not wait.
7. Every `needs-human` Check, one per item marked 🟡, each with the path to its picture and to its demo, for the user to judge (`principle-prefer-visual-verification`).

## Its Job PR

Read `../job-pr/SKILL.md` at the step that opens it. Without a plan, `/cross-verification` opens one Job PR for each finished job:
* **First tests** in a project with no tests: `test(<scope>): first tests for <the parts, in plain words>`.
* **Better tests** in a project with tests: `test(<scope>): better tests for <the parts, in plain words>`, after a move PR first in a project filed by plan.
* **A move:** `test(<scope>): move the tests into one set`.
* Each part comes from the handler's summary and the judge's findings; `./playbooks/without-a-plan.md` says which.

## Principles

Read the leaf skill in full whenever you apply one. Each entry says when it applies.

* **`principle-work-like-a-professional`**: every step, read once at the start. Keep asking what a top professional, doing this exact thing, would do and ask here.
* **`principle-extensive-verification`**: steps 3 and 5. Every requirement, rule and example gets its own Check.
* **`principle-incremental-verification`**: steps 4 and 5. Every Check and every Task's group of Checks runs on its own.
* **`principle-prefer-visual-verification`**: steps 3, 5 and 7. User-facing behavior is checked by driving the real surface.
* **`principle-exhaust-the-design-space`**: step 3. When a Check is tricky, compare at least 3 ways before writing it.
* **`principle-maker-never-has-the-last-word`**: steps 6.3 and 6.4. A fresh judge reviews every changed Check, and a fresh Verification Handler redoes a rejected one.
* **`principle-never-weaken-a-check`**: every edit to an existing Check, every fix in steps 5 and 6.
* **`principle-decompose-tasks`**: step 4. Break the Check list into modular batches with dependencies.
* **`principle-test-behavior-not-implementation`**: step 5. Assert what users can observe.
* **`principle-prove-it-works`**: steps 5 and 6. Run the real Check and read its real output.
* **`principle-sequence-verifiable-units`**: steps 4 and 5. Each batch ends in a state you can check.
* **`principle-separate-before-serializing-shared-state`**: step 4. Split shared files before sequencing around them.
* **`principle-shaping-or-settled-work`**: step 5. Writing Checks is Settled Work: use the pieces the plan names.
* **`principle-use-helpers-on-purpose`**: step 4. Batches go to helpers only when that makes the result clearly better.
