# Spec: A plan's requirement meets the Verification Layer

## Behaviors
- **Given** a plan requirement whose behavior no existing Check is about, **when** an existing Check already holds exactly the same requirement (S4), **then** the existing Check is cited for it and no second Check is added.
- **Given** a plan requirement whose behavior no existing Check is about, **when** it is genuinely new, **then** a new Check is added to the one living suite and is proven to fail before the work is done.
- **Given** a Check this same plan wrote that turns out wrong during the run (S2), **when** the fix changes the requirement it checks, **then** it is fixed and proven red first again, and you approve the change before the plan counts as done.
- **Given** a Check this same plan wrote that turns out wrong during the run (S2), **when** the fix keeps the requirement and changes only how it checks, **then** it is fixed, proven red first again, and noted with a one-line reason in the run's report, with no approval needed.
- **Given** an earlier plan's Check whose requirement is about the behavior this plan touches, which this plan changes, **when** another unfinished plan lists the same Check with a change that fits with it (E1, Q35), **then** you are not interrupted, whichever plan merges second combines both changes, and neither is silently overwritten.
- **Given** an earlier plan's Check whose requirement is about the behavior this plan touches, which this plan changes, **when** another unfinished plan lists the same Check with a change that contradicts it (E1, Q35), **then** you are asked which change wins while this plan is being written, before it builds anything.
- **Given** an earlier plan's Check whose requirement is about the behavior this plan touches, which this plan changes (S1), **when** no other unfinished plan changes it, **then** the Check is edited in place with 'changed by plan N: why', listed in the plan for your approval, fails before the plan's work and passes after it, and the history shows the requirement before and after.
- **Given** an earlier plan's Check whose requirement is about the behavior this plan touches, which this plan removes (S3), **when** the removal itself is a requirement, **then** the Check is deleted with 'retired by plan N: why', the deletion was listed for your approval, and a new Check proves the behavior is gone.
- **Given** an earlier plan's Check whose requirement is about the behavior this plan touches, which this plan removes (S3), **when** the removal is not itself a requirement, **then** the Check is deleted with 'retired by plan N: why', the deletion was listed for your approval, and the earlier plan's history still shows the item as retired.
- **Given** an earlier plan's Check that goes red although this plan keeps its behavior, for example because the Check read exact wording that moved, **when** this plan is carried out, **then** the Check is fixed to test the behavior rather than the wording, is never weakened, and the fix is recorded with no approval needed.

## Rules
- A plan's list of existing Checks it changes or retires is compared with the list of every other unfinished plan while the plan is being written (Q35). "Unfinished" means not done and not discarded.
- As a backup, a plan compares its Check changes with `main` again when it merges. A contradiction the lists did not show stops the merge and comes to you.
- When you pick a winner, the losing plan drops its item. If the losing plan is already running, the item is marked replaced by the winning plan and no longer has to be built (Q34).
- There is one living suite. No requirement is checked twice, and no Check belongs to a plan's folder.
- A Check's requirement is "about" a behavior whether or not the plan's change would turn it red. A green Check that checks a rule that is no longer wanted is stale too.
- Only an exactly equivalent requirement is cited. A stricter or broader version edits the existing Check.
- Every edit or deletion of an earlier plan's Check records the plan, the date, the requirement before and after, and a one-line why (F1). The history shows this, not a code diff:
  ```
  only "enough" ends the loop                 ← plan 2, 2026-11-30
    → "enough" or "stop" ends the loop        ← plan A, 2026-12-10: "users kept typing stop"
  ```
- A change in meaning, or a deletion, of an earlier plan's Check is listed in the plan while it is written, and you approve it in plan review (E3). Anything found later (a missed impact) is asked before the plan is marked done. A fix that keeps the requirement needs no approval and is only recorded.
- Every new or edited Check fails before the work it checks and passes after it. There are no exceptions, and a Check is never weakened to pass (F4).
- Retired items stay visible in their plan's history but are gone from the suite that runs.
- Every plan's items stay traceable: for any plan you can see each item it asked for, the Check that proves it today, and which later plans changed or retired that Check and why.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan A makes "stop" also end the demo loop; plan 2's `test_step_1_3_loops_until_an_explicit_enough` covers it | The Check is edited to also accept "stop", records "changed by plan A: 'stop' now also ends the loop", is approved in plan A's review, fails before plan A's code and passes after |
| Plan A changes "≥2 new ideas" to "≥3"; plan 2's Check for it would stay green | It still counts as covered: the Check is edited to ≥3 and listed for approval |
| Plan A says "stop also ends the loop", plan B says "only 'done' ends it", both unfinished | You are asked which wins while plan B is being written |
| Plan A moves step 1.3's text under another heading without changing the behavior | Plan 2's wording Check is fixed to test the behavior, recorded, no approval |
| Plan F removes the demo loop | Its Checks are retired with a reason; plan 2's history shows the items as retired; a new Check is added only if "there is no demo loop" is itself a requirement |

## Not shown by the tree
- Where the history is kept: in each area's Coverage Map (`plan/plan-14/task-1-demos/01-map-and-record.spec.md`). How a plan finds the Checks it touches: Task 14.4.
