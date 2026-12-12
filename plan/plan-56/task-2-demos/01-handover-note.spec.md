# Spec: The Handover note and the four ways a run wakes

## Example `plan/plan-12/handover.md`
```
written: 2026-12-14T13:02:11Z
Run Settings: Mode hands-off · Parallel entries 3
Open entries:
- T3 needs-human (Q2) · waits for: the user's answer
- V3 pending · waits for: T3
- F pending · waits for: V3
Choices not yet recorded: none
Open doubts: T3's builder thought the login test may be flaky; not yet proven.
Next step: on Q2's answer, start a fresh builder for T3 with the record, the answer and the Tried List.
```

## Behaviors
- **Given** the Execution Agent reports `needs-human` and ends at 13:02, **when** the user answers at 13:22, **then** the main agent resumes the same Execution Agent (warm), as today.
- **Given** the same, **when** the user answers at 16:02, **then** the main agent starts a fresh `cross-execute-chef` with `wake up` and the answer; it reads the note, the queue file and `road map evolution`, checks the Plan Branch tip and each `running` worktree, adds `2026-12-14 · woke from the Handover note`, and starts T3's fresh builder.
- **Given** `handover.md` is missing, **when** the fresh agent starts, **then** it adds `· woke with no note`, carries on from the records as `continue` does, and never stops for it.
- **Given** the note says T2 `running` but the queue file says `done`, **when** the fresh agent re-checks, **then** T2 stays `done`, is not started again, and a dated line names the difference.

## Rules
- The note is written last before the report, never after the agent wakes.
- The answer is in the queue file's `## Needs human` record before any resume or fresh start.
- No judge brief ever names `handover.md`.
