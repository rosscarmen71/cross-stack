# Spec: The handover

## Behaviors
- **Given** a builder whose conversation was compacted, **when** its next verification point passes and no helper is running, **then** it reports `T<n>: handover` with a Handover block and stops.
- **Given** a builder whose conversation was compacted, **when** it is inside the fix loop, **then** it carries on and does not hand over until a verification point passes.
- **Given** a `handover` report, **when** the Execution Agent reads it, **then** the entry stays `running`, the verdict is saved, and a fresh Execution Sub-agent is started with the step 1 brief plus the Handover block.
- **Given** a fresh builder with a Handover block, **when** it starts, **then** it works in the same worktree and branch, starts at the first item under `Left`, and redoes nothing under `Done`.
- **Given** an Execution Agent whose conversation was compacted, **when** entries are still running, **then** it starts no new entry and waits; **when** none is running, **then** it reports `handover` with its Run Settings, and the main agent starts a fresh Execution Agent that carries on from the queue file.

## Rules
- Rules 13 to 16 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md`.
- A handover is never a failure and never a `needs-human`: the user is not told unless the run's report lists it under `Notes for road map evolution`.
- The Execution Agent adds a dated line to `road map evolution` for every handover: `<date> · T<n> handed over after <item> at <commit>`, or `<date> · the Execution Agent handed over after <entry>`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Builder of T2 compacted after item 3; item 4 is a verification point that passes | `T2: handover`, `Handover: after item 4, at <commit>, verdict pass`, `Left: items 5–7` |
| Builder compacted during fix attempt 2 of item 4 | no handover until item 4's verdict passes |
| Fresh builder, branch tip ≠ Handover commit | `needs-human` with both commits, nothing changed |
| Execution Agent compacted while T3 runs | T4 not started; handover once T3 reports |

Practice run 2 of the plan:

| What is looked at | Expected |
|-------|-----------------|
| The verdict just before the first builder's `handover` | `Result: pass` |
| The fresh builder's first commit | a child of the first builder's last commit, on the same branch |
| Commits per Actionable Item | exactly one item's work each, none repeated |
| Entries `running` when the Execution Agent reported `handover` | none |
| The fresh Execution Agent's first action | reads `execution-queue.md` and starts the next ready entry |

## Not shown in the demo
- Real compaction, which can't be forced on cue; the practice run's test brief stands in for it.
