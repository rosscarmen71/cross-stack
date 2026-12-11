### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.**

Say once that the chat and the computer must stay open, and that "carry on" picks the job up if they close.

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero). Write it to `exit.md` in the job's scratch folder and in your first message. This is the Exit Condition.
2. Pick the wake mechanism using Claude Code's `/loop` in dynamic mode. An event to watch (CI, a merge, a ref advancing) gets a background command that exits on the event (`tools/pr-watch wait --jobs` for a PR, any other command run in the background), which wakes you, with a long time-based heartbeat as fallback. No event gets a fixed-interval heartbeat sized to when the result is worth re-checking. Pick each helper's model and effort for the job, per the Subagents section of `../../third-party/pstack/claude-code.md`.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits on the Job Branch if it advanced, discards changes that didn't help. Belt-and-suspenders that "might help" gets reverted, not left to ride.
   Sequence the work via the **sequence-verifiable-units** principle skill, verifying each unit before the next instead of batching checks at the end.
4. Mid-run discoveries that support the goal are yours. Address broken skills, related bugs, flaky verifiers, review noise, tooling failures, orphaned follow-ups, and fixable drift yourself via /cross-mode. Put out-of-band fixes in their own Job PR, as a Found-On-The-Way Bug. Do not park reversible work for the human or ask the user. Surface only irreversible actions, genuine product or preference calls no experiment can settle, or a real dead end, right away, while the rest goes on. Keep the predicate as the main drive, and return to it after each side fix.
5. Checkpoint every iteration via the **show-me-your-work** skill, a row for what changed and whether the predicate moved.
6. Stop when the predicate is met. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.
7. When the Exit Condition holds, a fresh `cross-judge-chef` checks it on the real thing (principle-maker-never-has-the-last-word), then run `playbooks/opening-a-pr.md`.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state, and the Job PRs.
