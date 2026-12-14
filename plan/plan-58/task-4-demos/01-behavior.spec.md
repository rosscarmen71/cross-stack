# Spec: 58.4 · Scripted jobs on Sonnet

## Behaviors
- The Run Settings table has the new row, and the Move, git-only entries and PR Review in `/cross-execute` and `job-pr` pass it as `model`.
- Catch Proof: every Caught Break of PR Review, 3 runs each on Opus and Sonnet (5 on disagreement); Sonnet catches each at least as often, or PR Review stays on Opus with the reason in the row (N5). (skill run: cross-judge-chef)

## Rules
- The Move's Verification Handler, git-only Queue Entries and, if its Catch Proof passes, PR Review run on Sonnet at effort high; every other role keeps its model.

## Examples
See the global demo named in this Task's Final Verification; its Examples table is this Task's.

## Not shown in the demo
- Implementation details, decided in the plan's `how`.
