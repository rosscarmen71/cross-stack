# Execution Queue: plan 6

| id | label        | covers                | files    | waits-for | run by    | status  |
|----|--------------|-----------------------|----------|-----------|-----------|---------|
| T1 | task         | Task 6.1              | Road Map |           | sub-agent | done    |
| V1 | verification | Checks of Task 6.1    |          | T1        | with T1   | done    |
| T2 | task         | Task 6.2              | Road Map | V1        | sub-agent | done    |
| V2 | verification | Checks of Task 6.2    |          | T2        | with T2   | done    |
| T3 | task         | Task 6.3              | Road Map | V2        | sub-agent | done    |
| V3 | verification | Checks of Task 6.3    |          | T3        | with T3   | done    |
| V4 | verification | every Task in the run |          | V3, Q1 | judge     | done    |
| E1 |              | ship the run          |          | V4, Q1 | sub-agent | done    |

## Needs human

### Q1 · T3 · Task 6.3 · older behavior
- **Actionable Item:** keep the old units
- **What it needs from the user:** which units win
- **Recommendation:** the new units
- **Picture:** q1 picture
- **Answer:** the new units

### Q2 · V3 · Checks of Task 6.3 · news
- **What happened:** an old bug got a ticket
