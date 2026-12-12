# Spec: How `tools/wait-counts` reads each count

| Count | Read from | Fixture |
|---|---|---|
| Re-reading after waits | Cache writes in the first answer after a gap over 5 min, per agent (the meter's "re-loaded"), main chat left out | one agent with a 25-min gap and 150k re-written |
| 1-hour extra | 1-hour write tokens × (1-hour − 5-minute price) | one agent with 1-hour writes |
| Questions asked twice | `## Needs human` records naming the same entry and kind as an earlier answered record | Q1 and Q3 both "T3 · older behavior", Q1 answered |
| Jobs done twice | A second builder brief for one entry with no retry, handover or fix-round line in `road map evolution` | two T2 briefs, no line between |
| Failures not found | Check failures named in all 3 "before" replays' verdicts and in none of the "after" | `test_login_render` red in all befores, absent after |
| Run minutes | First to last event of the run | — |
| Judge or helper 1-hour writes | 1-hour writes by `cross-judge-chef` or `cross-runner-chef` agents | one judge with a 1-hour write |
| Wake-ups | `woke from the Handover note` / `woke with no note` lines | one of each |

## Rules
- The done rule is plan 56's, word for word; "the setting never applied" (no 1-hour writes at all) is "not done".
