# Spec: 58.2 · One run per Shared Job

## Behaviors
- `tools/claim take` by two processes at once, 100 tries: exactly one wins each time (Builder Test).
- A Claim untouched for 2 hours with its job unproven is taken over with one line; one written within 2 hours never is (Builder Test with a set clock).
- Two runs on one test project 1 s apart, 3 times: one Move each time, the wait line in the other, no ownership question (N2). (skill run: /cross-execute)
- Two runs finding the same old cause: one ticket, the second links it `(already open)`.
- Two runs needing the same old bug fixed: one fix commit, taken in by the later run and re-proven.
- `test_plan_33_task_1_playbook.py` updated to move.md's wording, never deleted.

## Rules
- Concurrent runs on one computer claim each Shared Job (the Move, old-problem tickets, one old bug's fix), so exactly one does it and the others wait with one line, never asking the user.

## Examples
See the global demo named in this Task's Final Verification; its Examples table is this Task's.

## Not shown in the demo
- Implementation details, decided in the plan's `how`.
