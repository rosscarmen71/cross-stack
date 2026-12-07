# Spec: Two unfinished plans change the same Check

Covers the prototype `10-two-plans-collide.html` and its recording `11-two-plans-collide.webm`.

## Behaviors
- **Given** a running plan that changes an older Check, **when** you look at `main`, **then** the Check there still has its old requirement and passes, because the change is on the plan's own branch until the plan merges.
- **Given** a plan being written that lists an older Check, **when** another unfinished plan lists the same Check, **then** the two changes are compared before anything is built for the plan being written.
- **Given** the two changes contradict each other, **when** they are compared, **then** you are asked which one wins, with both requirements in plain words.
- **Given** you choose the plan that is already running, **when** your answer is applied, **then** the plan being written drops its item and records your choice.
- **Given** you choose the plan being written, **when** your answer is applied, **then** the running plan's item is marked replaced by it, and the running plan can finish without building it (Q34).
- **Given** the two changes can both be true, **when** they are compared, **then** you are not interrupted, and the plan that merges second combines them in the one Check, with both plans in its history.
- **Given** a clash the lists did not show, such as one caused by a missed impact, **when** the second plan is about to merge, **then** it compares its change with `main` as it is now, stops, and asks you which one wins.
- **Given** that late clash, **when** you choose the plan already on `main`, **then** the second plan takes out what it built for that item and merges the rest. **When** you choose the second plan, **then** its requirement replaces the first one, and the first plan's record shows its item was changed by the second.

## Rules
- There is always exactly one Check for the requirement on `main`.
- Neither plan's change is ever silently overwritten.
- "Unfinished" means not done and not discarded, so paused plans and plans still being written are compared too.
- Comparing the lists is the first line of defense. The comparison at merge always runs as well.

## Examples
| Plan A | Plan B | Expected output |
|-------|-------|-----------------|
| "enough" or "stop" ends the loop | only "done" ends the loop | You are asked while plan B is being written |
| "enough" or "stop" ends the loop | "enough" ends the loop in any letter case | Combined: "enough" or "stop" ends the loop, in any letter case |
| Changes the Check without having listed it, and merges first | only "done" ends the loop | Plan B stops at its merge and asks you |

## Not shown in the demo
- Plans A and B and their reasons are invented.
- The recording shows you choosing plan B both times. Choosing plan A works in the prototype.
