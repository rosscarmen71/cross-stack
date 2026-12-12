# Spec: Every verdict saved

## Behaviors
- **Given** a judge has its verdict, **when** it is about to reply, **then** it first writes the same text to `verdicts/<name>-<n>.md`.
- **Given** `V1-1.md` and `V1-2.md` exist, **when** a third round of V1 is verified, **then** the judge writes `V1-3.md` and leaves the others unchanged.
- **Given** a builder's verification point inside Task 6.1 (with entry V1), **when** its judge replies, **then** the file is `V1-<n>.md`.
- **Given** the Execution Agent receives a verdict with no file for it, **when** it records the report, **then** it saves the verdict as the next `<n>` and adds a dated `road map evolution` line.

## Rules
- No verdict file is replaced, overwritten or deleted during a run.
- The last verdict of an entry is its highest `<n>`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 6 replay: V1 ×3, V3, V4, V2 ×2 | `V1-1`, `V1-2`, `V1-3`, `V3-1`, `V4-1`, `V2-1`, `V2-2` |
| Merged Task PRs at commit `a1b2c3d` | `merged-a1b2c3d-1.md` |
| Old problems at the start | `old-problems-start-1.md` |

## Not shown in the demo
n/a
