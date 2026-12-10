# Sub-plan: Checks written just before each Task

**plan-id:** 35  ·  **task-id:** 35.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 35.1

**After this you can:** build a sample three-Task plan and watch each Task's Checks appear on its own branch just before it, each failing first, with the Checks of a Task that waits written only after the other is in.
**Worth attacking:** the order of the queue, the Baseline, and conflicts when two Tasks add Checks to the same map decide whether a run can still finish.

## Goal
`/cross-execute` writes the plan's own Checks at the start and each Task's Checks in a `checks` entry just before it, on the Task's own branch, and the judge finds the right Baseline for every Check.

## Why
- **Why the user wants this:** PRs were too big to review, with about 3,000 lines of tests written in one go before any work.
- **Why this result:** Checks for later Tasks written before any work are guesses about things that do not exist yet (ADR 0036), and a Task's Checks belong in its PR ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this approach:** the Execution Agent starts the Handler, so the Handler can still start its own judge within the 3 levels agents can reach ([Test what nested agents can do today](https://github.com/rosscarmen71/cross-stack/issues/39)).

## Out of scope
- What the builder and judge do with Builder Tests (35.3).
- A second review of the Checks a `checks` entry writes ([Plan: Tests you can trust](https://github.com/rosscarmen71/cross-stack/issues/83)).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Rules 1 to 7 of `demos/01-one-run-task-by-task.spec.md` hold during a real build, in both layouts, and slide 4's queue is what `/cross-execute` writes for the sample plan.

### Final Verification
- `plan/plan-35/task-2-demos/01-the-checks-entry.spec.md`: every rule and the practice runs. Made with the spec playbook.
- Rules 1 to 7 of `demos/01-one-run-task-by-task.spec.md`, word for word.
- For the sample plan of practice run 1, the queue file has exactly the rows of slide 4 of the demo, in that order.
- Practice runs 1 and 2: the order of commits and verdict files proves Must-have 2. The Plan PR, or the Plan Branch when there is none, holds every Task's Checks.
- A sample run where two parallel Tasks add Checks to the same Coverage Map finishes, with both sets of rows and history in date order, and `check-coverage-maps` passing.
- A sample run where a `checks` entry's Handler stops: the entry is `needs-human`, its Task and what waits for it do not start, and the other Tasks finish.
- The judge's Baseline for each Check is its latest result on an ancestor commit (rule 6), checked on a sample `verdicts/` folder with `baseline.md`, two `checks-*.md` and one verdict.

## Current Delta
- `skills/cross-execute/SKILL.md` step 2 (L60–71), step 3.1.5 (L95–102), 3.1.6 (L103–107), 3.1.8 (L108–131), 3.2 RULES (L142–149), "Handle An Unlabeled Entry" (L213–220).
- `playbooks/handle-task.md` step 2.2 (L40). `playbooks/new-branch.md` L4. `playbooks/merge.md`: no case for a conflict only in layer files.
- `skills/cross-verification/SKILL.md` Input (L28).
- `agents/cross-verification-chef/AGENT.md` L20–22, `agents/cross-execute-chef/AGENT.md` L21–22, `agents/cross-judge-chef/AGENT.md` L26.

## How
- `/cross-execute` step 2.2 asks `/cross-verification` for `plan items only`. Step 2.3 also writes one `builder-tests: <command>` line from the Handler's summary. Step 2.4 is unchanged: `baseline.md` holds that first result.
- Step 3.1.5 adds "Fixed: every Task in scope has one `checks` entry just before it". The rule "Never an entry that changes the Verification Layer" gains "other than a `checks` entry". Step 3.1.6 adds the label `checks`, step 3.1.7 the ordering of rule 2, and step 3.1.8 `C` ids, `run by` `handler`, and the example of slide 4.
- Step 3.2.2 gains: "A `checks` entry: run `./playbooks/handle-verification.md`, *Steps, For A Checks Entry*". That new section holds rules 3 and 4, and what happens when the Handler stops.
- A done Task that is left out of the queue (step 3.1.2) gets no `checks` entry: its Checks are already in.
- `handle-task.md` step 2.2 runs `new-branch.md` only when the branch does not exist. `new-branch.md` L4 names the Verification Handler of a `checks` entry as a third user.
- `merge.md` gains rule 7.
- `cross-verification-chef` gains a third kind of brief: **A Task's Checks**. It makes the branch, runs `/cross-verification` for the one Sub-plan, judge included, commits, and returns the red-first result and its paths. `cross-execute-chef` lists `checks-<task id>.md` among what it writes. `cross-judge-chef` step 2 becomes rule 6.
- Practice runs 1 and 2, as the plan's `How` says, run once this Task and 35.3 are both built. This Task's own Checks use sample queue files, verdict folders and git repos under `test/fixtures/plan-35/`.

### How out of scope
- Changing how `/cross-verification` chooses Checks inside one Task.

## Context
- [order] Second of three Tasks.

## Other Specs
- The sample plan for slide 4: plan 7, Tasks 7.1 (no depends-on), 7.2 (depends on 7.1), 7.3 (no depends-on).
