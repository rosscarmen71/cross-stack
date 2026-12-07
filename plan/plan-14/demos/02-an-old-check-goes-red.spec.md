# Spec: An existing Check goes red

## Behaviors
- **Given** an existing Check that goes red, **when** it could not run because the environment is broken, not the Check (Q50), **then** it is not quarantined, it counts as could not run and never as a pass, you are told what is broken, and it runs again once that is fixed.
- **Given** an existing Check that goes red and passes on a rerun, **when** one try at fixing it makes it reliable (Q49), **then** it counts as a normal Check again, and the fix is recorded with no approval needed because the requirement is unchanged.
- **Given** an existing Check that goes red and passes on a rerun, **when** one try at fixing it does not make it reliable (Q23, Q49), **then** it is quarantined with a reason and a deadline, you are told, and it never counts as a pass.
- **Given** an existing Check that goes red consistently, **when** no plan is running, or the Judge finds another plan's change caused it (Q21, Q27), **then** you are told right away with the Judge's read, the running plan is not blamed or blocked for it, and no new plan run starts on that red baseline until you decide.
- **Given** an existing Check that goes red consistently because of the running plan, **when** that plan listed it as changed or retired, **then** the red of the old version is expected and the Judge judges the updated Check instead: red means not done yet, green means met.
- **Given** an existing Check that goes red consistently because of the running plan, which did not list it, **when** the plan's demos and specs intend this behavior change, **then** it is a missed impact: the Check is updated with a recorded reason, you approve it, the run report counts and names it, and the plan is done only after the update.
- **Given** an existing Check that goes red consistently because of the running plan, which did not list it, **when** nothing in the plan's demos and specs intends this behavior change (S5, F2), **then** the Judge calls it a regression, the plan cannot be marked done while it is red, and the Check is never weakened.
- **Given** an existing Check that goes red consistently because of the running plan, which did not list it, **when** the plan's demos and specs do not settle whether the change is intended, **then** the Judge asks you whether it is an intended change or a regression.

## Rules
- A running plan's unfinished Checks live on the plan's own branch, never on `main` (Q29). There, a Check whose work is not built yet is expected red and does not enter this tree. It enters it only if it is still red when its work is finished.
- Because of that, a red Check on `main` always means something is wrong.
- A real regression is never waved off as "just stale" (F2).
- A red layer always has an owner (F3): the running plan for what it caused, otherwise you, told right away.
- A quarantined Check never counts as a pass, and has a reason and a deadline: at most 14 days, and at most 5 Checks at once. Past either limit it is handled like a red `main`.
- A Check that could not run is never a pass and does not count towards the limit of 5. No plan is marked done until every Check that could not run has run. The Layer View shows it as plan 9's `error` state.
- When `main` is red and the next run waits, you choose one of three, with the Judge's recommendation first (Q51): **fix it first** (the run starts once the Check is green), **the Check is outdated** (you approve changing or retiring it, and it goes in its history), or **start anyway** (the Check stays red and visible, your choice is recorded, and the new plan is not blamed for it). "Start anyway" covers that one run only.
- Missed impacts are put to you once, at the end of the run, before anything merges to `main`. You are asked right away only when later work in the same plan builds on the change (Q44).
- When you say no to a missed impact, the old requirement stands and the failure becomes a regression: the plan brings the old behavior back before it can be done, and its own conflicting item is dropped with your answer as the reason (Q52).
- "Listed" means the plan named the Check as changed or retired while it was written (tree 01). The old version's red is then expected and only the updated Check is judged.
- The Judge decides from the plan's demos and specs whether a change is intended; when they do not settle it, it asks you.
- Every run report counts and names its missed impacts, so the trend over plans can be seen.
- How a run fixes a regression (retries, asking, file-scope limits) is a Run Setting of the Execution Agent and is not decided here.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan A did not list plan 2's "≥2 ideas" Check, and its demo shows 3 ideas | Missed impact: the Check is updated, you approve, the run report shows "missed impacts: 1 (plan 2's ≥2-ideas Check)" |
| Plan A refactors the Plan View server, and a plan-2 visual Check goes red | Regression: plan A is not done until it is green again |
| Plan A's demos show the new loop but say nothing about the ideas count, which went red | The Judge asks you |
| A plan-3 refresh Check measures 2.1 s once and 1.8 s on a rerun | Flaky: one try at making it reliable; if that fails, quarantined with a reason and deadline, you are told, never a pass |
| Chrome does not start, so 40 visual Checks fail | Could not run: none is quarantined, you are told Chrome does not start, and all 40 run again once it does |
| You say no to changing plan 2's "≥2 ideas" Check to 3 | Regression: plan A goes back to 2 ideas, and its "3 ideas" item is dropped with your answer as the reason |
| Plan B merged and broke a plan-2 Check while plan A runs | Red on main: you are told; plan A is not blocked for it; no new run starts on that red baseline until you decide |
