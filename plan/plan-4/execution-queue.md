| id | label        | covers                                   | files    | waits-for          | run by    | status      |
|----|--------------|------------------------------------------|----------|--------------------|-----------|-------------|
| T1 | task         | Task 4.1                                 | Road Map |                    | sub-agent | pending     |
| V1 | verification | Checks of Task 4.1                       |          | T1                 | with T1   | pending     |
| T2 | task         | Task 4.2                                 | Road Map | V1                 | sub-agent | pending     |
| V2 | verification | Checks of Task 4.2                       |          | T2                 | with T2   | pending     |
| T3 | task         | Task 4.3                                 | Road Map | V1                 | sub-agent | pending     |
| V3 | verification | Checks of Task 4.3                       |          | T3                 | with T3   | pending     |
| T4 | task         | Task 4.4                                 | Road Map | V1                 | sub-agent | pending     |
| V4 | verification | Checks of Task 4.4                       |          | T4                 | with T4   | pending     |
| T5 | task         | Task 4.5                                 | Road Map | V1, V3             | sub-agent | pending     |
| V5 | verification | Checks of Task 4.5                       |          | T5                 | with T5   | pending     |
| T6 | task         | Task 4.6                                 | Road Map | V1, V2, V3, V4, V5 | sub-agent | pending     |
| V6 | verification | Checks of Task 4.6                       |          | T6                 | with T6   | pending     |
| V7 | verification | every Task in the run                    |          | V6                 | judge     | pending     |
| E1 |              | ship the run                             |          | V7                 | sub-agent | pending     |

Plan branch: `cross/plan-4`, started from `main`.

2026-12-07: T1 and V1 are reopened (`done` → `pending`) because the plan was revised. `test/plan_4/` on the plan branch still checks the old design and must be updated by a Verification Handler before T1 runs.

## Needs human

The T1 · Task 4.1 record was answered by the user on 2026-12-03 (retry with a new set of fix attempts) and is closed.

### T1 · Task 4.1
- **Actionable Item:** none left: all five files are written and verified on `cross/plan-4-task-1` at 84ffab3.
- **Failed requirement:** none. V1 passed with expected failures (all 40 Task 4.1 Checks pass).
- **What the judge observed:** see `plan/plan-4/verdicts/V1.md`.
- **What was tried:** not applicable.
- **What the sub-agent thinks is wrong:** nothing.
- **What it needs from the user:** review the PR at https://github.com/rosscarmen71/cross-stack/pull/30 (into `cross/plan-4`). Merge it with a merge commit (never a squash), leave comments, or ask the run to merge it.
- **Answered 2026-12-03:** "remove the cache files, then merge it". Closed.
