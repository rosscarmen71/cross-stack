# Spec: 58.3 · Overtaken Checks get one question

## Behaviors
- A test project with 3 Checks made wrong by a finished plan and 1 real old bug: one question listing the 3 (with plan and commit), the old bug ticketed as today, the plan not waiting. (skill run: /cross-execute)
- With no answer: nothing re-anchored or removed (N3). (skill run: /cross-execute)
- Re-anchor: Check Review ok and a planted break of today's state turns it red (N4). Remove: deleted with a `by answer <record>` history row. Keep red: recorded; the next run does not offer it.

## Rules
- A Check the judge proves a finished plan's approved change made wrong is an Overtaken Check: the run asks one question listing all of them, does not wait, and carries out each answer.

## Examples
See the global demo named in this Task's Final Verification; its Examples table is this Task's.

## Not shown in the demo
- Implementation details, decided in the plan's `how`.
