# Spec: What the judge is given, and when it cites

## Behaviors
- **Given** a check-in or fix round, **when** the Execution Agent briefs the judge, **then** the brief holds the tool's lines, the path of the entry's last verdict and `git diff <that verdict's commit>..HEAD`, and not the plan, Coverage Map or Evidence folder in full.
- **Given** a Task's own verification or the final verification, **when** it briefs the judge, **then** the brief holds everything today's brief holds, plus the tool's lines.
- **Given** an `OLD` line from the tool, **when** the judge writes its failure block, **then** it writes `old: yes · proof: plan/plan-6/layer/proofs/<file> (cited)` and runs nothing for it.
- **Given** a `NEW` failing Check that looks old, **when** the judge proves it on the Baseline worktree, **then** it runs `compare-layer --save-proof <check id>` there and cites the new file.
- **Given** any verification that runs breaks, **when** the judge runs them, **then** each break is run again, never cited.

## Examples
| Input | Expected output |
|-------|-----------------|
| Check-in in Task 6.1, last verdict `V2-1.md` at `a1b2c3d` | brief: tool lines + `V2-1.md` + diff `a1b2c3d..HEAD` |
| Final verification | today's brief + tool lines |
| `test_counts` old, message unchanged | cited, nothing run |
| `test_counts` message 412 → 415 | proven again on the Baseline, new proof saved |
| A Check added this run, failing | `new`; never cited |

## Not shown in the demo
- The verdict's other blocks are unchanged.
